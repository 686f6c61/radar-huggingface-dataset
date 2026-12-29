# YTan2000/Inkling-2-Mini-TQT

## Resumen

Inkling-2-Mini-TQT es un paquete de cuantización en formato TQT (trellis-coded quantization) de 4 y 3 bits para los expertos enrutados del modelo MoE thinkingmachines/Inkling-2-Mini, publicado por el usuario YTan2000 en Hugging Face. No es un modelo independiente, sino un overlay que sustituye los pesos de los expertos del checkpoint oficial y que debe combinarse con él para su ejecución. El modelo base cuenta con 25.838.258.688 parámetros totales según los metadatos del Hub.

La propuesta es relevante para desarrolladores con GPUs de 16 GB y 24 GB (incluido DGX Spark), que de otro modo no podrían cargar el checkpoint en BF16. Los archivos reducen el tamaño de los expertos a entre 12,81 GB y 14,08 GB, manteniendo una fidelidad alta frente al original: KLD de 1,13% a 0,64% y coincidencia del token top-1 del 96,2% al 96,9%. La ejecución requiere el runtime tqLLM 1.8.0 o superior, ya que otros motores no leen los tipos de tensor TQT (tipos GGUF 306/308).

Licencia Apache-2.0, heredada del modelo base y del runtime. La cuantización TQT la firma Scoobylolo. La model card no describe arquitectura interna ni datos de entrenamiento del modelo padre más allá de que se trata de un MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); arquitectura interna detallada no disponible |
| Parametros totales | 25.838.258.688 (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo del autor; máximo oficial no disponible |
| Tipos de cuantizacion | TQT 4-bit y TQT 3-bit para expertos enrutados; Q8_0 para embedding, LM head y proyecciones de atención (en `tqt-16gb-dense`, las proyecciones q/k/v/o también en TQT); checkpoint original en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF con tipos TQT 306/308 (requiere tqLLM); overlay sobre safetensors del checkpoint oficial |

## Arquitectura y entrenamiento

El modelo subyacente, Inkling-2-Mini de Thinking Machines, es un transformer de tipo MoE con 25.838 millones de parámetros totales. Esta ficha no cubre su entrenamiento; el repositorio solo describe la cuantización: cada archivo es un overlay que contiene los expertos enrutados en TQT (4 y 3 bits con codificación trellis) más copias Q8_0 de embedding, LM head y proyecciones de atención; el resto de tensores se lee del checkpoint oficial de BF16.

Tres variantes publicadas: `tqt-4bit` (14,08 GB, todos los expertos a 4 bits, para 24 GB y DGX Spark), `tqt-16gb` (13,06 GB, capas a 4 y 3 bits, para 16 GB) y `tqt-16gb-dense` (12,81 GB, igual que la anterior con proyecciones q/k/v/o en TQT, la más rápida en 16 GB). La calidad se ha medido con KLD de vocabulario completo y coincidencia top-1 frente a las salidas BF16 del oficial sobre 16 textos retenidos (8.768 posiciones): KLD 0,0064 / 96,9% en `tqt-4bit`, 0,0093 / 96,2% en `tqt-16gb` y 0,0113 / 96,2% en `tqt-16gb-dense`. Como referencia, el propio BF16 frente a la atención en F32 del modelo oficial difiere en KLD 0,0024 / 98,2%.

## Capacidades

- Generación de texto, chat y razonamiento en modo greedy o con el drafter DFlash2.
- Generación de código: el autor mide velocidades concretas con prompts de código (117,2 tok/s en RTX 5060 Ti 16 GB con drafter).
- Traducción: 100,6 tok/s en el mismo escenario con drafter.
- Decodificación especulativa opcional con incoai/Inkling-2-Mini-DFlash2; el autor indica que la salida redactada es igual a la salida normal.
- Formato de chat Jinja (`--jinja`) y servidor compatible con OpenAI mediante tqserve.
- Capacidades de tool calling, agentes, visión u otras: no disponibles.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno en contextos de hasta 32.768 tokens según los comandos de ejemplo; en RTX 5060 Ti 16 GB con `tqt-16gb-dense` y `--exact off` el chat ronda 121,9 tok/s con drafter y 73,2 tok/s a 1K sin él.
- Asistencia de programación local en estación de trabajo: con 25,8G parámetros totales pero expertos en 12,81 GB, cabe en una GPU de 16 GB y genera código a 117,2 tok/s con DFlash2; adecuado para autocompletado o revisión en IDE sin salida a la nube.
- Traducción automática por lotes: 100,6 tok/s en RTX 5060 Ti 16 GB con `tqt-16gb-dense` y `--exact off`; el uso de `--exact off` (atención y LM head en 8 bits) acelera la inferencia a costa de un KLD ligeramente mayor.
- Despliegue en DGX Spark: el autor mide `tqt-4bit` sobre GB10 a 38,0 / 36,6 / 32,1 tok/s a 1K / 8K / 32K con modo exacto; un centro de datos pequeño con una única unidad puede servir chat de contexto largo sin GPU de 80 GB.
- Servidor interno compatible con OpenAI: `tqserve --model ... --jinja --np 1 --context 32768` expone una API OpenAI-compatible, lo que permite sustituir llamadas a APIs de terceros en herramientas internas.
- Investigación sobre cuantización trellis: el repositorio publica KLD y coincidencia top-1 por variante, lo que lo convierte en un banco de pruebas reproducible para comparar 4-bit, 3-bit y proyecciones de atención cuantizadas frente a BF16.
- Prototipado de agentes en local: `--jinja` y servidor OpenAI permiten conectar un framework de agentes a un endpoint local en una sola GPU de 16 GB, sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización y velocidades:

| Archivo | Tamaño | KLD vs BF16 | Top-1 igual |
|---|---|---|---|
| `tqt-4bit/tqt_experts.gguf` | 14,08 GB | 0,0064 | 96,9 % |
| `tqt-16gb/tqt_experts.gguf` | 13,06 GB | 0,0093 | 96,2 % |
| `tqt-16gb-dense/tqt_experts.gguf` | 12,81 GB | 0,0113 | 96,2 % |
| Referencia: BF16 vs atención F32 | - | 0,0024 | 98,2 % |

Velocidad de decodificación (tok/s, una petición, greedy, sin drafter, contexto 1K / 8K / 32K):

| GPU | Archivo | Exacto | `--exact off` |
|---|---|---|---|
| RTX 5060 Ti 16 GB | `tqt-16gb-dense` | 71,3 / 56,4 / 43,3 | 73,2 / 69,4 / 55,0 |
| RTX 5060 Ti 16 GB | `tqt-16gb` | 58,9 / 38,4 / 31,0 | 71,0 / 63,4 / 50,1 |
| RTX 5060 Ti 16 GB | `tqt-4bit` | 54,0 / 27,2 / 24,6 | 68,9 / 48,3 / 38,0 |
| DGX Spark (GB10) | `tqt-4bit` | 38,0 / 36,6 / 32,1 | 44,9 / 42,7 / 36,6 |

Con el drafter DFlash2, RTX 5060 Ti 16 GB, `tqt-16gb-dense`, `--exact off`, 300 tokens: chat 121,9, código 117,2, traducción 100,6 tok/s.

## Requisitos de hardware

- VRAM: los expertos ocupan entre 12,81 y 14,08 GB según archivo; a ello se suman Q8_0 de embedding, LM head y atención (o TQT en `tqt-16gb-dense`). Los archivos están pensados para tarjetas de 16 GB y 24 GB, además de DGX Spark (GB10).
- GPU recomendadas: RTX 5060 Ti 16 GB (velocidades medidas por el autor), DGX Spark (GB10) y cualquier GPU de 24 GB; el `tqt-4bit` es el destinado a 24 GB y DGX Spark.
- Consumer GPU: sí, en RTX 5060 Ti 16 GB con el archivo `tqt-16gb-dense` y en cualquier tarjeta de 24 GB como RTX 4090. En 16 GB, el autor señala que el archivo más pequeño es más rápido porque mantiene más expertos en la GPU.
- Despliegue: obligatorio el runtime tqLLM 1.8.0 o superior (imagen Docker `ytan2000/tqllm:latest`, con 1.9.0 manteniendo más expertos residentes en 16 GB). No es compatible con llama.cpp, vLLM, TGI u Ollama, que no leen los tipos GGUF 306/308. El servidor es OpenAI-compatible mediante `tqserve`.
- Requisito de directorio: descargar el checkpoint oficial `thinkingmachines/Inkling-2-Mini` y colocar `tqt_experts.gguf` junto a él; tqLLM lo detecta automáticamente y, si se elimina, ejecuta los pesos oficiales.
- Latencia y throughput: entre 71 y 73 tok/s a 1K en RTX 5060 Ti 16 GB con `tqt-16gb-dense`, cayendo a 43-55 tok/s a 32K; hasta 121,9 tok/s con drafter en tramos de 300 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-TQT (`tqt-16gb-dense`) | 25,8G (overlay de 12,81 GB) | 32.768 en ejemplos del autor | Apache-2.0 | tqLLM 1.8.0+ | HF, 778 descargas, 1 like |
| Inkling-2-Mini (oficial, BF16) | 25,8G | no disponible | Apache-2.0 | Motores estándar | HF, checkpoint oficial |
| Inkling-2-Mini-TQT (`tqt-4bit`) | 25,8G (overlay de 14,08 GB) | 32.768 en ejemplos del autor | Apache-2.0 | tqLLM 1.8.0+ | HF |

No se dispone de datos de modelos comparables de terceros del mismo tamaño y tarea en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: sin el checkpoint oficial de Inkling-2-Mini no carga; el overlay solo contiene expertos, embedding, LM head y proyecciones de atención.
- Dependencia de motor: solo tqLLM lee los tipos TQT 306/308. Cualquier flujo basado en llama.cpp, vLLM, TGI u Ollama no funcionará.
- Pérdida de fidelidad medible: KLD de 0,0064 a 0,0113 y coincidencia top-1 de 96,2% a 96,9% frente a BF16; la variante más rápida y pequeña (`tqt-16gb-dense`) es también la de mayor deriva.
- `--exact off` activa atención y LM head en 8 bits, lo que acelera la inferencia pero aleja más la salida del original.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinación del modelo base; hay que consultar la ficha de thinkingmachines/Inkling-2-Mini.
- Métricas de calidad limitadas a 16 textos retenidos y 8.768 posiciones; no hay benchmarks de tareas (MMLU, HumanEval, GSM8K).
- Contexto máximo no declarado formalmente: 32.768 tokens aparece solo en los comandos de ejemplo.
- En 16 GB, el `tqt-4bit` cae a 24,6 tok/s a 32K; la elección del archivo afecta seriamente la latencia en contexto largo.
- Licencia Apache-2.0 en overlay; las obligaciones de atribución del modelo base y del runtime tqLLM deben respetarse en productos derivados.

## Enlaces

- Hugging Face (overlay): https://huggingface.co/YTan2000/Inkling-2-Mini-TQT
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime tqLLM: https://github.com/turbo-tan/tqllm
- Imagen Docker: `ytan2000/tqllm:latest`
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
