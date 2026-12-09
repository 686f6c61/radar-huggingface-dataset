# ya9919/sharp-4b-head-50k

## Resumen

YN-4b-head-50k (publicado originalmente como `ya9919/sharp-4b-head-50k`) es un checkpoint de investigacion desarrollado por el autor `ya9919` en el marco del proyecto S²-MAS, un entorno de simulacion multiagente a escala social orientado al estudio de decisiones financieras de hogares. El modelo no es un modelo de lenguaje generativo al uso: se trata de una cabeza de decision escalar (decision head) entrenada sobre un backbone Qwen3.5-4B-Base congelado, cuyo unico proposito es puntuar opciones candidatas en preguntas de eleccion financiera.

El checkpoint forma parte de una comparativa de presupuesto fijo dentro del paper S²-MAS, que agrupa doce sistemas en seis rutas de modelado de decisiones. Esta variante concreta representa la ruta "modelo de lenguaje mas cabeza de decision aprendida", con 50.000 filas de entrenamiento distintas procedentes de la particion de decision-QA y una seleccion de checkpoint en 100.000 exposiciones acumuladas. Su relevancia es metodologica: aísla el aprendizaje en la cabeza mientras el backbone permanece intacto, lo que permite medir cuanto rendimiento aporta exclusivamente la cabeza frente a una adaptacion LoRA equivalente.

El modelo solo maneja ingles, se distribuye bajo una licencia de investigacion controlada no comercial y su repo no contiene los pesos del backbone, que deben obtenerse por separado. No es un modelo apto para generacion de texto libre ni para uso en produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base congelado) mas cabeza de decision escalar compartida |
| Parametros totales | 4B en el backbone (congelado); parametros de la cabeza no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia reportada en BF16 backbone + FP32 scoring) |
| Idiomas soportados | en (ingles) |
| Licencia | s2-mas-controlled-research-v1.2 (uso cientifico no comercial, sin redistribucion) |
| Formato de pesos | `head.pt` (PyTorch); backbone en formato oficial Qwen, obtenido por separado |

## Arquitectura y entrenamiento

El modelo sigue la ruta "language model + learned decision head". El backbone oficial Qwen3.5-4B-Base permanece completamente congelado durante el entrenamiento; solo se entrena una cabeza escalar compartida que puntua candidatos codificados de forma independiente. La inferencia puntua el estado del hogar, la pregunta y el menu completo de candidatos, y selecciona la opcion con mayor puntuacion. El metodo de entrenamiento es `head_only`, con 50.000 filas distintas de la particion de entrenamiento de decision-QA.

El proceso de seleccion de checkpoint se realizo sobre un conjunto de desarrollo fijo de 20.000 ejemplos, eligiendo el punto de 100.000 exposiciones acumuladas dentro de una ejecucion terminal de 250.000. La particion de desarrollo completa (412.873 ejemplos) se reserva para comparar los dos metodos de adaptacion Qwen4B de 200k. El aprendizaje de decisiones utiliza datos de encuestas reales, y el motor GENESE/MAS subyacente permanece privado. La precision de inferencia reportada es BF16 para el backbone y FP32 para el scoring de candidatos.

## Capacidades

- Clasificacion de eleccion multiple en el dominio financiero de hogares: dado un estado del hogar, una pregunta y un menu de candidatos, devuelve la opcion puntuada mas alta.
- Puntuacion de candidatos codificados de forma independiente mediante cabeza escalar compartida.
- Respuesta a preguntas de tipo si/no y de seleccion entre opciones discretas sobre productos financieros (tarjetas de credito, cuentas de deposito, cuentas de valores, depositos a plazo).
- Manejo de versiones de pregunta: el conjunto de test comun incluye 119 versiones de pregunta distintas.
- No soporta generacion de texto libre, tool calling, function calling, razonamiento multi-paso, agentes ni multimodalidad.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion en simulacion de decisiones financieras: el checkpoint se integra en el motor S²-MAS para dotar a agentes sinteticos de hogar de una politica de decision de presupuesto fijo, permitiendo estudiar como afectan las decisiones de consumo y ahorro a nivel agregado.
- Linea base en comparativas de metodos de adaptacion: sirve como referencia congelada frente a variantes LoRA, SFT de siguiente token y clasificacion de esquema dinamico, aislando la contribucion de la cabeza de decision.
- Evaluacion de preguntas de encuesta financiera: permite reproducir respuestas a items de cuestionarios tipo consumo y banca sobre estados de hogar sinteticos, util para validar pipelines de datos antes de desplegar modelos mayores.
- Estudio de sensibilidad al presupuesto de entrenamiento: al existir variantes con 50k, 100k y 200k exposiciones, permite analizar la curva de rendimiento frente al coste de anotacion.
- Auditoria de sesgo en decisiones de credito y ahorro: al puntuar opciones sobre estados de hogar, se puede medir si la cabeza reproduce sesgos presentes en los datos de encuesta reales.
- Prototipado de interfaces de decision asistida: en entornos de investigacion controlada, el modelo puede servir para probar la viabilidad de un scoring ligero de opciones financieras antes de invertir en modelos generativos mayores.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test comun retenido: 240.458 registros de QA, 119 versiones de pregunta y 8.275 grupos de hogar/encuestado. La precision pondera cada registro por igual y las decisiones invalidas cuentan como incorrectas; el F1 macro por pregunta promedia sobre todas las clases candidatas definidas de cada version y pondera las 119 versiones por igual.

| Checkpoint / referencia | Accuracy (%) | F1 macro por pregunta (%) | Decisiones invalidas |
|---|---:|---:|---:|
| Este checkpoint (head-only, 50k) | 67,3369 | 31,0166 | 0 |
| Qwen4B LoRA + head, mismas 50k QA | 73,7289 | 36,6225 | 0 |

La comparativa muestra que la adaptacion LoRA del backbone supera a la cabeza congelada en unos 6,4 puntos de accuracy y 5,6 puntos de F1 macro con el mismo numero de ejemplos unicos.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone de 4B en BF16 requiere aproximadamente 8 GB solo para pesos; con activaciones y scoring FP32 de candidatos conviene reservar 12-16 GB.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes del conjunto de test completo; RTX 4090 o RTX 3090 suficientes para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4090, RTX 4080 Super, RTX 3090) para el backbone en BF16; en 8 GB requeriria cuantizacion del backbone, no documentada.
- Opciones de despliegue: el paquete incluye `qwen_decision.py` como interfaz de scoring; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy test comun | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YN-4b-head-50k (este) | 4B backbone congelado + cabeza | no disponible | 67,34 % | S²-MAS controlled research v1.2 | Hugging Face |
| Qwen4B LoRA + head, 50k | 4B backbone adaptado + cabeza | no disponible | 73,73 % | no disponible | Referencia del paper S²-MAS |
| Variantes nativas Laya (5 fixed-budget) | no disponible | no disponible | no disponible | no disponible | Paper S²-MAS |
| Qwen3.5-4B-Base (backbone sin adaptar) | 4B | no disponible | no disponible | licencia Qwen | Hugging Face |

La comparativa directa solo es posible dentro del ecosistema S²-MAS; no hay datos publicados que permitan contrastar con modelos de decision financiera externos.

## Limitaciones y advertencias

- El modelo no genera texto: solo puntua candidatos. Cualquier uso que espere salida en lenguaje natural fallara.
- Sesgos potenciales derivados de los datos de encuesta reales utilizados para el aprendizaje de decisiones; no se documenta una evaluacion de sesgo por subgrupos.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de calibracion: la cabeza puede puntuar alto opciones incorrectas cuando el estado del hogar cae fuera de la distribucion de entrenamiento.
- Cobertura limitada al ingles y al dominio de finanzas de hogares; no se reportan resultados en otros idiomas ni dominios.
- Licencia restrictiva: uso cientifico no comercial, sin redistribucion. El uso comercial esta prohibido por los terminos de la licencia v1.2.
- El repo no incluye el backbone ni el tokenizer: es necesario descargar Qwen3.5-4B-Base por separado y respetar su licencia.
- El motor GENESE/MAS es privado, lo que limita la reproducibilidad completa del pipeline de evaluacion.
- El checkpoint se selecciono sobre 20.000 ejemplos de desarrollo; el rendimiento en produccion puede diferir del reportado en test.
- No hay informacion sobre cuantizacion, por lo que el despliegue en hardware limitado no esta soportado oficialmente.

## Enlaces

- Hugging Face: https://huggingface.co/ya9919/sharp-4b-head-50k
- Repositorio GitHub del proyecto: https://github.com/KataDavidXD/s2-mas
- Paper S²-MAS: https://github.com/KataDavidXD/s2-mas/blob/main/paper/S2_MAS_Paper.pdf
- Licencia: https://huggingface.co/ya9919/YN-4b-head-50k/blob/main/LICENSE
- Ejemplos QA en JSON: https://huggingface.co/ya9919/sharp-4b-head-50k/qa_examples.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
