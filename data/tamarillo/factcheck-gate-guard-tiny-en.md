# Tamarillo/factcheck-gate-guard-tiny-en

## Resumen

Tamarillo/factcheck-gate-guard-tiny-en (v2) es un clasificador de texto de 32 millones de parametros derivado de jhu-clsp/ettin-encoder-32m, publicado por Tamarillo bajo licencia Apache-2.0. Su funcion es binaria: decidir si una consulta requiere verificacion factual (RAG o comprobacion de alucinaciones) o si, por el contrario, puede responderse sin esa capa adicional porque se trata de matematicas, codigo o prompts creativos. El objetivo es servir de compuerta (gate) en pipelines de agentes y routers semanticos, evitando costes de recuperacion y verificacion innecesarios.

El modelo destaca por su eficiencia: con 32,0 M de parametros y un checkpoint ONNX FP16 de 61,3 MB, reporta 7,64 ms de latencia en CPU (INT8, 64 tokens) y puede ejecutarse completamente en el navegador mediante WebAssembly con Transformers.js. Segun la model card, captura el 98,92 % de las consultas factuales con una tasa de falsos positivos del 0,42 % en dominios de matematicas y codigo.

Su relevancia actual radica en que los sistemas de agentes con RAG consumen recursos significativos en consultas que no necesitan verificacion; un gate ligero de estas caracteristicas permite filtrar antes de invocar al recuperador o al verificador, reduciendo latencia y coste sin sacrificar cobertura en consultas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base jhu-clsp/ettin-encoder-32m |
| Parametros totales | 32.031.746 (32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2048 tokens segun los ejemplos de la model card (longitud maxima de entrenamiento no indicada explicitamente) |
| Tipos de cuantizacion | FP32 (PyTorch), FP16 (ONNX, 61,3 MB), INT8 selectivo (ONNX, 86,8 MB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (model_fp16.onnx, model_int8.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, construido a partir del checkpoint jhu-clsp/ettin-encoder-32m. Se utiliza como clasificador de secuencia con dos etiquetas: FACT_CHECK_NEEDED y NO_FACT_CHECK_NEEDED. La model card menciona que es un reemplazo directo de vllm-sr/mmbert32k-factcheck-classifier-merged en el pipeline de transformers, sin necesidad de trust_remote_code.

La model card lista como datasets de entrenamiento Tamarillo/factcheck-gate-boundary-2026 (corpus propio Apache-2.0), vllm-sr/fact-check-classification-dataset, OpenAssistant/oasst1, nvidia/HelpSteer2, microsoft/orca-math-word-problems-200k e ise-uiuc/Magicoder-OSS-Instruct-75K. Estos ultimos aportan ejemplos de matematicas, codigo e instrucciones conversacionales para que el clasificador aprenda a distinguir consultas que no requieren verificacion factual. No se indica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset, el metodo de ajuste ni si se empleo RLHF o DPO.

Una innovacion operativa destacable es la calibracion de temperatura: la model card proporciona un valor T=1.0010 en calibration.json para el post-procesado de logits en ONNX Runtime. El modelo no emplea decodificacion especulativa ni atencion lineal fuera de lo que corresponde al encoder transformer estandar.

## Capacidades

- Clasificacion binaria de consultas: distingue entre FACT_CHECK_NEEDED y NO_FACT_CHECK_NEEDED con probabilidad calibrada.
- Deteccion de consultas que requieren verificacion factual o recuperacion RAG.
- Filtrado de consultas de matematicas y codigo para evitar comprobaciones innecesarias (FPR reportado del 0,42 % en estos dominios).
- Routing semantico en pipelines de agentes y guardrails de LLM.
- Integracion en transformers como pipeline de text-classification.
- Ejecucion en ONNX Runtime (CPU) y en Transformers.js (navegador WASM y Node.js).
- Salida con etiqueta y probabilidad (factcheck_prob) expuesta por el SDK tamarillo-guardrails.
- Capacidad multilingue: no (solo ingles).

## Casos de uso

- Compuerta previa a RAG en asistentes de empresa: antes de invocar al recuperador vectorial o al verificador de hechos, el modelo clasifica la consulta; si es matematica, codigo o creativa, se omite la recuperacion, reduciendo latencia y coste por consulta.
- Guardrail de agentes LLM: en un agente con tool calling que puede invocar buscadores o bases de datos, este clasificador decide si la consulta justifica una herramienta de verificacion o si el modelo puede responder directamente.
- Router semantico en arquitecturas multi-modelo: enrutar consultas factuales hacia modelos con RAG o hacia modelos mas grandes, y derivar consultas de codigo o matematicas hacia modelos especializados sin validacion adicional.
- Ejecucion local en el navegador: la version FP16 ONNX de 61,3 MB permite ejecutar la clasificacion en WebAssembly con Transformers.js, util para clientes web que necesitan filtrar consultas antes de enviarlas a un backend.
- Reduccion de costes en pipelines de fact-checking: en sistemas que verifican todas las respuestas, insertar este gate como paso previo evita lanzar verificadores costosos en consultas que por naturaleza no son verificables.
- Clasificacion por lotes en CPU: con 7,64 ms por consulta de 64 tokens en INT8, es viable procesar volumenes altos de consultas en un servidor sin GPU para pre-filtrar antes de etapas mas pesadas.
- Prototipado rapido con PyTorch: el drop-in de una linea con transformers permite sustituir clasificadores mas grandes en pruebas de concepto sin reescribir el pipeline.

## Benchmarks y rendimiento

Datos publicados en la model card (v2):

| Metrica | Valor |
|---|---|
| Real Mixed OOD F1 | 0,9906 |
| Math/Code FPR | 0,42 % |
| OOD-2 Media F1 | 0,9246 |
| OOD-2 Media AUC | 0,9748 |
| Cobertura de consultas factuales | 98,92 % |
| Latencia CPU (64 tokens, INT8) | 7,64 ms |
| Tamano ONNX FP16 | 61,3 MB |
| Tamano ONNX INT8 | 86,8 MB |
| Paridad Browser WASM | 100,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de generacion en la informacion disponible; estos datos no aplican al ser un modelo de clasificacion.

## Requisitos de hardware

- VRAM: no requiere GPU. El modelo es lo suficientemente pequeno para ejecutarse en CPU con 61,3 MB (FP16) u 86,8 MB (INT8) de memoria.
- GPU recomendadas: no aplica; la model card esta orientada a CPU y navegador. Cualquier GPU consumer (RTX 3060 o superior) puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en consumer GPU: si, en cualquier GPU consumer, e incluso en CPU y en navegador via WASM.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (CPUExecutionProvider), Transformers.js (navegador y Node.js), SDK tamarillo-guardrails con backend ONNX, y endpoints compatibles con text-embeddings-inference segun los tags del Hub.
- Latencia: 7,64 ms en CPU INT8 a 64 tokens; 21,00 ms para la variante small y 53,58 ms para base (FP32) segun la tabla comparativa de la model card.
- Throughput: no disponible de forma explicita, pero la latencia por consulta permite estimar decenas de miles de clasificaciones por minuto en CPU de un solo nucleo.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | ONNX FP16 | Latencia CPU 64 tok | F1 OOD mixto | Math/Code FPR | Licencia |
|---|---:|---|---:|---:|---:|---:|---|
| factcheck-gate-guard-tiny-en (este) | 32,0 M | Ingles | 61,3 MB | 7,64 ms (INT8) | 0,9906 | 0,42 % | Apache-2.0 |
| factcheck-gate-guard-small | 140,6 M | 14+ idiomas | 268,7 MB | 21,00 ms (INT8) | 0,9894 | 0,83 % | no disponible en la informacion |
| factcheck-gate-guard-base | 307,5 M | 14+ idiomas | 587,1 MB | 53,58 ms (FP32) | 0,9906 | 0,83 % | no disponible en la informacion |
| vllm-sr/mmbert32k-factcheck-classifier-merged | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con modelos de terceros especializados en fact-checking no esta disponible en la informacion proporcionada. Las dos alternativas mas cercanas son las otras variantes de la familia Tamarillo (small y base), que amplian idiomas y capacidad a costa de mayor tamano y latencia.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en otros idiomas no estan cubiertas por el entrenamiento declarado.
- Es un clasificador binario: no verifica hechos ni genera respuestas, solo decide si se necesita verificacion. Un falso negativo (NO_FACT_CHECK_NEEDED en una consulta factual) deja pasar la consulta sin control de alucinacion.
- El rendimiento fuera de distribucion esta reflejado en las metricas OOD-2 (F1 0,9246, AUC 0,9748), inferiores a las de distribucion real mixta; pueden aparecer degradaciones en dominios muy alejados de los de entrenamiento.
- La calibracion de probabilidades requiere aplicar la temperatura T=1.0010 en el post-procesado ONNX; sin ella, las probabilidades expuestas pueden no ser fiables.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan restricciones adicionales de los datasets de entrenamiento (HelpSteer2, OSS-Instruct, etc.) en la informacion disponible; conviene revisar sus terminos antes de produccion.
- Al ser un modelo de 32 M de parametros, su capacidad de discriminacion semantica fina es inferior a modelos mas grandes; se recomienda usar la variante small o base si se necesita soporte multilingue o mayor robustez OOD.
- El numero de descargas (111) y los likes (0) indican una adopcion muy temprana; no hay evidencia independiente de produccion en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Dataset Tamarillo/factcheck-gate-boundary-2026: https://huggingface.co/datasets/Tamarillo/factcheck-gate-boundary-2026
- Variante small: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Demo en vivo (Browser WASM): https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- SDK PyPI tamarillo-guardrails: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base jhu-clsp/ettin-encoder-32m: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Clasificador previo vllm-sr/mmbert32k-factcheck-classifier-merged: https://huggingface.co/vllm-sr/mmbert32k-factcheck-classifier-merged
