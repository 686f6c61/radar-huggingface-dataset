# SOTAagi2030/support-intent-classifier-release

## Resumen

El modelo `SOTAagi2030/support-intent-classifier-release` es un clasificador de intenciones para soporte al cliente, publicado por el usuario SOTAagi2030 en Hugging Face. Se trata de un ajuste fino (fine-tuning) de `distilbert-base-uncased`, un transformer encoder de la familia BERT destilada, orientado a la tarea de `text-classification` dentro del pipeline de `transformers`.

El modelo resuelve el problema de enrutar y categorizar consultas de usuarios en un sistema de helpdesk: dada una frase o mensaje de un cliente, predice la intencion subyacente. El autor ha publicado una model card con resultados de evaluacion de ocho ejecuciones de entrenamiento, seleccionando la `run_0008` como version de release por su equilibrio entre Macro-F1 (0.8731), accuracy (0.9051) y latencia P95 (119 ms).

Es relevante porque los clasificadores de intenciones ligeros basados en DistilBERT son una pieza habitual en arquitecturas de atencion al cliente automatizada, donde se necesita baja latencia y coste computacional reducido frente a modelos generativos de mayor tamano. Sin embargo, la informacion disponible sobre el modelo es muy limitada: no se especifican hiperparametros, composicion del dataset ni numero de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | no disponible (la arquitectura base distilbert-base-uncased tiene ~66M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (distilbert-base-uncased soporta hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es uncased en ingles, pero la model card no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido mediante destilacion de conocimiento de BERT-base. La tarea es de clasificacion de secuencias (`text-classification`), por lo que la cabeza de salida es una capa de clasificacion sobre el token `[CLS]` con un numero de clases no especificado en la model card.

El entrenamiento se realizo sobre el dataset `helpdesk-intents-v2` durante 5 epocas. La model card reporta resultados de ocho ejecuciones (runs) con distintas metricas de Macro-F1, accuracy y latencia P95. No se detalla la composicion del dataset, el numero de ejemplos, el numero de clases, la estrategia de validacion ni si se aplico algun tipo de regularizacion o aumento de datos. Tampoco se menciona el uso de tecnicas como RLHF, DPO o decodificacion especulativa, algo esperable en un modelo encoder de clasificacion.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de intencion a un mensaje de entrada.
- Inferencia de baja latencia: la model card reporta una latencia P95 de 119 ms para la run seleccionada.
- Compatible con el pipeline `text-classification` de `transformers`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, modo thinking ni audio.
- Capacidades multilingues: no disponibles; el modelo base es `uncased` en ingles y la model card no declara idiomas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje entrante en una intencion y permite dirigirlo automaticamente al equipo o cola correspondiente, reduciendo el tiempo de triaje manual.
- Clasificacion previa a un chatbot generativo: como primera etapa de un pipeline, el clasificador decide si la consulta debe resolverse con respuestas predefinidas o escalarse a un modelo generativo, ahorrando coste computacional.
- Analisis de volumen de consultas: procesar historicos de tickets para agrupar por intencion y detectar que tipos de incidencia son mas frecuentes, con la latencia baja (119 ms P95) como ventaja para procesar grandes lotes.
- Moderacion y priorizacion en tiempo real: clasificar mensajes de clientes en canales de chat para detectar intenciones urgentes (cancelaciones, reclamaciones) y priorizarlas en la cola de atencion.
- Automatizacion de respuestas FAQ: asociar cada intencion a una respuesta plantilla o articulo de base de conocimiento, permitiendo respuestas inmediatas en consultas de baja complejidad.
- Integracion en pipelines de CI/CD de soporte: el modelo puede servirse detras de un endpoint compatible con `transformers` y consumirse desde microservicios para validar o enrutar peticiones en produccion.
- Etiquetado asistido de datos: usar el clasificador para pre-etiquetar nuevos tickets y reducir el esfuerzo de anotacion humana en la construccion de futuros datasets.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de evaluacion de ocho ejecuciones de entrenamiento:

| Run | Macro-F1 | Accuracy | P95 Latency (ms) |
|---|---|---|---|
| run_0008 (release) | 0.8731 | 0.9051 | 119 |
| run_0007 | 0.8731 | 0.9064 | 128 |
| run_0011 | 0.8731 | 0.9070 | 131 |
| run_0005 | 0.8665 | 0.9022 | 173 |
| run_0009 | 0.8590 | 0.8975 | 96 |
| run_0012 | 0.8420 | 0.8788 | 138 |
| run_0003 | 0.8420 | 0.8790 | 142 |
| run_0001 | 0.8112 | 0.8427 | 220 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la informacion disponible. Las metricas reportadas corresponden al dataset de evaluacion interno del autor, cuya composicion no se detalla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Por la arquitectura base (DistilBERT, ~66M parametros), la inferencia en FP32 requeriria del orden de 250-300 MB de VRAM, y en FP16 alrededor de 130-150 MB, pero estos valores son estimaciones basadas en la arquitectura base y no datos confirmados por el autor.
- GPU recomendadas: no disponible. Un modelo de este tamano puede ejecutarse en CPU y en practicamente cualquier GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090, etc.), aunque el autor no lo confirma.
- Opciones de despliegue: `transformers` (pipeline `text-classification`), endpoints de Hugging Face (tag `endpoints_compatible`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: la model card reporta una latencia P95 de 119 ms para la run de release. No se reporta throughput.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia de categoria, el modelo se situa en la familia de clasificadores basados en DistilBERT para text-classification, pero no hay metricas comparables publicadas en la model card frente a alternativas como otros fine-tunes de DistilBERT o BERT para clasificacion de intenciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOTAagi2030/support-intent-classifier-release | no disponible | no disponible | Macro-F1 0.8731 / Accuracy 0.9051 (dataset interno) | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgos.
- Riesgo de alucinacion: al ser un clasificador, no genera texto, por lo que no hay alucinacion en sentido generativo; sin embargo, puede asignar etiquetas incorrectas con alta confianza en entradas fuera de distribucion.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el modelo base es `uncased` en ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial con atribucion y sin restricciones copyleft. No obstante, conviene revisar las condiciones del dataset `helpdesk-intents-v2`, cuya licencia no se especifica.
- Caveats para produccion: la model card no detalla el numero de clases, el esquema de etiquetas ni la composicion del dataset de entrenamiento, lo que dificulta evaluar la generalizacion a dominios distintos del helpdesk. El numero de descargas (82) y likes (0) es muy bajo, y el repositorio aparece con tamano 0.0 GB, lo que sugiere que los pesos pueden no estar correctamente subidos o que el repo esta incompleto. Se recomienda verificar la integridad del checkpoint antes de desplegarlo.
- No se documenta el proceso de validacion, la division train/test ni si las metricas reportadas son sobre un conjunto de test independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/support-intent-classifier-release
- Modelo base: https://huggingface.co/distilbert-base-uncased (referenciado en la model card, no enlazado explicitamente)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
