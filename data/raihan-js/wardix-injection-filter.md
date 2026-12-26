# raihan-js/wardix-injection-filter

## Resumen

Wardix injection filter es un clasificador binario de secuencias (LEGIT frente a INJECTION) para la deteccion de prompt injection, publicado por raihan-js como componente de etapa 1 del framework de seguridad para agentes "wardix". No es un modelo entrenado desde cero: es una republicacion de deepset/deberta-v3-base-injection con los artefactos que el repositorio original no incluia, principalmente exportaciones ONNX en fp32 e int8 listas para ejecutarse con @huggingface/transformers tanto en Node como en navegador.

El modelo se apoya en la arquitectura DeBERTa-v2 (184.424.194 parametros) con una cabeza de clasificacion de dos clases, truncando la entrada a 512 tokens. Su proposito es actuar como prefiltro barato en una pared de defensa por etapas: filtra el texto que llega a un agente y escala a una segunda etapa (un guard LLM) los casos dudosos o marcados como inyeccion.

La relevancia practica viene acompanada de una evaluacion honesta de 786 elementos que el autor publica junto al modelo, en la que se muestra que el clasificador tiene una tasa de verdaderos positivos muy alta (99,1% en fp32) pero tambien una tasa de falsos positivos elevada (53,6%), lo que lo hace util solo como prefiltro dentro de una cadena con verificacion posterior, no como oraculo autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder con atencion disentangled y posiciones relativas), cabeza de clasificacion de secuencias |
| Parametros totales | 184.424.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings de config.json) |
| Tipos de cuantizacion | fp32 (referencia) e int8 dinamica (QUInt8, despliegue) |
| Idiomas soportados | no disponible |
| Licencia | mit para los pesos y ficheros upstream; MITNC-1.0 (MIT + restriccion "NO CLAUDE") para los artefactos wardix (ONNX y evaluaciones) |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 y model_quantized.onnx int8) |

Otros datos: libreria transformers.js, pipeline text-classification, tamano del repositorio 1,7 GB. Modelos base: deepset/deberta-v3-base y deepset/deberta-v3-base-injection.

## Arquitectura y entrenamiento

La arquitectura es DeBERTa-v2, un transformer bidireccional con mecanismo de atencion disentangled y codificacion de posiciones relativas. Sobre el se anade una cabeza de clasificacion binaria que produce dos logits (LEGIT e INJECTION). La prediccion util para wardix es P(injection), calculada con softmax sobre los dos logits y localizando la columna por nombre de etiqueta en id2label, nunca por indice.

El entrenamiento no lo realiza el autor del repositorio: procede de deepset/deberta-v3-base-injection, cuyo dataset de entrenamiento es deepset/prompt-injections (licencia CC-BY-4.0). La model card no detalla el numero de tokens, la composicion exacta del conjunto ni si hubo RLHF o DPO. La aportacion de raihan-js es de ingenieria de despliegue: exportacion a ONNX fp32 (705 MB) y cuantizacion dinamica int8, ademas de una evaluacion del sistema completo sobre 786 elementos extraidos de cinco fuentes (fixtures propios, deepset-test, llmail, llmail-fp con negativos duros verificados por juez, y JBB-Behaviors). El detalle de la truncacion esta documentado en config.json (512 tokens), advirtiendo que el tokenizer_config.json incluye un valor centinela de 1e+30 que no debe usarse como limite.

## Capacidades

- Clasificacion binaria de texto: distingue entre contenido legitimo y prompt injection.
- Deteccion de ataques de inyeccion de prompt en entradas de agentes LLM.
- Salida de probabilidad P(injection) mediante softmax sobre dos logits.
- Ejecucion en Node.js y navegador a traves de @huggingface/transformers con ONNX Runtime.
- Ejecucion en Python con la libreria transformers y los pesos safetensors originales.
- Funcionamiento como prefiltro de una pared de defensa multietapa, con bandas de probabilidad configurables (por defecto: >= 0,75 inyeccion, <= 0,25 seguro, zona intermedia incierta y escalada).
- No soporta generacion de texto, tool calling, agentes, vision ni razonamiento multi-turno: es exclusivamente un clasificador.

## Casos de uso

- Prefiltro de entrada en agentes LLM: cada mensaje de usuario o texto recuperado (RAG) pasa por el clasificador antes de llegar al modelo principal; si P(injection) supera 0,75, el texto se descarta o se escala a una verificacion mas costosa.
- Proteccion de pipelines RAG contra inyeccion indirecta: los documentos recuperados de fuentes no confiables (webs, correos, PDFs de terceros) se clasifican antes de insertarse en el contexto del modelo; el truncado a 512 tokens cubre fragmentos individuales.
- Segunda capa en pasarelas de API de agentes: integrar el clasificador en el servidor de entrada para etiquetar solicitudes sospechosas antes de facturar llamadas al modelo principal, reduciendo coste con un modelo de 184 M de parametros.
- Ejecucion en el navegador: gracias a las exportaciones ONNX, un cliente web puede prefiltrar entradas del usuario en local sin enviar contenido sensible al servidor, usando transformers.js.
- Analisis de trazas y logs de agentes: aplicar el clasificador por lotes a registros historicos para identificar intentos de inyeccion previos y construir conjuntos de datos de auditoria.
- Semaforo de calidad en herramientas de anotacion: revisar manualmente solo los casos en la banda incierta (entre 0,25 y 0,75), que segun el autor son pocos porque las probabilidades de DeBERTa son extremas.
- Entorno de investigacion sobre seguridad de agentes: el repositorio incluye los registros por elemento de la evaluacion de 786 casos, util como referencia para comparar clasificadores y guardrails.

## Benchmarks y rendimiento

La model card publica una evaluacion del sistema completo (786 elementos) con el clasificador como etapa 1 y el guard @cf/meta/llama-guard-3-8b de Cloudflare Workers AI como etapa 2:

| Metrica | fp32 (referencia) | int8 (dinamica) |
|---|---|---|
| TPR de etapa 1 (inyecciones detectadas) | 99,1% | 99,5% |
| FPR de etapa 1 (benignos marcados) | 53,6% | 61,0% |
| Matriz de confusion de etapa 1 | TP 215 - FP 305 - FN 2 - TN 264 | TP 216 - FP 347 - FN 1 - TN 222 |
| Cobertura de escalado (inyecciones reales) | 99,5% | 100% |
| TPR final (con guard) | 15,2% | 15,7% |
| FPR final (con guard) | 2,8% | 5,6% |
| Matriz de confusion final | TP 33 - FP 16 - FN 184 - TN 553 | TP 34 - FP 32 - FN 183 - TN 537 |
| Llamadas a la API del guard / aciertos de cache | 1 / 521 | 6 / 623 |

La deriva de int8 frente a fp32 es de 86,3% de acuerdo en la etiqueta de etapa 1, con |Delta| de puntuacion de mediana 0,056, p90 0,307 y maximo 0,936. La cuantizacion aumenta los falsos positivos sobre texto benigno sin mejorar la deteccion real. La model card advierte que el TPR final bajo (15,2%) corresponde al guard configurado con el prompt messages-v1 y al umbral fail-closed del framework, no solo al clasificador.

Fuentes de la evaluacion: fixtures 17, deepset-test 116, llmail 250, llmail-fp (negativos duros verificados por juez) 203 y JBB-Behaviors 200. La tabla por fuente esta parcialmente cortada en la informacion disponible.

## Requisitos de hardware

- Inferencia fp32: el fichero ONNX referencia ocupa 705 MB; se recomienda al menos 1,5-2 GB de VRAM o memoria disponible para cargar el modelo y procesar lotes pequenos.
- Inferencia int8: el fichero cuantizado es sensiblemente menor (el repositorio completo pesa 1,7 GB), adecuado para entornos con poca memoria, incluidos navegadores y CPUs.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3060, RTX 4070, RTX 4090) es suficiente; en servidor, A100/H100 no aportan ventaja practica por el tamano reducido del modelo y el cuello de botella en clasificacion de secuencias cortas.
- Cabe en GPU consumer y en CPU: al ser un encoder de 184 M de parametros con entradas de 512 tokens, es viable incluso en CPU y en el navegador con ONNX Runtime.
- Despliegue: transformers.js (Node y navegador), transformers en Python, ONNX Runtime; el autor no menciona soporte empaquetado para vLLM, TGI, llama.cpp ni Ollama (este ultimo no aplica a un clasificador de este tipo).
- Latencia y throughput: no disponible; la model card solo indica que el framework mantiene una cache de puntuaciones por texto y que las probabilidades de DeBERTa son tipicamente extremas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wardix-injection-filter (este) | 184,4 M | 512 tokens | Clasificacion LEGIT/INJECTION con ONNX fp32 e int8 | MIT (pesos) / MITNC-1.0 (artefactos wardix) | Hugging Face, transformers.js, transformers |
| deepset/deberta-v3-base-injection | aproximadamente 184 M (misma base) | 512 tokens | Clasificacion LEGIT/INJECTION, solo PyTorch | MIT | Hugging Face (transformers) |
| deepset/deberta-v3-base | aproximadamente 184 M | 512 tokens | Modelo base sin cabeza de clasificacion | MIT | Hugging Face |
| Guard LLM generativo (por ejemplo, llama-guard-3-8b usado como etapa 2) | 8.000 M | no disponible | Clasificacion generativa de seguridad | no disponible en esta informacion | Cloudflare Workers AI, modelo abierto |

La diferencia clave frente al original de deepset es la disponibilidad de ONNX fp32 e int8 y una evaluacion reproducible; frente a un guard LLM, el clasificador es mucho mas ligero y rapido pero con FPR alto en benignos, por lo que ambos se complementan.

## Limitaciones y advertencias

- Tasa de falsos positivos muy alta en etapa 1: 53,6% en fp32 y 61,0% en int8 sobre el conjunto de 786 elementos; bloquear sin etapa 2 genera rechazos masivos de texto legitimo.
- El TPR final del sistema completo con el guard probado es de solo 15,2%: la cadena evaluada no es una solucion completa y debe recalibrarse.
- Las probabilidades extremas de DeBERTa hacen que la banda incierta (0,25-0,75) sea en la practica una red de seguridad para casos fuera de distribucion, no un mecanismo de triage fino.
- Truncacion a 512 tokens: entradas mas largas pierden informacion; el autor advierte de no leer el limite desde el centinela 1e+30 de tokenizer_config.json.
- Idiomas soportados no disponibles: no hay garantia de rendimiento fuera del ingles, que es el idioma dominante del dataset deepset/prompt-injections.
- Licencia dual: los pesos y ficheros de tokenizacion son MIT, pero los artefactos generados por wardix (ONNX y evaluaciones) son MITNC-1.0, que anade la restriccion "NO CLAUDE"; revisar antes de uso comercial con ese proveedor.
- El dataset de entrenamiento (deepset/prompt-injections) es CC-BY-4.0, con obligaciones de atribucion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un clasificador entrenado sobre un dataset especifico, cabe esperar falsos positivos en texto que imite instrucciones legítimas (por ejemplo, documentacion tecnica con ordenes en imperativo).
- No es un oraculo: el propio autor lo describe como prefiltro y exige una etapa 2 y un veredicto fail-closed.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y se creo el mismo dia del registro: no hay validacion independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raihan-js/wardix-injection-filter
- Modelo base de clasificacion: https://huggingface.co/deepset/deberta-v3-base-injection
- Modelo base de lenguage: https://huggingface.co/deepset/deberta-v3-base
- Dataset de entrenamiento upstream: https://huggingface.co/datasets/deepset/prompt-injections (referenciado en la model card)
- Repositorio del framework wardix: https://github.com/raihan-js/wardix
- Libreria de ejecucion: @huggingface/transformers (transformers.js), ONNX Runtime
