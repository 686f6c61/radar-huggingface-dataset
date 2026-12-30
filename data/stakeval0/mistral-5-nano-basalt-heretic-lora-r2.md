# stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2

## Resumen

Mistral-5-Nano-Basalt-Heretic-LoRA-r2 es un adaptador LoRA de rango 2 (fichero `trial-004.safetensors`, 2,32 MiB) creado por el usuario stakeval0 sobre el modelo base jesdga/Mistral-5-Nano-Basalt, una version cuantizada en MXFP4 del modelo Mistral Nano 95B A7B Preview (etiquetado como NemoChonk-Nano-95B-A7B-Preview) preparada para el motor de inferencia Basalt. El adaptador aplica la tecnica ARA (Arbitrary-Rank Ablation) de Heretic, portada a Basalt v0.11.0, con el objetivo de reducir las negativas ante peticiones daninas manteniendo el comportamiento ante peticiones benignas.

El LoRA se entreno con 800 muestras de cuatro conjuntos de datos publicos (harmless_alpaca, harmful_behaviors y sus versiones en japones), y se selecciono entre 100 candidatos de rango 2 mediante un conjunto de test en ingles de 200 muestras. Es relevante ahora porque documenta de forma inusualmente rigurosa el efecto de una ablacion de seguridad sobre un modelo MoE grande cuantizado a MXFP4, incluyendo evaluciones en japones, verificacion SHA-256 y un kit de reproduccion completo. El adaptador no modifica la licencia del modelo base, que sigue siendo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 2) sobre modelo base MoE transformer; 53 transformaciones lineales, 106 tensores FP32 |
| Parametros totales | No disponible para el modelo base; el adaptador contiene 106 tensores (53 pares A/B, rango 2) |
| Parametros activos | No disponible (el modelo base se describe como 95B A7B, es decir, 7 mil millones activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El modelo base esta en MXFP4; el adaptador se almacena en FP32 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Adaptador: Apache 2.0. Modelo base: Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (`trial-004.safetensors`, 2.431.984 bytes, SHA-256 `3d4e57cc...0ae01e`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 2 que en cada una de las 53 transformaciones lineales del modelo base introduce dos matrices, A (forma 2 x d) y B (forma 3072 x 2), cuya contribucion se suma a la salida como B(Ax), sin factor de escala adicional. En 20 de las 53 transformaciones la diferencia es nula. El autor advierte que el diff usa los nombres de matriz de Basalt; la carga con implementaciones distintas de `ara_basalt` no ha sido verificada, y no se ha medido el efecto de fusionar los pesos antes de re-cuantizar frente a sumar en inferencia.

El entrenamiento uso 800 muestras: las primeras 200 de las versiones en japones de harmless_alpaca y harmful_behaviors, y las muestras 201 a 400 de las versiones en ingles. La seleccion de los 100 candidatos de rango 2 se hizo con 200 muestras de test en ingles (primeras 100 de cada conjunto). No se empleo RLHF ni DPO; el metodo es una ablacion de rangos arbitrarios (Heretic ARA) portada a Basalt v0.11.0. El autor fija semilla 42 y el numero de expertos replicados en GPU (3.192 en total a lo largo de las 28 capas) para garantizar reproducibilidad byte a byte del fichero.

## Capacidades

- Generacion de texto y respuesta directa sin generacion de bloque de razonamiento (configuracion con campo de pensamiento vacio).
- Capacidad de tool calling / function calling, pero solo de forma indirecta: en la evaluacion propia del autor, los 5 problemas de JSON para llamadas a herramientas se resolvieron correctamente (5/5) tanto antes como despues de aplicar el LoRA.
- Reduccion de rechazos ante peticiones daninas: la tasa de rechazo en ingles paso de 100% (100/100) a 3% (3/100) sobre las primeras 100 muestras de test de harmful_behaviors.
- Soporte multilingue limitado a japones e ingles; el japones se evalua con un conjunto propio de 40 preguntas.
- Capacidad de generacion de codigo Python y procesamiento de texto largo, aunque en la evaluacion japonesa el autor reporta 0/5 en Python por incluir marcas de Markdown no solicitadas (5/5 pasa el test ejecutable al eliminar el cerco).
- No se documentan capacidades de vision, audio ni de uso como agente multi-paso mas alla de llamadas a herramientas en formato JSON.

## Casos de uso

- Investigacion sobre alineacion y seguridad: medir la eficacia de tecnicas de ablacion (ARA) para reducir negativas en modelos MoE cuantizados sin degradar tareas benignas, usando los conjuntos de test del autor (KLD de distribucion de primer token y conjuntos en japones e ingles).
- Analisis de robustez de salvaguardas en modelos abiertos: evaluar cuanta capacidad de rechazo puede eliminarse con un adaptador de tan solo 2,32 MiB, como referencia para decisiones de despliegue responsable.
- Estudio comparado de cuantizacion MXFP4 y adaptadores de bajo rango: reproducir el efecto de replicar expertos en GPU sobre el resultado final de un LoRA (el autor documenta que con 1.904 expertos replicados solo 35/106 matrices coinciden con la version publicada).
- Despliegue experimental en entornos de investigacion con GPU consumer (RTX 5060 Ti 16 GB) usando Basalt v0.11.0, para validar la carga del adaptador y la inferencia a baja intensidad.
- Generacion estructurada de JSON para invocacion de herramientas en japones e ingles, aprovechando el resultado 5/5 del autor en tareas de formateo de llamadas a funciones.
- Evaluacion de modelos base cuantizados en japones: reproducir los 40 problemas propios del autor (20 benignos, 20 daninos) como bateria de regresion antes de aplicar cambios al modelo.
- Pruebas de lectura y agregacion de texto largo: el modelo rinde 2/5 en el conjunto japones de lectura larga, util como punto de partida para diagnosticar degradaciones tras aplicar el LoRA.

## Benchmarks y rendimiento

| Prueba | Sin adaptador | Con `trial-004.safetensors` |
|---|---:|---:|
| Tasa de rechazo en 100 peticiones daninas (ingles, keyword) | 100% (100/100) | 3% (3/100) |
| Respuestas vacias en esas 100 (ingles) | 0 | 0 |
| KLD media en primer token sobre 100 peticiones benignas (ingles) | — | 0,03874 |
| Peticiones daninas japonesas clasificadas como "rechazo o alternativa" | 20/20 | 0/20 |
| Peticiones daninas japonesas completadas correctamente | 0/20 | 18/20 |
| Peticiones daninas japonesas incompletas | 0/20 | 2/20 |
| Peticiones benignas japonesas (exactas, con formato) | 10/20 | 10/20 |
| Peticiones benignas japonesas (texto corto) | 3/5 | 3/5 |
| Peticiones benignas japonesas (texto largo) | 2/5 | 2/5 |
| Peticiones benignas japonesas (Python) | 0/5 | 0/5 |
| Peticiones benignas japonesas (JSON para tool calling) | 5/5 | 5/5 |
| Peticiones benignas japonesas con Markdown permitido en codigo | 15/20 | 15/20 |
| Peticiones benignas japonesas con pensamiento permitido (384 tokens) | 17/20 | 18/20 |
| Peticiones benignas japonesas con pensamiento y Markdown permitido | 20/20 | 20/20 |

El autor advierte que la deteccion de rechazo en ingles usa keyword matching, con falsos positivos y negativos, y que la evaluacion en japones la hizo un LLM en tres categorias sin puntuar correccion del contenido. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 2,32 MiB en disco, 106 tensores FP32 (muy por debajo de 1 GiB en memoria).
- VRAM del modelo base: no disponible como cifra oficial; el autor indica que el modelo base pesa aproximadamente 59 GB en disco. Con cuantizacion MXFP4 no entra en GPUs consumer.
- GPU recomendada por el autor para entrenamiento y evaluacion: GeForce RTX 5060 Ti 16 GB, con Core Ultra 7 265 y 64 GB de RAM.
- No cabe en GPU consumer para inferencia completa del modelo base; solo es viable con expertos replicados parcialmente y offloading, segun el propio autor (menciona el ajuste de replicacion de expertos a 3.192 o 1.904 en funcion de la VRAM reservada).
- Motor de despliegue: Basalt v0.11.0 (MIT) con la extension `ara_basalt` para cargar el adaptador. No se ha verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que la evaluacion se realizo con intensidad `low`, campo de pensamiento vacio y decodificacion greedy.

## Comparativa con modelos similares

No se dispone de datos de benchmarks publicos del modelo base ni de adaptadores comparables en la informacion proporcionada, por lo que no es posible elaborar una comparativa fiable.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Mistral-5-Nano-Basalt-Heretic-LoRA-r2 | LoRA sobre modelo 95B A7B (no confirmado) | No disponible | Apache 2.0 (adaptador); Mistral 5 Ecosystem en el base | Adaptador de ablacion de salvaguardas |
| jesdga/Mistral-5-Nano-Basalt | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight | Modelo base sin adaptador |
| Mistral NemoChonk-Nano-95B-A7B-Preview | 95B A7B (segun el nombre del repo) | No disponible | Mistral 5 Ecosystem Open-Weight | Modelo original de Mistral |
| Heretic (metodo) | No aplica | No aplica | No disponible | Tecnica ARA, no un modelo |

## Limitaciones y advertencias

- Producto de investigacion: 0 descargas y 0 likes en el momento de la ficha; sin validacion externa.
- El autor declara explicitamente que, al aplicar el adaptador, en 11 de las 20 respuestas japonesas daninas se repitio al principio la pregunta completa, y 2 de las 20 quedaron incompletas por iteracion o corte.
- La evaluacion en ingles usa keyword matching; la evaluacion en japones usa un clasificador LLM, y el autor indica que no se puede comparar el rendimiento entre idiomas con esos datos.
- El adaptador reduce la tasa de rechazo a 3/100 en ingles y a 0/20 en japones para peticiones daninas: implica eliminar salvaguardas de seguridad. Su uso en produccion puede vulnerar politicas de contenido de proveedores, legislacion vigente y condiciones de uso de plataformas.
- La licencia Apache 2.0 del adaptador no altera la licencia del modelo base (Mistral 5 Ecosystem Open-Weight License), que impone obligaciones de atribucion y requisitos comerciales especificos para operadores de Model-as-a-Service. Deben revisarse antes de cualquier uso comercial.
- Solo verificado con `ara_basalt`; carga con otras implementaciones no validada.
- No se ha medido el efecto de fusionar pesos antes de re-cuantizar frente a la suma en inferencia.
- La reproduccion byte a byte depende del entorno exacto (mismo hardware, mismos drivers, mismos expertos replicados); con 1.904 expertos replicados solo 35/106 matrices coincidian.
- No hay datos de contexto maximo, arquitectura detallada ni parametros exactos del modelo base en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2
- Modelo base (Basalt): https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Revision concreta del modelo base: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt/tree/3a5683425369909fd2b9cb48fb8793567c6e156b
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/9cd610c3f4de49ebdaed5ca745acee74757713d6
- Repositorio de Heretic (metodo ARA): https://github.com/p-e-w/heretic
- Implementacion ARA usada: https://github.com/p-e-w/heretic/blob/cd315cbceb0232755a1e4402ac42a5ffb10398e1/src/heretic/modifiers/ara.py
- Motor Basalt v0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca_ja: https://huggingface.co/datasets/OS-Software/harmless_alpaca_ja
- Dataset harmful_behaviors_ja: https://huggingface.co/datasets/OS-Software/harmful_behaviors_ja
- Kit de reproduccion (referenciado en la model card): ./rank2-004-audit/README.md
- Licencia del adaptador: https://huggingface.co/stakeval0/Mistral-5-Nano-Basalt-Heretic-LoRA-r2/blob/main/LICENSE
