# Tamarillo/factcheck-gate-guard-base

## Resumen
Tamarillo/factcheck-gate-guard-base es un modelo de clasificacion de texto derivado de jhu-clsp/mmBERT-base, desarrollado por Tamarillo, disenado como una puerta de enrutamiento semantico que decide si una consulta requiere verificacion factual (RAG o comprobacion de alucinaciones) o si puede resolverse sin ella (matematicas, codigo o prompts creativos). Con 307,5 millones de parametros, formato ONNX y safetensors, y soporte para mas de 14 idiomas, resuelve el problema del coste innecesario de recuperacion y verificacion en pipelines de agentes LLM.

El modelo se presenta como una alternativa ligera y de licencia Apache-2.0 a los clasificadores tradicionales de fact-checking, con un enfoque especifico en guardrails para agentes y enrutamiento semantico. Su relevancia actual radica en que permite reducir la latencia y el coste de las consultas a modelos de lenguaje al evitar llamadas a RAG o a sistemas de verificacion cuando la consulta no es factual.

La arquitectura es de tipo encoder transformer (ModernBERT multilingue) con cabeza de clasificacion binaria, y su contexto de entrada en ejemplos de la model card alcanza los 2048 tokens. El modelo ha sido entrenado con datasets especificos de fact-checking, instrucciones y conversaciones multilingues, y se distribuye con ONNX (FP16, FP32) para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) multilingue, cabeza de clasificacion binaria |
| Parametros totales | 307,531,778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (segun ejemplo de inferencia de la model card) |
| Tipos de cuantizacion | FP32 (ONNX 1173,7 MB), FP16 (ONNX 587,1 MB); INT8 no incluido en este repositorio |
| Idiomas soportados | 14+ idiomas: en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx, model_fp16.onnx), compatible con Transformers.js |

## Arquitectura y entrenamiento
El modelo es un encoder transformer basado en jhu-clsp/mmBERT-base, adaptado como clasificador binario para la tarea de fact-checking y enrutamiento semantico. La salida se compone de dos etiquetas: FACT_CHECK_NEEDED y NO_FACT_CHECK_NEEDED (o FACTCHECK_NEEDED / NO_FACTCHECK_NEEDED en el SDK). El entrenamiento ha utilizado los datasets Tamarillo/factcheck-gate-boundary-2026, vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K.

La model card menciona la inclusión de un parametro de calibracion de temperatura (T=1.0206 en calibration.json) para ajustar las probabilidades de salida en la inferencia cruda con ONNX Runtime. No se dispone de informacion sobre numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO. El modelo no requiere trust_remote_code, lo que facilita su integracion con pipelines de Transformers y con runtimes ONNX.

## Capacidades
- Clasificacion binaria de consultas para decidir si requieren verificacion factual o no.
- Deteccion de consultas factuais complejas (efemérides, datos historicos, ciencia), con una tasa de captura reportada del 99,4%.
- Identificacion de prompts de matematicas, codigo y creatividad que no requieren RAG ni comprobacion de alucinaciones.
- Enrutamiento semantico multilingue en 14+ idiomas (en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr).
- Integracion como guardrail en agentes LLM para evitar llamadas innecesarias a sistemas de recuperacion o verificacion.
- Salidas con probabilidad calibrada y etiquetas binarias, con soporte para inferencia en CPU mediante ONNX Runtime, PyTorch (Transformers) y JavaScript (Transformers.js).
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del Hub).

## Casos de uso
- Enrutamiento de consultas en pipelines RAG: el modelo decide si una consulta necesita recuperacion documental o si puede resolverse sin ella, ahorrando coste y latencia en el 99,4% de consultas factuales y descartando las creativas o de codigo.
- Guardrail en agentes LLM: se coloca antes de la llamada al modelo y determina si se debe activar un verificador de hechos o un paso de comprobacion de alucinaciones, reduciendo el numero de llamadas a APIs de busqueda.
- Optimizacion de costes en atencion al cliente automatizada: las consultas sobre productos o politicas (factuales) se derivan a RAG, mientras que las peticiones de escritura o calculo se resuelven de forma directa, con soporte multilingue para clientes internacionales.
- Filtrado de peticiones en copilotos de codigo: el modelo identifica prompts de programacion y evita activar la recuperacion documental o la verificacion factual, reduciendo la latencia de respuesta.
- Clasificacion previa en pipelines de moderacion de contenido: para distinguir consultas factuales (que deben ser verificadas) de contenido creativo o instruccional (que no requiere verificacion), con inferencia en CPU en 53-62 ms para 64 tokens.
- Integracion en entornos serverless o de borde: al disponer de ONNX FP16 de 587,1 MB y FP32 de 1173,7 MB, se puede desplegar en contenedores con CPU sin GPU y sin dependencia de PyTorch, lo que simplifica el empaquetado.
- Enrutamiento en aplicaciones multilingues de soporte: el modelo cubre 14 idiomas y se puede usar como puerta de entrada para decidir si una consulta en espanol, frances, aleman o portugues necesita verificacion factual, sin necesidad de traducirla previamente.

## Benchmarks y rendimiento
De la model card se extraen los siguientes datos de rendimiento para el modelo base, comparado con las variantes small y tiny-en de la misma familia:

| Modelo | Parametros | Tamaño ONNX | Latencia CPU @ 64 tok | OOD-2 Mean F1 | OOD-2 Mean AUC | FPR Math/Code |
|---|---:|---|---:|---:|---:|---:|
| factcheck-gate-guard-tiny-en | 32,0M | 61,3 MB FP16 / 86,8 MB INT8 | 7,64 ms (INT8) | 0,9246 | 0,9748 | 0,42% |
| factcheck-gate-guard-small | 140,6M | 268,7 MB FP16 / 417,1 MB INT8 | 21,00 ms (INT8) | 0,9668 | 0,9979 | 0,83% |
| factcheck-gate-guard-base (este) | 307,5M | 587,1 MB FP16 / 1173,7 MB FP32 | 62,55 ms FP16 / 53,58 ms FP32 | no disponible en la informacion proporcionada | no disponible | no disponible |

Ademas, la model card indica una tasa de captura de consultas factuales del 99,4% y un "0.974 OOD-2 Mean F1" en la descripcion general, aunque la tabla comparativa no muestra el valor de F1 medio para el modelo base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no procedural, el modelo puede ejecutarse en CPU; en GPU, con FP16 el tamaño de pesos es de aproximadamente 0,59 GB, por lo que cabe en cualquier GPU con 2 GB de VRAM o mas.
- GPU recomendadas: no se requiere GPU; si se usa, cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es suficiente para inferencia de baja latencia.
- Cabe en GPU consumer: si, ampliamente; el modelo es de 307,5M de parametros y con cuantizacion FP16 ocupa menos de 1 GB.
- Opciones de despliegue: ONNX Runtime (CPU), Transformers (PyTorch), Transformers.js (JavaScript/Node.js), text-embeddings-inference y endpoints compatibles; tambien se menciona un paquete Python tamarillo-guardrails con backend ONNX.
- Latencia y throughput estimados: 62,55 ms por consulta de 64 tokens en CPU con FP16 y 53,58 ms con FP32; INT8 no se distribuye en este repositorio. No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Tamarillo/factcheck-gate-guard-base | 307,5M | 2048 tokens | 14+ | Apache-2.0 | Hugging Face (safetensors, ONNX) |
| Tamarillo/factcheck-gate-guard-small | 140,6M | no disponible | 14+ | Apache-2.0 | Hugging Face |
| Tamarillo/factcheck-gate-guard-tiny-en | 32,0M | no disponible | Ingles | Apache-2.0 | Hugging Face |
| vllm-sr/mmbert32k-factcheck-classifier-merged | no disponible | no disponible | no disponible | no disponible | Hugging Face (referenciado en la model card) |

No se dispone de informacion sobre otros modelos comparables de fact-checking o enrutamiento semantico en la busqueda web proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se han publicado analisis de sesgos en la informacion disponible; al tratarse de un clasificador entrenado con datos de instrucciones y conversaciones, puede heredar sesgos de esos datasets.
- Riesgo de alucinacion: el modelo es un clasificador binario y no genera texto, pero puede clasificar incorrectamente consultas ambiguas o de frontera, lo que llevaria a omitir verificaciones necesarias o a realizarlas innecesariamente.
- Limitaciones de contexto o idioma: el contexto maximo observado en los ejemplos es de 2048 tokens; aunque soporta 14 idiomas, el rendimiento puede variar entre ellos y no se han publicado metricas por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el reconocimiento; no se mencionan restricciones adicionales.
- Caveats para produccion: la cuantizacion INT8 no se distribuye en este repositorio (mencionada como "withheld"); las etiquetas de salida difieren entre el config.json (FACT_CHECK_NEEDED / NO_FACT_CHECK_NEEDED) y el SDK (FACTCHECK_NEEDED / NO_FACTCHECK_NEEDED), lo que puede causar confusion en integraciones; la calibracion de temperatura T=1.0206 debe aplicarse en inferencia cruda con ONNX Runtime para obtener probabilidades calibradas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: jhu-clsp/mmBERT-base (referenciado en la model card)
- Dataset de frontera: Tamarillo/factcheck-gate-boundary-2026
- Dataset de clasificacion: vllm-sr/fact-check-classification-dataset
- Repositorio con calibration.json y archivos ONNX: https://huggingface.co/Tamarillo/factcheck-gate-guard-base/tree/main
- Variantes de la familia: factcheck-gate-guard-tiny-en y factcheck-gate-guard-small (enlaces en la model card)
- Paper o blog adicional: no disponible en la informacion proporcionada.
