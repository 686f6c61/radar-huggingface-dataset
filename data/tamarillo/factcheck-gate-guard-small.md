# Tamarillo/factcheck-gate-guard-small

## Resumen
`Tamarillo/factcheck-gate-guard-small` (v2) es un clasificador de texto encoder-only basado en ModernBERT (`jhu-clsp/mmBERT-small`) con 140,6M de parametros. Su funcion es decidir si una consulta de usuario requiere verificacion factual (routing a RAG o comprobacion de alucinaciones) o si puede saltarse ese coste por ser matematicas, codigo o creacion pura. Lo desarrolla el autor Tamarillo y se publica bajo licencia Apache-2.0.

Resuelve un problema de ingenieria de agentes y pipelines LLM: evitar recuperacion RAG y validaciones innecesarias en prompts no factuales. El modelo clasifica en dos etiquetas (`FACTCHECK_NEEDED` / `NO_FACTCHECK_NEEDED`) con una latencia declarada de 21,00 ms en CPU a 64 tokens usando ONNX INT8, y cubre 14 idiomas: en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl y tr.

Es relevante ahora porque ofrece un filtro barato y sin `trust_remote_code` para guardrails de agentes y semantic routing, con un AUC fuera de dominio (OOD-2) de 0,9979, una tasa de falsos positivos de 0,83% en matematicas/codigo y un 99,17% de recall en consultas factuales, segun cifras de la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 140.642.306 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de inferencia usa `max_length=2048` |
| Tipos de cuantizacion | ONNX FP16 (268,7 MB) e INT8 selectiva (417,1 MB) |
| Idiomas soportados | en, es, fr, de, pt, it, ja, zh, ru, ko, ar, pl, nl, tr |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | text-classification |
| Tamano del repositorio | 3,7 GB |
| Dependencias especiales | Ninguna: sin `trust_remote_code` |

## Arquitectura y entrenamiento
Es un modelo de clasificacion de texto encoder-only derivado de `jhu-clsp/mmBERT-small`, una variante multilingue de ModernBERT. No es un modelo generativo ni un MoE: emite una distribucion sobre dos clases. El ajuste se realizo sobre el corpus `Tamarillo/factcheck-gate-boundary-2026` y un conjunto de datasets auxiliares: `vllm-sr/fact-check-classification-dataset`, `OpenAssistant/oasst1`, `nvidia/HelpSteer2`, `microsoft/orca-math-word-problems-200k` e `ise-uiuc/Magicoder-OSS-Instruct-75K`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta de cada dataset, ni si se uso RLHF o DPO (no aplica a un clasificador). La model card menciona una calibracion de temperatura `T=0,9566` en `calibration.json` para escalar logits en inferencia ONNX, lo que indica una fase explicita de calibracion probabilistica tras el entrenamiento.

## Capacidades
- Clasificacion binaria de consultas: `FACTCHECK_NEEDED` frente a `NO_FACTCHECK_NEEDED`.
- Deteccion de afirmaciones factuales sujetas a verificacion y discriminacion de prompts de matematicas, codigo y creacion.
- Routing semantico para decidir si se invoca RAG o un verificador de alucinaciones.
- Soporte multilingue en 14 idiomas: ingles, espanol, frances, aleman, portugues, italiano, japones, chino, ruso, coreano, arabe, polaco, neerlandes y turco.
- Exportacion ONNX FP16 e INT8 para inferencia en CPU sin PyTorch.
- Uso en navegador o Node.js via `@huggingface/transformers` con `dtype: "fp16"`.
- Compatible con `text-embeddings-inference`, endpoints compatibles y la libreria `transformers`.
- SDK Python `tamarillo-guardrails` con backend ONNX.
- No dispone de capacidades generativas, vision, audio ni tool calling.

## Casos de uso
- Guardrail de agentes LLM: antes de ejecutar un agente, clasificar la consulta con este modelo; si se etiqueta como `FACTCHECK_NEEDED`, se activa una llamada a RAG o a un verificador externo. El coste es de 21 ms en CPU, mucho menor que una recuperacion completa.
- Ahorro de costes RAG en produccion: en un chatbot multilingue, descartar la busqueda vectorial para peticiones de codigo, matematicas o generacion creativa. Con 0,83% de falsos positivos en matematicas/codigo, el ahorro de llamadas innecesarias es sustancial sin perder consultas factuales.
- Semantic router en pipelines multiagente: enrutar consultas hacia un agente de consulta documental frente a uno de programacion o calculo, usando la salida probabilistica como senal de routing.
- Filtrado previo en buscadores y asistentes de conocimiento: marcar como factuales las consultas de usuarios que requieren citas o comprobacion de datos antes de responderlas.
- Monitorizacion de alucinaciones en tiempo real: combinado con un verificador, usarse como primera etapa para decidir que respuestas generadas pasan por validacion externa.
- Procesamiento en el navegador o en dispositivos: con ONNX INT8 o la variante `tiny-en` de 32M, desplegar un gate local en un asistente web que decide si la consulta sale a un servicio remoto de verificacion.
- Filtrado de prompts en entornos de bajo recurso: al ejecutarse en CPU a 21 ms y no requerir GPU, es apropiado para gateways de inferencia en contenedores pequenos.
- Clasificacion por lotes en pipelines de datos: etiquetar grandes volumenes de consultas para construir conjuntos de entrenamiento o evaluar politicas de respuesta.

## Benchmarks y rendimiento
Los resultados publicados en la model card para este modelo son:

| Metrica | Valor |
|---|---|
| Real Mixed OOD F1 | 0,9894 |
| Math/Code FPR | 0,83% |
| Factual Recall | 99,17% |
| OOD-2 Mean F1 | 0,9668 |
| OOD-2 Mean AUC | 0,9979 |
| Latencia CPU (64 tok, INT8) | 21,00 ms |
| Tamano ONNX FP16 | 268,7 MB |
| Tamano ONNX INT8 | 417,1 MB |

Comparativa declarada por el autor con sus variantes:

| Modelo | Parametros | Idiomas | ONNX | CPU @64 tok | Mixed OOD F1 | Math/Code FPR | OOD-2 (F1/AUC) |
|---|---:|---|---:|---:|---:|---:|---|
| tiny-en | 32,0M | ingles | 61,3 MB / 86,8 MB | 7,64 ms (INT8) | 0,9906 | 0,42% | 0,9246 / 0,9748 |
| small (este) | 140,6M | 14+ | 268,7 MB / 417,1 MB | 21,00 ms (INT8) | 0,9894 | 0,83% | 0,9668 / 0,9979 |
| base | 307,5M | 14+ | 587,1 MB | 53,58 ms (FP32) | 0,9906 | 0,83% | 0,9739 / 0,9972 |

No se han publicado en la informacion disponible benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo. Las cifras anteriores son las reportadas por el autor y no se han verificado externamente.

## Requisitos de hardware
- VRAM/CPU: no requiere GPU; la model card reporta 21,00 ms por inferencia de 64 tokens en CPU con ONNX INT8 y 268,7-417,1 MB de peso segun formato.
- GPU recomendadas: no es necesaria ninguna; si se usa GPU, cualquier tarjeta con pocos GB de memoria es suficiente para 140,6M de parametros.
- Cabe en GPU consumer: si, incluso en iGPU; el modelo cabe con holgura en cualquier RTX o en Apple Silicon.
- Opciones de despliegue: ONNX Runtime (`CPUExecutionProvider`), `tamarillo-guardrails[onnx]`, `transformers` con `pipeline`, `@huggingface/transformers` en JS, `text-embeddings-inference` y endpoints compatibles.
- Latencia y throughput: 21,00 ms por peticion a 64 tokens en CPU (INT8). No se dispone de datos de throughput en GPU ni bajo carga concurrente.

## Comparativa con modelos similares
No hay una categoria cerrada de "gates de fact-checking" en la informacion disponible. El autor compara solo con sus propias variantes (`tiny-en` y `base`), resumidas en la tabla anterior. Frente a un clasificador generico de un solo idioma, la diferencia clave es el soporte multilingue (14 idiomas), la licencia Apache-2.0 y la ausencia de `trust_remote_code`. Frente a un modelo generativo grande usado como verificador, el coste de inferencia es ordenes de magnitud menor, pero su tarea es limitada a la clasificacion binaria.

| Alternativa | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| factcheck-gate-guard-tiny-en | 32,0M | no disponible | Apache-2.0 | Solo ingles, 7,64 ms CPU, menor AUC OOD-2 |
| factcheck-gate-guard-base | 307,5M | no disponible | Apache-2.0 | Mejor F1 global, 53,58 ms en FP32 |
| Otros clasificadores de fact-checking | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias
- Es un clasificador binario: no verifica hechos ni produce explicaciones; solo decide si conviene activar la verificacion.
- Los datos de benchmarks y latencias provienen de la model card del autor y no se han reproducido de forma independiente.
- El modelo tiene una tasa de error de 0,83% en prompts de matematicas y codigo (falsos positivos), lo que puede provocar verificaciones innecesarias en ese segmento.
- El recall factual reportado es del 99,17%; el 0,83% restante puede llevar a saltarse una verificacion en consultas que si la requeririan, con el consiguiente riesgo de alucinacion no detectada.
- No se documentan sesgos concretos ni datos de composicion detallada del dataset de entrenamiento en la informacion disponible.
- El contexto maximo no esta declarado; el ejemplo usa `max_length=2048`, pero no se garantiza el comportamiento en entradas mas largas.
- Aunque la licencia es Apache-2.0, conviene revisar los terminos de los datasets derivados (`OpenAssistant/oasst1`, `nvidia/HelpSteer2`, entre otros) antes de redistribuir datos derivados.
- El repositorio ocupa 3,7 GB, por lo que conviene descargar solo los ficheros ONNX necesarios en entornos con almacenamiento limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/factcheck-gate-guard-small
- Variante tiny-en: https://huggingface.co/Tamarillo/factcheck-gate-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/factcheck-gate-guard-base
- Demo Space: https://huggingface.co/spaces/Tamarillo/factcheck-gate-guard-demo
- SDK Python: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Corpus de entrenamiento (enlace parcial en la informacion disponible): https://huggingface.co/Tamarillo/factcheck-gate-boundary-2026 (URL inferida; no verificada en la busqueda web)
- Los resultados de busqueda web encontrados corresponden al fruto tamarillo y no son relevantes para este modelo.
