# vennyvirtuoso/moderncontract-8k

## Resumen

moderncontract-8k es un clasificador de texto especializado en la deteccion de riesgos en clausulas contractuales empresariales (MSA, DPA y SLA). Lo desarrolla el usuario vennyvirtuoso y se construye mediante fine-tuning del modelo base answerdotai/ModernBERT-base, una arquitectura encoder-only de tipo transformer bidireccional con atencion rotatoria. El modelo resuelve el problema de auditar contratos legales largos sin fragmentarlos en trozos ciegos: procesa hasta 8.192 tokens en una sola pasada, lo que permite evaluar acuerdos completos y detectar categorias de riesgo como responsabilidad ilimitada, renovacion automatica, cesion amplia de propiedad intelectual, incumplimientos de residencia de datos o terminacion unilateral.

Con 149,6 millones de parametros y un tamano de repositorio de 0,6 GB, el modelo esta pensado para despliegues de alta productividad y baja latencia en pipelines de revision contractual. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales. Es relevante para equipos de legaltech, procurement y compliance que necesitan triaje automatizado de contratos con contexto largo nativo, evitando el coste computacional de los modelos generativos de gran tamano.

La model card declara mejoras sustanciales frente al checkpoint base sin adaptar, aunque las cifras de evaluacion publicadas deben interpretarse con cautela dado que no se detalla la composicion exacta del split de test ni el desglose por clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only bidireccional (ModernBERT-base) con atencion rotatoria y FlashAttention-2 |
| Parametros totales | 149.609.478 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16/fp16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no especifica idiomas; los ejemplos estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer bidireccional que sustituye la atencion clasica por atencion rotatoria (rotary positional embeddings) y emplea FlashAttention-2, lo que permite manejar contextos de 8.192 tokens con coste cuadratico mitigado. Sobre esa base se anade una cabeza de clasificacion de secuencia de 6 clases, dando lugar a un clasificador de etiqueta unica por contrato o clausula.

El fine-tuning se realizo sobre el corpus ModernContract Enterprise MSA/DPA/SLA Clause Risk (10.000 contratos), segun la model card. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en clasificadores encoder). La evaluacion se declara sobre un split de test disjunto por grupos (group-disjoint), lo que sugiere que se evito la fuga de contratos entre train y test. No se documentan innovaciones adicionales como decodificacion especulativa ni modos de razonamiento.

## Capacidades

- Clasificacion de riesgo contractual en 6 categorias (la model card menciona ejemplos como UNCAPPED_LIABILITY, aunque no enumera las 6 etiquetas completas).
- Procesamiento de contexto largo nativo de hasta 8.192 tokens, suficiente para acuerdos completos sin troceado.
- Deteccion de patrones concretos: responsabilidad ilimitada, renovacion automatica, cesion amplia de PI, incumplimiento de residencia de datos y terminacion unilateral.
- Inferencia de alta productividad: la model card declara 2.625,1 contratos/segundo en GPU en modo batch y 71,3 ms por contrato en inferencia individual.
- Compatibilidad con transformers, sentence-transformers, peft y pipelines estandar de Hugging Face.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.

## Casos de uso

- Triaje automatizado en procurement: clasificar lotes de MSA y DPA entrantes para priorizar la revision humana de aquellos contratos con clausulas de responsabilidad ilimitada o renovacion automatica, usando el contexto completo de 8.192 tokens.
- Revision de cumplimiento de residencia de datos: escanear DPAs y SLA para detectar clausulas que permitan transferencias internacionales no declaradas, aprovechando la ventana larga para no perder referencias cruzadas entre secciones.
- Auditoria de carteras de contratos: procesar miles de acuerdos en batch (la model card declara mas de 2.600 contratos/s en GPU) para construir un inventario de riesgo por proveedor o por tipo de clausula.
- Integracion en plataformas CLM (Contract Lifecycle Management): exponer el clasificador como microservicio de baja latencia (71 ms por contrato) para etiquetar documentos en el momento de la carga.
- Filtro previo a revision legal asistida por LLM: usar el clasificador para descartar contratos de bajo riesgo antes de enviarlos a un modelo generativo, reduciendo coste de inferencia.
- Monitorizacion de renovaciones: detectar automaticamente clausulas de auto-renovacion con ventanas rigidas para alertar al equipo legal antes del plazo.
- Despliegue en edge o entornos con recursos limitados: al tratarse de un modelo de 149 M de parametros, puede ejecutarse en CPU o en GPUs de consumo para revisiones locales sin enviar contratos a la nube.

## Benchmarks y rendimiento

Datos declarados en la model card sobre el split de test retenido:

| Metrica | Fine-tuned | Baseline zero-shot | Ganancia |
|---|---|---|---|
| Accuracy | 100,00% | 16,90% | +83,10 pp |
| Macro-F1 | 1,0000 | 0,0482 | +0,9518 |
| Contexto nativo | 8.192 tokens | 8.192 tokens | - |
| Throughput batch (GPU) | 2.625,1 contratos/s | no disponible | - |
| Latencia individual | 71,3 ms/contrato | no disponible | - |

No se han publicado resultados desglosados por clase ni comparaciones con otros clasificadores legales en la informacion disponible. El 100% de accuracy y el Macro-F1 de 1,0 en un problema de 6 clases deben tratarse con escepticismo hasta que se publique el detalle del split y la distribucion de etiquetas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,3 GB de pesos (149 M de parametros), mas overhead de activaciones y batch; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: A100, H100 o L4 para maximo throughput en batch; RTX 4090, RTX 3090 o incluso GTX 1660 para inferencia individual.
- Cabe en GPU de consumo y en CPU: al ser un encoder de 149 M, es viable en portatiles y en entornos edge.
- Opciones de despliegue: transformers pipeline, ONNX Runtime, TensorRT, Triton Inference Server (recomendados en la model card); llama.cpp y Ollama no aplican por ser un clasificador, no un modelo generativo.
- Latencia y throughput declarados: 71,3 ms por contrato individual y 2.625,1 contratos/s en batch sobre GPU (sin especificar el hardware exacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moderncontract-8k | 149 M | 8.192 | Clasificacion de riesgo contractual (6 clases) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149 M | 8.192 | Encoder generalista (base) | Apache 2.0 | Hugging Face |
| Legal-BERT | ~110 M | 512 | Clasificacion legal general | Apache 2.0 | Hugging Face |
| Modelos generativos legales (p. ej. variantes de 7B) | 7.000 M+ | 4.000-32.000 | Generacion y analisis | variable | Hugging Face |

Frente a Legal-BERT, moderncontract-8k ofrece un contexto 16 veces mayor (8.192 frente a 512 tokens) y una especializacion en riesgo contractual concreto. Frente a modelos generativos de 7B, la ventaja es el coste de inferencia y la latencia, a cambio de no poder generar explicaciones ni resumir clausulas. No se dispone de comparaciones de rendimiento publicadas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas declaradas (100% accuracy, Macro-F1 1,0) no van acompanadas del desglose por clase ni de la distribucion del test; pueden reflejar un dataset muy balanceado o poco representativo y no deben extrapolarse a produccion sin validacion propia.
- Es un clasificador de etiqueta unica: no genera explicaciones, resumenes ni justificaciones de la decision, lo que limita su uso como herramienta de auditoria sin revision humana.
- No se documentan los idiomas soportados; los ejemplos de la model card estan en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la clasificacion, especialmente en clausulas ambiguas o redactadas de forma atipica.
- Sesgos potenciales derivados del corpus de entrenamiento (10.000 contratos de origen no especificado): puede no generalizar a jurisdicciones, sectores o formatos contractuales distintos.
- No se detalla la composicion del dataset ni el proceso de anotacion, lo que impide evaluar la calidad de las etiquetas.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el corpus de entrenamiento no imponga restricciones adicionales.
- No apto para asesoramiento legal automatico: debe usarse como herramienta de triaje con supervision de profesionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/moderncontract-8k
- Modelo base ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset declarado (referencia de la model card): https://huggingface.co/datasets/ModernContract
- Documentacion de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- TensorRT: https://developer.nvidia.com/tensorrt
- Triton Inference Server: https://github.com/triton-inference-server/server
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
