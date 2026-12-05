# usejul/jul-decision-e5-small

## Resumen

jul-decision-e5-small es un modelo derivado de intfloat/multilingual-e5-small, un encoder BERT de 117,6 millones de parametros, ajustado por el proyecto usejul para resolver decisiones tipadas dentro del framework jul. Su proposito no es la generacion de texto ni el razonamiento abierto, sino clasificar y puntuar pares de texto y pregunta segun tres formatos concretos: Choice (elegir entre opciones), Noul (respuesta si/no) y Score (puntuacion continua). El modelo se distribuye en dos conjuntos de pesos del mismo tamano: en la raiz del repositorio, un codificador de vectores que compara texto y opciones de forma separada; en el subdirectorio `cross/`, un modelo cross-encoder que lee pregunta y texto conjuntamente.

La relevancia del modelo esta en su perfil de despliegue: con 117 millones de parametros y una build ONNX de 8 bits, esta pensado para ejecutarse dentro de una funcion AWS Lambda con una latencia declarada de 4 ms por texto. Esto lo situa en la categoria de clasificadores ligeros para enrutamiento, moderacion y decision binaria en produccion, no en la de modelos conversacionales. La licencia es Apache-2.0 y los idiomas declarados son ingles, frances y multilingue, heredados del modelo base.

El modelo se publico en septiembre de 2026 (creacion el 26 de septiembre, actualizacion el 27) y acumula 122 descargas y 0 likes en Hugging Face, lo que indica una adopcion muy temprana y un ecosistema reducido alrededor del proyecto. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas que ofrece el autor son internas del framework jul.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (derivado de multilingual-e5-small) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX 8-bit (build publicada en `usejul/jul-decision-e5-small-onnx`); otras no disponibles |
| Idiomas soportados | en, fr, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repositorio principal); ONNX (repositorio `-onnx`) |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder BERT multilingue de 117,6 millones de parametros. Sobre esa base, el autor entrena dos cabezas con objetivos distintos. La primera, en la raiz del repositorio, es un modelo de embeddings con los pesos del encoder congelados: texto y opciones se codifican por separado y se comparan en el espacio vectorial, y las entradas se prefijan con `query: `. La segunda, en `cross/`, es un cross-encoder que procesa pregunta y texto de forma conjunta y dispone de una cabeza por tipo de pregunta (Noul, Score y Choice), entrenada con entropia cruzada sobre pares.

El entrenamiento usa como funcion de perdida la propia puntuacion de jul para la parte de vectores, y datos publicos en ingles y frances con licencias de uso comercial: clasificacion, enrutamiento de herramientas, moderacion, parafrasis, inferencia (QNLI), composiciones, fechas y tono. El autor indica que se realizo en una sola GPU. La version `v2.0`, la actual, incorpora los vectores de etapa 2 y el modelo cross; la `v1.0` solo contenia los primeros vectores sin el subdirectorio `cross/`.

## Capacidades

- Clasificacion zero-shot de texto contra un conjunto de etiquetas arbitrario (formato Choice), mediante comparacion de embeddings.
- Decision binaria si/no (formato Noul) con el modelo cross, sin ejemplos etiquetados.
- Puntuacion continua (formato Score) de un texto respecto a una pregunta.
- Deteccion de parafrasis: el autor reporta una mejora de 0,50 a 0,79 con el modelo cross.
- Inferencia textual (QNLI): de 0,55 a 0,70 con el modelo cross.
- Moderacion de contenido: deteccion de publicaciones ofensivas, de 0,725 a 0,80.
- Deteccion de tono emocional: "is the customer angry?" alcanza 0,84-0,99 en mensajes de soporte enfadados y 0,00-0,02 en mensajes calmados.
- Enrutamiento de herramientas y decisiones de clasificacion multiple.
- Soporte multilingue limitado a ingles y frances, con capacidades multilingues heredadas del modelo base.
- No soporta generacion de texto, tool calling generativo, agentes multi-paso, vision ni audio.

## Casos de uso

- Enrutamiento de peticiones en atencion al cliente: el modelo clasifica el mensaje entrante contra un conjunto de categorias (facturacion, incidencias, cancelaciones) usando el formato Choice con embeddings, lo que permite derivar el ticket al equipo adecuado sin un LLM generativo y con 4 ms de latencia por texto en ONNX 8-bit.
- Moderacion de comentarios en tiempo real: con el modelo cross se puntua si un texto es ofensivo; el autor reporta 0,80 en publicaciones ofensivas, suficiente para un primer filtro en un pipeline de moderacion con revision humana posterior.
- Deteccion de tono en soporte: la pregunta "is the customer angry?" sobre el mensaje del cliente discrimina con alta precision (0,84-0,99 en mensajes enfadados, 0,00-0,02 en calmados), lo que permite priorizar la cola de atencion.
- Clasificacion de documentos y correos: zero-shot sobre etiquetas definidas en tiempo de ejecucion, util para bandejas de entrada compartidas o triaje documental sin datos etiquetados iniciales.
- Deteccion de parafrasis y duplicados: con el modelo cross se comparan pares de frases para detectar duplicados en bases de conocimiento o reescrituras en contenidos, con una tasa reportada de 0,79.
- Filtro previo en funciones serverless: al caber en una funcion AWS Lambda con la build ONNX 8-bit, sirve como paso de decision barato antes de invocar un modelo mayor, reduciendo coste por peticion.
- Enrutamiento de herramientas en un agente: el formato Choice permite decidir que herramienta o accion corresponde a una consulta, como paso de clasificacion previo a la ejecucion.

## Benchmarks y rendimiento

El autor publica metricas internas del framework jul, no benchmarks academicos estandar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la informacion disponible.

Jev bench (AG News, Banking77, Emotion; solo Choice, es decir, vectores), ONNX 8-bit, 4 ms por texto:

| Metrica | e5-small | jul-decision-e5-small |
|---|---:|---:|
| Zero-shot | 0,543 | 0,557 |
| `autotune`, cabeza hibrida (1.000 etiquetas) | 0,790 | 0,780 |

Decisiones tipadas de Kev (split de desarrollo `transfer-v9`, preguntas limpias, nunca vistas en entrenamiento), a traves de jul:

| Configuracion | yes/no | Choice | Score | total |
|---|---:|---:|---:|---:|
| Solo vectores | 0,579 | 0,401 | 0,275 | 0,460 |
| Con el modelo cross | 0,726 | 0,401 | 0,500 | 0,524 |

Mejoras del modelo cross reportadas por el autor: parafrasis de 0,50 a 0,79, inferencia (QNLI) de 0,55 a 0,70, publicaciones ofensivas de 0,725 a 0,80.

## Requisitos de hardware

- VRAM estimada: con 117,6 millones de parametros, la inferencia en FP32 requiere aproximadamente 0,5 GB de pesos; en ONNX 8-bit baja a unos 0,12-0,15 GB, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo esta disenado para CPU en Lambda, por lo que una RTX 4090 o una T4 son mas que suficientes. En entornos cloud, A100 o H100 no aportan ventaja practica para este tamano.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida; tambien en CPU.
- Opciones de despliegue: transformers (safetensors), ONNX Runtime (build oficial 8-bit), integracion nativa con el CLI de jul (`jul models add ... --backend onnx`), y despliegue en AWS Lambda.
- Latencia y throughput: el autor reporta 4 ms por texto en ONNX 8-bit para el bench Jev; no se han publicado cifras de throughput agregado ni de latencia en otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jul-decision-e5-small | 117,6 M | no disponible | Clasificacion zero-shot, si/no, score | Apache-2.0 | Hugging Face (122 descargas) |
| intfloat/multilingual-e5-small | 117,6 M | no disponible | Embeddings multilingues | MIT | Hugging Face (modelo base ampliamente usado) |
| Otros clasificadores zero-shot ligeros (p. ej. variantes de DeBERTa o MiniLM) | 20-200 M | no disponible | Clasificacion zero-shot | variable | Hugging Face |

La comparacion directa con el modelo base es la mas informativa: jul-decision-e5-small mejora ligeramente en zero-shot (0,557 frente a 0,543) y empeora en `autotune` con cabeza hibrida (0,780 frente a 0,790), segun los datos del autor. La ventaja diferencial no es la precision bruta sino la incorporacion del modelo cross para decisiones si/no y score, donde los vectores solos rinden claramente peor (0,460 frente a 0,524 en el total).

## Limitaciones y advertencias

- Punto debil declarado: no es bueno en urgencia, en quejas duras pero educadas (las lee como ofensivas), en frases con las mismas palabras en otro orden y en preguntas de conocimiento.
- El rendimiento zero-shot es solo un punto de partida; el autor recomienda ajustar con pocas etiquetas por tarea.
- El formato Choice no mejora con el modelo cross en los datos publicados (0,401 en ambos casos), por lo que la mejora se concentra en si/no y score.
- Idiomas limitados a ingles y frances; el tag multilingue hereda las capacidades del modelo base, pero el ajuste se realizo sobre datos en esos dos idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de clasificaciones erroneas en dominios alejados de los datos de entrenamiento (clasificacion, moderacion, parafrasis, fechas, tono).
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al entrenarse con datos publicos de moderacion y tono, puede heredar sesgos de esas fuentes.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es MIT y el autor no detalla restricciones adicionales sobre los datasets de entrenamiento.
- Ecosistema muy pequeno (0 likes, 122 descargas) y dependencia del framework jul para aprovechar el flujo completo de dos modelos; el uso fuera de jul requiere integrar manualmente el codificador y el cross-encoder.
- No es un modelo generativo: no debe usarse para tareas de generacion, resumen o conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/usejul/jul-decision-e5-small
- Build ONNX 8-bit: https://huggingface.co/usejul/jul-decision-e5-small-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio del framework jul: https://github.com/usejul/jul
