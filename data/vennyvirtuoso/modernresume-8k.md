# vennyvirtuoso/modernresume-8k

## Resumen

modernresume-8k es un clasificador de secuencias derivado de answerdotai/ModernBERT-base, afinado por el usuario vennyvirtuoso para la tarea de alineamiento entre currículum y oferta de empleo en contextos largos. El modelo resuelve un problema concreto del sector HR-tech: evaluar de forma automática si un candidato encaja con una descripción de puesto, detectando desajustes de stack tecnológico, brechas de seniority y conflictos de elegibilidad, todo ello dentro de una única ventana de 8.192 tokens.

Con 149,6 millones de parámetros, se posiciona como una alternativa ligera y de baja latencia frente a los LLM generativos usados habitualmente para screening. Su arquitectura ModernBERT incorpora atención bidireccional con FlashAttention-2 y codificaciones rotatorias para extender el contexto, lo que permite procesar currículums multi-página junto con la oferta completa sin truncamientos agresivos. La licencia Apache 2.0 facilita su adopción comercial y su despliegue on-premise sin enviar datos personales a APIs externas.

El modelo se publica como un checkpoint de clasificación de 5 clases, con pesos en safetensors y un tamaño de repositorio de 0,6 GB. Es relevante ahora porque cubre un nicho donde el coste por inferencia y la privacidad son críticos, y porque ofrece una latencia declarada de decenas de milisegundos por currículum en GPU, apta para pipelines de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional) con FlashAttention-2 y contexto rotatorio |
| Parametros totales | 149.608.709 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16/fp16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer bidireccional que sustituye la atención tradicional por FlashAttention-2 y emplea codificaciones posicionales rotatorias para soportar ventanas de 8.192 tokens. Sobre esa base se añade una cabeza de clasificación de secuencia con 5 clases, orientada a emitir un veredicto de encaje entre candidato y puesto. El checkpoint se distribuye con precisión mixta (bfloat16/fp16) y está integrado con transformers, sentence-transformers y peft.

El ajuste fino se realizó sobre el corpus ModernResume Candidate-to-Job Alignment & Seniority Triage Corpus, compuesto por 10.000 pares de currículum y oferta. La model card declara evaluación sobre un split de test group-disjoint para evitar fuga de datos. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se documentan innovaciones adicionales más allá de la propia arquitectura ModernBERT y el uso de FlashAttention-2.

## Capacidades

- Clasificación de encaje candidato-puesto en 5 clases, incluyendo categorías como STRONG_MATCH, PARTIAL_STACK_MATCH y UNDERQUALIFIED_SENIORITY.
- Detección de brechas de seniority entre la experiencia declarada y la requerida.
- Identificación de desajustes de stack tecnológico (frameworks o lenguajes ausentes).
- Evaluación de conflictos de elegibilidad y localización.
- Procesamiento de currículums multi-página junto con descripciones de puesto completas dentro de 8.192 tokens.
- Inferencia por pares (texto de oferta + texto de currículum) con salida de logits y probabilidades por clase.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Screening masivo en ATS: el modelo clasifica lotes de currículums contra una oferta concreta a velocidades declaradas de 1.583 currículums por segundo en GPU, lo que permite filtrar miles de candidaturas en segundos antes de la revisión humana.
- Triaje de seniority: detecta candidatos por debajo del nivel requerido (UNDERQUALIFIED_SENIORITY) y los separa de los que solo carecen de parte del stack, agilizando la priorización de entrevistas.
- Matching de stack técnico: compara las tecnologías declaradas en el currículum con las exigidas en la oferta y emite PARTIAL_STACK_MATCH cuando falta algún framework clave, útil en procesos de selección técnica.
- Verificación de elegibilidad: comprueba conflictos de localización o requisitos legales antes de avanzar candidaturas, reduciendo descartes tardíos.
- Despliegue on-premise con privacidad: al ser un modelo de 149M parámetros y licencia Apache 2.0, puede ejecutarse en infraestructura propia sin enviar PII de candidatos a APIs externas de LLM.
- Microservicio de baja latencia: con latencias declaradas de 57,68 ms por currículum en GPU y la posibilidad de exportar a ONNX Runtime o TensorRT, encaja en arquitecturas de scoring en tiempo real dentro de portales de empleo.
- Filtrado previo a revisión humana: actúa como primera capa de descarte en pipelines de reclutamiento, reservando el juicio humano para los casos dudosos o de alta confianza.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Held-Out Fit Classification Accuracy (fine-tuned) | 100,00% |
| Zero-Shot Baseline Accuracy | 20,00% |
| Ganancia absoluta de accuracy | +80,00% |
| Held-Out Macro-F1 (fine-tuned) | 1,0000 |
| Zero-Shot Baseline Macro-F1 | 0,0667 |
| Ganancia absoluta de Macro-F1 | +0,9333 |
| Throughput por lotes (GPU) | 1.583,3 currículums/segundo |
| Latencia por currículum (GPU) | 57,68 ms |
| Longitud de contexto nativa | 8.192 tokens |

Los resultados proceden de la model card del autor y deben interpretarse con cautela: un 100% de accuracy y un Macro-F1 de 1,0 en el split de test sugieren un conjunto de evaluación pequeño o poco diverso, por lo que conviene validar el modelo con datos propios antes de confiar en esas cifras en producción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en bfloat16/fp16 (149M parámetros), y del orden de 0,15 GB en cuantización de 8 bits si se aplica.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, L4 o RTX 4090 para máximo throughput en lote.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: transformers con pipeline de text-classification, ONNX Runtime, TensorRT, Triton Inference Server y sentence-transformers.
- Latencia y throughput declarados: 57,68 ms por currículum y 1.583,3 currículums por segundo en GPU; el autor menciona latencias inferiores a 3 ms con ONNX Runtime o TensorRT en scoring por lotes.
- CPU: es viable para inferencia puntual, aunque el throughput será notablemente inferior al de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernresume-8k | 149,6M | 8.192 | Clasificación currículum-puesto | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | 149M | 8.192 | Encoder base (sin afinar) | Apache 2.0 | Hugging Face |
| LLM generativos para screening (p. ej. variantes de 7B-8B) | 7.000M-8.000M | 8.192-128.000 | Generación y razonamiento | Variable | Hugging Face / APIs |

Frente a ModernBERT-base, modernresume-8k añade la cabeza de clasificación y el ajuste específico para HR-tech, con una ganancia declarada de +80 puntos de accuracy sobre el baseline zero-shot. Frente a LLM generativos de 7B-8B usados para screening, ofrece un coste computacional y una latencia mucho menores, a cambio de limitarse a una clasificación de 5 clases y no poder generar explicaciones ni razonamiento multi-paso.

## Limitaciones y advertencias

- El 100% de accuracy y el Macro-F1 de 1,0 en el split de test son sospechosamente altos; podrían reflejar un conjunto de evaluación pequeño, poco diverso o con solapamiento no detectado. Es imprescindible validar con datos propios.
- No se documentan los idiomas soportados; aunque ModernBERT-base está orientado principalmente al inglés, el ajuste fino podría degradar el rendimiento en castellano u otros idiomas.
- Al ser un clasificador y no un modelo generativo, no puede explicar sus decisiones ni mantener conversaciones; solo emite una etiqueta y una probabilidad.
- Riesgo de sesgos en el corpus de 10.000 pares: posibles desequilibrios por sector, género, origen o tipo de puesto que se trasladen a las predicciones.
- No se especifican los tokens de entrenamiento ni la composición del dataset, lo que dificulta auditar la cobertura de dominios.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en selección de personal está sujeto a normativas de protección de datos y a regulaciones sobre decisiones automatizadas (por ejemplo, el RGPD y la AI Act en la UE).
- No se han publicado cuantizaciones oficiales; el uso de cuantizaciones externas puede alterar la calibración de las probabilidades.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vennyvirtuoso/modernresume-8k
- Modelo base ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset ModernResume: https://huggingface.co/datasets/ModernResume
- Documentación de pipelines de transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- ONNX Runtime: https://github.com/microsoft/onnxruntime
- NVIDIA TensorRT: https://developer.nvidia.com/tensorrt
- Triton Inference Server: https://github.com/triton-inference-server/server
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
