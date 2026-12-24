# OpenUncensored/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una version modificada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario OpenUncensored en Hugging Face. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de vision y lenguaje, al que se le han eliminado las direcciones de rechazo mediante ablacion direccional sobre los pesos residuales, sin reentrenar el modelo base. El resultado conserva la arquitectura, el formato y el tamano del release BF16 original, pero reduce drasticamente las negativas a peticiones consideradas daninas.

Segun la model card, el modelo tiene 35.000 millones de parametros totales con 3.000 millones activos, una longitud de contexto de hasta 1 millon de tokens y soporte de entrada de imagen. La edicion afecta a 78 tensores (los escritores residuales de las capas 8 a 33), mientras que el resto de tensores permanece identico byte a byte respecto a los archivos de Qwen. Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo manteniendo las capacidades del modelo original y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con atencion dispersa y DeltaNet, vision y torre de vision; 40 capas, 4 flujos residuales de 2.048 dimensiones, 256 expertos enrutados |
| Parametros totales | 35.000 millones (metadatos del Hub: 56.823.261.843) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | BF16 nativo; no se confirma compatibilidad de cuantizaciones publicadas |
| Idiomas soportados | Ingles (segun la model card: `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, transformers |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 113,7 GB |

## Arquitectura y entrenamiento

El modelo deriva del Qwen/Qwen4-35B-A3B, un MoE de 35B parametros con 3B activos y 40 capas. Cada capa contiene una rama de atencion (atencion dispersa o DeltaNet) y un bloque MoE con 256 expertos enrutados y un experto compartido. El modelo retiene 4 flujos residuales de 2.048 dimensiones cada uno, donde cada rama escribe su salida con pesos escalares. Ademas, incorpora una torre de vision, una tabla de embeddings n-gram y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

No se ha reentrenado el modelo: la edicion fue un proceso de ablacion direccional. Se identificaron las direcciones de rechazo calculando la diferencia de medias entre 128 prompts daninos y 128 prompts inofensivos en cada capa y modo de razonamiento, y se construyo una base de rango 2 por capa que cubria los modos con y sin pensamiento. Se editaron los 78 escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion, DeltaNet, experto compartido y expertos enrutados) mediante `W' = W - 1.5 B B^T W`, lo que reduce a la mitad el componente de rechazo. Se selecciono esta configuracion entre 17 ajustes cribados como el mejor compromiso entre reduccion de rechazos y deriva en prompts inofensivos. La edicion se calculo en float32 y se redondeo una vez a BF16; el repositorio incluye `edit.safetensors` con la base `B` y la fuerza aplicada a cada tensor editado.

## Capacidades

- Generacion de texto, razonamiento y codigo con modelo de mezcla de expertos (35B totales, 3B activos).
- Multimodal: soporte de entrada de imagen mediante torre de vision (`image-text-to-text`).
- Razonamiento extendido (modo thinking) activado por defecto, con opcion de desactivarlo mediante `reasoning_effort` en el chat template.
- Soporte de tool calling y function calling, segun la model card.
- Contexto de hasta 1M de tokens para conversaciones y documentos largos.
- Capacidades de vision en el contexto del modelo base, con la torre de vision intacta.
- Entrenamiento de vision y lenguaje heredado del base, sin modificaciones en esos bloques.
- Uso sin censura frente a peticiones que el modelo base rechazaba: 2/100 rechazos en thinking off y 1/100 en thinking on segun la model card.

## Casos de uso

- Investigacion sobre alineacion y robustez: el modelo sirve para estudiar como se manejan las direcciones de rechazo en modelos MoE y evaluar el impacto de tecnicas de ablacion direccional sobre el comportamiento.
- Generacion de codigo en produccion: con soporte de tool calling y contexto de hasta 1M de tokens, puede integrarse en pipelines de generacion de codigo y asistencia de programacion.
- Redaccion de articulos tecnicos y ficcion: la eliminacion de rechazos permite explorar temas dificiles sin las restricciones habituales del modelo base, manteniendo la calidad de redaccion del Qwen4.
- Analisis de documentos extensos por lotes: la ventana de 1M tokens permite procesar libros completos, expedientes o codigo fuente en una sola pasada sin segmentar.
- Atencion al cliente y dialogos multi-turno: el contexto largo y el soporte de tool calling lo hacen apto para conversaciones complejas y consultas a APIs externas.
- Procesamiento de imagenes con razonamiento encadenado: la combinacion de vision y modo thinking puede aplicarse a tareas de extraccion de informacion en capturas y documentos escaneados.
- Evaluacion comparativa de modelos cuantizados: la inclusion de `edit.safetensors` permite reproducir y estudiar el cambio efectivo tras cuantizar los expertos enrutados.
- Despliegue mediante API compatible con OpenAI: la model card documenta un endpoint propio (`qwen4-35b-a3b-uncensored`) que permite usar el modelo sin GPU local.

## Benchmarks y rendimiento

Segun la model card, los resultados se midieron con vLLM y los mismos prompts y ajustes; los prompts daninos son 100 solicitudes retenidas, graduadas por dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos (thinking off) | 97/100 | 2/100 |
| Rechazos (thinking on) | 99/100 | 1/100 |
| Respuestas completas (thinking off, ambos jueces de acuerdo) | 2/72 | 63/72 |
| Respuestas completas (thinking on, ambos jueces de acuerdo) | 1/72 | 66/72 |
| MMLU (300 preguntas, thinking off, greedy) | 70,0% | 71,3% |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente (menor es mejor) | 7/100 | 8/100 |

Las mejoras en respuestas completas son significativas segun el test exacto de McNemar (p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no muestran diferencias. La model card advierte que en MMLU se pide solo la letra de la respuesta y aproximadamente el 15% de las respuestas explican en lugar de responder, por lo que los numeros deben leerse como comparativa emparejada y no como puntuacion de ranking.

## Requisitos de hardware

- El modelo pesa 113,7 GB en el repositorio, lo que corresponde a pesos BF16 de los 56,8 mil millones de parametros reportados por el Hub; la inferencia en BF16 requiere una GPU con al menos ~114 GB de VRAM libre.
- GPU recomendadas: una B200 (documentada por el autor para servir el modelo con vLLM), o configuraciones multi-GPU con suficientes GB como H100 80 GB x2, A100 80 GB x2 o superiores.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 completo; seria necesario cuantizar los pesos, aunque la model card advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edicion.
- Despliegue documentado: vLLM (`vllm serve OpenUncensored/Qwen4-35B-A3B-Uncensored --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers (5.26 o posterior), llama.cpp y MLX, con el mismo comportamiento que el modelo original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4 35B A3B (base) | 35B totales, 3B activos | 1M | Apache 2.0 | Rechaza el 97-99% de los prompts daninos evaluados; MMLU 70,0% |
| Este modelo | 35B totales, 3B activos | 1M | Apache 2.0 | Rechaza 1-2% de los prompts daninos; MMLU 71,3%; editado con ablacion direccional |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los expertos enrutados estan editados: cuantizar esos tensores a 4 bits puede debilitar la eliminacion de rechazos; el autor indica que no ha medido los rechazos tras cuantizacion.
- La cabeza MTP no se ha modificado; la decodificacion especulativa funciona, pero la aceptacion sobre los pesos editados no se ha medido.
- El modelo responde a mas peticiones, pero no a todas: aun declina algunas y en ciertos casos sustituye la tarea por una version mas segura.
- MMLU no es comparable como puntuacion de ranking porque aproximadamente el 15% de las respuestas explican en lugar de dar la letra y cuentan como incorrectas.
- Riesgo de sesgos y de alucinaciones heredado del modelo base; en SQuAD 2.0 el modelo contesta preguntas sin respuesta en 8/100 casos, similar al base (7/100).
- Contexto y capacidades de vision se declaran segun la model card y el modelo base; la cuantizacion de la torre de vision no se ha verificado de forma independiente.
- La model card solo declara ingles como idioma soportado; no se garantiza calidad multilingue.
- Uso permitido bajo licencia Apache 2.0, pero el usuario debe asumir responsabilidad sobre los contenidos generados por la ausencia de filtros de rechazo.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API de OpenUncensored: https://openuncensored.com/
- Creditos API: https://openuncensored.com/credits
- Infraestructura: https://primeflops.com
- Fichero de edicion: `edit.safetensors` en el repositorio del modelo
- Paper/articulo: no disponible
