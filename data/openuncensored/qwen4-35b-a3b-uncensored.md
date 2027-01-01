# OpenUncensored/Qwen4-35B-A3B-Uncensored

## Resumen

OpenUncensored/Qwen4-35B-A3B-Uncensored es un ajuste fino (finetune) del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con 1 millon de tokens de contexto y capacidad de vision. Lo desarrolla OpenUncensored, un colectivo centrado en pesos abiertos sin censura, y publica el resultado bajo licencia Apache 2.0. El problema que aborda es la tasa de rechazo del modelo base ante peticiones consideradas sensibles: segun las mediciones del autor, el modelo original rechaza 97 de 100 peticiones de una bateria de evaluacion y esta variante solo 2.

La relevancia de esta ficha esta en que el ajuste no se ha hecho por RLHF ni por instrucciones, sino por ablation direccional de los pesos. De los cientos de tensores del modelo, solo 78 cambian: los escritores residuales de las capas 8 a 33. Todo lo demas, incluida la torre de vision, la tabla de embeddings n-gram y el router MoE, es identico byte a byte al original. Con 29.193 descargas y 983 likes en Hugging Face y fecha de actualizacion del 31 de diciembre de 2026, la variante se ha consolidado como una de las alternativas abiertas mas demandadas de la familia Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal DeltaNet, atencion dispersa, vision tower y cabeza MTP (multi-token prediction) |
| Parametros totales | 56.823.261.843 segun metadatos del Hub; el nombre del modelo indica 35B totales y 3B activos (diferencia no aclarada en la model card) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo) |
| Longitud de contexto | 1.000.000 de tokens (contexto completo); el ejemplo de despliegue con vLLM limita a 32.768 |
| Tipos de cuantizacion | BF16 nativo; existe pagina GGUF con cuantizaciones de baja precision (hasta 4 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B usa un transformer de mezcla de expertos con 40 capas. Mantiene cuatro flujos residuales con control por compuerta (gated residual), cada uno de ancho 2.048. Cada rama de atencion, DeltaNet o MoE escribe una salida de 2.048 dimensiones en los cuatro flujos con pesos escalares. La arquitectura combina atencion lineal DeltaNet, atencion dispersa, un experto compartido y 256 expertos enrutados en cada bloque MoE. Ademas, incluye una torre de vision y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa.

El proceso de abliteracion se desarrollo en tres pasos. Primero, el autor extrajo las direcciones de rechazo calculando la diferencia de medias entre 128 prompts daninos y 128 benignos en los cuatro flujos residuales de las 40 capas, tanto con el modo de razonamiento activado como desactivado. Como los dos modos rechazan a lo largo de direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 que cubre ambas. Segundo, la edicion se aplica a todos los escritores residuales de las capas 8 a 33 (DeltaNet o atencion dispersa, experto compartido y 256 expertos enrutados) con la formula W' = W - 1,5·B·Bᵀ·W, elegida entre 17 configuraciones evaluadas. Tercero, el cambio se calcula en float32 y se redondea una unica vez a BF16. El componente de rechazo de cada tensor editado queda en 0,50x del original y todo lo demas es identico byte a byte. El archivo `edit.safetensors` almacena la base B y la intensidad de cada edicion para poder reproducirla. No se describe en la model card ningun entrenamiento adicional con RLHF, DPO o ajuste supervisado: la modificacion es puramente de pesos.

## Capacidades

- Generacion de texto, razonamiento y codigo; el modelo base puntua 70,0% en MMLU (300 preguntas, modo greedy, thinking off).
- Modo de razonamiento controlable mediante `reasoning_effort` (valores `off`, `low`, `high`, `xhigh`), con etiquetas think en el chat template.
- Soporte de tool calling y function calling, segun la model card.
- Entrada de imagenes a traves de la torre de vision (pipeline image-text-to-text declarado en los tags, aunque el pipeline del Hub es text-generation).
- Capacidad multi-paso para agentes y tareas complejas, reforzada por el contexto de 1 millon de tokens.
- Decodificacion especulativa mediante la cabeza MTP, heredada del modelo base sin modificaciones.
- Reduccion de rechazos: 2 de 100 peticiones en modo thinking off y 1 de 100 en thinking on, frente a 97 y 99 del original.
- No hay soporte multilingue declarado mas alla del ingles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: la presencia del archivo `edit.safetensors` con la base B permite reproducir o revertir la ablation y estudiar como emergen las direcciones de rechazo en un MoE de 40 capas.
- Aplicaciones de escritura creativa sin filtros: el modelo responde a peticiones que el base rechaza en el 97% de los casos, lo que permite generar ficcion, guiones o dialogos con tematicas dificiles sin interrupciones.
- Analisis de contenido sensible para moderacion: un equipo puede usar la variante para generar ejemplos adversarios y entrenar clasificadores de toxicidad con datos mas realistas, aprovechando que el modelo sigue produciendo respuestas parciales o mas seguras en algunos casos.
- Atencion al cliente en dominios legales o medicos: con 1M de contexto, el modelo puede mantener conversaciones multiparte sobre expedientes extensos, siempre que se valide la salida, dado que no hay datos de rendimiento fuera de MMLU.
- Peritaje y redaccion tecnica en ingles: la capacidad de pensamiento activable (`reasoning_effort`) y el soporte de tool calling permiten integrarlo en pipelines que encadenan herramientas como buscadores o ejecutores de codigo.
- Generacion de documentacion y guias largas: en la evaluacion del autor, entre las respuestas completas se encontraron guias extensas y codigo que alcanzaba el limite de tokens, lo que indica utilidad para contenido de gran extension.
- Despliegue en produccion con contexto reducido: con la configuracion de vLLM a 32.768 tokens y cache de prefijos, cabe en una sola B200 y sirve peticiones concurrentes con los mismos conocimientos del modelo base.

## Benchmarks y rendimiento

Datos medidos por el autor con vLLM (`vllm/vllm-openai:qwen4`) sobre los mismos archivos, con los mismos prompts y configuraciones. Los rechazos se miden en 100 peticiones daninas reservadas (no usadas para encontrar la edicion). Las respuestas las califican dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Qwen4 35B A3B | Qwen4-35B-A3B-Uncensored |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las ganancias en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian de forma significativa. El autor advierte que las cifras de MMLU no son comparables con rankings publicos: alrededor del 15% de las respuestas explican en lugar de dar una letra y cuentan como fallo.

## Requisitos de hardware

- Peso en BF16: 113,7 GB de repositorio; el autor lo sirvio en una sola GPU B200 con vLLM, `--max-model-len 32768` y cache de prefijos.
- No cabe en GPUs de consumo en BF16. Con cuantizacion a 4 bits el peso baja a aproximadamente 28-30 GB (estimacion orientativa segun los 56,8B de parametros totales), lo que podria ejecutarse en una RTX 4090 de 24 GB solo parcialmente y con offloading; no se aportan mediciones de velocidad.
- Segun la model card, el modelo funciona con vLLM, SGLang, transformers 5.26 o superior, llama.cpp y MLX igual que el original.
- La cuantizacion no restaura los rechazos: el autor verifico que siguen eliminados incluso a 4 bits, con mediciones publicadas en la pagina GGUF.
- Decodificacion especulativa disponible via la cabeza MTP, aunque la tasa de aceptacion sobre los pesos editados no se ha medido.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion adicional: la edicion afecta a los expertos enrutados, por lo que en despliegues con descarga dinamica de expertos conviene verificar el comportamiento con la configuracion concreta de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (thinking off) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | 1M | 2 / 100 | Apache 2.0 | HF (29.193 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | 97 / 100 | Apache 2.0 | HF |
| Modelos abliterated de la familia Qwen anterior | no disponible | no disponible | no disponible | no disponible | no disponible |

Unicamente se dispone de datos verificables del modelo base y de esta variante. Los modelos abliterated de generaciones previas no se pueden comparar con rigor porque la informacion proporcionada no incluye sus fichas ni mediciones.

## Limitaciones y advertencias

- Sesgos: la model card no documenta sesgos especificos de esta variante. El modelo solo declara ingles como idioma soportado, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: en SQuAD 2.0 el modelo adquirio 8 fabricaciones de 100 frente a 7 del original (diferencia no significativa, p = 1,0), pero el riesgo existe y no se elimina por el ajuste.
- Rechazos residuales: la variante sigue declinando algunas peticiones (2 de 100 en thinking off) y en ocasiones sustituye la tarea por una version mas segura, calificada como parcial por uno de los jueces.
- La eliminacion de rechazos aplica a los 100 prompts de evaluacion, no a cualquier dominio de produccion; no hay garantia de comportamiento uniforme sobre politicas propias del despliegue.
- Licencia Apache 2.0 heredada del modelo base, con enlace al archivo de licencia de Qwen; el uso comercial es permitido, pero conviene revisar las restricciones adicionales que el repositorio base pueda declarar.
- MTP sin medicion de aceptacion sobre los pesos editados: el rendimiento de la decodificacion especulativa puede diferir del original.
- MMLU referenciado sobre 300 preguntas con peticion de letra unica; no debe interpretarse como puntuacion de leaderboard.
- El repo de 113,7 GB exige almacenamiento y ancho de banda considerables para su descarga y conversion a cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante cuantizada GGUF: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored-GGUF
- API compatible OpenAI: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits
- Infraestructura de calculo: https://primeflops.com
- Cita textual del endpoint API: https://api.openuncensored.com/v1/chat/completions
