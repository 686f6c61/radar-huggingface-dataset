# vpalmisano/nemotron-decision-webgpu

## Resumen

Nemotron 3.5 Decision 8B · WebGPU es una version cuantizada del modelo NVIDIA Nemotron 3.5 Decision 8B (BF16) preparada por el usuario vpalmisano para ejecutarse directamente en el navegador mediante WebGPU. El modelo original, desarrollado por NVIDIA, no genera texto libre: responde preguntas estructuradas sobre un contexto (denominado *state*) devolviendo probabilidades, con tres tipos de consulta soportados: `noul` (si/no), `choice` (elegir entre opciones nombradas) y `score` (elegir un punto de una escala ordenada). Cada pregunta se resuelve en un unico forward pass leyendo los logits en un token de mascara, restringidos a los tokens de etiqueta de esa pregunta.

El repositorio publica tres variantes cuantizadas en formato binario propio para WebGPU: q4 (int4, 4,2 GiB), q3 (int3/int4 con GPTQ, 3,5 GiB) y q8 (int8, 7,9 GiB), junto con el exportador TypeScript que las consume. La relevancia practica radica en que permite clasificacion y toma de decisiones estructuradas sin salida del navegador ni servidor: los datos del usuario nunca abandonan el cliente, lo que encaja en escenarios de privacidad estricta. Con 8B parametros en el modelo base, el contexto y la arquitectura de este derivado son los del checkpoint original de NVIDIA, que no se detallan en la model card disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Ministral3 bidireccional con YaRN RoPE y lectura en token de mascara (heredada del checkpoint base) |
| Parametros totales | 8B (denominacion del modelo base NVIDIA-Nemotron-3.5-Decision-8B-BF16) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int4 (grupo 32), int3 MLP + int4 GPTQ atencion, int8 (grupo 32); escalas f16 |
| Idiomas soportados | Ingles y multilingue |
| Licencia | openmdw-1.1 |
| Formato de pesos | Formato binario propio para WebGPU (`manifest.json`, `embed-NN.bin`, `layer-NN.bin`, `head.bin`, `tokenizer.json`); no compatible con `transformers` |

Variantes publicadas:

| Carpeta | Pesos lineales | Embeddings | Tamano | Fidelidad frente a BF16 |
|---|---|---|---|---|
| `nemotron-8b-q4/` | int4, grupo 32 | int4 | 4,2 GiB | respuestas seguras dentro de 0,003; casos limite pueden variar hasta ~0,3 |
| `nemotron-8b-q3/` | int3 MLP (gate/up, down), int4 atencion (GPTQ) | int4 | 3,5 GiB | media \|Δp\| 0,041 (q4: 0,034); preguntas ambiguas pueden cambiar de respuesta |
| `nemotron-8b-q8/` | int8, grupo 32 | int8 | 7,9 GiB | todas las probabilidades dentro de 0,013 respecto a BF16 |

## Arquitectura y entrenamiento

El derivado mantiene la arquitectura del checkpoint base: un backbone Ministral3 bidireccional con RoPE extendido mediante YaRN, y un mecanismo de decision que lee los logits en una posicion de token de mascara restringida al conjunto de tokens de etiqueta de cada pregunta. En lugar de decodificar texto, el modelo evalua unicamente los tokens candidatos de la pregunta, lo que reduce el coste a un unico forward pass por consulta. El exportador elimina la cabeza completa de 131k tokens y conserva solo las filas de `lm_head` correspondientes a los tokens de etiqueta (en f32) junto con la RMSNorm final.

El proceso de cuantizacion es simetrico por grupo de 32 canales de entrada, con escalas en f16 y codigos en complemento a dos empaquetados en `u32` (8 por palabra en int4, 4 en int8; int3 usa 3 palabras por grupo de 32). Las escalas se eligen mediante una busqueda que minimiza el error de reconstruccion. La variante q3 aplica GPTQ a todas las proyecciones de las capas del decodificador (QKV, salida, gate/up y down), compensando el error de redondeo de cada columna en las restantes con estadisticas de entrada recogidas sobre unos 22k tokens de prompts de decision integrados en varias areas y idiomas; las peticiones de evaluacion no forman parte del conjunto de calibracion. El layout concatena las proyecciones Q/K/V en una sola matriz y entrelaza por filas gate y up para fusionar SwiGLU en el matmul. Los pesos proceden de la cuantizacion del checkpoint BF16 de NVIDIA; no hay informacion sobre datos de entrenamiento adicionales en esta variante.

## Capacidades

- Clasificacion estructurada mediante preguntas de tipo `noul` (si/no), `choice` (seleccion entre opciones nombradas) y `score` (escala ordenada).
- Salida probabilistica en lugar de texto generado, con lectura de logits en token de mascara restringida a las etiquetas de la pregunta.
- Evaluacion de preguntas multiples en una misma llamada (`model.decide` devuelve un objeto `answers` con todas las respuestas).
- Soporte de contexto estructurado arbitrario (el campo `state` admite objetos como tickets o registros).
- Capacidades multilingues segun los metadatos (ingles y multilingue).
- Ejecucion local en el navegador con WebGPU (Chrome, Edge, Safari recientes; tambien Deno).
- Persistencia de pesos en Cache Storage mediante el parametro `cacheName`.
- No dispone de generacion de texto libre, tool calling, agentes ni otras capacidades conversacionales en la informacion disponible.

## Casos de uso

- Triaje de tickets de soporte en el navegador: con `state` conteniendo el texto del ticket y preguntas `choice` sobre equipo responsable y `noul` sobre urgencia, el modelo devuelve la asignacion y la probabilidad de urgencia aproximadamente en un forward pass local, sin enviar datos del usuario al servidor.
- Clasificacion de documentos sensibles en clientes: al ejecutarse en la GPU local y no abandonar el navegador, es adecuado para documentacion clinica, legal o financiera cuyas politicas impiden enviar contenido a APIs externas.
- Filtrado y moderacion en formularios web: preguntas `noul` sobre si un contenido incumple politicas y `score` para asignar severidad en una escala, con probabilidades calibradas para aplicar umbrales configurables.
- Enrutado de peticiones en aplicaciones web multilingues: ante una consulta del usuario en varios idiomas, responde con `choice` sobre el departamento o flujo adecuado; el modelo declara soporte multilingue.
- Evaluacion de formularios o encuestas de forma offline: el usuario completa un cuestionario en el navegador y el modelo calcula probabilidades de respuestas `score` sin conexion permanente.
- Sistemas de recomendacion con pocos recursos: con la variante q3 (3,5 GiB) puede ejecutarse en GPU integradas o equipos de 8 GB, permitiendo clasificacion local en portatiles y moviles compatibles con WebGPU.
- Validacion de coherencia en pipelines editoriales: preguntas `noul` y `score` sobre criterios de calidad de textos pueden integrarse en un editor web para marcar articulos que requieren revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye medidas de fidelidad de la cuantizacion y de la implementacion WebGPU:

| Prueba | Resultado |
|---|---|
| Kernels WebGPU frente a referencia PyTorch (checkpoint aleatorio) | error relativo ~4e-6 en todos los layouts de atencion y lecturas por lotes |
| 8B q4 frente a referencia PyTorch des-cuantizada | diferencia < 0,025 de probabilidad |
| 8B q4 frente a BF16 | respuestas seguras dentro de 0,003; casos limite hasta ~0,3; 2 preguntas limite cambian la respuesta principal |
| 8B q8 frente a BF16 | todas las probabilidades dentro de 0,013 |
| 8B q3 frente a referencia PyTorch des-cuantizada | sin diferencia medible |
| 8B q3 frente a BF16 (86 respuestas) | media \|Δp\| 0,041 (q4: 0,034); peor respuesta 0,43 (q4: 0,28); 6 preguntas cambian respuesta (q4: 2), todas ambiguas |

## Requisitos de hardware

- Memoria GPU estimada: aproximadamente 4,5 GiB en uso para q4 y 8 GiB para q8, segun la model card; entornos con WebGPU que puedan asignar buffers de varios cientos de MiB como minimo.
- Variante recomendada para iniciar: `nemotron-8b-q4` (4,2 GiB en disco); `nemotron-8b-q3` para mantenerse por debajo de 3,5 GiB de memoria (GPU integradas, moviles, equipos de 8 GB); `nemotron-8b-q8` cuando importen los casos limite.
- GPU compatibles: cualquier GPU con soporte WebGPU; no se detallan modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Navegadores: Chrome, Edge o Safari recientes con WebGPU; Deno tambien funciona.
- No cabe en GPU de consumo sin WebGPU ni mediante el runtime habitual: los archivos no son cargables con `transformers`; para PyTorch, vLLM o SGLang debe usarse el checkpoint original de NVIDIA.
- Opciones de despliegue: libreria TypeScript `@vpalmisano/nemotron-decision-webgpu` (construida desde el repositorio de GitHub), ejecutada en navegador o Deno; no se documenta compatibilidad con llama.cpp, Ollama, TGI ni vLLM para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vpalmisano/nemotron-decision-webgpu | 8B | int4/int3/int8 | no disponible | Navegador (WebGPU) | openmdw-1.1 | Hugging Face + GitHub |
| nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B | BF16 | no disponible | PyTorch, vLLM, SGLang | openmdw-1.1 | Hugging Face |
| Otros modelos comparables de clasificacion en navegador | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La alternativa natural es el checkpoint BF16 original de NVIDIA, que ofrece mayor fidelidad numerica y soporte de runtimes de servidor, mientras que este derivado intercambia algo de precision por ejecucion local en navegador y menor huella de memoria (3,5 a 7,9 GiB frente al tamano BF16 de 8B parametros).

## Limitaciones y advertencias

- Solo responde a preguntas estructuradas con etiquetas predefinidas: no es un modelo generativo ni conversacional.
- La cuantizacion introduce error: en q3, la media \|Δp\| es 0,041 y las preguntas ambiguas pueden cambiar de respuesta; en q4, los casos limite pueden moverse hasta ~0,3 de probabilidad.
- Las limitaciones, sesgos, seguridad y privacidad del modelo original se aplican igualmente a estos pesos, segun indica la model card.
- El formato binario es especifico de WebGPU y no puede cargarse con `transformers`; el ecosistema de herramientas habitual no es aplicable.
- Depende de un navegador con WebGPU y de una GPU con capacidad suficiente para asignar buffers de varios cientos de MiB.
- No hay datos publicados sobre contexto maximo, sesgos medidos ni benchmarks estandar en la informacion disponible.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; la model card enlaza a `LICENSE` sin detallar restricciones.
- El modelo es un derivado de terceros no oficial de NVIDIA; no se indica soporte, garantia ni mantenimiento por parte de NVIDIA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vpalmisano/nemotron-decision-webgpu
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio GitHub con libreria TypeScript y exportador: https://github.com/vpalmisano/nemotron-decision-webgpu
- Documentacion del formato de pesos: https://github.com/vpalmisano/nemotron-decision-webgpu/blob/main/docs/FORMAT.md
