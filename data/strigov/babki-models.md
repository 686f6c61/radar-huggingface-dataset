# Strigov/babki-models

## Resumen

`Strigov/babki-models` no es un modelo de lenguaje en sentido estricto, sino un repositorio de bundles autocontenidos y firmados destinados a la aplicacion de escritorio de transcripcion Transcribario. El autor, Strigov, empaqueta en un unico repositorio de 26,5 GB las dependencias binarias y los pesos de terceros que la aplicacion descarga en tiempo de instalacion, verificando su integridad mediante SHA-256 y tamano fijados en el instalador. La model card advierte explicitamente de que el contenido no esta pensado para usarse directamente.

El repositorio agrupa cuatro tipos de artefactos: paquetes de calidad para CPU y GPU (con runtime de Python 3.11 y PyTorch 2.8.0+cpu), un paquete CUDA que incluye ONNX Runtime con cuBLAS y cuDNN junto con el runtime Vulkan de llama.cpp b10539, el export ONNX FP32 de GigaAM v3 e2e-RNNT para reconocimiento de voz, y el modelo de diarizacion pyannote speaker-diarization-community-1 en su revision `3533c8cf8e369892e6b79ff1bf80f7b0286a54ee`. Su relevancia es operativa: actua como espejo redistribuible y con atribucion de pesos con licencias permisivas (MIT, CC-BY-4.0) que de otro modo requeririan acceso a paginas con gating.

No se dispone de datos sobre arquitectura, numero de parametros ni longitud de contexto del conjunto, ya que el repositorio no contiene un unico modelo entrenado por el autor sino artefactos empaquetados de varios proyectos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de bundles; incluye ASR RNNT, diarizacion, VAD y runtime llama.cpp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el bundle de GigaAM se distribuye en ONNX FP32) |
| Idiomas soportados | no disponible |
| Licencia | mixed-upstream (MIT para GigaAM, ONNX Runtime, llama.cpp y Silero VAD; CC-BY-4.0 para pyannote; EULA de NVIDIA para cuBLAS y cuDNN; Apache-2.0 WITH LLVM-exception para LLVM OpenMP; PSF/MPL-2.0 para CPython; BSD-3-Clause para PyTorch) |
| Formato de pesos | ONNX FP32 (`.tar`), pesos PyTorch/tar de pyannote, archivos GGML/GGUF gestionados por llama.cpp, ZIP de bundle con runtime incluido |

## Arquitectura y entrenamiento

El repositorio no documenta un entrenamiento propio. Los componentes incluidos son artefactos de terceros redistribuidos sin modificacion: GigaAM v3 e2e-RNNT en su export ONNX FP32 realizado por Ilya Stupakov para onnx-asr, y pyannote speaker-diarization-community-1 en la revision indicada, con sus ficheros de segmentacion, embedding y PLDA intactos. La model card no aporta detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO para ninguno de los modelos empaquetados.

La innovacion del repositorio es de empaquetado y trazabilidad: cada bundle incluye un directorio `notices/` con los textos de licencia de cada dependencia, un `*.artifact-release-record.json` con revisiones exactas y hashes SHA-256, y un `python-wheelhouse-inventory.json` con los nombres de fichero y SHA-256 de cada wheel de PyPI o download.pytorch.org usada para ensamblar el runtime de Python. El paquete CUDA integra el runtime Vulkan de llama.cpp b10539 (`ggml-vulkan.dll` junto con los ficheros CPU y `libomp.dll`) para ejecutar el modelo de "judge" en GPU NVIDIA.

## Capacidades

- Reconocimiento automatico de voz (ASR) mediante GigaAM v3 e2e-RNNT en ONNX FP32.
- Diarizacion de hablantes mediante pyannote speaker-diarization-community-1 (segmentacion, embeddings y PLDA).
- Deteccion de actividad vocal con Silero VAD v6.
- Ejecucion de inferencia en CPU con un runtime Python 3.11 cerrado y PyTorch 2.8.0+cpu en los bundles de calidad.
- Ejecucion acelerada en GPU NVIDIA mediante ONNX Runtime GPU 1.28.0 con cuBLAS 13.11.0.59 y cuDNN cu13 9.29.0.40.
- Ejecucion de un modelo "judge" con llama.cpp b10539 sobre Vulkan.
- Distribucion firmada con verificacion de integridad (SHA-256 y tamano fijados en el instalador de la aplicacion cliente).
- No se documentan capacidades de generacion de texto general, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de audio en escritorio: la aplicacion Transcribario descarga estos bundles para ejecutar ASR local con GigaAM v3 sin depender de servicios en la nube; el empaquetado garantiza que el usuario recibe exactamente los binarios verificados por el instalador.
- Diarizacion de reuniones y entrevistas: pyannote Community-1 etiqueta turnos de hablante sobre el audio transcrito, permitiendo generar actas con intervenciones atribuidas.
- Segmentacion previa de audio con VAD: Silero VAD v6 recorta silencios antes de pasar el audio al modelo ASR, reduciendo coste computacional en grabaciones largas.
- Despliegue sin conexion en equipos sin GPU: el bundle `babki-quality-cpu` incluye un runtime Python 3.11 y PyTorch CPU cerrados que permiten transcripcion en portatiles o estaciones sin acelerador.
- Aceleracion en estaciones con NVIDIA: el bundle `babki-gpu-cuda` aporta ONNX Runtime GPU con cuBLAS y cuDNN para reducir la latencia de ASR y de las voces Lite v2.
- Revision de transcripciones con modelo "judge": llama.cpp con backend Vulkan ejecuta un modelo auxiliar que evalua o corrige las transcripciones generadas.
- Replicacion de entornos en auditoria: los ficheros `artifact-release-record.json` y `python-wheelhouse-inventory.json` permiten reconstruir y verificar la cadena de suministro del software para cumplimiento interno.
- Espejo con atribucion de pesos con gating: el repositorio redistribuye pyannote Community-1 con la atribucion exigida por CC-BY-4.0, evitando que cada usuario tenga que pasar por la pagina original con gating.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 26,5 GB en disco, repartidos entre bundles ZIP y ficheros `.tar` de modelos.
- Bundle CPU: no requiere GPU; el runtime incluye PyTorch 2.8.0+cpu y ONNX Runtime en modo CPU.
- Bundle GPU: requiere GPU NVIDIA compatible con CUDA, cuBLAS 13.11.0.59 y cuDNN cu13 9.29.0.40.
- Modelo "judge": utiliza llama.cpp b10539 con backend Vulkan, por lo que necesita un controlador Vulkan funcional; la model card no especifica VRAM minima.
- No se indica VRAM estimada por modelo ni GPU recomendadas (A100, H100, RTX 4090 u otras).
- Opciones de despliegue documentadas: aplicacion de escritorio Transcribario con los bundles firmados, ONNX Runtime (CPU y GPU) para los modelos ONNX, y llama.cpp b10539 para el "judge".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Strigov/babki-models | ai-sage/GigaAM-v3 | pyannote/speaker-diarization-community-1 |
|---|---|---|---|
| Naturaleza | Repositorio de bundles y espejo | Modelo ASR | Modelo de diarizacion |
| Parametros | no disponible | no disponible en la informacion | no disponible en la informacion |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | mixed-upstream | MIT | CC-BY-4.0 |
| Disponibilidad | Abierto en HF, sin descargas ni likes registrados | Pagina original upstream | Pagina original con gating |

Frente a los repositorios upstream, `babki-models` no aporta un modelo nuevo, sino un empaquetado reproducible y un espejo con atribucion; no se dispone de datos para comparar rendimiento.

## Limitaciones y advertencias

- La model card indica de forma explicita que el contenido no esta pensado para usarse directamente: la aplicacion cliente descarga solo los archivos referenciados por su release firmada.
- Licencia mixta: cada componente tiene su propia licencia; el uso comercial combinado exige respetar MIT, CC-BY-4.0, Apache-2.0 WITH LLVM-exception, PSF/MPL-2.0, BSD-3-Clause y los EULA de NVIDIA para cuBLAS y cuDNN.
- La redistribucion de pyannote Community-1 se ofrece tal cual, sin garantias, y con la atribucion exigida por CC-BY-4.0; nombrar a los autores no implica respaldo de Transcribario.
- El espejo no recoge los datos de contacto de la newsletter de pyannote que si solicita la pagina original con gating.
- El repositorio registra 0 descargas y 0 likes, y no tiene pipeline declarado; no hay evidencia de validacion independiente en la informacion disponible.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en transcripcion, cobertura idiomatica ni calidad en audio ruidoso.
- La ausencia de datos de parametros y contexto impide estimar requisitos de memoria y latencia con precision.
- El bundle GPU depende de versiones concretas de cuBLAS y cuDNN; incompatibilidades de controlador pueden impedir su ejecucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Strigov/babki-models
- Licencia y atribucion: https://huggingface.co/Strigov/babki-models#attribution
- GigaAM v3 (upstream): https://huggingface.co/ai-sage/GigaAM-v3
- Conversion ONNX de GigaAM v3: https://huggingface.co/istupakov/gigaam-v3-onnx
- pyannote speaker-diarization-community-1: https://huggingface.co/pyannote/speaker-diarization-community-1
- Release de llama.cpp b10539: https://github.com/ggml-org/llama.cpp/releases/tag/b10539
- onnxruntime-gpu 1.28.0: https://pypi.org/project/onnxruntime-gpu/1.28.0/
- nvidia-cublas 13.11.0.59: https://pypi.org/project/nvidia-cublas/13.11.0.59/
- nvidia-cudnn-cu13 9.29.0.40: https://pypi.org/project/nvidia-cudnn-cu13/9.29.0.40/
- Texto de CC BY 4.0, seccion 5: https://creativecommons.org/licenses/by/4.0/legalcode#s5
