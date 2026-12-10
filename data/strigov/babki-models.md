# Strigov/babki-models

## Resumen

`Strigov/babki-models` no es un modelo de lenguaje propiamente dicho, sino un repositorio de distribución de *bundles* firmados para la aplicación de escritorio Babki, orientada a transcripción de audio. El autor, Strigov, publica aquí los archivos comprimidos (ZIP y TAR) que el instalador de su aplicación descarga, con hashes SHA-256 y tamaños fijados en el propio instalador. El repositorio no está pensado para consumo directo por parte de desarrolladores o investigadores: la model card indica explícitamente que «nothing here is meant to be used directly».

El contenido real son artefactos de terceros empaquetados sin modificar: el modelo de reconocimiento de voz GigaAM v3 en formato ONNX FP32 (exportado por Ilya Stupakov), el modelo de diarización de hablantes pyannote speaker-diarization-community-1, el detector de actividad de voz Silero VAD v6, y runtimes de inferencia (ONNX Runtime con CUDA, llama.cpp con backend Vulkan, CPython 3.11 con PyTorch 2.8.0+cpu). El tamaño del repositorio es de 13,9 GB, coherente con la suma de runtimes CUDA, pesos ONNX y dependencias binarias.

La relevancia de este repositorio es, por tanto, la de un espejo de distribución con licencias mixtas (MIT para GigaAM y llama.cpp, CC-BY-4.0 para pyannote, EULA de NVIDIA para cuBLAS/cuDNN). No aporta arquitectura propia ni innovación técnica: es infraestructura de empaquetado reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de bundles; incluye ASR GigaAM v3 e2e-RNNT, diarización pyannote Community-1 y VAD Silero v6) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (GigaAM se distribuye como ONNX FP32) |
| Idiomas soportados | No disponible |
| Licencia | Mixta (`mixed-upstream`): MIT, CC-BY-4.0, EULA de NVIDIA CUDA, Apache-2.0 WITH LLVM-exception, PSF/MPL-2.0, BSD-3-Clause |
| Formato de pesos | ONNX (FP32), TAR, ZIP; runtimes binarios (DLL, wheels) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado por el autor. Agrupa artefactos de inferencia de terceros: GigaAM v3 e2e-RNNT (modelo de reconocimiento de voz end-to-end con decodificador RNNT, exportado a ONNX FP32), pyannote speaker-diarization-community-1 (pipeline de segmentación, embeddings y clustering PLDA para diarización) y Silero VAD v6 para detección de actividad de voz. Los pesos se redistribuyen sin modificar, con las revisiones upstream exactas y los valores SHA-256 documentados en los ficheros `*.artifact-release-record.json` y en `notices/` dentro de cada bundle.

Los runtimes empaquetados incluyen ONNX Runtime GPU 1.28.0 con cuBLAS 13.11.0.59 y cuDNN cu13 9.29.0.40, llama.cpp b10539 con backend Vulkan (`ggml-vulkan.dll` y `libomp.dll` de LLVM OpenMP), y CPython 3.11 (python-build-standalone) con PyTorch 2.8.0+cpu. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, porque el autor no entrena ninguno de los componentes.

## Capacidades

- Reconocimiento automático de voz (ASR) mediante GigaAM v3 e2e-RNNT en ONNX FP32.
- Diarización de hablantes («quién habla cuándo») con pyannote Community-1.
- Detección de actividad de voz con Silero VAD v6.
- Inferencia en CPU (bundle Quality CPU) y en GPU NVIDIA vía CUDA (bundle GPU).
- Inferencia en GPU con backend Vulkan mediante llama.cpp b10539 (runtime del «judge»).
- Empaquetado reproducible con verificación de integridad por SHA-256 y tamaño fijados en el instalador.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Transcripción de reuniones y entrevistas: la aplicación Babki usa GigaAM v3 para convertir audio en texto y pyannote para separar interlocutores, lo que permite generar actas con hablantes identificados.
- Subtitulado de vídeo: el pipeline ASR + VAD permite segmentar audio largo y producir subtítulos con marcas temporales.
- Análisis de llamadas de atención al cliente: la diarización separa agente y cliente, y el ASR transcribe la conversación para auditoría de calidad.
- Investigación en lingüística de corpus: transcripción por lotes de grabaciones con separación de hablantes para análisis posteriores.
- Accesibilidad: generación de transcripciones en tiempo real o diferido para personas con discapacidad auditiva.
- Despliegue en equipos sin GPU: el bundle Quality CPU con ONNX Runtime y PyTorch CPU permite ejecutar el pipeline completo en portátiles convencionales.
- Verificación de integridad en cadena de suministro: los hashes SHA-256 y los registros de release permiten auditar que los binarios descargados coinciden con los publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio no publica cifras de memoria por componente.
- GPU recomendadas: no disponible; el bundle GPU usa ONNX Runtime con CUDA y cuBLAS/cuDNN, y el runtime de llama.cpp usa Vulkan, pero no se especifican modelos de GPU soportados.
- CPU: el bundle Quality CPU está pensado para ejecución sin GPU, con PyTorch 2.8.0+cpu y ONNX Runtime CPU.
- Opciones de despliegue: ejecución a través de la aplicación Babki (instalador firmado); no se documenta integración con vLLM, TGI, Ollama ni llama.cpp como servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Contenido | Licencia | Uso directo | Disponibilidad |
|---|---|---|---|---|
| Strigov/babki-models | Bundles ASR + diarización + VAD para Babki | Mixta (MIT, CC-BY-4.0, EULA NVIDIA) | No (solo vía instalador) | Público, 0 descargas |
| ai-sage/GigaAM-v3 | Modelo ASR upstream | MIT | Sí | Público |
| pyannote/speaker-diarization-community-1 | Diarización upstream | CC-BY-4.0 (pesos), MIT (código) | Sí (página con gating) | Público con condiciones |
| istupakov/gigaam-v3-onnx | Conversión ONNX de GigaAM v3 | MIT | Sí | Público |

## Limitaciones y advertencias

- El repositorio no está destinado a uso directo: la model card indica que los archivos solo deben descargarse a través del instalador firmado de Babki.
- Licencia mixta: cada componente tiene su propia licencia (MIT, CC-BY-4.0, EULA de NVIDIA, Apache-2.0 WITH LLVM-exception, PSF/MPL-2.0, BSD-3-Clause); el uso comercial requiere revisar cada una por separado.
- La redistribución de pyannote Community-1 exige atribución según CC-BY-4.0; el espejo no recoge los datos de contacto de la newsletter de pyannote que sí solicita la página original.
- Los componentes de NVIDIA (cuBLAS, cuDNN) están sujetos al EULA del CUDA Toolkit, lo que puede restringir la redistribución y el uso en determinados entornos.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática de los modelos subyacentes en este repositorio.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado información de benchmarks ni de rendimiento.
- No hay información sobre idiomas soportados por GigaAM v3 en la documentación proporcionada; conviene consultar la model card upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Strigov/babki-models
- Repositorio del proyecto Babki: https://github.com/strigov/babki
- GigaAM v3 (upstream): https://huggingface.co/ai-sage/GigaAM-v3
- Conversión ONNX de GigaAM v3: https://huggingface.co/istupakov/gigaam-v3-onnx
- pyannote speaker-diarization-community-1: https://huggingface.co/pyannote/speaker-diarization-community-1
- onnxruntime-gpu 1.28.0: https://pypi.org/project/onnxruntime-gpu/1.28.0/
- nvidia-cublas 13.11.0.59: https://pypi.org/project/nvidia-cublas/13.11.0.59/
- nvidia-cudnn-cu13 9.29.0.40: https://pypi.org/project/nvidia-cudnn-cu13/9.29.0.40/
- llama.cpp b10539: https://github.com/ggml-org/llama.cpp/releases/tag/b10539
- Licencia CC BY 4.0, sección 5: https://creativecommons.org/licenses/by/4.0/legalcode#s5
