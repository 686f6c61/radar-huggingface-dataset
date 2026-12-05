# OpenStems/OpenStems-Models

## Resumen

OpenStems-Models es el repositorio de pesos y constantes que alimenta StemDeck Ultra, una aplicación de escritorio para Windows dedicada a la separación de fuentes musicales (stems), transcripción de letras y análisis de audio. No se trata de un modelo de lenguaje único, sino de una colección de 17 artefactos de distinto origen que el autor, OpenStems, empaqueta y versiona de forma inmutable: modelos de separación propios en formato GGUF, el ASR Whisper large-v3-turbo en GGML F16, un modelo de superresolución de audio (LavaSR v2) y utilidades de análisis rítmico y estructural. El repositorio declara 203.069.771 parámetros en safetensors, cifra que corresponde a las constantes de análisis y no al conjunto completo de pesos.

La relevancia del proyecto es práctica: ofrece un pipeline de audio-to-audio reproducible, con SHA256 y manifiestos (`models.json`) para cada fichero, pensado para ejecutarse mediante un motor nativo en C++ (CPU y GPU NVIDIA) en lugar de frameworks de Python. El pipeline declarado es audio-to-audio, con etiquetas de separación de fuentes, ASR, superresolución y multilingüismo (inglés y chino). La licencia no está disponible en la información proporcionada, lo que constituye un punto crítico antes de cualquier uso comercial.

El conjunto ocupa 7,0 GB en el repositorio y 3.705.369.284 bytes en la revisión concreta documentada (`f2da66683f7a0fddcd772ccd5fbf0b460378daef`, actualizada el 2026-11-05). La model card es explícita sobre un punto que suele malinterpretarse: el formato GGUF aquí es solo un contenedor y no implica cuantización entera; esta versión no incluye modelos INT8.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: modelos de separación propios (B400, B62, karaoke, sw) en GGUF; Whisper large-v3-turbo (transformer encoder-decoder) en GGML F16; LavaSR v2 (superresolución) en FP32; Beat-this y All-In-One Harmonix para análisis |
| Parámetros totales | 203.069.771 (dato de safetensors, corresponde a constantes de análisis); el conjunto completo de pesos no se expresa como un único recuento |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del motor nativo) |
| Tipos de cuantización | GGUF sin cuantización entera en esta versión; ASR en F16 GGML; LavaSR en FP32; no se incluyen modelos INT8 |
| Idiomas soportados | en, zh (declarados); etiqueta multilingual en la model card |
| Licencia | no disponible |
| Formato de pesos | GGUF (separación), GGML `.bin` (ASR), `.pt` FP32 (superresolución), `.ckpt` (beat), `.pth` x8 (secciones), `.safetensors` (constantes) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de los modelos de separación B400, B62, karaoke y sw más allá de su formato GGUF y de los pasos de entrenamiento seleccionados (step 38200 para B400, step 27000 para B62). No se especifican número de tokens, composición del dataset, ni si hubo RLHF o DPO; en el dominio de separación de fuentes estos detalles rara vez se publican, y aquí no están disponibles. El componente ASR es un artefacto upstream reconocible: Whisper large-v3-turbo en F16 GGML, de 1.624.555.275 bytes, con arquitectura transformer encoder-decoder y decodificación autoregresiva estándar de Whisper.

La innovación técnica del paquete es de ingeniería de despliegue más que de modelado: inferencia nativa en C++ con backend seleccionable CPU/NVIDIA GPU compartiendo los mismos pesos y SHA256, un modo Ensemble que encadena karaoke y sw en dos etapas, y una etapa opcional de mejora a 48 kHz (LavaSR v2) desactivada por defecto e independiente de la elección Fast/Pro/Ensemble. El análisis rítmico usa Beat-this final0 y el de secciones musicales All-In-One Harmonix con ocho folds. La model card advierte que los GGUF requieren el motor y los manifiestos correspondientes y que la extensión por sí sola no garantiza compatibilidad con runtimes GGUF ajenos.

## Capacidades

- Separación de fuentes musicales en modo Fast (B400) y Pro (B62), con pesos distintos y pasos de entrenamiento fijados.
- Modo Ensemble en dos etapas: separación karaoke seguida de una segunda etapa sw.
- Reconocimiento automático de voz y transcripción de letras mediante Whisper large-v3-turbo, con soporte multilingüe (inglés y chino declarados).
- Superresolución de audio opcional hasta 48 kHz mediante LavaSR v2, desactivada por defecto.
- Análisis de tempo y beats con Beat-this final0.
- Análisis de estructura musical (secciones de canción) con All-In-One Harmonix en ocho folds.
- Ejecución en CPU y en GPU NVIDIA con el mismo conjunto de pesos.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Producción de karaokes y pistas instrumentales: el modo Ensemble encadena karaoke y sw para aislar la voz principal y generar una versión instrumental utilizable en ensayos o publicaciones, con dos etapas que reducen el sangrado de voces en la mezcla.
- Remezcla y edición musical: separar batería, bajo, voz y otros elementos permite a un técnico de estudio reequilibrar niveles o sustituir una pista sin acceso a las multipistas originales.
- Transcripción de letras para catálogos musicales: el ASR Whisper large-v3-turbo integrado genera letras sincronizables para archivos de audio existentes, útil en plataformas de streaming o archivos personales.
- Restauración de grabaciones de baja calidad: la etapa opcional LavaSR v2 a 48 kHz mejora el ancho de banda de material con muestreo limitado antes de la masterización o el archivo.
- Análisis musical asistido por ordenador: Beat-this y All-In-One Harmonix permiten extraer beats y estructura de secciones para anotación de datasets, investigación en music information retrieval o generación de mapas de canción.
- Docencia e investigación en procesamiento de audio: el repositorio ofrece pesos versionados con SHA256 y manifiesto reproducible, lo que facilita experimentos comparables entre máquinas y configuraciones CPU/GPU.
- Preprocesado para pipelines de ASR en producción: separar la voz del acompañamiento antes de transcribir reduce errores en grabaciones musicales o con música de fondo, un patrón habitual en la industria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de tamaño, el conjunto completo son 3,7 GB en disco; el ASR F16 ocupa 1,62 GB y el modelo Pro de separación 812 MB, de modo que una ejecución simultánea razonable se mueve en el orden de pocos GB de memoria, aunque no hay cifras publicadas de VRAM.
- GPU recomendadas: la model card solo distingue backend CPU y NVIDIA GPU, sin listar modelos concretos (A100, H100, RTX 4090 u otros).
- GPU de consumo: no confirmado por el autor; por tamaño de pesos, cabría esperar que quepa en GPUs de consumo con suficiente VRAM, pero es una inferencia y no un dato publicado.
- Opciones de despliegue: motor nativo C++ de StemDeck Ultra con sus manifiestos; los GGUF no están garantizados para vLLM, llama.cpp, Ollama o TGI, y la model card advierte explícitamente contra asumir compatibilidad con runtimes GGUF no relacionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenStems-Models | Suite de separación + ASR + análisis | 203 M (safetensors) y pesos múltiples | no disponible | no disponible | Hugging Face, repo de 7,0 GB |
| Demucs (referencia de la categoría) | Separación de fuentes | no disponible en esta ficha | no disponible | no disponible | no disponible |
| Whisper large-v3-turbo (upstream) | ASR | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a categoría y formato.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin contactar con el autor; es el riesgo principal para producción.
- Los GGUF requieren el motor nativo y los manifiestos de StemDeck Ultra; no son intercambiables con otros runtimes GGUF.
- El repositorio mezcla pesos propios con artefactos upstream (Whisper, LavaSR, Beat-this, All-In-One Harmonix) cuyas licencias originales pueden aplicar por separado y no se detallan.
- Idiomas declarados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación en la transcripción de letras: Whisper puede inventar texto en pasajes instrumentales o con coros superpuestos.
- La mejora a 48 kHz está desactivada por defecto y es independiente de los modos de separación; activarla no mejora la separación en sí.
- No hay modelos INT8 en esta versión, por lo que el ahorro de memoria frente a F16/FP32 no está disponible.
- Sin datos publicados de benchmarks, VRAM, latencia ni calidad objetiva: la evaluación debe hacerse empíricamente sobre el material propio.
- El recuento de 203 M parámetros en safetensors no representa el tamaño real del conjunto de pesos; no debe citarse como tamaño del modelo.
- Fechas de creación y actualización del repositorio (2026) resultan anómalas y conviene verificarlas antes de referenciarlas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenStems/OpenStems-Models
- Árbol de ficheros de la revisión actual: https://huggingface.co/OpenStems/OpenStems-Models/tree/f2da66683f7a0fddcd772ccd5fbf0b460378daef/ultra-20261105
- Manifiesto exacto: https://huggingface.co/OpenStems/OpenStems-Models/blob/f2da66683f7a0fddcd772ccd5fbf0b460378daef/ultra-20261105/models.json
- Documentación de la carpeta de versión: https://huggingface.co/OpenStems/OpenStems-Models/blob/f2da66683f7a0fddcd772ccd5fbf0b460378daef/ultra-20261105/README.md
- ASR Whisper large-v3-turbo (GGML F16): https://huggingface.co/OpenStems/OpenStems-Models/blob/f2da66683f7a0fddcd772ccd5fbf0b460378daef/ultra-20261105/assets/1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69/ggml-large-v3-turbo.bin
- Descarga directa del ASR: https://huggingface.co/OpenStems/OpenStems-Models/resolve/f2da66683f7a0fddcd772ccd5fbf0b460378daef/ultra-20261105/assets/1fc70f774d38eb169993ac391eea357ef47c88757ef72ee5943879b7e8e2bc69/ggml-large-v3-turbo.bin?download=true
