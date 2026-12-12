# ruygar/artha-ai-studio

## Resumen

Artha AI Studio es un repositorio de Hugging Face publicado por el usuario `ruygar` que no contiene un modelo de lenguaje al uso, sino un conjunto de artefactos de entorno: ruedas (wheels) precompiladas para Windows x64, runtimes portables y pesos cuantizados etiquetados como "Gemma-4 INT8 ConvRot". El repositorio se presenta como el hub oficial del entorno portable Artha AI Studio, orientado a ejecutar modelos generativos en GPUs NVIDIA modernas (Ampere, Ada, Hopper y Blackwell, incluida la RTX 5090) bajo Windows, con toolchain fijo de Python 3.13.14, MSVC 14.44 y CUDA 13.2.

El interes practico del repositorio esta en la distribucion de wheels que normalmente son dificiles de compilar en Windows: PyTorch 2.13.0 con CUDA 13.2, SageAttention 2.2.0 con kernels FP8 y FP16 para `sm_120`, FlashAttention-2 2.8.4, Ray Attention y llama-cpp-python. Tambien incluye binarios portables de FFmpeg 8.1.3, FluidSynth 2.6.2 y abcMIDI 2026.11.14, lo que sugiere un entorno de generacion multimodal con audio y MIDI.

No obstante, la informacion disponible no describe un modelo con arquitectura, parametros, contexto o dataset definidos. Los pesos "Gemma-4" aparecen mencionados en la estructura de directorios, pero no se aportan especificaciones tecnicas, benchmarks ni model card del modelo en si. Por tanto, esta ficha debe leerse como evaluacion del repositorio y de su propuesta de entorno, no de un modelo concreto verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio aloja pesos etiquetados como Gemma-4, sin especificar arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot (mencionado para los pesos Gemma-4); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (repositorio); componentes de terceros con licencias propias (GPLv3 en FFmpeg, GPLv2 en abcMIDI, LGPL-2.1 en FluidSynth) |
| Formato de pesos | safetensors (pesos Gemma-4 INT8 ConvRot); wheels `.whl`; paquete `.nupkg` de Python |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo subyacente. La unica referencia es la ruta `models/llm/gemma/`, que sugiere pesos derivados de la familia Gemma en una variante denominada "Gemma-4" y cuantizados a INT8 mediante un metodo llamado ConvRot. No se especifica si se trata de un transformer denso, un MoE o una arquitectura hibrida, ni se aportan datos sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica documentada pertenece al entorno de ejecucion, no al modelo: wheels con ABI estable de Python (`cp310-abi3`) y de LibTorch (`TORCH_STABLE_ONLY`), kernels de SageAttention compilados para `sm_80`, `sm_86`, `sm_89`, `sm_90a` y `sm_120a`, soporte nativo de FP8 y FP16 en RTX 5090, y wheels de llama-cpp-python con CUDA para Ampere, Ada y Blackwell. El objetivo declarado es ofrecer un stack reproducible en Windows sin necesidad de compilar desde fuente.

## Capacidades

- Generacion de texto y razonamiento: presuntamente heredadas de la familia Gemma, aunque no se documentan capacidades concretas ni modos de razonamiento.
- Codigo y matematicas: no disponible en la informacion proporcionada.
- Vision: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales: el entorno incluye FFmpeg, FluidSynth y abcMIDI, lo que apunta a generacion o procesamiento de audio y MIDI, pero no se documenta ningun modelo de audio.
- Inferencia cuantizada INT8 mediante llama-cpp-python y aceleracion de atencion con SageAttention, FlashAttention-2 y Ray Attention.

## Casos de uso

- Despliegue de LLM en Windows con GPU Blackwell: el repositorio proporciona wheels de PyTorch, SageAttention y llama-cpp-python compiladas para `sm_120a`, lo que permite poner en marcha inferencia CUDA en una RTX 5090 sin compilar dependencias desde cero.
- Entornos de investigacion reproducibles: el toolchain fijo (Python 3.13.14, MSVC 14.44, CUDA 13.2) permite recrear un entorno identico en varias maquinas Windows x64, reduciendo diferencias entre estaciones de trabajo.
- Evaluacion de cuantizacion INT8: los pesos Gemma-4 INT8 ConvRot permiten medir el impacto de la cuantizacion en calidad y latencia frente a pesos en FP16, aunque el repositorio no publica resultados.
- Procesamiento de audio y MIDI en pipelines locales: la inclusion de FFmpeg, FluidSynth y abcMIDI facilita tareas de transcodificacion, sintesis y conversion ABC/MIDI dentro del mismo entorno.
- Prototipado de atencion eficiente: los wheels de SageAttention y FlashAttention-2 permiten comparar kernels de atencion cuantizada en FP8/FP16 sobre distintas generaciones de GPU.
- Integracion con llama.cpp: el wheel de llama-cpp-python con CUDA habilita servir modelos GGUF desde Python en Windows, util para demos y herramientas internas.
- Formacion y docencia: un paquete portable con Python, CUDA y librerias multimedia simplifica la preparacion de aulas o talleres sin instalaciones complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al no conocerse el tamano del modelo. El repositorio ocupa 36 GB, pero incluye wheels, runtimes y pesos, por lo que no permite inferir el tamano del checkpoint.
- GPU recomendadas: el repositorio compila explicitamente para Ampere (`sm_80`, `sm_86`), Ada (`sm_89`), Hopper (`sm_90a`) y Blackwell (`sm_120a`), con mencion destacada a la RTX 5090.
- Cabe en GPU consumer: si, segun los wheels publicados (RTX 30xx, 40xx y 50xx), aunque la VRAM necesaria depende del modelo y la cuantizacion, datos no disponibles.
- Opciones de despliegue: llama-cpp-python con CUDA, PyTorch 2.13.0+cu132, SageAttention 2.2.0, FlashAttention-2 2.8.4 y Ray Attention.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no define un modelo comparable de forma directa; los pesos Gemma-4 no estan especificados y no se ofrecen datos de rendimiento. Como referencia de categoria, el repositorio se asemeja a distribuciones de wheels precompiladas para Windows (por ejemplo, builds comunitarios de llama-cpp-python o de FlashAttention), pero no se dispone de datos verificables para una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card del modelo: no hay informacion sobre arquitectura, parametros, contexto, datos de entrenamiento ni evaluaciones, lo que impide validar su calidad.
- Riesgo de alucinacion y sesgos: no evaluables sin documentacion ni benchmarks.
- Idiomas: no declarados; no se puede garantizar soporte multilingue.
- Licencia del repositorio Apache 2.0, pero los componentes de terceros tienen licencias distintas: FFmpeg bajo GPLv3, abcMIDI bajo GPLv2 y FluidSynth bajo LGPL-2.1. El uso comercial combinado exige revisar la compatibilidad de estas licencias.
- Dependencia de Windows x64 y de un toolchain muy concreto (Python 3.13.14, CUDA 13.2, PyTorch 2.13.0); no hay wheels para Linux ni macOS en la informacion proporcionada.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- Fechas de creacion y actualizacion (noviembre y diciembre de 2026) y versiones de software muy adelantadas respecto a los ciclos habituales; conviene verificar la integridad y procedencia de los binarios antes de usarlos en entornos criticos.
- Los pesos "Gemma-4 INT8 ConvRot" no incluyen tarjeta de modelo propia ni instrucciones de uso detalladas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruygar/artha-ai-studio
- Python 3.13.14 win_amd64: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/python/python-3.13.14-win_amd64.nupkg
- NVIDIA CUDA Runtime 13.2.86: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/wheels/nvidia/nvidia_cuda_runtime-13.2.86-py3-none-win_amd64.whl
- PyTorch 2.13.0+cu132: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/wheels/torch/torch-2.13.0%2Bcu132-cp313-cp313-win_amd64.whl
- Torchvision 0.28.0+cu132: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/wheels/torch/torchvision-0.28.0%2Bcu132-cp313-cp313-win_amd64.whl
- Torchaudio 2.11.1+cu132: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/wheels/torch/torchaudio-2.11.1%2Bcu132-py3-none-win_amd64.whl
- SageAttention 2.2.0+cu132torch2.13.0: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/wheels/sage/sageattention-2.2.0%2Bcu132torch2.13.0-cp310-abi3-win_amd64.whl
- FlashAttention-2 2.8.4+cu132torch2.13.0: https://huggingface.co/ruygar/artha-ai-studio/resolve/main/wheels/flash/flash_attn-2.8.4%2Bcu132torch2.13.0-cp313-cp313-win_amd64.whl
