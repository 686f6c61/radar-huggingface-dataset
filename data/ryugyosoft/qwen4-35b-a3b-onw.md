# ryugyosoft/Qwen4-35B-A3B-onw

## Resumen

Qwen4-35B-A3B-onw es una conversión del modelo Qwen4-35B-A3B de Alibaba Cloud (Qwen) al formato del motor onw, un runtime que permite ejecutar LLM exclusivamente sobre la NPU integrada de los procesadores Intel Core Ultra. El modelo resultante mantiene la arquitectura MoE original (35B parámetros totales, unos 3B activos por token) y añade soporte multimodal texto-imagen, pero sus pesos y grafos de computación están recompilados para el acelerador neuronal de Intel, no para GPU.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo poco habitual de despliegue de un MoE de gran tamaño sobre hardware de consumo sin GPU dedicada; por otro, expone las decisiones de cuantización (INT4 rotado asimétrico en expertos, INT8 en atención) necesarias para que un modelo de esta familia quepa en un working set de 23 GB. El repositorio incluye tanto los pesos como los grafos compilados por segmentos, y se distribuye bajo licencia Apache 2.0.

El autor es ryugyosoft, que también mantiene el motor onw. El modelo base es Qwen/Qwen4-35B-A3B y la conversión incorpora innovaciones propias de Qwen4 como las hyper-connections, el n-gram embedding y la atención dispersa QSA, además de una capa MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención con gate, hyper-connections, n-gram embedding, QSA (atención dispersa), capa MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B por token (8 de 256 expertos + experto compartido) |
| Longitud de contexto | No disponible de forma explícita; QSA opera desde 2.048 tokens y se documentan pruebas a 4K, 12K y 32K |
| Tipos de cuantizacion | Expertos INT4 asimétrico por fila con rotación Hadamard; DeltaNet y experto compartido INT4 GPTQ rotado (escalas de 128); atención e hyper-connections INT8; salida INT8; embeddings INT4; tabla n-gram IQ4_NL; ViT INT8 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (grafos XML + binarios .bin por segmento), qsa.npz, engine.json, tokenizador y configuración del repo original |

## Arquitectura y entrenamiento

El modelo hereda la estructura de Qwen4: 40 capas en total, de las cuales 30 son Gated DeltaNet y 10 son atención con gate, con un MoE de 256 expertos del que se activan 8 más un experto compartido por token. Sobre esa base, Qwen4 introduce cuatro corrientes residuales que se mezclan por bloque mediante hyper-connections (normalización por corriente, gate de bajo rango y media ponderada), un n-gram embedding en la segunda capa que consulta una tabla de 160 millones de filas con hash de los últimos 2-3 tokens y extrae 16 filas por paso, y un cambio en la puerta de salida de DeltaNet de silu a sigmoid. La atención dispersa QSA agrupa claves en bloques de 4 y cada token atiende a los 512 bloques mejor puntuados (2.048 tokens) más el bloque final incompleto, con un indexador de 4 cabezas × 128 dimensiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card describe el proceso de conversión y cuantización, no el entrenamiento original. Sí se detalla la calibración de GPTQ para DeltaNet y el experto compartido, realizada con unos 4.000 tokens de texto (README y código fuente de onwx). La capa MTP (1 capa de atención + 256 expertos) permite decodificación especulativa con aciertos del 85% en código, 70% en inglés y 60% en japonés.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Comprensión de imágenes: ViT de 27 capas que procesa 512×512 píxeles y produce 256 tokens visuales.
- Razonamiento multi-paso y tool calling: probado con 2 herramientas en japonés e inglés, con y sin modo de pensamiento, con 9 aciertos de 9 en la formación correcta de llamadas.
- Modo de pensamiento (thinking) con niveles sin / low / activado, según la descripción de las pruebas de tool calling.
- Decodificación especulativa mediante capa MTP (activable con ONW_MTP).
- Atención de contexto largo mediante QSA, con coste de atención en NPU constante a partir de 2.048 tokens.
- Servidor compatible con la API de OpenAI en http://localhost:8000/v1.
- Capacidades multilingües limitadas a los idiomas declarados (ja, en); no se documentan otros.

## Casos de uso

- Asistente local en portátiles con Intel Core Ultra: el modelo corre íntegramente en NPU con un working set de 23 GB, lo que permite tener un asistente conversacional privado sin GPU dedicada ni conexión a la nube.
- Análisis de documentos e imágenes en el dispositivo: la entrada image-text-to-text permite adjuntar capturas o escaneos y hacer preguntas sobre ellos, procesando la imagen en la NPU con el ViT INT8.
- Automatización de escritorio con tool calling: los 9/9 aciertos en formación de llamadas con dos herramientas lo hacen apto para integrarse en flujos que invocan APIs locales mediante el servidor OpenAI-compatible.
- Generación asistida de código en entornos sin GPU: con una tasa de acierto MTP del 85% en código, la decodificación especulativa acelera la generación en máquinas Panther Lake con RAM suficiente.
- Procesamiento por lotes de prompts largos: con 130 tok/s de prefill en NPU 5010 para 2.000 tokens, es viable clasificar o resumir lotes moderados de texto en local.
- Despliegue en entornos con requisitos de soberanía de datos: al ejecutarse sin red y con pesos Apache 2.0, encaja en escenarios donde el texto no puede salir del equipo.
- Prototipado de agentes con contexto largo: QSA mantiene el coste de atención en NPU constante más allá de 2.048 tokens, útil para conversaciones multi-turno extensas en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de calidad de cuantización y rendimiento de inferencia:

| Metrica | NPU 3720 (Arrow Lake, Core Ultra 9 285HX) | NPU 5010 (Panther Lake, 64 GB) | NPU 4000 (Lunar Lake, 16 GB) |
|---|---|---|---|
| Generación (chat) | ~5,4 tok/s | ~13-15 tok/s (con MTP) | ~7-8,5 tok/s (expertos desde SSD) |
| Prefill 2.000 tokens | ~34 s (~60 tok/s) | ~15,5 s (~130 tok/s) | ~77 s (~26 tok/s) |
| KL frente a fp32 | 0,096 | 0,090 | 0,091 |
| Coincidencia primera candidata | 89-90% | 89-90% | 89-90% |
| Working set | ~23 GB | ~23-26 GB | ~6 GB (4 GB de expertos en memoria) |
| Compilación inicial NPU | ~50 min | ~25 min | ~8-13 min |

Datos adicionales: la cuantización INT4 rotada y asimétrica reduce el KL de 0,154 (INT4 simétrico por fila) a 0,077 en expertos. QSA acelera la generación a 32K en un 19% en NPU 3720 y un 8% en Panther Lake, pero la ralentiza un 27% en Lunar Lake. La aproximación sin QSA presenta KL de 0,010 a 4K tokens y 0,027 a 12K tokens frente a fp32.

## Requisitos de hardware

- NPU integrada en Intel Core Ultra de Meteor Lake, Arrow Lake, Lunar Lake o Panther Lake; Windows 11 o Ubuntu.
- Working set de ~23 GB en Arrow Lake y ~23-26 GB en Panther Lake; ~6 GB en Lunar Lake (expertos leídos desde SSD).
- RAM recomendada: 24 GB o más para mantener los expertos en memoria y activar MTP; por debajo, los expertos se leen de SSD y el prefill avanza en bloques de 16 tokens.
- Descarga de ~31 GB (11,5 GB corresponden a la tabla n-gram).
- No requiere GPU dedicada; el motor onw 3.8.0 o superior gestiona la ejecución sobre NPU.
- Despliegue mediante el motor onw (instalación vía PowerShell o curl) y exposición como servidor OpenAI-compatible en el puerto 8000.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el formato es específico de OpenVINO/onw.
- Consumo de memoria adicional de ~10 MB por cada 1.000 tokens de contexto.
- La compilación inicial para NPU tarda entre 8 y 50 minutos según el chip; las arrancadas posteriores reutilizan el resultado y tardan decenas de segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-onw | 35B totales, ~3B activos | No disponible (QSA desde 2.048 tokens) | Apache 2.0 | NPU Intel Core Ultra | Hugging Face, motor onw |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache 2.0 | GPU | Hugging Face |
| Qwen4-35B-A3B-nf4-onw | 35B totales, ~3B activos | No disponible | Apache 2.0 | NPU Intel Lunar Lake o posterior | Hugging Face, motor onw |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales, ~3B activos | No disponible | Apache 2.0 | CPU/GPU con llama.cpp | Hugging Face |

La variante nf4-onw del mismo autor aplica NF4 a DeltaNet y al experto compartido, resultando algo más rápida y precisa en Lunar Lake y posteriores con el mismo tamaño de descarga. La versión GGUF de Unsloth sirve para despliegues en CPU/GPU y es la fuente de la tabla n-gram IQ4_NL empleada aquí.

## Limitaciones y advertencias

- Idiomas limitados a japonés e inglés según la model card; el rendimiento en castellano no está documentado.
- Sensibilidad alta a la cuantización: el propio autor señala que Qwen4 empeora ~30 veces más que Qwen3.6 con INT4 estándar, de ahí el esquema rotado y asimétrico.
- Los prompts con definiciones de herramientas sufren el impacto de la cuantización unas 10 veces más que el texto plano, según la model card; conviene validar el tool calling en el caso de uso concreto.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de veracidad.
- La latencia de generación es baja (5,4-15 tok/s) comparada con GPU, lo que limita su uso interactivo exigente.
- El contexto máximo no se declara explícitamente; las pruebas documentadas llegan a 32K tokens y QSA introduce aproximaciones (KL 0,010 a 4K y 0,027 a 12K frente a atención completa).
- Dependencia total del motor onw y del stack OpenVINO; no es portable a otros runtimes sin reconversión.
- La primera compilación para NPU puede tardar hasta 50 minutos en Arrow Lake.
- La tabla n-gram (11,5 GB) se mantiene en disco y se consulta por filas; el rendimiento depende de la velocidad del almacenamiento.
- Licencia Apache 2.0 permite uso comercial, pero los pesos derivan de Qwen4-35B-A3B y de la tabla n-gram de Unsloth, ambos Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Variante NF4: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-nf4-onw
- GGUF de Unsloth (fuente de la tabla n-gram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
