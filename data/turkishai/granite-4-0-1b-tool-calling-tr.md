# turkishai/granite-4.0-1b-tool-calling-tr

## Resumen

`turkishai/granite-4.0-1b-tool-calling-tr` es un espejo (mirror) en Hugging Face de `enescobann/granite-4.0-1b-tool-calling-tr`, un ajuste fino del modelo Granite 4.0 de 1B de IBM orientado al uso de herramientas (tool calling) en turco. El repositorio lo publica la organizacion Turkish AI, que no ha entrenado el modelo: se limita a redistribuir los mismos pesos del modelo original con una model card traducida y documentacion de prueba en turco. El modelo base esta etiquetado como `granitemoehybrid`, lo que indica la arquitectura hibrida MoE/mamba-transformer de la familia Granite 4.0.

El modelo resuelve un problema concreto: la generacion fiable de llamadas a funciones en turco, un idioma con menor cobertura en modelos pequenos. El ajuste se ha realizado sobre el dataset `bilalabic/turkish-tool-calling`, orientado a esquemas de herramientas en turco. Con 1.631.750.144 parametros totales segun los metadatos del Hub y un repo de 3,3 GB en safetensors, esta pensado para despliegue ligero en CPU o GPU consumer.

Su relevancia ahora es doble: por un lado, demuestra que la familia Granite 4.0 de IBM (licencia Apache 2.0) permite ajustes especificos de dominio en modelos de 1B; por otro, la model card documenta un caso de prueba concreto (busqueda de sala de reunion con campos obligatorios dia y hora) en el que el modelo pide aclaracion cuando falta un campo en lugar de inventarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (hibrida MoE / transformer, segun tag `granitemoehybrid`) |
| Parametros totales | 1.631.750.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni cuantizaciones precomputadas) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria: transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de un ajuste previo: la cadena es Granite 4.0 1B original -> `enescobann/granite-4.0-1b-tool-calling-tr` -> este espejo. La etiqueta `granitemoehybrid` del Hub corresponde a la arquitectura hibrida de Granite 4.0, que combina capas MoE con capas del tipo mamba/transformer; los metadatos no desglosan el reparto de parametros activos por token ni la configuracion exacta de expertos.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset (mas alla del identificador `bilalabic/turkish-tool-calling`), ni sobre el uso de RLHF o DPO. Tampoco se documenta el metodo de ajuste (SFT, LoRA, etc.). La model card del espejo indica explicitamente que los pesos son identicos a los del modelo original y que Turkish AI no ha entrenado el modelo, por lo que cualquier detalle de entrenamiento debe consultarse en el repositorio fuente.

La model card si documenta una innovacion de uso relevante para tool calling: en su prueba con el esquema `oda_ara(gun, saat)` (ambos campos obligatorios), el modelo propone la llamada cuando recibe dia y hora, y cuando solo recibe el dia pide aclaracion sobre la hora en lugar de inventarla. Esa prueba se ejecuto en CPU, con el modo de pensamiento desactivado en la plantilla de chat, sin muestreo y con un limite de 96 tokens nuevos, inspeccionando la llamada solo como texto sin ejecutar ninguna herramienta.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Tool calling / function calling en turco: el foco principal del ajuste y el objeto del dataset de entrenamiento.
- Gestion de argumentos obligatorios en esquemas de herramientas, con peticion de aclaracion cuando falta un campo (segun el caso documentado de dia/hora).
- Modo de pensamiento (thinking) disponible en la plantilla de chat; la prueba publicada se realizo con dicho modo desactivado.
- Razonamiento multietapa limitado por el tamano de 1B y por la ausencia de datos de benchmark.
- Capacidades de agente: no documentadas especificamente; solo se demuestra tool calling de un paso.
- Multilingue: solo turco e ingles declarados.
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede generar llamadas a funciones para consultar pedidos, reservas o incidencias a partir de peticiones en lenguaje natural. Su tamano de 1B permite desplegarlo como componente de clasificacion/extraccion dentro de un pipeline mayor.
- Reserva de salas y recursos: el caso documentado en la model card (`oda_ara(gun, saat)`) es directamente aplicable a sistemas de reserva que necesitan validar campos obligatorios antes de llamar al backend, pidiendo aclaracion al usuario cuando falta la hora.
- Integracion en asistentes de calendario: generacion de llamadas a APIs de agenda en turco, con deteccion de parametros ausentes, adecuada para entornos de baja latencia en CPU.
- Enrutamiento de intenciones en chatbots: uso del modelo para decidir que herramienta invocar en aplicaciones de mensajeria turca, como agentes de soporte de operadores o e-commerce locales.
- Generacion de codigo de llamada a funciones para prototipado: el modelo puede servir como ejemplo de referencia para desarrolladores que construyan sus propios ajustes de tool calling con Granite 4.0.
- Evaluacion y comparacion de tool calling en turco: el repo incluye enlaces a `AhmetCannn/turkish-tool-calling-eval`, util como banco de pruebas para medir la calidad de peticiones de aclaracion en solicitudes con fecha u hora incompletas.
- Experimentacion en investigacion: como linea base ligera Apache 2.0 para estudiar el comportamiento de modelos MoE hibridos en tareas de function calling en idiomas de menor cobertura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un caso cualitativo de prueba en CPU (dos peticiones con el esquema `oda_ara(gun, saat)`, limite de 96 tokens nuevos, sin muestreo): el modelo propuso la llamada con ambos campos y pidio aclaracion cuando faltaba la hora. El autor advierte explicitamente de que esta prueba pequena no indica una tasa general de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 3,3 GB solo de pesos (coherente con el tamano del repo de 3,3 GB) mas memoria de activaciones y KV cache. En cuantizacion de 8 bits, del orden de 1,6-1,8 GB; en 4 bits, del orden de 1 GB (estimaciones basadas en parametros, no publicadas por el autor).
- GPU recomendadas: compatible con GPUs consumer con 4 GB o mas de VRAM en FP16 (RTX 3060, 4060, 4070, 4090); en cuantizacion cabe en portatiles con 2-4 GB. Para despliegues de servidor, A100 o H100 son mas que suficientes dado el tamano.
- Cabe en consumer GPU: si. El autor documento ejecucion en CPU, por lo que tambien es viable en entornos sin GPU.
- Opciones de despliegue: transformers (libreria declarada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF; el soporte en esas herramientas dependeria de la compatibilidad con la arquitectura GraniteMoEHybrid del ecosistema.
- Latencia y throughput: no disponibles. La unica referencia es la prueba en CPU con limite de 96 tokens nuevos, sin tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `turkishai/granite-4.0-1b-tool-calling-tr` | 1.631.750.144 | no disponible | Apache 2.0 | Espejo de `enescobann/granite-4.0-1b-tool-calling-tr`; foco en tool calling en turco |
| `enescobann/granite-4.0-1b-tool-calling-tr` | no disponible (se asume identico) | no disponible | Apache 2.0 (según fuente) | Modelo original; prohibido como fuente de datos pero referenciado como base |
| Granite 4.0 1B (original) | del orden de 1B (no disponible en detalle) | no disponible | Apache 2.0 | Modelo generalista de IBM sin ajuste especifico de tool calling en turco |

No hay datos de rendimiento comparativo publicados en la informacion disponible para establecer diferencias cuantitativas frente a estos modelos ni frente a alternativas multilingues de tool calling de tamano similar.

## Limitaciones y advertencias

- Riesgo de alucinacion de argumentos: el autor senala que la prueba demuestra que el modelo puede pedir aclaracion, pero una prueba unica no garantiza que evite inventar valores en todos los casos.
- Sesgos conocidos: no disponibles. No se documenta ningun analisis de sesgos ni de toxicidad.
- Cobertura de idiomas: solo turco e ingles declarados; el rendimiento en otros idiomas no esta verificado.
- Contexto: la longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar usos de contexto largo.
- Limitacion de la prueba publicada: se ejecuto en CPU, con thinking desactivado, sin muestreo, con un tope de 96 tokens nuevos que puede truncar respuestas, e inspeccionando la llamada solo como texto sin ejecutar herramientas.
- Restricciones de licencia: el repo es Apache 2.0, pero el modelo base podria tener obligaciones de atribucion. La model card no detalla terminos adicionales; conviene revisar el repositorio fuente y LICENSE antes de uso comercial.
- Origen del redistribuidor: Turkish AI no entrena el modelo, solo lo espeja; los avisos y limitaciones del repositorio original prevalecen.
- El dataset de eval sugerido (`AhmetCannn/turkish-tool-calling-eval`) tiene sus propios terminos de uso que deben respetarse.
- No hay pesos cuantizados publicados; cualquier despliegue en llama.cpp, Ollama o similares requiere conversion propia y validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/granite-4.0-1b-tool-calling-tr
- Modelo original: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr
- Revision concreta del original: https://huggingface.co/enescobann/granite-4.0-1b-tool-calling-tr/tree/58d2dbb2a41e70ecaf64726c795027190fbc662c
- Licencia (Apache 2.0): https://huggingface.co/turkishai/granite-4.0-1b-tool-calling-tr/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/bilalabic/turkish-tool-calling
- Dataset de evaluacion sugerido: https://huggingface.co/datasets/AhmetCannn/turkish-tool-calling-eval
- Tarjeta en navegador: https://turkishai-blog.static.hf.space/kartlar/granite-4-0-1b-tool-calling-tr.html
- Articulo relacionado: https://turkishai-blog.static.hf.space/posts/arac-cagirma-testi.html
- Listado de tarjetas: https://turkishai-blog.static.hf.space/modeller.html
