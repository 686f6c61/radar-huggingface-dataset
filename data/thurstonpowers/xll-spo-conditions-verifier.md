# thurstonpowers/xll-spo-conditions-verifier

## Resumen

XLL SPO conditions verifier es un clasificador binario de texto desarrollado por el usuario thurstonpowers, afinado a partir del modelo base convaiinnovations/laya. Su funcion es decidir si una afirmacion legal en formato sujeto-predicado-objeto (SPO) debe enrutarse a un extractor estructurado de condiciones, sin validar la afirmacion ni generar el JSON de condiciones. Es, por tanto, un componente de enrutamiento dentro de un pipeline mayor de procesamiento legal.

El modelo cuenta con aproximadamente 421 millones de parametros y esta especializado en un unico dominio: la deteccion de condiciones y excepciones con alcance (scoped exceptions) en texto legal, con especial atencion al derecho de Connecticut. Se entreno sobre 12.723 aristas legales durante dos epocas y utiliza una logica de decision basada en el margen entre los logits de las dos clases, con un umbral calibrado de -16,5693.

Su relevancia reside en que demuestra un enfoque de enrutamiento de alta exhaustividad (high-recall) para reducir llamadas costosas a extractores, con metricas publicadas frente a un modelo comercial (Jev 1.13 via OpenRouter) y una evaluacion honesta de sus limitaciones. No obstante, es un modelo experimental con cero descargas, sin licencia declarada y sin validacion independiente bloqueada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (transformer; detalles internos no disponibles) |
| Parametros totales | 421.293.830 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (limite de secuencia completo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Laya, cargada mediante el SDK nativo (`laya.train.load_checkpoint`). Se trata de un clasificador de dos clases (`false`, `true`) que opera sobre la representacion de una arista legal y una pregunta guardada (`needs_structure` en `questions.json`). La entrada es la cadena `input_json` original, preservando espacios en blanco, offsets y la arista de foco. La decision no se toma por argmax ni por probabilidad por defecto, sino por el margen entre logits en orden `[false, true]` comparado con un umbral calibrado de -16,569334030151367, almacenado en `router-complete.json`.

El entrenamiento parte de la revision base `7b928d828b7b0e022f929d9bd2e44165aa270148` y del dataset `thurstonpowers/xll-spo-conditions-dataset` (revision `0c17c385ffbca897792727cf8b46438daab1f0a3`). Se realizaron dos epocas sobre 12.723 aristas de Connecticut, reservando 675 aristas de entrenamiento por familia legal para calibracion. De 398 actualizaciones intentadas, 392 se aplicaron y seis se omitieron por desbordamiento en FP16. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion binaria de enrutamiento: decide si una arista SPO debe ir al extractor de condiciones estructuradas.
- Deteccion de excepciones con alcance (scoped exceptions) incluso sin disparador local, gracias al umbral de alta exhaustividad.
- Preservacion de offsets y espacios en blanco del texto fuente para mantener trazabilidad.
- Manejo de secuencias de hasta 8.192 tokens; las entradas que excedan el limite o fallen la clasificacion deben enviarse a revision manual.
- No valida la veracidad de la afirmacion ni genera JSON de condiciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Enrutamiento previo a extraccion legal: el modelo filtra aristas SPO para decidir cuales requieren pasar por un extractor de condiciones estructuradas, reduciendo llamadas costosas. En validacion evito el 4,36% de llamadas al extractor con una exhaustividad del 98,41%.
- Revision de contratos y clausulas: en un pipeline de analisis contractual, el clasificador identifica afirmaciones que contienen condiciones o excepciones con alcance y las deriva al modulo de extraccion, manteniendo las demas como texto libre.
- Control de calidad en conjuntos legales anotados: se puede usar para marcar aristas que probablemente contienen condiciones no capturadas en la anotacion estructurada, priorizando la revision humana.
- Filtrado en sistemas de recuperacion aumentada (RAG) legal: antes de invocar un extractor o un LLM generador, el clasificador descarta aristas sin condiciones, ahorrando latencia y coste.
- Monitorizacion de flujos documentales: integrado en un servicio de ingestion, clasifica aristas entrantes y enruta las que superan el umbral al extractor, enviando las de longitud excesiva o fallo a una cola de revision.
- Evaluacion comparativa de enrutadores: sirve como referencia reproducible para comparar estrategias de enrutamiento (umbral por margen de logits frente a modelos comerciales) en dominios legales acotados.
- Investigacion sobre calibracion de umbrales: el modelo y sus artefactos (`router-complete.json`, `comparison.json`) permiten estudiar el compromiso entre exhaustividad y ahorro de llamadas en clasificacion de alta exhaustividad.

## Benchmarks y rendimiento

Resultados de entrenamiento y evaluacion publicados en la model card:

| Split | Aristas positivas enrutadas | Exhaustividad | Aristas omitidas |
|---|---:|---:|---:|
| Calibracion | 550 / 552 | 99,64% | 27 / 675 |
| Validacion de desarrollo | 993 / 1.009 | 98,41% | 53 / 1.216 |

Comparativa frente a stock Jev 1.13 (via OpenRouter System One), con umbrales calibrados al tercer score positivo mas bajo de calibracion:

| Modelo | Umbral | Exhaustividad en validacion | Positivos perdidos | Negativos omitidos correctamente | Llamadas al extractor evitadas | ROC AUC |
|---|---:|---:|---:|---:|---:|---:|
| Laya afinado | -16,5693 margen de logit | 98,41% | 16 | 37 | 53 / 1.216 | 0,9139 |
| Stock Jev 1.13 | 0,13 score `noul` | 99,41% | 6 | 18 | 24 / 1.216 | 0,9077 |

A presupuesto igual de 53 omisiones, Laya perdio 16 positivos frente a una expectativa de 17,38 para Jev. La diferencia de ROC AUC (Laya menos Jev) fue +0,0061, con intervalo de confianza al 95% por bootstrap pareado de -0,0175 a +0,0311 (10.000 remuestreos, semilla 102301). Excluyendo la familia legal dominante (372 aristas), las AUC fueron 0,9061 y 0,8992. En umbrales neutros (margen de Laya >= 0, score de Jev >= 0,5), la exactitud fue 89,39% frente a 85,53% y la exhaustividad 94,75% frente a 86,12%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 421 millones de parametros, en FP16 rondaria 0,85 GB de pesos mas overhead de activaciones y contexto (8.192 tokens), por lo que cabria holgadamente en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna (RTX 3060 8 GB en adelante) seria suficiente, y para lotes grandes se usarian A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas de VRAM.
- Opciones de despliegue: el autor indica cargar el repositorio raiz con el SDK nativo de Laya (`laya.train.load_checkpoint`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exhaustividad (validacion) | ROC AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| XLL SPO conditions verifier | 421 M | 8.192 tokens | 98,41% (umbral calibrado) | 0,9139 | no disponible | Hugging Face (0 descargas) |
| Stock Jev 1.13 | no disponible | no disponible | 99,41% (umbral calibrado) | 0,9077 | no disponible | Via OpenRouter (System One) |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte explicitamente de que la evaluacion no es un test independiente bloqueado; el rendimiento en otras jurisdicciones y en umbrales logicos raros no esta establecido.
- El umbral calibrado (-16,5693) esta ajustado a un dominio concreto (Connecticut); usar argmax o un corte de probabilidad por defecto dara resultados distintos.
- La comparativa con Jev es retrospectiva y no constituye un umbral de despliegue; una sola familia legal aporto 372 aristas de validacion, lo que sesga la estimacion.
- Riesgo de alucinacion no aplica como generacion de texto, pero si hay riesgo de clasificacion erronea: 16 positivos perdidos en validacion con el umbral calibrado.
- Las entradas de mas de 8.192 tokens o que fallen la clasificacion deben enviarse a revision, no truncarse ni omitirse.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido.
- Los idiomas soportados no estan documentados.
- El modelo tiene cero descargas y cero likes, sin evidencia de uso en produccion por terceros.
- No valida la veracidad de las afirmaciones ni genera JSON de condiciones; su alcance es exclusivamente el enrutamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thurstonpowers/xll-spo-conditions-verifier
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-spo-conditions-dataset
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Modelo comparado (Jev 1.13): https://huggingface.co/typesafe/jev-1.13-20260917
