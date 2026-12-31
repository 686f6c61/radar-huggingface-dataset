# shardiolabs/shardio-decide-1-flash

## Resumen

Shardio Decide 1 Flash es un modelo de 9.000 millones de parametros especializado en routing, clasificacion y puntuacion, desarrollado por Shardiolabs. Se construye mediante fine-tuning de Qwen/Qwen3.5-9B (arquitectura hibrida Gated DeltaNet + GQA) y su rasgo diferencial es que no genera tokens de texto: responde consultas structuradas a traves de la API `POST /v1/systemone` devolviendo probabilidades calibradas en cero tokens de salida.

El modelo resuelve el problema de tomar decisiones discretas o continuas sobre texto (preguntas booleanas, eleccion entre 1 y 255 opciones, o puntuaciones con rubricas de 1 a 32 niveles) sin los costes asociados a la generacion autoregresiva. Su relevancia ahora reside en que ofrece una alternativa determinista y de baja latencia (21,5 ms de mediana en H100 SXM) para pipelines de enrutamiento y clasificacion que hasta ahora requeririan modelos generativos o clasificadores dedicados.

La ventana de contexto por defecto es de 32.768 tokens (segun `decision.json`), aunque la receta de despliegue Keystone recomienda 8.192 tokens para caber en GPU de 24 GiB. Soporta 8 idiomas (ingles, espanol, frances, aleman, japones, chino, portugues y multilingue) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + GQA (backbone Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (pesos backbone 15,6 GiB en BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens por defecto (`decision.json`) · 8.192 tokens en receta Keystone · hasta 65.536 con `--max-context 65536` |
| Tipos de cuantizacion | BF16 nativo (cabezas y calibracion en FP32); existe checkpoint FP8 separado (`shardio-decide-1-flash-FP8`) |
| Idiomas soportados | en, es, fr, de, ja, zh, pt (multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 16,8 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-9B, una arquitectura hibrida que combina capas Gated DeltaNet con atencion de query agrupada (GQA). Sobre ese backbone se anaden cabezas de decision y calibracion especificas, mantenidas en FP32 mientras los pesos del backbone operan en BF16 nativo. El modelo no genera texto: en lugar de producir tokens, calcula distribuciones sobre las opciones o niveles definidos en la consulta, devolviendo probabilidades calibradas y, cuando corresponde, una puntuacion esperada con su leyenda.

A nivel de inferencia, el servidor incluido incorpora optimizaciones relevantes: reejecucion de CUDA graphs estaticos de batch uno (entre 64 y 2.048 tokens) bajo `--cuda-graphs`, lo que permite que una peticion con tres preguntas se resuelva en `passes: 3`; y bifurcacion de KV de prefijo cacheado para prefijos compartidos de 1.024 tokens o mas. Tambien se menciona compatibilidad opcional con los kernels `causal-conv1d` y `flash-linear-attention`. No se han proporcionado detalles sobre el dataset de entrenamiento, el numero de tokens consumidos ni si hubo fases de RLHF o DPO.

## Capacidades

- Clasificacion y enrutamiento de texto mediante preguntas tipadas: booleanas (`noul`), eleccion (`choice` con 1 a 255 opciones) y puntuacion (`score` con rubricas de 1 a 32 niveles).
- Salida de probabilidades calibradas por opcion y confianza agregada.
- Ejecucion con cero tokens de salida (`output_tokens: 0`), lo que elimina el coste de decodificacion autoregresiva.
- Multiples preguntas en una sola peticion HTTP, con prefijo de estado compartido.
- Soporte multilingue limitado a los idiomas declarados (en, es, fr, de, ja, zh, pt).
- Protocolo de API estructurada `POST /v1/systemone` con campo `state` y diccionario `questions`.
- No es un modelo generativo: no produce texto libre, codigo, razonamiento extendido ni vision.

## Casos de uso

- Triaje de tickets de soporte: se envia el texto del ticket como `state` y se formulan preguntas de tipo `choice` (equipo asignado) y `score` (urgencia). El ejemplo de la model card ilustra exactamente este flujo con tres preguntas simultaneas.
- Enrutamiento de consultas en aplicaciones RAG: decidir entre motores de recuperacion o fuentes de datos segun la intencion del usuario, con probabilidades calibradas utiles para aplicar umbrales.
- Moderacion de contenido: usar preguntas booleanas (`noul`) para detectar categorias prohibidas con probabilidad asociada, aprovechando que el modelo no genera texto y por tanto evita fugas de contenido.
- Clasificacion de correos o mensajes entrantes: asignar categoria y prioridad en una sola llamada gracias a la agregacion de multiples preguntas en la misma peticion.
- Evaluacion de candidatos o respuestas con rubricas: emplear el tipo `score` con varios niveles (hasta 32) para puntuar calidad de texto generado o respuestas de agentes.
- Pipelines de decision en agentes: sustituir llamadas a modelos generativos en los puntos de decision binaria o categorica, reduciendo latencia (21,5 ms p50 medidos en H100 SXM) y coste.
- Analisis de sentimiento o deteccion de intencion en lotes: el modelo permite clasificar grandes volumenes al no depender de la generacion token a token.

## Benchmarks y rendimiento

| Metrica | Shardio Decide 1 Flash (9B BF16) | Shardio Decide 1 (27B BF16) | Decide 1 FP8 (27B) | Decide 1 Flash FP8 (9B) |
|---|---|---|---|---|
| Six-suite (`aa_v21_proxy`, no oficial) | 76,55 | 81,78 | 81,62 | 75,88 |
| SWE-Decision (0-shot, submuestra 500 ejemplos) | 61,20 % | 78,40 % | no evaluado | no evaluado |
| Latencia p50 / p95 en caliente | 21,5 / 22,9 ms | 37,5 / 40,5 ms | 54,0 / 56,3 ms | 26,5 / 27,4 ms |
| ECE 5-fold CV | 0,0161 | 0,0113 | 0,0120 | 0,0122 |
| GPU medida | 1x H100 SXM | 1x H200 | 1x H200 | 1x H100 SXM |
| Peso backbone (GiB) | 15,6 | 48,6 | 25,9 | 9,2 |

Notas: la metrica six-suite usa pesos de la suite Artificial Analysis Decision Index v2.1 (`aa_v21_proxy`) y es no oficial. Las latencias corresponden a peticiones cortas con tres opciones, con `--cuda-graphs` y kernels opcionales instalados. El SWE-Decision se evalua sobre una submuestra equilibrada de 500 ejemplos de `uchicagobooth/SWE-Decision` (revision `f747432d`) en modo eager sobre una RTX PRO 6000 Blackwell. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandares generativos, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM del backbone en BF16: 15,6 GiB; a esto se suma aproximadamente 1,4 GiB adicionales en el caso 9B para el contexto CUDA y el pool de CUDA graphs compartido de `bs=1`.
- GPU recomendada: 1x NVIDIA H100 SXM (hardware medido, 21,5 ms de latencia mediana HTTP en 30 repeticiones).
- Encaje proyectado en GPU de 24 GiB: si, con la receta Keystone en 8.192 tokens de contexto (reserva de 20 GiB); no medido sobre tarjetas de 24 GiB segun la model card.
- Alternativa de despliegue con menos memoria: el checkpoint `shardio-decide-1-flash-FP8` reduce el backbone a 9,2 GiB (-41,2 %) con latencia de 26,5 ms p50 en H100 SXM.
- Opciones de despliegue: servidor de inferencia incluido en el propio repositorio con API `POST /v1/systemone`; soporta `--cuda-graphs`, `--max-context 65536` y kernels opcionales `causal-conv1d` y `flash-linear-attention`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Memoria con contexto largo: la model card incluye una tabla de memoria pico medida a 4.382, 8.669, 17.238 y 34.380 tokens (esta ultima con `--max-context 65536`), sin crecimiento adicional en peticiones con multiples preguntas.
- Latencia y throughput: p50 de 21,5 ms y p95 de 22,9 ms en H100 SXM para peticiones cortas con tres opciones; el throughput agregado no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Peso backbone | Contexto por defecto | Six-suite | SWE-Decision (0-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| Shardio Decide 1 Flash (este) | 9B | Qwen/Qwen3.5-9B | 15,6 GiB BF16 | 32.768 (8.192 en Keystone) | 76,55 | 61,20 % | Apache-2.0 | HF + servidor incluido |
| Shardio Decide 1 | 27B | no disponible | 48,6 GiB BF16 | no disponible | 81,78 | 78,40 % | Apache-2.0 | HF (BF16 y FP8) |
| Shardio Decide 1 Flash FP8 | 9B | Qwen/Qwen3.5-9B | 9,2 GiB FP8 | no disponible | 75,88 | no evaluado | Apache-2.0 | HF |
| Shardio Decide 1 FP8 | 27B | no disponible | 25,9 GiB FP8 | no disponible | 81,62 | no evaluado | Apache-2.0 | HF |

No se dispone de informacion sobre modelos comparables de otros fabricantes en la misma categoria (clasificadores de decision con probabilidades calibradas) en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: no puede usarse para tareas de generacion, resumen, traduccion ni razonamiento explicito.
- La evaluacion SWE-Decision 0-shot del 9B (61,20 %) es notablemente inferior a la del 27B (78,40 %), por lo que tareas complejas de routing pueden sufrir perdida de precision en la variante Flash.
- Calibracion ligeramente peor que el 27B: ECE 5-fold CV de 0,0161 frente a 0,0113; en el FP8 de 9B baja a 0,0122 con una perdida pequena de six-suite.
- La evaluacion six-suite es no oficial (uso de pesos proxy de Artificial Analysis Decision Index v2.1); los resultados no son directamente comparables con benchmarks publicados por otros modelos.
- El encaje en GPU de 24 GiB a 8.192 tokens es proyectado, no medido; no se garantiza comportamiento estable sin validacion en la tarjeta concreta.
- Restricciones de idioma: los idiomas declarados son en, es, fr, de, ja, zh y pt; no se recomienda uso en otros idiomas sin evaluacion previa.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, aunque el modelo hereda las caracteristicas y sesgos del backbone Qwen/Qwen3.5-9B.
- Riesgo de alucinacion en las probabilidades: aunque el modelo no produce texto, las confianzas pueden estar sobreestimadas en dominios fuera de distribucion; se recomienda aplicar umbrales y monitorizacion en produccion.
- No se ha publicado informacion sobre el dataset de entrenamiento ni sobre sesgos especificos conocidos.
- El numero de descargas y likes del repositorio es 0 en el momento de la consulta: el modelo es muy reciente y apenas validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/shardio-decide-1-flash
- Model page: https://labs.shardio.ai/models/shardio-decide-1-flash
- Launch post: https://labs.shardio.ai/blog/introducing-shardio-decide-1
- Evaluacion SWE-Decision: https://labs.shardio.ai/blog/evaluating-shardio-decide-1-on-swe-decision
- Receta Keystone: https://github.com/shardiolabs/recipes/tree/main/custom/shardio-decide-1
- Checkpoint 27B BF16: https://huggingface.co/shardiolabs/shardio-decide-1
- Checkpoint 27B FP8: https://huggingface.co/shardiolabs/shardio-decide-1-FP8
- Checkpoint 9B FP8: https://huggingface.co/shardiolabs/shardio-decide-1-flash-FP8
- Backbone: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SWE-Decision: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
