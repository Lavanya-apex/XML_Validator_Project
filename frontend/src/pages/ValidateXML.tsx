// import { useState } from 'react'
// import { useMutation } from '@tanstack/react-query'
// import { validationAPI } from '@/services/api'
// import Button from '@/components/ui/Button'
// import Input from '@/components/ui/Input'
// import { Card, CardHeader, CardTitle, CardDescription, CardContent } from '@/components/ui/Card'
// import { Upload, Link as LinkIcon, FileSpreadsheet, CheckCircle, XCircle, AlertCircle } from 'lucide-react'
// import type { Validation } from '@/types'
// import { formatDuration } from '@/lib/utils'

// export default function ValidateXML() {
//   const [activeTab, setActiveTab] = useState<'file' | 'url' | 'batch'>('file')
//   const [file, setFile] = useState<File | null>(null)
//   const [url, setUrl] = useState('')
//   const [batchFile, setBatchFile] = useState<File | null>(null)
//   const [validationResult, setValidationResult] = useState<Validation | null>(null)

//   const validateFileMutation = useMutation({
//     mutationFn: (file: File) => validationAPI.validateFile(file),
//     onSuccess: (data) => {
//       setValidationResult(data)
//     },
//     onError: (error: any) => {
//       alert(error.response?.data?.detail || 'Validation failed')
//     },
//   })

//   const validateURLMutation = useMutation({
//     mutationFn: (url: string) => validationAPI.validateURL(url),
//     onSuccess: (data) => {
//       setValidationResult(data)
//     },
//     onError: (error: any) => {
//       alert(error.response?.data?.detail || 'Validation failed')
//     },
//   })

//   const validateBatchMutation = useMutation({
//     mutationFn: (file: File) => validationAPI.validateExcelBatch(file),
//     onSuccess: (data) => {
//       setValidationResult(data)
//     },
//     onError: (error: any) => {
//       alert(error.response?.data?.detail || 'Validation failed')
//     },
//   })

//   const handleFileUpload = (e: React.FormEvent) => {
//     e.preventDefault()
//     if (file) {
//       validateFileMutation.mutate(file)
//     }
//   }

//   const handleURLValidation = (e: React.FormEvent) => {
//     e.preventDefault()
//     if (url) {
//       validateURLMutation.mutate(url)
//     }
//   }

//   const handleBatchUpload = (e: React.FormEvent) => {
//     e.preventDefault()
//     if (batchFile) {
//       validateBatchMutation.mutate(batchFile)
//     }
//   }

//   const getStatusIcon = (status: string) => {
//     switch (status) {
//       case 'success':
//         return <CheckCircle className="w-6 h-6 text-green-500" />
//       case 'failed':
//         return <XCircle className="w-6 h-6 text-red-500" />
//       case 'partial':
//         return <AlertCircle className="w-6 h-6 text-yellow-500" />
//       default:
//         return null
//     }
//   }

//   return (
//     <div className="max-w-4xl mx-auto space-y-6">
//       <h1 className="text-3xl font-bold">Validate XML</h1>

//       <Card>
//         <CardHeader>
//           <CardTitle>Upload & Validate</CardTitle>
//           <CardDescription>Choose a validation method below</CardDescription>
//         </CardHeader>
//         <CardContent>
//           {/* Tabs */}
//           <div className="flex space-x-2 mb-6 border-b">
//             <button
//               className={`px-4 py-2 font-medium ${
//                 activeTab === 'file'
//                   ? 'text-primary border-b-2 border-primary'
//                   : 'text-muted-foreground hover:text-foreground'
//               }`}
//               onClick={() => setActiveTab('file')}
//             >
//               <Upload className="w-4 h-4 inline mr-2" />
//               File Upload
//             </button>
//             <button
//               className={`px-4 py-2 font-medium ${
//                 activeTab === 'url'
//                   ? 'text-primary border-b-2 border-primary'
//                   : 'text-muted-foreground hover:text-foreground'
//               }`}
//               onClick={() => setActiveTab('url')}
//             >
//               <LinkIcon className="w-4 h-4 inline mr-2" />
//               URL
//             </button>
//             <button
//               className={`px-4 py-2 font-medium ${
//                 activeTab === 'batch'
//                   ? 'text-primary border-b-2 border-primary'
//                   : 'text-muted-foreground hover:text-foreground'
//               }`}
//               onClick={() => setActiveTab('batch')}
//             >
//               <FileSpreadsheet className="w-4 h-4 inline mr-2" />
//               Excel Batch
//             </button>
//           </div>

//           {/* File Upload Tab */}
//           {activeTab === 'file' && (
//             <form onSubmit={handleFileUpload} className="space-y-4">
//               <div>
//                 <label className="block text-sm font-medium mb-2">Select XML File</label>
//                 <Input
//                   type="file"
//                   accept=".xml"
//                   onChange={(e) => setFile(e.target.files?.[0] || null)}
//                   required
//                 />
//               </div>
//               <Button type="submit" disabled={validateFileMutation.isPending || !file}>
//                 {validateFileMutation.isPending ? 'Validating...' : 'Validate File'}
//               </Button>
//             </form>
//           )}

//           {/* URL Tab */}
//           {activeTab === 'url' && (
//             <form onSubmit={handleURLValidation} className="space-y-4">
//               <div>
//                 <label className="block text-sm font-medium mb-2">XML URL</label>
//                 <Input
//                   type="url"
//                   placeholder="https://example.com/data.xml"
//                   value={url}
//                   onChange={(e) => setUrl(e.target.value)}
//                   required
//                 />
//               </div>
//               <Button type="submit" disabled={validateURLMutation.isPending || !url}>
//                 {validateURLMutation.isPending ? 'Validating...' : 'Validate URL'}
//               </Button>
//             </form>
//           )}

//           {/* Excel Batch Tab */}
//           {activeTab === 'batch' && (
//             <form onSubmit={handleBatchUpload} className="space-y-4">
//               <div>
//                 <label className="block text-sm font-medium mb-2">
//                   Select Excel File
//                 </label>
//                 <p className="text-sm text-muted-foreground mb-2">
//                   Excel file must contain 'xml_content' and 'expected_result' columns
//                 </p>
//                 <Input
//                   type="file"
//                   accept=".xlsx,.xls"
//                   onChange={(e) => setBatchFile(e.target.files?.[0] || null)}
//                   required
//                 />
//               </div>
//               <Button type="submit" disabled={validateBatchMutation.isPending || !batchFile}>
//                 {validateBatchMutation.isPending ? 'Validating...' : 'Validate Batch'}
//               </Button>
//             </form>
//           )}
//         </CardContent>
//       </Card>

//       {/* Results */}
//       {validationResult && (
//         <Card>
//           <CardHeader>
//             <CardTitle className="flex items-center gap-2">
//               {getStatusIcon(validationResult.status)}
//               Validation Results
//             </CardTitle>
//           </CardHeader>
//           <CardContent className="space-y-4">
//             <div className="grid grid-cols-2 gap-4">
//               <div>
//                 <p className="text-sm text-muted-foreground">Status</p>
//                 <p className="font-medium capitalize">{validationResult.status}</p>
//               </div>
//               <div>
//                 <p className="text-sm text-muted-foreground">Execution Time</p>
//                 <p className="font-medium">
//                   {validationResult.execution_time
//                     ? formatDuration(validationResult.execution_time)
//                     : 'N/A'}
//                 </p>
//               </div>
//               <div>
//                 <p className="text-sm text-muted-foreground">Type</p>
//                 <p className="font-medium capitalize">{validationResult.validation_type}</p>
//               </div>
//               <div>
//                 <p className="text-sm text-muted-foreground">Source</p>
//                 <p className="font-medium truncate">{validationResult.source}</p>
//               </div>
//             </div>

//             {/* Results Details */}
//             <div>
//               <p className="text-sm font-medium mb-2">Results:</p>
//               <pre className="bg-muted p-4 rounded-md overflow-x-auto text-xs">
//                 {JSON.stringify(validationResult.results, null, 2)}
//               </pre>
//             </div>

//             {/* Error Details */}
//             {validationResult.error_details && (
//               <div>
//                 <p className="text-sm font-medium mb-2 text-destructive">Errors:</p>
//                 <pre className="bg-destructive/10 p-4 rounded-md overflow-x-auto text-xs">
//                   {JSON.stringify(validationResult.error_details, null, 2)}
//                 </pre>
//               </div>
//             )}
//           </CardContent>
//         </Card>
//       )}
//     </div>
//   )
// }

// import { useState } from 'react'
// import { useMutation } from '@tanstack/react-query'
// import { validationAPI } from '@/services/api'
// import Button from '@/components/ui/Button'
// import Input from '@/components/ui/Input'
// import { Card, CardHeader, CardTitle, CardDescription, CardContent } from '@/components/ui/Card'
// import { Upload, Link as LinkIcon, FileSpreadsheet, CheckCircle, XCircle, AlertCircle } from 'lucide-react'
// import type { Validation } from '@/types'
// import { formatDuration } from '@/lib/utils'

// export default function ValidateXML() {
//   const [activeTab, setActiveTab] = useState<'file' | 'url' | 'batch'>('file')
//   const [file, setFile] = useState<File | null>(null)
//   const [url, setUrl] = useState('')
//   const [batchFile, setBatchFile] = useState<File | null>(null)
//   const [validationResult, setValidationResult] = useState<Validation | null>(null)

//   // Color constant to match your sidebar "Validate XML" item
//   // const brandDarkBlue = "bg-[#2D3748] hover:bg-[#1a202c] text-white border-none";
//   const brandDarkBlue = "bg-[#2D3748] hover:bg-[#1a202c] text-white border-none transition-colors";

//   const validateFileMutation = useMutation({
//     mutationFn: (file: File) => validationAPI.validateFile(file),
//     onSuccess: (data) => {
//       setValidationResult(data)
//     },
//     onError: (error: any) => {
//       alert(error.response?.data?.detail || 'Validation failed')
//     },
//   })

//   const validateURLMutation = useMutation({
//     mutationFn: (url: string) => validationAPI.validateURL(url),
//     onSuccess: (data) => {
//       setValidationResult(data)
//     },
//     onError: (error: any) => {
//       alert(error.response?.data?.detail || 'Validation failed')
//     },
//   })

//   const validateBatchMutation = useMutation({
//     mutationFn: (file: File) => validationAPI.validateExcelBatch(file),
//     onSuccess: (data) => {
//       setValidationResult(data)
//     },
//     onError: (error: any) => {
//       alert(error.response?.data?.detail || 'Validation failed')
//     },
//   })

//   const handleFileUpload = (e: React.FormEvent) => {
//     e.preventDefault()
//     if (file) {
//       validateFileMutation.mutate(file)
//     }
//   }

//   const handleURLValidation = (e: React.FormEvent) => {
//     e.preventDefault()
//     if (url) {
//       validateURLMutation.mutate(url)
//     }
//   }

//   const handleBatchUpload = (e: React.FormEvent) => {
//     e.preventDefault()
//     if (batchFile) {
//       validateBatchMutation.mutate(batchFile)
//     }
//   }

//   const getStatusIcon = (status: string) => {
//     switch (status) {
//       case 'success':
//         return <CheckCircle className="w-6 h-6 text-green-500" />
//       case 'failed':
//         return <XCircle className="w-6 h-6 text-red-500" />
//       case 'partial':
//         return <AlertCircle className="w-6 h-6 text-yellow-500" />
//       default:
//         return null
//     }
//   }

// //   
// // export default function ValidateXML() {
  


//   return (
//     <div className="max-w-4xl mx-auto space-y-6">
//       <h1 className="text-3xl font-bold">Validate XML</h1>

//       <Card>
//         <CardHeader>
//           <CardTitle>Upload & Validate</CardTitle>
//         </CardHeader>
//         <CardContent>
//           {/* Tabs */}
//           <div className="flex space-x-2 mb-6 border-b">
//             <button
//               className={`px-4 py-2 font-medium transition-colors ${
//                 activeTab === 'file'
//                   ? 'text-primary border-b-2 border-primary'
//                   : 'text-muted-foreground hover:text-foreground'
//               }`}
//               onClick={() => setActiveTab('file')}
//             >
//               <Upload className="w-4 h-4 inline mr-2" />
//               File Upload
//             </button>
//             <button
//               className={`px-4 py-2 font-medium transition-colors ${
//                 activeTab === 'url'
//                   ? 'text-primary border-b-2 border-primary'
//                   : 'text-muted-foreground hover:text-foreground'
//               }`}
//               onClick={() => setActiveTab('url')}
//             >
//               <LinkIcon className="w-4 h-4 inline mr-2" />
//               URL
//             </button>
//           </div>

//           {/* File Upload Tab */}
//           {activeTab === 'file' && (
//             <form onSubmit={handleFileUpload} className="space-y-4">
//               <div>
//                 <label className="block text-sm font-medium mb-2">Select XML File</label>
//                 <Input
//                   type="file"
//                   accept=".xml"
//                   onChange={(e) => setFile(e.target.files?.[0] || null)}
//                   required
//                 />
//               </div>
//               {/* 2. Updated Button with brandDarkBlue */}
//               <Button 
//                 type="submit" 
//                 className={brandDarkBlue} 
//                 disabled={validateFileMutation.isPending || !file}
//               >
//                 {validateFileMutation.isPending ? 'Validating...' : 'Validate File'}
//               </Button>
//             </form>
//           )}

//           {/* URL Tab */}
//           {activeTab === 'url' && (
//             <form onSubmit={handleURLValidation} className="space-y-4">
//               <div>
//                 <label className="block text-sm font-medium mb-2">XML URL</label>
//                 <Input
//                   type="url"
//                   placeholder="https://example.com/data.xml"
//                   value={url}
//                   onChange={(e) => setUrl(e.target.value)}
//                   required
//                 />
//               </div>
//               {/* 3. Updated Button with brandDarkBlue */}
//               <Button 
//                 type="submit" 
//                 className={brandDarkBlue}
//                 disabled={validateURLMutation.isPending || !url}
//               >
//                 {validateURLMutation.isPending ? 'Validating...' : 'Validate URL'}
//               </Button>
//             </form>
//           )}
//         </CardContent>
//       </Card>

//     </div>
//   )
// }

import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { validationAPI } from '@/services/api'
import Button from '@/components/ui/Button'
import Input from '@/components/ui/Input'
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/Card'
import { Upload, Link as LinkIcon, CheckCircle, XCircle, AlertCircle } from 'lucide-react'
import type { Validation } from '@/types'
import { formatDuration } from '@/lib/utils'

export default function ValidateXML() {
  const [activeTab, setActiveTab] = useState<'file' | 'url'>('file')
  const [file, setFile] = useState<File | null>(null)
  const [url, setUrl] = useState('')
  const [validationResult, setValidationResult] = useState<Validation | null>(null)

  // This matches the exact dark navy from your "Validate XML" sidebar item
  const brandDarkBlue = "bg-[#2D3748] hover:bg-[#1a202c] text-white border-none transition-all disabled:opacity-50 disabled:bg-[#2D3748]";

  // Mutations (Simplified for brevity, keep your existing logic)
  const validateFileMutation = useMutation({
    mutationFn: (file: File) => validationAPI.validateFile(file),
    onSuccess: (data) => setValidationResult(data),
    onError: (error: any) => alert(error.response?.data?.detail || 'Validation failed'),
  })

  const validateURLMutation = useMutation({
    mutationFn: (url: string) => validationAPI.validateURL(url),
    onSuccess: (data) => setValidationResult(data),
    onError: (error: any) => alert(error.response?.data?.detail || 'Validation failed'),
  })

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'success': return <CheckCircle className="w-6 h-6 text-green-500" />
      case 'failed': return <XCircle className="w-6 h-6 text-red-500" />
      case 'partial': return <AlertCircle className="w-6 h-6 text-yellow-500" />
      default: return null
    }
  }

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <h1 className="text-3xl font-bold text-slate-800">Validate XML</h1>

      <Card className="border-slate-200 shadow-sm">
        <CardHeader className="pb-4">
          <CardTitle className="text-2xl font-semibold">Upload & Validate</CardTitle>
        </CardHeader>
        <CardContent>
          {/* Tabs - Styled to match image */}
          <div className="flex space-x-6 mb-8 border-b border-slate-200">
            <button
              className={`flex items-center pb-2 text-sm font-medium transition-all ${
                activeTab === 'file'
                  ? 'text-blue-600 border-b-2 border-blue-600'
                  : 'text-slate-500 hover:text-slate-700'
              }`}
              onClick={() => setActiveTab('file')}
            >
              <Upload className="w-4 h-4 mr-2" />
              File Upload
            </button>
            <button
              className={`flex items-center pb-2 text-sm font-medium transition-all ${
                activeTab === 'url'
                  ? 'text-blue-600 border-b-2 border-blue-600'
                  : 'text-slate-500 hover:text-slate-700'
              }`}
              onClick={() => setActiveTab('url')}
            >
              <LinkIcon className="w-4 h-4 mr-2" />
              URL
            </button>
          </div>

          {/* Form Content */}
          <div className="mt-4">
            {activeTab === 'file' ? (
              <form onSubmit={(e) => { e.preventDefault(); if (file) validateFileMutation.mutate(file); }} className="space-y-6">
                <div className="space-y-2">
                  <label className="text-sm font-semibold text-slate-700">Select XML File</label>
                  <Input
                    type="file"
                    accept=".xml"
                    className="cursor-pointer"
                    onChange={(e) => setFile(e.target.files?.[0] || null)}
                    required
                  />
                </div>
                <Button 
                  type="submit" 
                  className={brandDarkBlue}
                  disabled={validateFileMutation.isPending || !file}
                >
                  {validateFileMutation.isPending ? 'Validating...' : 'Validate File'}
                </Button>
              </form>
            ) : (
              <form onSubmit={(e) => { e.preventDefault(); if (url) validateURLMutation.mutate(url); }} className="space-y-6">
                <div className="space-y-2">
                  <label className="text-sm font-semibold text-slate-700">XML URL</label>
                  <Input
                    type="url"
                    placeholder="https://example.com/data.xml"
                    value={url}
                    onChange={(e) => setUrl(e.target.value)}
                    required
                  />
                </div>
                <Button 
                  type="submit" 
                  className={brandDarkBlue}
                  disabled={validateURLMutation.isPending || !url}
                >
                  {validateURLMutation.isPending ? 'Validating...' : 'Validate URL'}
                </Button>
              </form>
            )}
          </div>
        </CardContent>
      </Card>

      {/* Results Section */}
      {validationResult && (
        <Card className="animate-in fade-in duration-500">
          <CardHeader>
            <CardTitle className="flex items-center gap-2">
              {getStatusIcon(validationResult.status)}
              Validation Results
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="grid grid-cols-2 gap-4 bg-slate-50 p-4 rounded-lg">
              <div>
                <p className="text-xs text-slate-500 uppercase tracking-wider">Status</p>
                <p className="font-bold capitalize text-slate-800">{validationResult.status}</p>
              </div>
              <div>
                <p className="text-xs text-slate-500 uppercase tracking-wider">Execution Time</p>
                <p className="font-bold text-slate-800">
                  {validationResult.execution_time ? formatDuration(validationResult.execution_time) : 'N/A'}
                </p>
              </div>
            </div>

            <div className="space-y-2">
              <p className="text-sm font-semibold text-slate-700">Results Data</p>
              <pre className="bg-slate-900 text-slate-100 p-4 rounded-md overflow-x-auto text-xs leading-relaxed">
                {JSON.stringify(validationResult.results, null, 2)}
              </pre>
            </div>
          </CardContent>
        </Card>
      )}
    </div>
  )
}