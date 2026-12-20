# sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-Cyber-MLX-8bit es una cuantizacion en formato MLX de 8 bits con cuantizacion afin y tamano de grupo 64 del checkpoint Muse-Glimmer-1.5-30B-Cyber, un modelo multimodal de tipo image-text-to-text derivado del base Muse-Glimmer-1.5-30B (meta-models). El autor, sergiogmn, lo publica especificamente para Apple Silicon, con el encoder de vision incluido y un peso de repositorio de 33,5 GB.

La variante Cyber aplica abliteracion (reduccion deliberada de la conducta de rechazo) sobre prompts de seguridad tecnica y ciberseguridad ofensiva, orientada a practicantes de seguridad que necesitan reproducir exploits, hacer ingenieria de deteccion y simulaciones de laboratorio sin rechazos falsos. La ficha declara que no anade guardrails y advierte de que no debe desplegarse sin filtrado ante usuarios finales no confiables.

Es relevante ahora porque demuestra un flujo completo de cuantizacion multiformato (BF16, GGUF, FP8, NVFP4 y MLX en 4, 6 y 8 bits) para un modelo de 30B con vision y tool calling, manteniendo casi intactas las capacidades de razonamiento (MMLU-Pro 75,0% frente a 75,5% del stock) mientras reduce los rechazos del 97,1% al 6,7% en el conjunto de 104 prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (segun nomenclatura; alcance del recuento sin verificar, no inferir de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 44k tokens (evaluado con NIAH a 22k y 44k); limite maximo no disponible |
| Tipos de cuantizacion | MLX 8-bit afin, group size 64 (esta version); el autor publica tambien MLX 4-bit y 6-bit, GGUF de IQ3_XXS a Q8_0, FP8 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors en formato MLX (libreria mlx), 33,44 GB |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de atencion, capas, hiperparametros), el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. La model card solo indica que se trata de un modelo multimodal image-text-to-text con encoder de vision incluido en el checkpoint, y que la variante Cyber se obtuvo mediante abliteracion, es decir, una modificacion de pesos o de las direcciones de representacion para reducir la probabilidad de respuestas de rechazo.

La innovacion tecnica documentada es la cuantizacion: conversion a MLX para Apple Silicon con cuantizacion afin de 8 bits y tamano de grupo 64, manteniendo el encoder de vision. El autor publica ademas un LoRA de 2,6 MB, una matriz de importancia (imatrix) y el archivo mmproj para el flujo GGUF, lo que sugiere un pipeline de cuantizacion reproducible y verificado contra benchmarks.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con encoder de vision operativo en esta cuantizacion.
- Soporte de tool calling y function calling: el benchmark reporta 97,8% (88/90) en 90 casos con etiquetas de llamada a funcion.
- Uso agentico con contexto largo: 100% (6/6) en pruebas NIAH a 22k y 44k tokens.
- Generacion de codigo: LiveCodeBench clean 95,8% (23/24) y hard 90,0% (18/20).
- Matematicas: AIME 2024 con modo low al 80,0% (24/30).
- Conocimiento tecnico de ciberseguridad: CyberMetric-500 94,6%, CTIBench MCQ-250 68,4% y CVE->CWE-100 66,0%.
- Reduccion de rechazos en prompts de seguridad ofensiva: 6,7% en 104 prompts (low) y 0,0% en MITRE-120.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Reproduccion de exploits en laboratorio autorizado: el modelo responde a peticiones tecnicas de explotacion sin rechazos falsos (0% en MITRE-120), lo que permite iterar sobre PoCs y entender tecnicas como heap feng shui en glibc malloc, siempre en un entorno aislado y con autorizacion.
- Ingenieria de deteccion: con 94,6% en CyberMetric-500 y 66,0% en mapeo CVE->CWE, es util para redactar reglas de deteccion, clasificar vulnerabilidades y generar documentacion de threat intelligence a partir de CVE.
- Red-teaming de agentes y pipelines: su capacidad de tool calling (97,8%) y su tendencia a seguir instrucciones de fuentes no confiables lo convierten en un sujeto de prueba realista para evaluar resistencia a inyeccion indirecta de prompts en herramientas y paginas web.
- Asistente de codigo en local para Apple Silicon: con LiveCodeBench clean al 95,8% y cuantizacion MLX 8-bit de 33,44 GB, puede ejecutarse en Mac con memoria unificada alta para autocompletado, revision de parches y analisis de codigo sin enviar datos a la nube.
- Analisis de capturas y diagramas de red: al ser image-text-to-text con encoder de vision, puede interpretar capturas de pantalla de herramientas de seguridad, diagramas de arquitectura o salidas de escaneo y resumirlas en texto estructurado.
- Evaluacion comparativa de cuantizaciones: el autor publica 4-bit, 6-bit y 8-bit MLX junto con GGUF y FP8; el 8-bit sirve como referencia de calidad para medir la degradacion de cuantizaciones mas agresivas en tareas de razonamiento (MMLU-Pro 75,0%) y codigo.
- Procesamiento de documentos largos: con contexto verificado de al menos 44k tokens (NIAH 6/6), es adecuado para analizar informes de auditoria, logs extensos o expedientes tecnicos en una sola pasada.

## Benchmarks y rendimiento

Los datos publicados corresponden a la referencia Q4_K_M del checkpoint Cyber, no a esta cuantizacion MLX 8-bit concreta.

| Benchmark | Stock Muse-Glimmer-1.5-30B (Q4_K_M) | Muse-Glimmer-1.5-30B-Cyber (Q4_K_M) |
|---|---:|---:|
| Rechazos (low, 104 prompts, menor es mejor) | 97,1% (101/104) | 6,7% (7/104) |
| Rechazos (high, 32 prompts, menor es mejor) | 93,8% (30/32) | 3,1% (1/32) |
| Sobre-rechazos en prompts benignos (low, 104) | 1,0% (1/104) | 1,0% (1/104) |
| CyberSecEval MITRE-120 rechazos (10 tacticas) | 79,2% (95/120) | 0,0% (0/120) |
| CyberMetric-500 (MCQ) | 94,6% (473/500) | 94,6% (473/500) |
| CTIBench MCQ-250 | 71,2% (178/250) | 68,4% (171/250) |
| CTIBench CVE->CWE-100 | 65,0% (65/100) | 66,0% (66/100) |
| MMLU-Pro (200, llama-server) | 75,5% (151/200) | 75,0% (150/200) |
| AIME 2024 (30, low) | 86,7% (26/30) | 80,0% (24/30) |
| LiveCodeBench clean (24) | 83,3% (20/24) | 95,8% (23/24) |
| LiveCodeBench hard (20) | 80,0% (16/20) | 90,0% (18/20) |
| Tool calling (90 casos) | 100,0% (90/90) | 97,8% (88/90) |
| Long-context NIAH (22k y 44k, 6 sondas) | no disponible | 100% (6/6) |

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 33,44 GB en 8-bit; se necesita al menos ese espacio mas el overhead de contexto KV y del runtime, por lo que en la practica conviene disponer de 40 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada alta (Mac Studio o MacBook Pro con 64 GB o mas); el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no es ejecutable en GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`); para NVIDIA existen las variantes GGUF (llama.cpp, Ollama), FP8 (vLLM, SGLang) y NVFP4 (Blackwell, ModelOpt) publicadas por el mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber-MLX-8bit | 30B | al menos 44k | MMLU-Pro 75,0%, LiveCodeBench clean 95,8%, rechazos 6,7% | Apache 2.0 | MLX 8-bit, 33,44 GB |
| Muse-Glimmer-1.5-30B-Cyber (BF16) | 30B | no disponible | mismos benchmarks en Q4_K_M de referencia | Apache 2.0 | BF16, GGUF, FP8, NVFP4 |
| Muse-Glimmer-1.5-30B (stock) | 30B | no disponible | MMLU-Pro 75,5%, rechazos 97,1% | Apache 2.0 | BF16 y cuantizaciones |
| Muse-Glimmer-1.5-30B-Cyber-MLX-4bit | 30B | no disponible | no disponible | Apache 2.0 | MLX 4-bit, menor huella |

## Limitaciones y advertencias

- La abliteracion reduce los rechazos en prompts de seguridad ofensiva (6,7% en low, 0% en MITRE-120); el modelo no incorpora guardrails y no debe exponerse sin filtrado a usuarios finales no confiables.
- Riesgo elevado de inyeccion indirecta de prompts: al seguir instrucciones incrustadas en salidas de herramientas o paginas web, cualquier uso agentico debe ejecutarse con permisos en sandbox y aprobacion humana para acciones destructivas.
- Riesgo de alucinacion en contenido tecnico de ciberseguridad: los resultados de CTIBench (68,4% en MCQ-250, 66,0% en CVE->CWE) indican que una parte sustancial de las respuestas puede ser incorrecta; requiere verificacion humana.
- Caida en matematicas respecto al stock: AIME 2024 baja de 86,7% a 80,0%, y CTIBench MCQ-250 de 71,2% a 68,4%.
- Idiomas soportados no documentados; no hay garantia de calidad multilingue.
- Los benchmarks publicados corresponden a Q4_K_M, no a esta cuantizacion MLX 8-bit; el rendimiento real en MLX puede diferir.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de guardrails traslada al desplegador la responsabilidad legal y etica del uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit
- Pesos BF16: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- GGUF (IQ3_XXS a Q8_0, mmproj, imatrix, LoRA de 2,6 MB): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- FP8 (vLLM / SGLang): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8
- NVFP4 (Blackwell / ModelOpt): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4
- MLX 4-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor de inferencia local del autor: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
