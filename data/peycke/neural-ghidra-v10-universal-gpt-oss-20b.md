# peycke/neural-ghidra-v10-universal-gpt-oss-20b

## Resumen

Neural-Ghidra v10 Universal (también denominado Halftone v10) es un ajuste fino de GPT-OSS-20B desarrollado por Zane Peycke (usuario `peycke`) en el marco de la competición White Circle Halo. El modelo está entrenado para una tarea muy específica de interpretabilidad mecanicista: escribir funciones en Python capaces de predecir señales internas de otro modelo de lenguaje (en los experimentos publicados, Qwen3-4B). El objetivo es que investigadores puedan editar reglas, probarlas sobre texto nuevo y medir si el modelo auditado sigue funcionando cuando utiliza esas predicciones.

El modelo parte de GPT-OSS-20B en BF16 y continúa el entrenamiento desde un ajuste previo del mismo autor (`peycke/neural-ghidra-v8-5-universal-gpt-oss-20b`). Cuenta con 20.914.757.184 parámetros y un repositorio de 41,9 GB en formato safetensors, compatible con la librería `transformers`. La licencia es Apache 2.0.

Su relevancia es acotada pero clara: no es un modelo de propósito general, sino una herramienta de investigación para sustituir señales internas de un transformer por funciones generadas automáticamente y evaluar el impacto en el comportamiento del modelo auditado. Los resultados publicados muestran una mejora sustancial en la puntuación de predicción de señales respecto al GPT-OSS base, aunque con matices frente a métodos alternativos como la búsqueda por tokens (token lookup).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en GPT-OSS-20B (no se detalla la configuración interna en la información disponible) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados están en safetensors; el modelo base se distribuye en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GPT-OSS-20B, un transformer de 20.900 millones de parámetros. El entrenamiento de esta etapa se realizó con Halo offline GRPO y la función de pérdida DAPO durante 450 pasos sobre dos GPU B200 de Modal, con semilla 8101. Los pesos publicados incluyen el adaptador LoRA ya fusionado.

Los datos de entrenamiento están en el fichero `halo_train_v10/grpo_universal_v10.jsonl` del dataset `peycke/neural-ghidra-v2-datasets`, que contiene 2.886 grupos de ocho completaciones con sus recompensas. La tarea de entrenamiento es la generación de funciones Python que predicen señales internas de otro modelo; el refuerzo se aplica sobre la calidad de esas predicciones. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición del corpus ni detalles sobre la arquitectura interna de GPT-OSS-20B (número de capas, atención, etc.).

## Capacidades

- Generación de código Python orientado a predecir señales internas de modelos de lenguaje.
- Razonamiento sobre reglas editables: el modelo produce funciones que un investigador puede modificar y volver a probar.
- Ajuste por refuerzo (GRPO con pérdida DAPO) para optimizar la puntuación de predicción de señales.
- Integración con el pipeline Halo para sustituir señales en un modelo auditado y medir el impacto en tareas de código.
- Soporte de conversación multi-turno (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecanicista: generar funciones que aproximen señales internas de un modelo (por ejemplo, Qwen3-4B) y sustituirlas para estudiar qué información codifican.
- Auditoría de circuitos internos: editar una regla generada, aplicarla a texto nuevo y comprobar si el modelo auditado mantiene su comportamiento, aislando la contribución de una señal concreta.
- Experimentos de ablación controlada: comparar el rendimiento del modelo auditado con señales intactas, desactivadas, aproximadas por búsqueda de tokens o aproximadas por las funciones generadas.
- Reproducción de resultados de la competición Halo: ejecutar el pipeline documentado en `REPRODUCE.md` sobre las 120 señales de Qwen3-4B y verificar la puntuación de predicción.
- Generación de código de análisis para pipelines de experimentación: producir scripts Python que calculen señales a partir de activaciones o tokens, integrables en flujos de evaluación propios.
- Docencia y formación en interpretabilidad: usar las funciones generadas como material didáctico para explicar cómo se aproximan señales internas y qué límites tiene esa aproximación.
- Evaluación comparativa de métodos de sustitución de señales: medir en tareas de código (por ejemplo, los 164 problemas reportados) si las funciones generadas superan a la búsqueda por tokens en distintos modelos auditados.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a la tarea específica de predicción de señales y a su efecto en tareas de código, no a benchmarks estándar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks convencionales en la información disponible.

| Evaluación | Resultado |
|---|---|
| Puntuación de predicción en 120 señales reservadas de Qwen3-4B (GPT-OSS base) | −0,0134 |
| Puntuación de predicción en 120 señales reservadas de Qwen3-4B (v10) | 0,1870 |
| Problemas de código resueltos por Qwen3-4B con señales intactas (164 problemas) | 99 |
| Problemas resueltos con señales desactivadas | 11 |
| Problemas resueltos con sustitución por búsqueda de tokens | 35 |
| Problemas resueltos con funciones generadas por v10 | 68 |

Condiciones: misma tarea Halo, una GPU B200, tres semillas de decodificación. Se sustituyeron 9.216 señales en Qwen3-4B. La búsqueda por tokens superó a las funciones generadas en matemáticas; en coding con Qwen3.6-35B ambos métodos empataron.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 20.900 millones de parámetros, en BF16 se requieren aproximadamente 42 GB de VRAM, y en cuantizaciones de 8 bits o 4 bits el requisito baja aproximadamente a 21 GB y 11-12 GB respectivamente (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el autor reporta entrenamiento en B200; para inferencia son adecuadas A100 80 GB, H100 80 GB y B200. En consumer, una RTX 4090 (24 GB) solo admitiría cuantizaciones de 8 bits o inferiores.
- Cabe en GPU consumer: sí, en cuantizaciones de 4-8 bits, siempre que se disponga de suficiente VRAM; no en BF16 con 24 GB.
- Opciones de despliegue: `transformers` (librería declarada); el Hub indica `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de una comparativa publicada con modelos de la misma categoría. La model card menciona como referencia el GPT-OSS-20B base y la búsqueda por tokens (token lookup) como método alternativo de sustitución de señales, pero no ofrece una tabla comparativa formal con otros modelos.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neural-ghidra-v10-universal-gpt-oss-20b | 20,9 B | no disponible | Predicción de señales internas | Apache 2.0 | Hugging Face |
| GPT-OSS-20B BF16 (base) | 20,9 B | no disponible | Propósito general | no disponible en la información | Hugging Face (unsloth) |
| neural-ghidra-v8-5-universal-gpt-oss-20b (predecesor) | no disponible | no disponible | Predicción de señales internas | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Una regla puede predecir una señal sin explicar la causa de una decisión: la aproximación no equivale a una explicación causal.
- El código generado debe tratarse como no confiable y ejecutarse en aislamiento.
- El rendimiento es inferior a la búsqueda por tokens en tareas de matemáticas según los resultados del autor.
- El modelo está especializado en una tarea muy concreta; su uso como modelo de propósito general no está validado.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (GPT-OSS-20B) puede tener condiciones adicionales que conviene revisar antes de un despliegue en producción.
- Solo 2 descargas y 0 likes en el Hub en la fecha de consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peycke/neural-ghidra-v10-universal-gpt-oss-20b
- Modelo predecesor: https://huggingface.co/peycke/neural-ghidra-v8-5-universal-gpt-oss-20b
- Modelo base GPT-OSS-20B BF16: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/peycke/neural-ghidra-v2-datasets
- Demo interactiva (Space): https://huggingface.co/spaces/peycke/halftone
- Resultados completos (research brief): https://github.com/ZanePeycke/halo/blob/work/projects/halftone/HALFTONE_RESEARCH_BRIEF.md
- Guía de reproducción: https://github.com/ZanePeycke/halo/blob/work/projects/halftone/REPRODUCE.md
- Fuentes: https://github.com/ZanePeycke/halo/blob/work/projects/halftone/SOURCES.md
- Resultados de las 120 señales: https://github.com/ZanePeycke/halo/blob/work/projects/halftone/results/release/stock_halo_120.json
