# Rumiii/Qwen3.5-9B-Guard

## Resumen

Qwen3.5-9B-Guard es un ajuste fino del modelo Qwen3.5-9B desarrollado por el usuario Rumiii, orientado especificamente a la seleccion de funciones (function calling) con capacidad de abstenerse cuando ninguna herramienta disponible puede satisfacer la peticion del usuario. El modelo resuelve un problema concreto en el despliegue de agentes: la llamada forzada a funciones inadecuadas, la invencion de argumentos o la ejecucion de herramientas cuando la respuesta honesta es que ninguna aplica. Para ello devuelve una lista JSON de llamadas cuando alguna funcion encaja, o exactamente `[]` cuando ninguna lo hace.

El modelo parte de la arquitectura Qwen3.5-9B, con aproximadamente 9.650 millones de parametros (9,653 mil millones segun safetensors) y licencia Apache-2.0, la misma que el modelo base. Se ha entrenado con 10.755 ejemplos que combinan casos negativos (peticiones sin herramienta valida) y positivos (peticiones con funcion y argumentos verificados), lo que equilibra la tendencia a llamar siempre frente a la de no llamar nunca.

Es relevante ahora porque los pipelines de agentes basados en tool calling necesitan modelos que sepan reconocer sus propios limites operativos. Un modelo de 9B con comportamiento de abtencion explicito permite construir orquestadores mas robustos sin depender de modelos mucho mayores, y su compatibilidad con vLLM y endpoints OpenAI facilita la integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino supervisado |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa `--max-model-len 8192`) |
| Tipos de cuantizacion | no disponible (repo en safetensors; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3.5-9B, un transformer denso de aproximadamente 9.650 millones de parametros. No se trata de una arquitectura MoE ni de un modelo hibrido; la model card no detalla innovaciones arquitectonicas propias del ajuste, sino que se centra en el protocolo de entrenamiento y de inferencia. El entrenamiento se realizo con las etiquetas think desactivadas (`enable_thinking=False`), de modo que el modelo responde directamente sin fase de razonamiento explicito.

El conjunto de entrenamiento consta de 10.755 ejemplos: 7.500 del dataset MadeAgents/xlam-irrelevance-7.5k (casos negativos, peticiones que ninguna funcion listada puede resolver, con objetivo `[]`), 3.000 muestras del Salesforce/xlam-function-calling-60k (casos positivos con funcion y argumentos verificados) y 255 ejemplos sinteticos de conversacion general y saludos. La combinacion de negativos y positivos es deliberada: los negativos ensenan a devolver `[]` cuando procede, mientras que los positivos evitan que el modelo se sesgue hacia listas vacias cuando si existe una funcion adecuada. El protocolo de prompt situa las funciones en el system prompt como JSON y espera una lista JSON como respuesta; no se emplea el formato nativo de tokens de tool calling del modelo base.

## Capacidades

- Seleccion de funciones entre una lista proporcionada en el system prompt, devolviendo una lista JSON con nombre y argumentos.
- Deteccion de irrelevancia: devuelve exactamente `[]` cuando ninguna funcion listada puede satisfacer la peticion o cuando no se listan funciones.
- Deteccion de relevancia: genera llamadas correctas con argumentos correctos cuando existe una funcion adecuada.
- Conversacion general sin herramientas: responde de forma conversacional a saludos y charla casual.
- Soporte de tool calling y function calling mediante protocolo JSON en el system prompt.
- Capacidad multimodal heredada del modelo base (etiqueta image-text-to-text), aunque la model card no documenta su uso en este ajuste.
- No se documenta soporte de agentes multi-paso ni de bucles multi-turno de herramientas; el autor indica explicitamente que no se ha evaluado para esos casos.
- Capacidades multilingues: el entrenamiento se realizo principalmente en ingles; no se documentan otras lenguas.

## Casos de uso

- Orquestacion de agentes con abtencion: el modelo decide si alguna herramienta del catalogo resuelve la peticion y devuelve `[]` cuando no procede, lo que permite al orquestador derivar a un fallback, pedir aclaracion o responder directamente sin ejecutar llamadas erroneas.
- Enrutamiento de peticiones en asistentes: dado un conjunto de funciones disponibles, clasificar la intencion del usuario y emitir la llamada correspondiente con argumentos validados antes de ejecutar cualquier accion con efectos secundarios.
- Atencion al cliente automatizada: gestionar consultas en las que el agente dispone de herramientas limitadas (consultar pedido, cambiar direccion, abrir incidencia) y debe abstenerse cuando la peticion queda fuera del catalogo, evitando respuestas inventadas.
- Integracion en pipelines de CI/CD: como paso de validacion de tool calling, comprobar que las peticiones de usuario se mapean a funciones existentes y que los argumentos cumplen el esquema, rechazando llamadas invalidas antes de llegar a sistemas productivos.
- Sistemas de retrieval aumentado con acciones: decidir si la consulta requiere invocar una busqueda externa o una API de datos, o si puede responderse con el contexto disponible, reduciendo llamadas innecesarias.
- Evaluacion y test de catalogos de herramientas: usar el modelo como juez para detectar definiciones de funciones ambiguas o solapadas, comprobando en que casos devuelve `[]` o selecciona una funcion distinta de la esperada.
- Prototipado rapido de asistentes conversacionales: desplegar un endpoint compatible con OpenAI mediante vLLM para experimentar con flujos de tool calling sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19-20 GB para los pesos (9.653 millones de parametros a 2 bytes por parametro), mas overhead de activaciones y cache KV.
- En cuantizacion de 8 bits: en torno a 10-11 GB; en 4 bits: en torno a 5-6 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S o RTX 4090 (24 GB, justa para bf16 con contexto moderado).
- Cabe en GPU de consumo en cuantizaciones de 8 o 4 bits (RTX 3090, 4090, 4080); en bf16 completo requiere 24 GB o mas.
- Despliegue: transformers (ejemplo oficial del autor), vLLM con `--max-model-len 8192` y `--default-chat-template-kwargs '{"enable_thinking": false}'`, y servidor compatible con OpenAI. No se documentan instrucciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumiii/Qwen3.5-9B-Guard | 9,65 B | no disponible | Function calling con abtencion (`[]`) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65 B | no disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| MadeAgents xLAM (familia) | variable | no disponible | Function calling | variable segun variante | Hugging Face |

La comparativa con alternativas especificas de la misma categoria (modelos de 9B especializados en tool calling con abtencion) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El protocolo de prompt es obligatorio: las funciones deben ir en el system prompt como JSON y la respuesta es una lista JSON; no se usa el formato nativo de tokens de tool calling del modelo base.
- No se ha evaluado para bucles de agente multi-paso ni para uso multi-turno de herramientas; su ambito es la seleccion de funciones para una unica peticion.
- Las herramientas de entrenamiento son mayoritariamente APIs sinteticas de estilo xLAM en ingles; es necesario probar el modelo con las definiciones de herramientas propias antes de confiar en el.
- Riesgo de alucinacion en nombres de funciones o argumentos si las definiciones del catalogo son ambiguas; el autor recomienda validar y sanear las llamadas devueltas antes de ejecutar cualquier accion con efectos secundarios.
- Idiomas: entrenado principalmente en ingles; el rendimiento en castellano u otras lenguas no esta documentado.
- Licencia Apache-2.0 para el modelo, pero los datasets de entrenamiento (xLAM) tienen licencia CC-BY-4.0; conviene revisar las condiciones de atribucion si se redistribuye el modelo o se usa comercialmente a gran escala.
- Modelo con muy pocas descargas (79) y sin likes en el momento de la consulta; no hay evidencia comunitaria de robustez en produccion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3.5-9B-Guard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de casos negativos: https://huggingface.co/datasets/MadeAgents/xlam-irrelevance-7.5k
- Dataset de function calling: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Paper xLAM (arxiv:2406.18518): https://arxiv.org/abs/2406.18518
- Paper adicional referenciado (arxiv:2410.04587): https://arxiv.org/abs/2410.04587
