# thiefyzheng/Qwen4-35B-A3B-scoria

## Resumen

Qwen4-35B-A3B-scoria es un repositorio de pesos cuantizados del modelo Qwen4-35B-A3B (variante `qwen4exp`), empaquetados en el formato propietario `.scoria` por el desarrollador independiente thiefyzheng. El objetivo no es ofrecer un modelo nuevo, sino facilitar la ejecución del modelo original en una única GPU de consumo AMD RX 7900 XTX con 24 GiB de VRAM, un escenario habitualmente reservado a hardware NVIDIA de gama alta. El repositorio incluye tokenizer, configuración y packs de pesos listos para usar, de modo que no es necesario descargar el checkpoint BF16 original de aproximadamente 110 GB.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3000 millones de parámetros activos por token, según indica el nombre. El pack principal ocupa 44 GB y emplea cuantización de expertos en `q5g64` (5,25 bits por peso) y capas densas en `i8g64`, mientras que el pack alternativo reduce el tamaño a 43 GB para ajustarse a configuraciones con menos VRAM o 32 GiB de RAM de sistema.

La relevancia del repositorio es doble: por un lado, demuestra que un MoE de 35B puede servirse a velocidades de decodificación de 174 a 290 tok/s en una GPU AMD de consumo mediante decodificación especulativa MTP; por otro, introduce el motor `scoria`, escrito en ROCm/HIP puro sin dependencias de CUDA, lo que abre la inferencia de modelos grandes en el ecosistema AMD. La licencia Apache 2.0 del modelo original se mantiene en esta distribución derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun nomenclatura A3B; detalles internos no disponibles |
| Parametros totales | 35 000 millones (35B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | Hasta 262K–1M tokens con streaming de KV en RAM de sistema (perfil `q5-stream`); contexto nativo no disponible |
| Tipos de cuantizacion | Expertos `q5g64` (5,25 bpw) o `q4g32`/`q5g64` (5,0 bpw); capas densas `i8g64`; tabla PLE en `Q8_0`; KV FP16 o INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.scoria` (formato propietario del motor scoria); incluye tokenizer y configuración en JSON/Python |
| Tamano del repositorio | 93,8 GB (dos packs de 43–44 GB mas ficheros auxiliares) |
| Vision encoder | BF16 incluido, ejecucion en CPU (vision perezosa) |
| Decodificacion especulativa | Capa MTP (multi-token prediction) incluida |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35B parámetros totales con solo 3B activos por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representación propia de un modelo denso mucho mayor. El repositorio no documenta la composición del dataset de entrenamiento, el número de tokens procesados ni si hubo fases de RLHF o DPO; esa información corresponde a la model card oficial de Qwen y no se incluye aquí.

La innovación técnica relevante en este repositorio es el empaquetado y el motor de inferencia. Los packs incorporan una tabla PLE (probablemente una estructura de n-gramas o embeddings posicionales) de 20,3 GiB almacenada en `Q8_0` en RAM de sistema, una capa MTP para decodificación especulativa y un encoder de visión BF16 que se ejecuta en CPU de forma perezosa. El motor `scoria` implementa streaming de KV cache desde RAM del host, lo que permite alcanzar contextos de hasta 1M tokens en una GPU de 24 GiB con resultados bit-exactos respecto a KV residente en VRAM. La decodificación especulativa MTP eleva el throughput de 174 tok/s en decodificación plana a 190–290 tok/s.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de visión: el pack incluye encoder BF16 ejecutado en CPU, lo que habilita entrada de imágenes aunque con mayor latencia que en GPU.
- Decodificación especulativa mediante capa MTP, que acelera la generación sin cambiar la distribución de salida.
- Soporte de contexto largo: hasta 1M tokens con streaming de KV en RAM de sistema.
- Servidor de API compatible con OpenAI mediante `tools/serve.py` (puerto configurable, por defecto 8090).
- Capacidades de tool calling y agentes: no documentadas explícitamente en la información disponible, aunque el modelo base Qwen4 las soporta según su familia; verificar en la model card oficial.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con GPU AMD: el pack `q5-stream` permite ejecutar un MoE de 35B en una RX 7900 XTX y servir una API compatible con OpenAI, integrándose en editores o pipelines de CI/CD sin depender de la nube.
- Agente de codificación multi-turno: las sesiones de agente Pi reportadas alcanzan 224,6 tok/s de media con decodificación especulativa, lo que hace viable la ejecución de bucles de razonamiento y edición de código con latencia interactiva.
- Análisis de documentos extensos: con contexto de hasta 1M tokens y streaming de KV en RAM, el modelo puede procesar libros, expedientes o bases de código completas en una sola pasada, manteniendo coherencia a lo largo de la ventana.
- Procesamiento de imágenes con descripción textual: el encoder de visión en CPU permite tareas de OCR, captioning o respuesta a preguntas sobre imágenes, aunque con throughput limitado por la ejecución en CPU.
- Despliegue en estaciones de trabajo con 32 GiB de RAM: el perfil `ram32` desactiva el `mlock` de la tabla PLE y mantiene el KV en VRAM, lo que permite servir el modelo en equipos de gama media sin iGPU.
- Investigación en inferencia eficiente sobre ROCm: el repositorio y el motor `scoria` sirven como banco de pruebas para estudiar cuantización de expertos, streaming de KV y decodificación especulativa en hardware AMD.
- Servicio de chat multi-turno con contexto largo: la combinación de KV INT8 a 32K (prefill de 5050 tok/s) y decodificación a 174–290 tok/s permite atender conversaciones prolongadas con baja latencia percibida.

## Benchmarks y rendimiento

| Metrica | Valor medido (RX 7900 XTX, 24 GiB) |
|---|---|
| Decodificacion plana | ~174 tok/s |
| Decodificacion especulativa (MTP) | 190–290 tok/s (224,6 tok/s de media en sesiones de agente Pi) |
| Prefill a 8K (KV FP16) | 4817 tok/s |
| Prefill a 32K (KV INT8) | 5050 tok/s |
| Decodificacion con contexto de 1M (streaming KV en RAM) | 74,8 tok/s (22,3 GiB VRAM) |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores son mediciones de rendimiento del motor, no de calidad del modelo.

## Requisitos de hardware

- VRAM estimada: 22,3 GiB para el pack principal con contexto de 1M y streaming de KV; aproximadamente 21,5 GiB para el pack `g4u5d5` con KV FP16 en perfil `desktop`.
- GPU recomendada: AMD RX 7900 XTX (24 GiB, `gfx1100`) con ROCm/HIP. No se documenta soporte para otras GPU AMD ni para NVIDIA en esta información.
- RAM de sistema: la tabla PLE requiere 20,3 GiB; el perfil `ram32` está pensado para equipos con 32 GiB. El streaming de KV para 1M de contexto consume RAM adicional no cuantificada.
- Cabe en GPU de consumo: sí, en RX 7900 XTX. No se indica compatibilidad con GPUs de menos de 24 GiB.
- Opciones de despliegue: motor `scoria` (ROCm/HIP puro, compilado con CMake y `-DCMAKE_HIP_ARCHITECTURES=gfx1100`), servidor `tools/serve.py` con API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; prefill de 4817–5050 tok/s y decodificación de 174–290 tok/s en la configuración medida.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-scoria | 35B | 3B | Hasta 1M (streaming KV) | Apache 2.0 | AMD RX 7900 XTX (24 GiB) |
| Qwen4-35B-A3B (original BF16) | 35B | 3B | No disponible | Apache 2.0 | Multi-GPU, ~110 GB en BF16 |
| Modelos MoE de ~30-40B con cuantizacion GGUF | ~30-40B | Variable | Variable | Variable | NVIDIA consumer (RTX 4090, 24 GiB) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto, licencia y hardware, sin cifras de calidad.

## Limitaciones y advertencias

- El formato `.scoria` es propietario y solo lo soporta el motor `scoria`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- La información sobre idiomas soportados, dataset de entrenamiento y benchmarks de calidad no está disponible; no se puede evaluar el rendimiento real del modelo frente a alternativas.
- La ejecución de visión en CPU añade latencia significativa frente a un encoder en GPU.
- El streaming de KV para contextos de 1M consume RAM de sistema no cuantificada; en equipos con 32 GiB puede haber presión de memoria.
- El modelo base puede presentar sesgos y alucinaciones propios de los LLM; no se documentan evaluaciones de seguridad ni de sesgo en esta información.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el motor `scoria` se distribuye bajo licencia MIT y debe verificarse el cumplimiento de ambas.
- No se documenta soporte para GPUs distintas de la RX 7900 XTX (`gfx1100`); otras arquitecturas AMD requerirían recompilación y podrían no funcionar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thiefyzheng/Qwen4-35B-A3B-scoria
- Motor scoria (GitHub): https://github.com/thiefyzheng/scoria
- Modelo base Qwen4-35B-A3B: no disponible en la información proporcionada
