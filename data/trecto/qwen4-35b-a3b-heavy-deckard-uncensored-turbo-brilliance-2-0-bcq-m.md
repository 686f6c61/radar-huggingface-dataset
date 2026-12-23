# Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M es una cuantizacion en formato BCQ (nivel medio, preset `bcq-m`) del fine-tune sin censura DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, que a su vez deriva de la arquitectura Qwen4-35B-A3B de Qwen. El modelo mantiene la estructura MoE original (35B parametros totales, 3B activos por token) y ha sido modificado mediante tecnicas de abliteration para eliminar las capas de rechazo del modelo base.

El repositorio lo publica Trecto y solo cambia el formato de pesos: no reentrena el modelo, sino que empaqueta los pesos del checkpoint de DavidAU en BCQ v3, un formato propietario optimizado para la placa AMD BC-250 y ejecutable unicamente mediante el runtime PreonStar (p36), no compatible con GGUF. Incluye una cabeza MTP (multi-token prediction) actualizada al 2026-12-07 para decodificacion especulativa, que segun el autor aporta +16,06 t/s (+14,0 %) frente a la cabeza MTP original.

Su relevancia es acotada: interesa a quienes despliegan modelos MoE de gran tamano en hardware AMD BC-250 con el runtime PreonStar, y a quienes necesitan una variante sin rechazos del modelo Qwen4-35B-A3B. No es un modelo de proposito general para inferencia estandar en GPU NVIDIA, dado que el formato BCQ no es portable a otros runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion indexada (`indexed_attention`), capas `linear_attn` y `self_attn`, expertos compartidos y hyper-connections; incluye cabeza MTP de decodificacion especulativa |
| Parametros totales | 35B (20.480.458.752 parametros en metadatos del Hub) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BCQ-M (formato BCQ v3, preset `bcq-m`); lm_head con 72.700 filas calientes en `q8r` y 175.620 filas frias en `nf4b`; `embed_tokens` en BF16; tabla PLE en Q8_0 |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ v3 (no GGUF); `mtp.safetensors` empaquetado aparte; `bcq.json` como configuracion |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer de mezcla de expertos con 35B parametros totales y 3B activos, que combina capas de atencion lineal (`linear_attn`) y atencion completa (`self_attn`) bajo el nombre canonico `indexed_attention` de `transformers` 5.26+. Incorpora expertos compartidos, hyper-connections y una tabla PLE (n-gram) en los shards 1-10, identica bit a bit al modelo stock. El checkpoint de DavidAU difiere del stock en 675 tensores de los shards 11-33, incluyendo todos los expertos (80/80), 150 de 270 tensores de `linear_attn`, 40 de 90 de `self_attn`, 402 tensores de expertos compartidos y hyper-connections, `embed_tokens` y 2 de 17 proyecciones `ple`. Permanecen identicos al stock `lm_head`, `mtp`, `vision` (333/333), `router` (40/40) y `norm_hc` (81/81).

El proceso de entrenamiento del modelo base no esta documentado en la informacion disponible (no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO). La unica modificacion documentada por el autor del repositorio es la sustitucion de la cabeza MTP por la version actualizada de Qwen del 2026-12-07, que es una cabeza de borrador especulativo sin efecto en la distribucion de salida. La cuantizacion BCQ-M se evaluo contra el profesor BF16 del propio modelo: PPL global de 7,941 (BF16) frente a 7,551 (BCQ-M) sobre 122.880 tokens, con KL de 0,1454, top-1 del 91,97 % y top-5 del 98,79 %. En los dominios de asistente (47.398 tokens), la KL es de 0,0178, top-1 del 95,57 % y top-5 del 99,96 %.

## Capacidades

- Generacion de texto multilingue en 16 idiomas declarados (ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi).
- Razonamiento y matematicas: el modelo base incluye dominios de evaluacion especificos de math y agentic_code.
- Generacion de codigo y tareas agenticas: evaluado en dominios `agentic_code` y `tools`.
- Soporte de tool calling: el dominio `tools` figura en la evaluacion eval6 con PPL de 1,420 en BCQ-M.
- Razonamiento multi-paso y agentes: el dominio `agentic_code` obtiene top-1 del 95,53 % frente al profesor BF16.
- Capacidades de vision: los 333 tensores `vision` son identicos al stock Qwen4-35B-A3B, por lo que el modelo conserva la torre de vision del original.
- Modo sin censura: el fine-tune esta abliterado y responde a instrucciones que el Qwen4-35B-A3B stock rechaza, sin capa de seguridad adicional.
- Decodificacion especulativa mediante cabeza MTP actualizada (2026-12-07).

## Casos de uso

- Despliegue en hardware AMD BC-250: el formato BCQ-M esta disenado especificamente para esta placa y el runtime PreonStar (p36), con un rendimiento medido de 99,14 t/s en decodificacion M=1 sin MTP y 131,04 t/s con MTP activado en contexto de 2K. Es el caso de uso principal y practicamente exclusivo del repositorio.
- Evaluacion de cuantizacion BCQ v3: util para investigadores que quieran medir la fidelidad de la cuantizacion BCQ-M frente al profesor BF16, con datos publicados de KL, top-1 y top-5 por dominio.
- Generacion de codigo agentico en pipelines internos: el modelo mantiene el dominio `agentic_code` con top-1 del 95,53 % y soporte de tool calling, adecuado para tareas de generacion de codigo con llamadas a herramientas en entornos controlados.
- Procesamiento multilingue en 16 idiomas: cubre arabe, chino, hindi, tailandes, vietnamita y las principales lenguas europeas, con capacidad de conversacion multi-turno (dominio `chat` con top-1 del 93,20 %).
- Investigacion sobre abliteration y seguridad: el modelo sirve como referencia para estudiar el efecto de eliminar capas de rechazo en un MoE de 35B, comparando con el Qwen4-35B-A3B stock.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP actualizada permite medir el impacto de la decodificacion especulativa en throughput (+14 % frente a la cabeza original) en un entorno de placa unica.
- Analisis de imagenes: al conservar la torre de vision del stock (333 tensores identicos), puede usarse en tareas de comprension visual dentro del runtime PreonStar, aunque no se documentan benchmarks de vision.

## Benchmarks y rendimiento

Evaluacion eval6 contra el profesor BF16 de Heavy Deckard 2.0 (top-4096, evaluador torch `bcq_eval6.py`):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,430 | 1,420 | 0,0099 | 98,11 % | 99,98 % |
| agentic_code | 10.013 | 2,191 | 2,198 | 0,0121 | 95,53 % | 99,99 % |
| math | 14.916 | 1,657 | 1,664 | 0,0130 | 97,39 % | 99,98 % |
| chat | 17.080 | 2,855 | 2,866 | 0,0278 | 93,20 % | 99,92 % |
| Todos los tokens de asistente | 47.398 | 2,103 | 2,108 | 0,0178 | 95,57 % | 99,96 % |
| Todos los dominios (6) | 122.880 | 7,941 | 7,551 | 0,1454 | 91,97 % | 98,79 % |

Evaluacion en dispositivo (`p36-perplexity`, PreonStar `b329f43`, decode M=1, KV q8/q4, PLE Q8_0): PPL 7,5483 ± 0,08012, KL 0,1490, top-1 91,96 %, teacher-in-student-top5 98,75 %, student-in-teacher-top5 98,83 %. Comprobacion GPTQ: KLD 0,0412, `non_chat_kld` 0,0283, p99 0,472, top-1 92,7 %. Prueba `bcq-pass1-v1` en placa: QA 1,0 (6/6) y generacion 1,0 (10/10), 0 bucles.

Rendimiento en AMD BC-250 (`p36-bench`, contexto 2K, 128 tokens, PreonStar `b329f43`, PLE Q8_0, 2026-12-22):

| Modo de decodificacion | Velocidad |
|---|---:|
| MTP off (M=1, frio / caliente) | 95,19 / 99,14 t/s |
| MTP on (`d5m1`, MTP 2026-12-07 `4d6d111a`) | 131,48 / 130,60 t/s (media 131,04 t/s) |
| MTP on (`d5m1`, MTP original pre-12-07 `9f33b7c4`) | 115,22 / 114,74 t/s (media 114,98 t/s) |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 47,3 GB en disco; no se indica el uso de VRAM en ejecucion en la informacion disponible.
- GPU recomendadas: AMD BC-250, unica placa para la que el formato BCQ-M esta optimizado y documentado.
- Compatibilidad con GPU de consumo: no disponible; el formato BCQ no se ejecuta en runtimes estandar, por lo que no hay datos de compatibilidad con RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: exclusivamente PreonStar (`p36`), commit `4882b3d` o posterior (cabeza bucketed) y `9c7d94e` o posterior para la tabla PLE Q8_0. No es compatible con llama.cpp, Ollama, vLLM ni TGI, ya que no es GGUF.
- Latencia y throughput: en AMD BC-250 con contexto 2K y 128 tokens, 99,14 t/s sin MTP y 131,04 t/s con MTP activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M (este) | 35B totales / 3B activos | no disponible | PPL 7,551 en eval6; 131,04 t/s en BC-250 con MTP | Apache 2.0 | Solo PreonStar (formato BCQ) |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B totales / 3B activos | no disponible | Profesor BF16 de referencia: PPL 7,941 en eval6 | Apache 2.0 | Checkpoint original en Hugging Face |
| Trecto/Qwen4-35B-A3B-BCQ-M | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Solo PreonStar (formato BCQ) |
| Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Solo PreonStar (formato BCQ) |
| Qwen/Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, runtime `transformers` |

## Limitaciones y advertencias

- Modelo sin censura (abliterated): sigue instrucciones que el Qwen4-35B-A3B stock rechaza y no incorpora capa de seguridad. No debe exponerse directamente a usuarios finales sin moderacion propia.
- Formato no portable: BCQ v3 no es GGUF y solo funciona en PreonStar; no puede desplegarse en llama.cpp, Ollama, vLLM, TGI ni en GPU NVIDIA con los runtimes habituales.
- Requiere una version concreta del runtime: PreonStar commit `4882b3d` o posterior, y `9c7d94e` o posterior para la tabla PLE Q8_0.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; el modelo es un fine-tune de un MoE de 35B sin datos de entrenamiento documentados.
- Sesgos: no se documentan sesgos conocidos; la abliteration puede alterar el comportamiento en dominios sensibles de forma no medida.
- Longitud de contexto: no disponible en la informacion proporcionada; los benchmarks se realizaron con contexto de 2K.
- Calidad de cuantizacion: la KL global de 0,1454 sobre todos los dominios es notablemente superior a la de los dominios de asistente (0,0178), lo que indica mayor deriva en tokens no pertenecientes a respuestas de asistente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion independiente.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin censura recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M
- Modelo base: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Runtime PreonStar: https://github.com/Trecto34/PreonStar
- Formato BCQ: https://github.com/Trecto34/bcq-quant
- Documentacion de hardware BC-250: https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
- Cuantizacion hermana Qwen4-35B-A3B-BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Cuantizacion hermana Qwen4-35B-A3B-Unbound-2.0-BCQ-M: https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M
