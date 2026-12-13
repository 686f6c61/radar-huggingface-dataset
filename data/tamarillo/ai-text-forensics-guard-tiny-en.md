# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en es un clasificador de texto disenado para detectar si un texto en ingles ha sido generado por un modelo de lenguaje o escrito por un humano. Lo desarrolla Tamarillo y se presenta como la version 2.1 de su familia de detectores forenses, con un enfoque explicito en robustez frente a "humanizadores" adversarios y en la reduccion de falsos positivos sobre textos de hablantes no nativos de ingles. Se construye sobre el encoder ModernBERT de 32 millones de parametros jhu-clsp/ettin-encoder-32m, afinado como ModernBertForSequenceClassification con dos etiquetas (0 = humano, 1 = ai_generated).

El modelo resuelve un problema concreto de observabilidad y guardrails: integrar un detector de procedencia textual ligero que pueda ejecutarse en CPU o incluso en el navegador sin dependencias de codigo remoto. Con 32,0 millones de parametros, 2.048 tokens de contexto entrenado y 8.192 nativos por RoPE, ofrece un equilibrio entre coste computacional y rendimiento fuera de distribucion, con un ROC-AUC medio de 0,9676 en el benchmark compuesto OOD-6 declarado por el autor.

Su relevancia actual radica en que la deteccion de texto IA se ha vuelto fragil frente a reescritores automaticos y sesgada contra hablantes no nativos. Este modelo ataca ambos frentes con destilacion de caracteristicas desde un modelo mayor de 396 millones de parametros y un esquema de entrenamiento con BCE balanceada para baja tasa de falsos positivos. La licencia Apache-2.0 y los formatos ONNX y safetensors facilitan su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), ModernBertForSequenceClassification |
| Parametros totales | 32.031.746 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens entrenados; 8.192 nativos por RoPE |
| Tipos de cuantizacion | FP32, FP16, INT8 (ONNX); safetensors en transformers |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Tarea | text-classification (0 = human, 1 = ai_generated) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros, derivado de jhu-clsp/ettin-encoder-32m y adaptado a clasificacion binaria de secuencias. Emplea atencion con RoPE que permite extender el contexto hasta 8.192 tokens, aunque el entrenamiento se realizo con 2.048 tokens. La cabeza de clasificacion produce logits para las clases human y ai_generated, y el autor declara que todas las metricas se calculan con softmax sin calibrar (T = 1.0).

El entrenamiento combina varios datasets: Tamarillo/ai-text-forensics-2026, liamdugan/raid, yaful/MAGE y ChristophSchuhmann/essays-with-instructions. La innovacion principal de la version 2.1 es la destilacion de conocimiento desde el modelo base-en de 396 millones de parametros, que incluye destilacion de caracteristicas en la penultima capa (1024 dimensiones), destilacion de logits suaves, una BCE balanceada orientada a baja tasa de falsos positivos (fp_weight = 1.40) y una KL emparejada sobre textos humanizados. Segun el autor, este esquema eleva el ROC-AUC medio OOD-6 de 0,9468 (v2) a 0,9676 (v2.1) y multiplica por 8,3 la TPR@5%FPR en dominios RAID no vistos como recetas y poesia. No se especifica el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO, algo poco habitual en un clasificador.

## Capacidades

- Clasificacion binaria de procedencia textual: distingue texto humano de texto generado por IA en ingles.
- Deteccion robusta frente a humanizadores adversarios, segun el benchmark Humanizer-2026 declarado por el autor.
- Deteccion de texto generado por familias de modelos no vistas durante el entrenamiento, como DeepSeek-R1-Distill-Llama-8B.
- Baja tasa de falsos positivos sobre ensayos humanos de hablantes no nativos de ingles (IELTS ESL).
- Soporte de contexto largo: 2.048 tokens entrenados y hasta 8.192 nativos por RoPE.
- Ejecucion en navegador mediante ONNX y Transformers.js (61,3 MB en FP16).
- Integracion con text-embeddings-inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido generado por usuarios: el modelo puede etiquetar envios de texto como potencialmente generados por IA antes de publicacion, con un coste de inferencia de milisegundos en CPU que permite filtrar en tiempo real.
- Guardrail en pipelines de LLM: integrado como paso de verificacion posterior a la generacion, permite marcar respuestas sinteticas en sistemas de observabilidad o auditoria, gracias a su licencia Apache-2.0 y su formato ONNX.
- Deteccion de fraude academico: clasificacion de ensayos y trabajos, con la ventaja de una tasa de falsos positivos del 4,75% sobre ensayos ESL humanos, muy inferior a la de detectores comerciales segun los datos del autor.
- Verificacion de originalidad en medios: comprobacion de articulos y comunicados para detectar contenido generado automaticamente antes de su publicacion.
- Analisis forense de documentos: revision de correos, informes o contratos para identificar secciones generadas por IA en flujos de investigacion interna.
- Filtrado en datasets de entrenamiento: limpieza de corpus recopilados de la web para separar texto humano de texto sintetico antes de usarlo en el entrenamiento de otros modelos.
- Ejecucion en el navegador: la version ONNX FP16 de 61,3 MB permite clasificar texto localmente en aplicaciones web sin enviar datos a un servidor, util para herramientas de privacidad.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (softmax sin calibrar, T = 1.0). No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| OOD-6 compuesto (media macro no ponderada) | ROC-AUC medio | 0,9676 |
| OOD-6 compuesto (media macro no ponderada) | TPR@5%FPR medio | 0,8583 |
| Humanized AI vs. IELTS ESL (OOD, n=1.500) | ROC-AUC | 0,9916 |
| Humanized AI vs. IELTS ESL (OOD, n=1.500) | TPR@5%FPR | 0,9833 |
| Humanized AI vs. IELTS ESL (OOD, n=1.500) | Macro-F1 | 0,9372 |
| Auditoria de falsos positivos en ensayos ESL humanos (n=1.200) | FPR@0,50 | 0,0475 |
| DeepSeek-R1-Distill-Llama-8B limpio y adversarial (OOD, n=1.554) | ROC-AUC | 0,997 |
| DeepSeek-R1-Distill-Llama-8B limpio y adversarial (OOD, n=1.554) | TPR@5%FPR | 0,994 |

El autor compara estos resultados con versiones anteriores de la familia: la v2 obtenia 0,9468 de ROC-AUC medio OOD-6, y los modelos mayores small-en (0,966) y base-en (0,971) quedan cerca del tiny-en v2.1 pese a ser 4,7 y 12,4 veces mas grandes respectivamente.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para el modelo completo; en la practica cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU con latencias declaradas de 9,1 ms en FP32 y 8,6 ms en INT8.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) y en dispositivos de borde.
- Despliegue: transformers (>= 4.48.0), ONNX Runtime, Transformers.js en navegador, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: el autor declara 9,1 ms por inferencia en CPU FP32 y 8,6 ms en INT8; el tamano del artefacto ONNX FP16 para navegador es de 61,3 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo tiny-en v2.1 (este modelo) | 32,0M | 2.048 (8K nativo) | 0,9676 | Apache-2.0 | Hugging Face, ONNX |
| Tamarillo small-en v2 | no disponible | no disponible | 0,966 | Apache-2.0 | Hugging Face |
| Tamarillo base-en v2 | 396M | no disponible | 0,971 | Apache-2.0 | Hugging Face |
| desklib/ai-text-detector-v1.01 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| fakespot | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El autor solo aporta datos comparativos de FPR sobre ensayos ESL humanos: 4,75% para este modelo frente a 49,5% de desklib/ai-text-detector-v1.01 y 24,8% de fakespot. No se dispone de datos de benchmarks completos de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es un clasificador binario: no explica el motivo de la clasificacion ni aporta evidencia textual.
- Riesgo de alucinacion no aplica (no genera texto), pero si de clasificaciones erroneas en generos no representados en el entrenamiento.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- Aunque la tasa de falsos positivos sobre ensayos ESL es baja (4,75%), sigue existiendo y puede penalizar a hablantes no nativos en contextos de alta exigencia.
- La ventana de entrenamiento es de 2.048 tokens; textos mas largos requieren truncado o fragmentacion, lo que puede degradar la deteccion.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios muy alejados de los datos de entrenamiento.
- La deteccion de texto humanizado por herramientas desconocidas puede degradarse fuera de los conjuntos evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite forense multimodal: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Version small-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Version base-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
- Dataset forense: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Dataset RAID: https://huggingface.co/datasets/liamdugan/raid
- Dataset MAGE: https://huggingface.co/datasets/yaful/MAGE
