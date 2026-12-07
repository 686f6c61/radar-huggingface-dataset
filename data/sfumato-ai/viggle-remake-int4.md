# sfumato-ai/Viggle-Remake-INT4

## Resumen

Viggle-Remake-INT4 es una versión cuantizada a 4 bits de los pesos del modelo de difusión (DiT) de Viggle-Remake, un sistema de video-to-video especializado en reemplazo de personajes y edición de vídeo. La ficha la publica Sfumato, un proyecto de herramientas de cuantización, y deriva de dos modelos base: Viggle/Viggle-Remake (tarea de edición y swap) y MiniMaxAI/MiniMax-H3 (modelo fundacional sobre el que se construye). El objetivo es hacer viable la inferencia de un modelo de vídeo de gran tamaño en GPUs de consumo, reduciendo los pesos a 11,78 GB mediante cuantización W4A8.

La relevancia actual reside en que la edición de vídeo con modelos de difusión exige tradicionalmente mucha memoria (el oráculo INT8 de referencia ocupa 20,97 GB), lo que limita su uso a GPUs profesionales. Esta versión INT4, calibrada con estadísticas reales de denoising y técnicas como SmoothQuant, SVDQuant y GPTQ, permite ejecutar tanto el modo `swap` como el `edit` en GPUs CUDA desde la serie RTX 30 (sm_86) hasta Blackwell, con unos 11,9 GB de VRAM.

El modelo no es un LLM de texto: es un pipeline `video-to-video` que toma un vídeo fuente y varias imágenes de referencia para sustituir personajes o editar contenido, manteniendo la coherencia temporal y la identidad visual. La cuantización es la innovación central de esta ficha, más que la arquitectura del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de Viggle-Remake; cuantizacion W4A8 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de hasta 226 frames en los ejemplos) |
| Tipos de cuantizacion | INT4 W4A8 (pesos 4 bits, activaciones 8 bits); variante NVFP4 nativa para Blackwell en repo hermano |
| Idiomas soportados | no disponible (modelo de video, no linguistico) |
| Licencia | minimax-h3-community-license (license: other) |
| Formato de pesos | safetensors (`dit/viggle-remake-swap-int4.safetensors`, `dit/viggle-remake-edit-int4.safetensors`) |
| Tamano del repo | 23,6 GB |
| Tamano de pesos DiT | 11,78 GB |
| Libreria | minimax-h3 (ejecutable con `tela`) |
| Pipeline | video-to-video |

## Arquitectura y entrenamiento

El modelo base Viggle-Remake emplea una arquitectura DiT (Diffusion Transformer) para tareas de video-to-video, con dos modos operativos: `swap` (reemplazo de personaje) y `edit` (edición de contenido guiada por prompt). Esta ficha no modifica la arquitectura, sino que cuantiza los 200 módulos lineales del DiT a 4 bits con activaciones de 8 bits.

El proceso de cuantización, ejecutado nativamente en C++ y CUDA dentro de `tela`, consta de cuatro etapas: captura de Hessianos puramente de vídeo (`H_v`) para evitar contaminación de audio forzado; migración de canales con SmoothQuant multi-dominio, mezclando escalas RMS de Viggle con las de MiniMax-H3 para acotar cada canal dentro de 1,41× de ambas distribuciones; rama de bajo rango BF16 de rango 32 según SVDQuant y HSVDQuant; y GPTQ con rotación Hadamard de 256 puntos, grupo de 256, escalas FP16 y búsqueda de recorte de 10 puntos. Los pesos se calibran con estadísticas reales de denoising en lugar de round-to-nearest.

## Capacidades

- Reemplazo de personajes en vídeo (`swap`): sustituye la identidad de un sujeto en un clip fuente usando imágenes de referencia.
- Edición de vídeo guiada por prompt (`edit`): permite eliminar o modificar elementos de la escena (por ejemplo, eliminar turbinas).
- Coherencia temporal: procesa clips de hasta 226 frames con keyframe pins para anclar la generación.
- Condicionamiento por múltiples referencias: acepta un vídeo fuente y varias imágenes de referencia simultáneamente.
- Copia de audio verbatim: el modelo preserva la pista de audio original del vídeo fuente en lugar de sintetizarla.
- Ejecución en GPUs CUDA de consumo: soporta sm_86 (RTX 30), sm_89 (RTX 40) y sm_120/sm_121 (Blackwell).
- No dispone de tool calling, function calling, agentes ni capacidades multilingües de texto: es un modelo de vídeo.

## Casos de uso

- Reemplazo de personaje en postproducción: sustituir un actor o figura por otra identidad en un clip rodado, usando el modo `swap` con imágenes de referencia y pins de keyframe para mantener la coherencia entre frames.
- Eliminación de objetos en vídeo: usar el modo `edit` con un prompt para borrar elementos no deseados (como turbinas en un paisaje) manteniendo el resto de la escena intacta y el audio original.
- Prototipado rápido en GPUs de consumo: un estudio pequeño puede ejecutar el pipeline en una RTX 3090 con unos 11,9 GB de VRAM, sin necesidad de GPUs de centro de datos.
- Generación de variantes de contenido para redes sociales: crear versiones alternativas de un clip con distinto personaje o escenario, manteniendo la estructura temporal del original.
- Previsualización de VFX antes de render final: validar el resultado de un swap o edit a 4 bits (PSNR medio de 36,99 dB frente al oráculo INT8 en el clip de edición) antes de comprometer recursos a una pasada de mayor precisión.
- Investigación en cuantización de modelos de difusión: servir como referencia reproducible para calibrar y comparar técnicas (SmoothQuant, SVDQuant, GPTQ) sobre un DiT de vídeo real.
- Integración en pipelines de edición automatizada: el formato safetensors y la herramienta `tela` permiten encadenar renders por línea de comandos con semillas y prompts fijos para resultados deterministas.

## Benchmarks y rendimiento

Resultados de paridad frente al oráculo INT8 (20,97 GB) en la misma RTX 3090, sobre clips no vistos durante la calibración:

| Clip | Modo y pins | Render INT8 | Render W4A8 | PSNR medio | PSNR mínimo | SSIM medio | PSNR en pins |
|---|---|---:|---:|---:|---:|---:|---|
| edit-remove-turbines (226 f) | edit · 12,190 | 200,2 s | 209,4 s | 36,99 dB | 34,60 dB | 0,9649 | f12: 37,63 dB · f190: 37,96 dB |
| swap-card-royals (73 f) | swap · 12,60 | 57,7 s | 61,5 s | 30,07 dB | 28,06 dB | 0,9711 | f12: 33,07 dB · f60: 32,56 dB |
| swap-pineapple-mascot (226 f) | swap · 12,184 | 199,6 s | 213,3 s | 22,15 dB | (dato truncado en la informacion disponible) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: unos 11,9 GB para inferencia en modo `swap` y `edit` (50/50 bloques residentes en RTX 3090).
- GPUs compatibles: toda la gama CUDA desde RTX 30 (sm_86) y RTX 40 (sm_89) hasta Blackwell (sm_120/sm_121); para FP4 nativo en Blackwell existe el repo hermano `sfumato-ai/Viggle-Remake-NVFP4`.
- Cabe en GPUs de consumo: sí, en RTX 3090 y presumiblemente en RTX 4090 y modelos con 12 GB o más de VRAM; no se especifican requisitos para GPUs de 8 GB.
- Despliegue: mediante la herramienta `tela` (CLI `tela render` y `tela quantize`), con calibración nativa en C++/CUDA sin dependencias de Python.
- Latencia observada en RTX 3090: 209,4 s para 226 frames en modo `edit`; 61,5 s para 73 frames en modo `swap`; 213,3 s para 226 frames en modo `swap`.
- Throughput: no disponible de forma explícita; se puede derivar de los tiempos anteriores (aproximadamente 0,9-1,1 s por frame en los clips de 226 frames).

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viggle-Remake-INT4 (esta ficha) | 11,78 GB DiT W4A8 | no disponible | safetensors INT4 | minimax-h3-community-license | Hugging Face |
| Viggle-Remake (INT8 oracle) | 20,97 GB | no disponible | safetensors INT8 | minimax-h3-community-license | Hugging Face (Viggle/Viggle-Remake) |
| Viggle-Remake-NVFP4 | no disponible | no disponible | NVFP4 | minimax-h3-community-license | Hugging Face (sfumato-ai) |
| MiniMax-H3 (base fundacional) | no disponible | no disponible | no disponible | no disponible | Hugging Face (MiniMaxAI/MiniMax-H3) |

La comparativa se limita a las variantes del mismo modelo base; no se dispone de datos de otros modelos de video-to-video en la información proporcionada.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license` es de tipo "other": es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- El clip `swap-pineapple-mascot` muestra una caída notable de calidad (PSNR medio de 22,15 dB frente al oráculo INT8), por debajo del umbral de 25 dB que el autor considera "visualmente muy cercano"; el rendimiento no es uniforme entre escenarios.
- La cuantización introduce degradación acumulativa en clips largos (226 frames) y en escenas con movimiento complejo; conviene validar con clips propios antes de producción.
- Riesgo de artefactos y pérdida de identidad en el reemplazo de personajes, especialmente con referencias pobres o múltiples sujetos.
- El modelo copia el audio verbatim: no genera ni sincroniza audio nuevo, lo que limita su uso en doblaje o sustitución de voz.
- No hay información sobre sesgos demográficos del modelo base; al operar sobre rostros y personas, existe riesgo de sesgo en la representación de identidades.
- Requiere la herramienta `tela` y un entorno CUDA concreto; no es compatible con ecosistemas estándar como diffusers o ComfyUI según la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/Viggle-Remake-INT4
- Modelo base Viggle-Remake: https://huggingface.co/Viggle/Viggle-Remake
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Variante NVFP4 para Blackwell: https://huggingface.co/sfumato-ai/Viggle-Remake-NVFP4
- Repositorio de la herramienta tela: https://github.com/sfumato-ai/tela
- Prompts de calibración: https://github.com/sfumato-ai/tela/tree/main/docs/calibration
- Metodología de calibración: https://github.com/sfumato-ai/tela/blob/main/docs/calibration.md
- Paper SmoothQuant: https://arxiv.org/abs/2211.10438
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
