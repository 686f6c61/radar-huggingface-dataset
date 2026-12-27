# Tamarillo/ai-text-forensics-guard-small-en

## Resumen

Tamarillo/ai-text-forensics-guard-small-en (v2) es un clasificador de texto en ingles disenado para detectar prosa generada por IA, incluido texto que ha pasado por una segunda ronda de "humanizacion" adversarial mediante LLM. Lo desarrolla Tamarillo y se apoya en el encoder ModernBERT-base de Answer.AI, con 149,6 millones de parametros y una ventana de contexto de 2.048 tokens. La tarea es de clasificacion binaria: humano frente a generado por IA.

Su relevancia radica en el sesgo documentado de los detectores habituales contra hablantes no nativos de ingles: el autor declara una tasa de falsos positivos del 5,25 % sobre ensayos humanos ESL fuera de distribucion, frente al 49,5 % de desklib en la misma auditoria, es decir, unas 9,4 veces menos falsos positivos. Todo ello bajo licencia Apache-2.0, sin `trust_remote_code` y con exportaciones ONNX (285,8 MB en FP16) pensadas para despliegue en servidor y en navegador mediante Transformers.js.

El modelo forma parte de una familia de guardrails de Tamarillo con SDK en PyPI (`tamarillo-guardrails`), orientada a observabilidad, seguridad y control de contenido en pipelines de texto en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base: answerdotai/ModernBERT-base), cabeza de clasificacion de secuencias |
| Parametros totales | 149.606.402 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX (model.onnx de 571,2 MB y model_fp16.onnx de 285,8 MB); pesos safetensors en el repositorio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias construido sobre ModernBERT-base, un encoder transformer con soporte nativo de contexto largo y atencion optimizada, adaptado aqui a una cabeza de dos clases (humano / ai_generated). El autor recomienda cargarlo en PyTorch con `attn_implementation="eager"`. El repositorio ocupa 3,0 GB e incluye pesos safetensors, exportaciones ONNX en FP32 y FP16 y los artefactos necesarios para ejecucion en JavaScript via Transformers.js.

Los datos de entrenamiento declarados en la model card incluyen el dataset propio Tamarillo/ai-text-forensics-2026, ademas de liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions. La model card no detalla el numero total de tokens, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO; tampoco se especifica el procedimiento de ajuste fino (fine-tuning supervisado, congelacion de capas, etc.). El enfasis declarado esta en robustez frente a texto "humanizado" adversarial y en la reduccion de falsos positivos sobre hablantes no nativos, lo que sugiere un diseno del dataset orientado a esos dos ejes.

## Capacidades

- Clasificacion binaria de texto en ingles: etiquetas `human` y `ai_generated`, con probabilidades por clase.
- Deteccion de texto generado por LLM incluso tras una segunda pasada de humanizacion adversarial.
- Robustez declarada frente a ensayos humanos de hablantes no nativos (ESL) en regimen fuera de distribucion.
- Deteccion sobre textos de modelos abiertos de 2025-2026, incluidos DeepSeek-R1-Distill-Llama-8B en version limpia y adversarial.
- Entrada de hasta 2.048 tokens, adecuada para articulos, ensayos y documentos medianos.
- Ejecucion en cuatro runtimes: PyTorch `transformers`, ONNX Runtime sin PyTorch, SDK `tamarillo-guardrails` y Transformers.js en navegador (WASM).
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso, y no soporta otros idiomas.

## Casos de uso

- Moderacion de plataformas de contenido: puntuar envios de usuarios en tiempo real para marcar contenido presuntamente generado por IA antes de su publicacion, con umbral ajustable segun la tolerancia a falsos positivos.
- Integridad academica en evaluacion de ensayos: los datos del autor muestran una tasa de falsos positivos del 5,25 % sobre ensayos IELTS de hablantes no nativos, muy inferior a la de detectores de referencia, lo que reduce el riesgo de sancionar injustamente a estudiantes internacionales.
- Control de calidad editorial y fraude en contribuciones: filtrar articulos y propuestas recibidas que hayan sido generados por LLM y pasar despues por herramientas de humanizacion.
- Guardrail en pipelines de datos de entrenamiento: etiquetar y excluir texto sintetico antes de incorporarlo a corpus de preentrenamiento o ajuste fino, evitando contaminacion por colapso de modelos.
- Observabilidad de LLM en produccion: medir que proporcion de las respuestas registradas en un sistema se genero con modelos externos o sinteticos, con coste de CPU bajo (55,4 ms por 64 tokens en FP32 segun el autor).
- Deteccion en cliente sin servidor: la exportacion ONNX en FP16 (285,8 MB) y el soporte Transformers.js permiten ejecutar la clasificacion en navegador o en equipos sin GPU para demos y herramientas ligeras.
- Analisis forense de documentos: revisar correos, informes o expedientes en busca de secciones generadas por IA como parte de una investigacion o auditoria interna.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Evaluacion | Dataset | Metrica | Valor |
|---|---|---|---|
| IA humanizada adversarial vs. ensayos humanos ESL (OOD) | Tamarillo/ai-text-forensics-2026 (Phi-4-mini Humanized) vs. IELTS ESL Human Essays | ROC-AUC | 0,9931 |
| IA humanizada adversarial vs. ensayos humanos ESL (OOD) | Idem | TPR@5%FPR | 0,9933 |
| IA humanizada adversarial vs. ensayos humanos ESL (OOD) | Idem | Macro-F1 | 0,9369 |
| Auditoria de falsos positivos en humanos ESL (OOD) | chillies/ielts-writing-task2-essays (100 % humano ESL) | FPR @ 0,50 | 0,0525 |
| Forense sobre LLM abiertos 2025-2026 estrictamente no vistos (OOD) | DeepSeek-R1-Distill-Llama-8B Clean & Adversarial | ROC-AUC | 0,9979 |
| Forense sobre LLM abiertos 2025-2026 estrictamente no vistos (OOD) | Idem | TPR@5%FPR | 0,994 |

La model card compara el FPR del 5,2 % con el 49,5 % atribuido a `desklib` en la misma auditoria ESL, lo que supone una reduccion de 9,4 veces. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU: segun el autor, 55,4 ms por secuencia de 64 tokens en FP32 con ONNX, lo que permite procesar texto sin GPU.
- Memoria: el modelo en FP16 ONNX ocupa 285,8 MB en disco; en FP32 ONNX, 571,2 MB. El uso de VRAM en GPU depende del runtime, pero con 149,6 millones de parametros el peso en memoria ronda unos 0,3 GB en FP16 y 0,6 GB en FP32, mas las activaciones de la secuencia (hasta 2.048 tokens).
- GPU: cabe con holgura en cualquier GPU consumer, incluidas RTX 3060, RTX 4090 o GPUs integradas; tambien en A100 y H100 para despliegue de alto throughput.
- Opciones de despliegue: `tamarillo-guardrails[onnx]`, ONNX Runtime, PyTorch `transformers>=4.48.0` (con `attn_implementation="eager"`), Transformers.js, y el repo declara compatibilidad con Hugging Face Text Embeddings Inference y endpoints para clasificacion.
- Latencia: 55,4 ms por 64 tokens en CPU FP32 como referencia del autor; no se han publicado cifras de throughput por lotes ni latencias en GPU.
- Formato recomendado para produccion: FP16 ONNX por el equilibrado entre tamano y precision.

## Comparativa con modelos similares

Los datos comparativos disponibles proceden unicamente de la model card. No se dispone de especificaciones verificadas de competidores en la informacion proporcionada.

| Modelo | Parametros | Contexto | FPR en humanos ESL (OOD) | Licencia | Notas |
|---|---|---|---|---|---|
| Tamarillo/ai-text-forensics-guard-small-en | 149,6 M | 2.048 tokens | 5,25 % @ 0,50 | Apache-2.0 | Datos del autor; robusto frente a humanizacion adversarial |
| desklib (detector citado en la model card) | No disponible | No disponible | 49,5 % | No disponible | Dato citado por Tamarillo como referencia |
| Otros detectores de texto IA en la misma categoria | No disponible | No disponible | No disponible | No disponible | No se incluyen en la informacion disponible |

## Limitaciones y advertencias

- Sesgos: el modelo solo fue entrenado y evaluado en ingles; cualquier texto en otro idioma queda fuera de alcance.
- Falsos positivos: aun con un FPR del 5,25 % sobre ensayos ESL, uno de cada veinte textos humanos de ese perfil podria marcarse como IA con umbral 0,50; en escenarios sancionadores conviene subir el umbral o combinar con revision humana.
- Falsos negativos: la model card no publica el FPR por separado ni la tasa de acierto sobre texto humano estandar fuera de los datasets OOD indicados; no hay datos sobre ataques de evasion mas sofisticados que la humanizacion de segundo pase.
- Alucinacion: no aplica como modelo generativo, pero si el riesgo de puntuaciones confiadas sobre textos ambiguos o demasiado breves, dado que la evidencia forense con pocos tokens es debil.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados; must not usarse como unica prueba en decisiones disciplinarias sin clausula de contestacion; la longitud maxima de 2.048 tokens implica truncar documentos largos, por lo que habria que segmentar el texto.
- Repositorio de 3,0 GB con artefactos ONNX que pueden inflar el traspaso de peso en despliegues con ancho de banda limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Demo en Space (WASM en navegador): https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- SDK en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset propio: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Datasets de entrenamiento: https://huggingface.co/datasets/liamdugan/raid , https://huggingface.co/datasets/yaful/MAGE , https://huggingface.co/datasets/ChristophSchuhmann/essays-with-instructions
- Dataset de auditoria ESL: https://huggingface.co/datasets/chillies/ielts-writing-task2-essays
