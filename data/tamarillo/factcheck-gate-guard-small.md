# Tamarillo/factcheck-gate-guard-small

## Resumen

Tamarillo/factcheck-gate-guard-small es un clasificador binario de texto disenado como puerta de enrutamiento ("gate") para decidir si un prompt de usuario requiere verificacion factual o no. Lo desarrolla el usuario independiente Tamarillo y se apoya en el backbone multilingue jhu-clsp/mmBERT-small (140,6 millones de parametros), sobre el que se anade una cabeza de clasificacion de secuencias estandar de ModernBERT. El modelo resuelve un problema muy concreto en pipelines de agentes y RAG: evitar lanzar costosas fases de recuperacion y verificacion cuando la consulta es puramente matematica, de programacion o creativa, manteniendo una alta cobertura sobre consultas que si necesitan comprobacion.

La version v2 se presenta como reemplazo directo de una linea de codigo para vllm-sr/mmbert32k-factcheck-classifier-merged y vllm-sr/halugate-sentinel, sin trust_remote_code y con licencia Apache-2.0. Declara una ventana de contexto de 2.048 tokens, soporte para 14 idiomas y pesos en safetensors y ONNX (FP32, FP16 e INT8 selectivo). La relevancia actual reside en su papel como guardarrail de bajo coste en arquitecturas de agentes: con 21 ms de latencia en CPU para 64 tokens en INT8, permite filtrar peticiones antes de invocar modelos grandes y sistemas de retrieval.

El modelo no genera texto ni razona: es un clasificador de dos etiquetas (NO_FACT_CHECK_NEEDED y FACT_CHECK_NEEDED) pensado para integrarse como primer eslabon de un enrutador semantico. Su utilidad practica depende de umbrales calibrados (el autor publica un calibration.json con temperatura 0,9566) y de la distribucion de prompts del sistema donde se despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), ModernBertForSequenceClassification |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32, FP16 e INT8 selectivo (ONNX) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder multilingue de la familia ModernBERT con atencion de tipo full y mecanismos de eficiencia propios de esa arquitectura (RoPE, atencion sin sesgo, capas alternas de atencion global y local). Sobre ese backbone se anade una cabeza lineal de clasificacion binaria estandar, con id2label {0: NO_FACT_CHECK_NEEDED, 1: FACT_CHECK_NEEDED}, de modo que no requiere codigo remoto ni dependencias especiales mas alla de transformers 4.48.0 o superior.

El autor declara un entrenamiento orientado a la frontera entre consultas que necesitan verificacion y las que no, usando un corpus propio (Tamarillo/factcheck-gate-boundary-2026, con 30.006 ejemplos de entrenamiento y 4.868 de validacion) y datos auxiliares de vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual seria un ajuste supervisado con posible calibracion posterior de probabilidades. El autor publica un factor de temperatura de 0,9566 para calibracion de la salida softmax.

## Capacidades

- Clasificacion binaria de prompts: decide entre FACT_CHECK_NEEDED y NO_FACT_CHECK_NEEDED.
- Deteccion de consultas factuales que requieren retrieval o verificacion (declara 99,17% de recall en SimpleQA + FRAMES).
- Supresion de falsos positivos en prompts de matematicas, programacion y creatividad (0,83% de tasa de falsos positivos en math/code segun el autor).
- Enrutamiento semantico multilingue en 14 idiomas.
- Soporte de payloads multi-turno de agentes de hasta 2.048 tokens (Macro-F1 de 1,0000 en un conjunto sintetico de 300 ejemplos segun el autor).
- Inferencia en CPU, GPU y navegador via ONNX Runtime y WebAssembly.
- Integracion directa con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No soporta generacion de texto, tool calling, vision, audio ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento previo en pipelines RAG: antes de lanzar una busqueda vectorial o una llamada a un verificador, el gate clasifica el prompt; si la salida es NO_FACT_CHECK_NEEDED se omite la recuperacion, ahorrando latencia y coste de tokens en el modelo generador.
- Guardarrail en agentes autonomos: en cada turno del agente se evalua si la consulta del usuario exige comprobacion factual; el modelo cabe en CPU y anade unos 21 ms en INT8, por lo que no penaliza el bucle del agente.
- Filtrado en atencion al cliente automatizada: distingue preguntas sobre datos verificables (precios, normativa, fechas) de peticiones creativas o de calculo, y solo deriva las primeras al modulo de verificacion.
- Moderacion de contenido factual en foros o plataformas: clasificacion por lotes de mensajes para marcar cuales conviene contrastar antes de publicarlos o de responderlos con un modelo generativo.
- Despliegue en el navegador: la demo publica ejecuta la variante tiny en WASM; la variante small puede usarse en clientes con ONNX Runtime Web para prefiltrar consultas antes de enviarlas al backend.
- Evaluacion de calidad de respuestas de LLM: como segunda senal en un pipeline de deteccion de alucinaciones, marcando respuestas a preguntas factuales para revision humana o verificacion automatica.
- Enrutamiento multilingue en productos con base de usuarios diversa: al cubrir 14 idiomas, un unico gate sirve para decidir que consultas de usuarios en espanol, aleman, japones o arabe pasan por el verificador.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y no han sido verificados de forma independiente.

| Metrica | factcheck-gate-guard-small (v2) | tiny-en v2 | base v2 | vllm-sr/mmbert32k |
|---|---|---|---|---|
| Real Mixed OOD F1 | 0,9894 | 0,9906 | 0,9906 | no disponible |
| Math/Code FPR | 0,83% | 0,42% | 0,83% | no disponible |
| OOD-2 Mean F1 | 0,9668 | 0,9246 | 0,9739 | no disponible |
| OOD-2 Mean ROC-AUC | 0,9979 | 0,9748 | 0,9972 | 0,9596 |
| AUC multilingue (9 idiomas TyDiQA) | 0,9964 | no disponible | no disponible | no disponible |
| Macro-F1 multilingue | 0,9443 | no disponible | no disponible | 0,8250 |
| Recall SimpleQA + FRAMES | 99,17% | no disponible | no disponible | no disponible |
| Latencia CPU a 64 tokens | 21,0 ms (INT8) | 7,6 ms (INT8) | 53,6 ms (FP32) | no disponible |

El autor indica que el modelo queda primero entre nueve modelos evaluados en OOD-2 Mean ROC-AUC y que reduce los falsos disparos en codigo y matematicas 17 veces respecto a la v1 (de 14,25% a 0,83%). No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible, lo cual es coherente con que el modelo sea un clasificador y no un generador.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP32 ocupa aproximadamente 560 MB de pesos; en FP16 unos 281 MB; el ONNX INT8 pesa 417,1 MB y el FP16 268,7 MB.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con al menos 1 GB de memoria disponible; tambien funciona integramente en CPU.
- GPU recomendadas para produccion de alto throughput: T4, L4, A10G, L40S, A100 o H100, aunque el cuello de botella real sera la red y no el computo.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime (CPU, GPU, Web), text-embeddings-inference, vLLM no aplica de forma nativa a clasificadores ModernBERT, y llama.cpp no soporta esta arquitectura.
- Latencia declarada: 21,00 ms por inferencia en CPU con INT8 a 64 tokens (1,30 veces mas rapido que FP32 a 27,29 ms); 53,6 ms en FP32 para la variante base. El throughput en GPU no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/factcheck-gate-guard-small | 140,6M | 2.048 | 14 | Apache-2.0 | Gate binario de fact-checking |
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0M | no disponible | Ingles | Apache-2.0 | Gate binario, solo ingles, menor latencia (7,6 ms INT8) |
| Tamarillo/factcheck-gate-guard-base | 307,5M | no disponible | 14 | Apache-2.0 | Gate binario, mayor precision, 53,6 ms FP32 |
| vllm-sr/mmbert32k-factcheck-classifier-merged | no disponible | 32.768 (por el nombre) | no disponible | no disponible | Clasificador de fact-checking previo, requiere trust_remote_code |

La comparativa se limita a la familia del propio autor y al modelo al que reemplaza, ya que en la informacion disponible no aparecen otros clasificadores de fact-checking comparables con especificaciones publicas.

## Limitaciones y advertencias

- Es un clasificador binario, no un verificador: no determina si una afirmacion es verdadera o falsa, solo si conviene verificarla.
- El umbral de decision (0,50 por defecto) y la temperatura de calibracion (0,9566) deben validarse sobre la distribucion real de prompts del sistema; un umbral mal ajustado degrada el recall o dispara el coste.
- Los resultados de benchmarks son declarados por el autor y no han sido replicados de forma independiente; la mayoria de conjuntos de evaluacion son sinteticos o derivados de los propios datos de entrenamiento del autor.
- Riesgo de deriva en dominios especializados (juridico, medico, financiero) donde la frontera entre consulta factual y no factual puede diferir de la del corpus de entrenamiento.
- Cobertura limitada a 14 idiomas; prompts en otros idiomas pueden clasificarse con menor fiabilidad.
- Ventana de contexto de 2.048 tokens: prompts mas largos se truncan y pueden perder la senal necesaria para la decision.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar los datos de entrenamiento si el uso es sensible.
- No sustituye a un sistema de deteccion de alucinaciones completo: es una pieza de enrutamiento y debe combinarse con verificacion real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Dataset de frontera: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Variante tiny: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo al que reemplaza: https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged
- Dataset auxiliar: https://huggingface.co/datasets/vllm-sr/fact-check-classification-dataset
