# yixuanzheng/Thinking-Jev-PAR-GSM8K

## Resumen

Thinking-Jev-PAR-GSM8K es una coleccion de modelos de investigacion derivados de Qwen2.5-0.5B que resuelven problemas aritmeticos cortos de tipo GSM8K mediante razonamiento latente en lugar de pasos escritos. En lugar de generar una cadena de texto intermedia, ocho capas centrales del transformer se ejecutan repetidamente sobre un bloque pequeno (looped transformer con computo adaptativo) y a continuacion el modelo emite directamente un unico numero como respuesta.

El proyecto lo desarrolla el usuario de Hugging Face `yixuanzheng` y documenta el ciclo completo de un experimento de investigacion sobre GSM8K cerrado el 28 de diciembre de 2026, incluyendo tanto los modelos con mejores resultados (`vertical-s0`, `vertical-s1`, `horizontal-s0`) como los baselines (`single-pass-s0`, `written-steps-s0`) y los modelos intermedios de entrenamiento (`*-60min`). Incorpora tambien reglas de parada temprana entrenadas (`stopping/`) que deciden automaticamente cuantos "pensamientos" aplicar segun el estado interno.

Su relevancia es experimental: sirve para estudiar si el computo recurrente en espacio latente puede sustituir al razonamiento explicito. Los propios autores advierten de que son modelos mas debiles que el razonamiento escrito, no son de proposito general y nunca han sido evaluados sobre el test oficial de GSM8K. El modelo base es Qwen2.5-0.5B, con licencia Apache 2.0 y pesos en safetensors; el repositorio ocupa 9,0 GB por alojar el conjunto completo de variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (razonamiento latente): 8 capas centrales de Qwen2.5-0.5B reejecutadas sobre un bloque pequeno; variantes vertical (bloque sobrescrito) y horizontal (cada pensamiento anade bloque) |
| Parametros totales | 0,5B (derivado de Qwen/Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE); el computo efectivo varia con el numero de pensamientos (1 a 8 probados) |
| Longitud de contexto | No disponible (no se especifica; los problemas entrenados tienen 1-5 pasos) |
| Tipos de cuantizacion | No disponible (pesos distribuidos en safetensors; funcionamiento en bf16 en GPU) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Los modelos son variantes de un transformer con recurrencia en capas intermedias: ocho capas centrales de Qwen2.5-0.5B se aplican repetidamente sobre un bloque de estado latente. En la variante `vertical` el bloque se sobrescribe en cada iteracion y el texto atraviesa el nucleo en cada pensamiento; en la variante `horizontal` cada iteracion anade un bloque nuevo que atiende a los anteriores y el texto se lee una sola vez. El numero de iteraciones ("pensamientos") se fija manualmente (1-8 probados) o lo decide una regla de parada entrenada que observa los estados internos; se ofrecen ocho reglas por modelo, con la regla por defecto "number of steps, all states" y tambien una sonda lineal.

El entrenamiento se realizo en ciclos cortos sobre problemas aritmeticos de tipo GSM8K: entre 11 y 90 minutos segun la variante. Las variantes `vertical-s0` y `vertical-s1` requirieron 90 minutos, `horizontal-s0` 90 minutos, `single-pass-s0` 60 minutos y `written-steps-s0` solo 11 minutos. No se menciona composicion detallada del dataset, numero de tokens ni uso de RLHF o DPO. Los modelos se evaluan sobre un conjunto de desarrollo de 1.879 problemas y uno final de 5.000 problemas propios (no oficiales), ademas de 500 problemas de validacion de GSM8K considerados mas dificiles. Los problemas con 6-8 pasos quedan cerca del suelo (4-7% de acierto), lo que indica que la distribucion de entrenamiento se limita a 1-5 pasos.

## Capacidades

- Resolucion de problemas aritmeticos cortos de tipo GSM8K mediante razonamiento latente sin pasos escritos.
- Generacion directa de una respuesta numerica (numero plano no negativo).
- Razonamiento iterativo controlado: numero fijo de pensamientos (1-8) o parada adaptativa mediante reglas entrenadas o sonda lineal.
- Trazabilidad del estado interno: el metodo `trace()` devuelve respuesta, probabilidades y estados tras cada pensamiento, util para entrenar reglas propias de parada.
- Variantes experimentales comparables: vertical (recurrencia con sobrescritura), horizontal (apilamiento de bloques) y single-pass (sin recurrencia).
- Baselines incluidos: `written-steps-s0` genera las ecuaciones paso a paso y sirve de referencia de razonamiento explicito.
- No soporta dialogo, explicaciones ni rechazo; no se documenta tool calling, function calling, capacidades de agente, vision ni audio.
- Capacidades multilingues no disponibles (idiomas no especificados).

## Casos de uso

- Estudio academico de razonamiento latente: comparar `vertical-s0`, `horizontal-s0` y `single-pass-s0` sobre el mismo conjunto de problemas permite aislar el efecto de la recurrencia frente al computo adicional en una sola pasada.
- Investigacion sobre parada temprana adaptativa: las reglas en `stopping/<model>/` y el metodo `trace()` permiten entrenar y evaluar clasificadores que decidan cuantos pensamientos usar, con datos de estados intermedios y probabilidades por iteracion.
- Docencia sobre transformer recurrente: el ejemplo minimo (`PAR.from_pretrained`, `answer`, `trace`) se ejecuta con un modelo de 0,5B parametros, adecuado para aulas con GPU consumer.
- Replicacion de resultados: el script `verify.py` comprueba cada archivo y compara cada modelo con sus respuestas almacenadas; util para auditorias de reproducibilidad en articulos.
- Analisis del coste computacional en produccion: los datos de trabajo ahorrado (23% en `vertical-s0` adaptativo) frente a tiempo ahorrado (solo 3% en un problema aislado, 9% mas de problemas por segundo a 256 concurrentes) sirven para dimensionar infraestructura en modelos con decodificacion dominada por la escritura de la respuesta.
- Exploracion de modos de fallo: dado que las respuestas erroneas pueden tener probabilidad alta y que los problemas de 6-8 pasos caen al 4-7%, el modelo puede usarse como banco de pruebas para tecnicas de deteccion de incertidumbre o calibracion en razonamiento latente.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre sus propios conjuntos (no el test oficial de GSM8K):

| Modelo | Desarrollo (1.879), 1 pensamiento | Desarrollo, mejor config | Final (5.000) | Validacion GSM8K (500) |
|---|---|---|---|---|
| `vertical-s0` | 51,4% | 59,6% (3 pensamientos) | 52,4% (1) / 59,3% (3) | 34,6% (3) / 25,2% (1) |
| `vertical-s1` | 55,4% | 60,9% | 54,8% (1) / 60,6% (3) | 35,6% (3) / 28,8% (1) |
| `horizontal-s0` | 58,2% | 60,6% (5 pensamientos) | 57,4% (1) / 59,9% (5) | 32,2% (5) |
| `single-pass-s0` | 62,9% (dos lecturas) | - | 62,6% | 35,6% |
| `written-steps-s0` | 77,8% | - | 79,1% | 60,2% |
| `vertical-s0-60min` | 50,6% | 57,5% | 50,2% (1) / 57,4% | - |
| `vertical-s1-60min` | 53,2% | 60,0% | - | - |
| `horizontal-s0-60min` | 55,8% | 59,8% | - | - |
| `single-pass-s0-90min` | 62,4% | - | - | - |

Rendimiento de las reglas de parada sobre los 5.000 problemas finales:

| Modelo | Numero fijo | Adaptativo | Pensamientos ahorrados | Trabajo ahorrado (capas x tokens) |
|---|---|---|---|---|
| `vertical-s0` | 59,2% (4) | 59,4% (media 2,72) | 32% | 23% |
| `vertical-s1` | 60,6% (3) | 60,5% (media 2,38) | 21% | 14% |
| `horizontal-s0` | 59,8% (4) | 59,8% (media 3,14) | 21% | 7% |

Conclusiones registradas: la parada adaptativa se declara "supported on average, not repeated in each seed" en vertical y "no useful stopping" en horizontal. Las reglas mejoran solo +0,4 puntos [0,06; 0,8] frente a juzgar solo la pregunta. El ahorro de trabajo no se traduce en ahorro de tiempo: 3% mas rapido con un problema, 2% menos de problemas por segundo con 32 concurrentes y 9% mas con 256, porque la escritura de la respuesta domina.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 0,5B parametros; cada variante descargada individualmente ocupa alrededor de 1 GB segun el autor (`PAR.from_pretrained(repo, "vertical-s0")` descarga solo ese modelo, 1 GB). El repositorio completo ocupa 9,0 GB.
- GPU recomendadas: no se especifican; cualquier GPU consumer con >=2 GB de VRAM libre deberia poder alojar una variante en bf16.
- Cabe en GPU consumer: si, incluidas GTX/RTX de gama media con suficiente VRAM para 1 GB de pesos y overhead de activaciones.
- Opciones de despliegue: inferencia mediante la libreria de transformers con el helper `gsm_par.py` (clase `PAR`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el tag `endpoints_compatible` esta presente en los metadatos pero sin documentacion adicional.
- Latencia y throughput: solo datos relativos. Con 32 peticiones concurrentes el modelo adaptativo procesa un 2% menos de problemas por segundo; con 256 procesa un 9% mas. No se reportan tiempos absolutos.
- Nota de precision: en GPU las capas se ejecutan en bf16, por lo que respuestas individuales pueden diferir respecto a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acierto GSM8K propio (final 5.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thinking-Jev-PAR-GSM8K `vertical-s0` | 0,5B (8 capas recurrentes) | no disponible | 59,3% | Apache 2.0 | Hugging Face (yixuanzheng/Thinking-Jev-PAR-GSM8K) |
| Thinking-Jev-PAR-GSM8K `single-pass-s0` | 0,5B | no disponible | 62,6% | Apache 2.0 | misma |
| Thinking-Jev-PAR-GSM8K `written-steps-s0` | 0,5B | no disponible | 79,1% | Apache 2.0 | misma |
| Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (segun doc oficial de Qwen, no incluido en la informacion proporcionada) | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-0.5B) |

Los autores explican que `single-pass-s0` (sin recurrencia) supera a las variantes verticales y horizontales en 2-3 puntos en el conjunto final, y `written-steps-s0` (razonamiento explicito) llega al 79,1%, muy por encima de cualquier variante latente. Estos numeros no son comparables con los reportados oficialmente para GSM8K por emplearse conjuntos internos.

## Limitaciones y advertencias

- Solo se ha explorado un tamano de modelo (0,5B), dos semillas verticales y una horizontal partiendo del mismo modelo base.
- Entrenado en problemas de 1-5 pasos; los de 6-8 pasos caen al 4-7% de acierto.
- Respuesta unicamente numerica no negativa: sin dialogo, sin explicacion y sin posibilidad de rechazo.
- Las respuestas incorrectas pueden presentar probabilidad alta; no hay documentacion de calibracion.
- Los conjuntos de evaluacion no son oficiales: `final` es mas facil que GSM8K y se leyo dos veces; el conjunto de desarrollo se uso repetidamente.
- No se probaron mas de 8 pensamientos; el comportamiento fuera de ese rango es desconocido.
- En GPU las capas se ejecutan en bf16 y pueden producir respuestas distintas de CPU.
- El ahorro de computo de las reglas de parada no se traduce en mejora de latencia en produccion (la escritura de la respuesta domina).
- El proyecto principal del que deriva (Thinking-Jev-PAR para ProsQA) y el codigo de investigacion estan en un repositorio privado (`kyle8581/Thinking-Jev`, rama `student-latent-research`); la reproduccion completa requiere solicitarlo a los autores.
- Licencia Apache 2.0 permite uso comercial, pero los autores declaratan explicitamente que estos modelos no son de proposito general.
- Se advierte de que no hay evidencia de que un pensamiento corresponda a un paso de la solucion ni de que la cadena de pensamientos (frente a mas computo) sea lo que mejora la precision; tampoco hay evidencia de ventaja frente a una sola pasada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixuanzheng/Thinking-Jev-PAR-GSM8K
- Proyecto relacionado (ProsQA, mismo autor): https://huggingface.co/yixuanzheng/Thinking-Jev-PAR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio de codigo: GitHub `kyle8581/Thinking-Jev`, rama `student-latent-research` (privado, acceso previa peticion a los autores); documentos citados: `docs/gsm8k-pilot-protocol.md`, `docs/gsm8k-findings.md`, `HANDOVER.md`
- Scripts incluidos en el repositorio: `gsm_par.py`, `example.py`, `verify.py`, `gsm_data.py`, `evaluate.py`, `requirements.txt`
- Checksum del conjunto final: SHA-256 `2d3c26c070c8dcc2592db43ad18ecad4570613db856` (final.jsonl; valor truncado en la model card)
