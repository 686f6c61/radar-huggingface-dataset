# Prehak/Qwen3.8-Flash-Next-Snug-Edition

## Resumen

Qwen3.8-Flash-Next-Snug-Edition es una cuantización experimental del modelo Qwen/Qwen3.8-Flash-Next publicada por el usuario Prehak, orientada a ejecutar el modelo en Macs con Apple Silicon y 64 GB de memoria unificada o más. La compresión se realiza con la herramienta Snug (desarrollada por el mismo autor), que aplica una codificación trellis-coded LittleBit-NL a los expertos del modelo (a unos 3,1 bits) y mantiene el resto de componentes entre 4 y 8 bits, reduciendo el peso en disco a 97,2 GB frente a los 354 GB de la versión BF16 original.

El modelo base es un modelo de tipo MoE (Mixture of Experts) de la familia Qwen, con etiquetas que indican `qwen4_exp`, `snug`, `kapitsa` y `littlebit-nl`. La ficha se centra en el paquete distribuido por el autor: incluye tanto los pesos como el motor de inferencia propietario (Snug), que sirve una API compatible con OpenAI en `http://127.0.0.1:8000/v1` y una interfaz de chat local. El modelo está pensado exclusivamente para texto (se excluye la parte de visión) y su relevancia radica en hacer viable un modelo de gran tamaño en hardware de consumo Apple Silicon, con una deriva (KL) de 0,076 frente al original.

La licencia es `qwen-community-1.0` (etiquetada como "other"), y el paquete incluye un modo "Unrestricted" que aplica una ablación de cuatro "direcciones de rechazo" en las capas 12-40 para reducir las negativas del modelo, con implicaciones éticas y de uso que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) del modelo base Qwen3.8-Flash-Next; cuantización trellis-coded LittleBit-NL en expertos (~3,1 bits) y 4-8 bits en el resto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (chat length declarada por el autor) |
| Tipos de cuantizacion | Mixta: ~3,1 bits en expertos (trellis-coded LittleBit-NL), 4-8 bits en otras partes; formato propietario Snug |
| Idiomas soportados | no disponible (el conjunto de evaluación incluye inglés, chino, código y matemáticas) |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | Propietario Snug (no compatible con Transformers, MLX, llama.cpp ni el Kapitsa oficial); repo de 97,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo MoE según las etiquetas del repositorio (`qwen4_exp`), pero la información disponible no detalla el número de parámetros totales ni activos, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO. La model card del autor se centra en el proceso de cuantización, no en el entrenamiento del modelo original.

La innovación técnica principal de esta edición es el esquema de compresión Snug: codificación trellis-coded LittleBit-NL aplicada a los expertos (a ~3,1 bits) combinada con cuantización de 4 a 8 bits en el resto de componentes. El autor reporta una deriva KL de 0,076 sobre 40.960 tokens de retención (inglés, chat, código, chino y matemáticas), aproximadamente la mitad de la deriva de una cuantización 4-bit simple (0,159), y una coincidencia de "misma palabra top" del 91,9 % frente al original. El motor Snug incluye decodificación especulativa (drafting), que eleva la velocidad de escritura de 25-28 a 29-37 tokens/s en un M1 Max. Además, el modo "Unrestricted" aplica una ablación de cuatro direcciones de rechazo (`ablation.json`) en las capas 12-40 sin modificar los pesos.

## Capacidades

- Generación de texto conversacional en modo chat, con una longitud de contexto declarada de 32.768 tokens.
- Razonamiento matemático de nivel escolar (GSM8K: 82 % en modo restringido, 80 % en no restringido, sobre 40 preguntas) y matemáticas avanzadas (AIME 2025: 80 % reportado).
- Soporte de tool calling / function calling: 94 % de acierto en 16 casos de prueba medidos en el runtime Snug.
- Capacidades de código y chat multilingüe (el conjunto de evaluación incluye inglés, chino, código y matemáticas), aunque los idiomas oficialmente soportados no están declarados.
- Modo "thinking" (razonamiento extendido) mencionado en la model card: las métricas de rechazo se midieron con "thinking off".
- Modo "Unrestricted" conmutable por API (`/littlebit/unrestricted`) que reduce las negativas de 102/104 a 4/104 en prompts de prueba.
- Sin capacidades de visión: la parte del modelo que lee imágenes se excluye explícitamente.
- Servidor local con API compatible con OpenAI en `http://127.0.0.1:8000/v1`.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta íntegramente en un M1 Max con 64 GB (52 GB de memoria en uso) y ofrece una interfaz de chat y una API OpenAI-compatible, adecuado para entornos donde no se quiere enviar datos a la nube.
- Automatización de agentes con tool calling: el 94 % de acierto en 16 casos de function calling permite integrarlo en flujos de agentes multi-paso que invocan herramientas locales a través de la API compatible con OpenAI.
- Generación y revisión de código en local: el conjunto de evaluación incluye código y el modelo mantiene una coincidencia del 91,9 % con la palabra top del original, lo que lo hace utilizable para asistencia de programación sin conexión.
- Razonamiento matemático y resolución de problemas: con un 82 % en GSM8K y un 80 % en AIME 2025, es apto para tutoría o verificación de cálculos en entornos educativos o de investigación.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir o extraer información de documentos extensos en una sola pasada, con una velocidad de lectura de 190-250 tokens/s.
- Evaluación de cuantizaciones y de técnicas de compresión: el paquete incluye métricas de deriva KL y comparativas con otras cuantizaciones (MLX, GGUF, EXL3, Unsloth), lo que lo convierte en una referencia práctica para investigadores que estudian el compromiso entre tamaño y fidelidad.
- Despliegue de modelos de gran tamaño en hardware de consumo: al reducir el peso a 97 GB y la memoria a ~52 GB, permite probar un MoE grande en un portátil Apple Silicon sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos publicados por el autor (17 de diciembre de 2026), medidos en un M1 Max (GPU de 32 núcleos, 64 GB) salvo que se indique otra fuente:

| Version | Fuente | Descarga GB | Memoria GB | Cabe en Mac 64 GB | Deriva (KL) | Misma palabra top | Escritura tok/s | Lectura tok/s | AIME 2025 |
|---|---|---|---|---|---|---|---|---|---|
| Original (BF16) | ISTA | 354 | 354 | no | 0 | 100 % | - | - | 100 % |
| **Snug Edition (esta)** | M1 Max aquí | **97** | **52** | **sí** | **0,076** | **91,9 %** | **29-37** (25-28 sin drafting) | **190-250** | **80 %** |
| Plain 4-bit, 8-bit resto | M1 Max aquí, simulado | - | 73 | no | 0,054 | 92,7 % | - | - | - |
| Plain 4-bit | M1 Max aquí, simulado | - | 71 | no | 0,159 | 86,4 % | - | - | - |
| Plain 3-bit, 8-bit resto | M1 Max aquí, simulado | - | 58 | no | 0,160 | 87,3 % | - | - | - |
| Plain 3-bit | M1 Max aquí, simulado | - | 56 | apenas, sin margen | 0,249 | 83,0 % | - | - | - |
| Nace plain 4-bit MLX | Nace | 103,4 | ~75 | no | 0,141 | - | - | - | - |
| mlx-community 4-bit MLX | Nace | 110,6 | ~80 | no | 0,249 | - | - | - | - |
| Nace Q4 MLX | Nace | 105,2 | ~76 | no | 0,067 | - | - | - | - |
| Nace IQ4_XS GGUF | Nace | 93,4 | ~65 | no | 0,063 | 91,3 % | - | - | - |
| turboderp EXL3 3.18 (solo NVIDIA) | Nace | 104,7 | - | no | 0,078 | - | - | - | - |
| Unsloth UD-IQ3_XXS | Unsloth | 82,0 | ~54 | apenas | 0,165 | 85,4 % | - | - | - |
| Unsloth UD-Q3_K_XL | Unsloth | 90,0 | ~62 | no | 0,107 | 88,3 % | - | - | - |

Métricas adicionales del modo restringido frente al no restringido: rechazos en 104 prompts de prueba (thinking off) de 102 a 4; tool calling en 16 casos, 94 % en ambos; GSM8K (40 preguntas), 82 % frente a 80 %; velocidad de escritura idéntica. El autor advierte que estas pruebas son pequeñas y deben leerse como "aproximadamente iguales".

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~52 GB para inferencia en el runtime Snug (según medición del autor en M1 Max de 64 GB).
- GPU recomendadas: Apple Silicon con 64 GB o más de memoria unificada (probado en M1 Max de 32 núcleos de GPU); no probado en otros Mac.
- Cabe en GPU de consumo: no en GPUs NVIDIA orientadas a consumo (el formato Snug es propietario y el runtime solo existe para Apple Silicon). Otras cuantizaciones del mismo modelo base (GGUF, MLX) requieren 54-80 GB, por lo que tampoco caben en GPUs de consumo típicas.
- Opciones de despliegue: exclusivamente el runtime Snug incluido en el paquete (`qwen3.8-flash-next-snug-edition.zip`), con chat local y API OpenAI-compatible en `http://127.0.0.1:8000/v1`. No es compatible con vLLM, llama.cpp, MLX, Transformers, TGI ni el Kapitsa oficial.
- Requisitos de sistema: macOS 14 o superior, ~100 GB de disco libre, sin necesidad de Python, Homebrew ni Xcode.
- Latencia y throughput: escritura 29-37 tokens/s (25-28 sin drafting), lectura de prompt 190-250 tokens/s, medidos en M1 Max.

## Comparativa con modelos similares

| Modelo | Formato | Descarga GB | Memoria GB | Deriva (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Snug Edition (esta) | Snug propietario | 97 | 52 | 0,076 | qwen-community-1.0 | HF + GitHub (runtime) |
| Nace IQ4_XS GGUF | GGUF | 93,4 | ~65 | 0,063 | no disponible | HF |
| Nace Q4 MLX | MLX | 105,2 | ~76 | 0,067 | no disponible | HF |
| Unsloth UD-Q3_K_XL | GGUF | 90,0 | ~62 | 0,107 | no disponible | Unsloth |
| Unsloth UD-IQ3_XXS | GGUF | 82,0 | ~54 | 0,165 | no disponible | Unsloth |
| turboderp EXL3 3.18 | EXL3 (NVIDIA) | 104,7 | - | 0,078 | no disponible | HF |

La ventaja de la Snug Edition es que es la única de la tabla que cabe con margen en un Mac de 64 GB (52 GB de memoria) manteniendo una deriva competitiva (0,076), mientras que las alternativas GGUF/MLX requieren 54-80 GB y, en varios casos, no dejan espacio para el chat. El coste es la dependencia de un runtime propietario y la ausencia de compatibilidad con el ecosistema estándar.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo los lee el runtime Snug incluido; Transformers, MLX, llama.cpp y el Kapitsa oficial no pueden cargarlos.
- Hardware limitado: solo probado en un M1 Max de 64 GB; no hay datos en otros Mac ni en GPUs NVIDIA/AMD.
- Sin visión: la parte del modelo que lee imágenes se excluye; es un modelo solo de texto.
- Idiomas no declarados oficialmente; la evaluación cubre inglés, chino, código y matemáticas, pero no hay garantías sobre otros idiomas.
- Modo "Unrestricted": reduce las negativas de 102/104 a 4/104 mediante ablación de direcciones de rechazo en las capas 12-40. El autor advierte que, en ese modo, el modelo "hace lo que se le pide con poco juicio propio" y que la responsabilidad del uso recae en el usuario; implica riesgos de seguridad y de cumplimiento en producción.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; la deriva KL de 0,076 indica cierta degradación respecto al original (coincidencia de palabra top del 91,9 %).
- Licencia `qwen-community-1.0`: es necesario revisar sus términos antes de uso comercial; la model card la etiqueta como "other".
- Las métricas de tool calling y GSM8K se midieron en pruebas pequeñas (16 y 40 casos) y el propio autor pide interpretarlas como aproximadas.
- El paquete se distribuye como zip con ejecutable no verificado por Apple; macOS bloquea descargas desde navegador y el autor recomienda usar `curl`.
- El repositorio tiene 129 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Prehak/Qwen3.8-Flash-Next-Snug-Edition
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Snug (GitHub): https://github.com/prehakanson-art/snug
- Release del runtime: https://github.com/prehakanson-art/snug/releases/tag/flash-next-snug-v1
- Original BF16 (ISTA): https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Cuantizaciones MLX (Nace): https://huggingface.co/nace-ai/Qwen3.8-Flash-Next-MLX
- Cuantizaciones GGUF (Nace): https://huggingface.co/nace-ai/Qwen3.8-Flash-Next-GGUF
- Documentación Unsloth: https://unsloth.ai/docs/models/qwen3.8-next
