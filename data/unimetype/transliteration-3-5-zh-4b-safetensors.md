# UnimeType/Transliteration-3.5-zh-4B-Safetensors

## Resumen

UnimeType Transliteration 3.5 zh-en 4B es un modelo especializado en transliteración de Pinyin a caracteres chinos para motores de método de entrada (IME) en dispositivo. Lo desarrolla UnimeType y parte de Qwen/Qwen3.5-4B (BF16 sin cuantizar), al que se le ha aplicado un ajuste fino supervisado con todos los parámetros y un entrenamiento consciente de la cuantización (QAT) de 6 bits. El objetivo es resolver un problema muy concreto: convertir borradores de Pinyin con términos en inglés intercalados en texto chino correcto sin cambiar de teclado ni perder identificadores de código, URL o números.

Su relevancia radica en que dedica el 100 % de la capacidad de sus 4B parámetros a la tarea bilingüe chino-inglés en lugar de repartirla entre decenas de idiomas. Según la model card, alcanza un 85,0 % (51/60) en una batería de estrés de escritura real a ciegas, con una latencia P50 de 197 ms en Apple M5 Pro, y es unas 2 veces más rápido que la variante de 9B. Se publica bajo licencia Apache 2.0 con pesos en safetensors, además de variantes en MLX 6 bits y GGUF. El contexto disponible no detalla la longitud máxima de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B; librería transformers, tipo qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors (objeto de QAT de 6 bits); MLX 6-bit; GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | zh (chino simplificado) y en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también MLX 6-bit y GGUF en repos separados) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-4B sin cuantizar y hereda el tipo de arquitectura qwen3_5_text de la librería transformers. No se aportan detalles en la información disponible sobre capas, mecanismos de atención, longitud de contexto ni datos de preentrenamiento del modelo base.

El ajuste propio consiste en SFT con todos los parámetros seguido de un QAT de 6 bits con grupo g=64 aplicado a las 248 capas lineales, destilado con divergencia KL para que las versiones de 6 bits (MLX) y de 4/8 bits (GGUF) preserven la fidelidad de BF16 con una variación de NLL menor o igual a 0,0007. El entrenamiento usa el protocolo unimetype-convert-short-v3 sin tokens de prompt de sistema, con segmentación de sílabas y soporte de retícula de bigramas chinos (v4), además de reconversión y léxico personal. Se entrenó con un 31-34 % de dropout sin retícula para que funcione tanto con pistas de cliente como sin ellas (clientes móviles sin pistas). No se especifica el volumen de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Transliteración de Pinyin a chino simplificado con términos en inglés intercalados preservados (identificadores de código, rutas, URL, números).
- Manejo de Pinyin difuso: confusión nasal n/ng, retrofleja z/zh y transposiciones por escritura rápida.
- Espaciado Pangu entre carácteres CJK y ASCII/números, y protección de listas ordenadas Markdown sin alterar URL, @handles o tramos protegidos.
- Reconversión multi-palabra de frases completas, con rechazo de salidas previas mediante rejected_outputs (devuelve UNIMETYPE_NO_ALTERNATIVE cuando se agota) y respeto de un léxico personal por usuario.
- Modo conversacional bilingüe zh/en (tag conversational), con la etiqueta think si el cliente la aporta; no hay información sobre razonamiento, matemáticas, visión, tool calling ni agentes.
- Operación determinista con temperatura 0 y cero tokens de prompt de sistema.

## Casos de uso

- Teclados IME en escritorio y móvil: el modelo convierte borradores de Pinyin en caracteres chinos dentro de la misma aplicación mientras mantiene intactos los términos en inglés, con latencia P50 de 197 ms en M5 Pro y funcionamiento sin conexión.
- Flujos mixtos chino-inglés en terminal y IDE: al escribir comandos o identificadores ASCII no se rompen, y los borradores Pinyin se convierten en comentarios o mensajes sin salir del entorno.
- Mensajería móvil (WeChat, WhatsApp, Slack): el protocolo sin tokens de sistema y el entrenamiento con dropout de retícula lo hacen apto para clientes Android sin pistas de retícula.
- Revisión de borradores de Pinyin con errores tipográficos: el soporte de Pinyin difuso cubre escrituras rápidas como z/zh o n/ng, útil en corrección asistida de entradas.
- Sistemas de corrección con léxico personal: un cliente puede enviar un lexicon por usuario y rechazar una salida previa con rejected_outputs para refinar la conversión de nombres o jerga.
- Integración en pipelines de escritura en LaTeX o editores: la protección de URLs, rutas y tramos UNIMETYPE_PROTECTED_* evita corromper referencias mientras se convierten palabras en chino.
- Prototipado y pruebas locales: las variantes GGUF Q4_K_M y Q8_0 permiten ejecutar el modelo con llama.cpp, LM Studio u Ollama en equipos sin GPU dedicada.

## Benchmarks y rendimiento

La model card cita una batería de 6 conjuntos y una ablación Android --no-hints, evaluados de forma determinista (temperatura 0, 0 tokens de prompt de sistema) en Apple M5 Pro con MLX 6-bit:

| Metrica | Valor reportado |
|---|---|
| Bateria de estres de escritura real a ciegas | 85,0 % (51/60) |
| Coloquial WeChat | 10/10 |
| Desarrollo y trabajo mixto | 10/10 |
| Erratas por escritura rapida | 9/10 |
| Trazas internas (dogfood) sin procesar | 7/15 |
| Latencia P50 (M5 Pro, MLX 6-bit) | 197 ms |
| Variante acento | 0 variantes dañadas |
| Variacion de NLL 6-bit vs BF16 | <= 0,0007 |

La comparativa frente a la variante 9B (P50 401 ms) indica que el modelo 4B es aproximadamente 2 veces más rápido. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La tabla de la model card queda truncada en la información proporcionada, por lo que no se dispone de los valores completos de product-v2/zh ni pv2 real.

## Requisitos de hardware

- VRAM: unos 8,4 GB de repo en BF16 (4.205M parámetros más overhead); las compilaciones cuantizadas ocupan según la model card aproximadamente 2,7-3,4 GB en MLX 6-bit y GGUF Q4_K_M/Q8_0.
- GPU recomendadas: no disponible como lista explícita; la evaluación se hizo en Apple Silicon (M5 Pro) con MLX 6-bit. Para inferencia PyTorch/vLLM en BF16 se necesita una GPU con al menos 8-9 GB efectivos.
- Consumer GPU: los formatos cuantizados (MLX 6-bit, GGUF Q4_K_M/Q8_0) caben en equipos Apple Silicon y en GPU de gama media con 6 GB o más; el BF16 completo es más exigente.
- Opciones de despliegue: transformers, vLLM (BF16 safetensors, tag endpoints_compatible), MLX, llama.cpp, LM Studio y Ollama (GGUF); el repositorio de GitHub de kit de inferencia local incluye Modelfiles de Ollama.
- Latencia y throughput: P50 de 197 ms en M5 Pro (MLX 6-bit) para las conversiones; no se indican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formatos |
|---|---|---|---|---|---|
| Transliteration-3.5-zh-4B (este) | 4,205B | no disponible | 85,0 % (51/60) en estrés a ciegas; P50 197 ms | Apache 2.0 | safetensors BF16, MLX 6-bit, GGUF |
| Transliteration-3.5-zh-9B | no disponible | no disponible | ligeramente superior (supera a DeepSeek V4.1 Flash según la card); P50 401 ms | no indicada en la información disponible | MLX 6-bit, safetensors, GGUF |
| Transliteration-3.4-4B | no disponible | no disponible | 74,0 % en evaluación de 12 idiomas | no indicada en la información disponible | MLX 6-bit, safetensors, GGUF |
| Transliteration-3.0-2B / 0.8B | 2B / 0.8B | no disponible | no disponible | no indicada en la información disponible | MLX, safetensors, GGUF |

Las cifras de los modelos de la familia provienen de la propia model card de UnimeType; no se dispone de comparación independiente con modelos IME de terceros en la información proporcionada.

## Limitaciones y advertencias

- Octava especialización deliberada: solo zh (simplificado) y en; no cubre japonés, hindi, árabe u otros idiomas de la familia 3.0, ni caracteres tradicionales (la card afirma que no deriva hacia ellos).
- Rendimiento limitado en trazas reales sin procesar: 7/15 en las trazas internas de dogfood, muy por debajo del 85,0 % de la batería controlada, lo que sugiere alta sensibilidad a la calidad de las pistas del cliente.
- El resultado sin pistas (Android --no-hints) solo se menciona como ablación; los números finales no aparecen en la información disponible.
- Riesgo de alucinación o de conversión incorrecta en Pinyin muy ambiguo; no se ha cuantificado la tasa de error por categoría fuera de las suites reportadas.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento y las obligaciones derivadas de Qwen/Qwen3.5-4B deben verificarse en el repositorio base.
- La model card está truncada en la información proporcionada, por lo que faltan datos de contexto, detalles de entrenamiento y valores completos de benchmarks.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante MLX 6-bit: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B
- Variante GGUF: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Variante 9B: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B
- Familia 3.4-4B: https://huggingface.co/UnimeType/Transliteration-3.4-4B
- Familia 3.0 (2B y 0.8B): https://huggingface.co/UnimeType/Transliteration-3.0-2B y https://huggingface.co/UnimeType/Transliteration-3.0-0.8B
- Repositorio GitHub de herramientas de inferencia y especificación: https://github.com/UnimeType/transliteration
- Playground interactivo (Space): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descargas de la aplicación: https://unimetype.com/download
- Sitio del proyecto: https://unimetype.com/
