# positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq

## Resumen

Este repositorio contiene una build cuantizada en GPTQ de 4 bits del modelo `mistralai/Ministral-3-8B-Instruct-2512`, publicada por Positron AI. Se trata de un artefacto derivado del modelo base de Mistral AI, orientado a inferencia en GPU con menor huella de memoria que la versión original en bf16, manteniendo la licencia Apache 2.0 del modelo fuente.

El modelo base es un modelo de generación de texto de tipo instruct, de aproximadamente 8.000 millones de parámetros según su denominación, pensado para tareas conversacionales y de instrucciones. La build de Positron AI aplica cuantización GPTQ de 4 bits con grupo de 64 y cuantización simétrica, calibrada sobre un conjunto de 256 muestras de conversaciones multiturno con longitud de secuencia 2048.

Su relevancia radica en que permite desplegar el modelo base en hardware con menos VRAM que la versión bf16, con un formato compatible con el ecosistema `transformers` y con endpoints. No obstante, la model card no publica métricas de calidad, por lo que la degradación introducida por la cuantización debe validarse antes de usar en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, según la nomenclatura del modelo) |
| Parametros totales | no disponible (el nombre del modelo indica 8B, dato no verificado) |
| Parametros activos | no disponible (no es un modelo MoE según la model card: expertos MoE por token = n/a) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4 bits, grupo de 64, simétrica, `desc_act` desactivado, damp 0,05 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizados en GPTQ) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura del modelo base en la documentación proporcionada. La model card del artefacto cuantizado no describe la arquitectura interna (tipo de atención, capas, mecanismos de normalización, etc.) ni los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO). El único dato estructural explícito es que no se trata de un modelo MoE, ya que el campo de expertos MoE por token figura como no aplicable.

Lo que sí está documentado es el proceso de cuantización: se partió de la precisión bf16 del modelo base y se aplicó GPTQ de 4 bits con grupo de 64, cuantización simétrica y sin `desc_act`. La calibración se realizó con el conjunto `calib-instruct-multiturn-2048`, que aplica la plantilla de chat a filas de mensajes, con 256 muestras y longitud de secuencia 2048. La cadena de herramientas empleada fue GPTQModel 7.3.4, transformers 5.12.1, torch 2.9.1 y CUDA 12.8. Las activaciones no se cuantizan.

## Capacidades

- Generación de texto conversacional en formato instruct, según la etiqueta `conversational` y la plantilla de chat aplicada durante la calibración.
- Generación de texto general mediante el pipeline `text-generation`.
- Compatibilidad con endpoints, según la etiqueta `endpoints_compatible`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en GPU de gama media: la versión GPTQ de 4 bits reduce el requisito de VRAM frente al modelo en bf16, lo que permite servir el modelo en tarjetas con menos memoria para tareas de generación de texto conversacional.
- Prototipado de asistentes conversacionales: al estar calibrado con una plantilla de chat multiturno, el artefacto es adecuado para probar flujos de conversación con historial antes de escalar a la versión de mayor precisión.
- Integración en pipelines basados en `transformers`: el repositorio usa la librería `transformers` y pesos safetensors, lo que facilita su carga en entornos Python existentes sin cambios de formato.
- Servicio de inferencia compatible con endpoints: la etiqueta `endpoints_compatible` indica que puede desplegarse en infraestructuras de endpoints gestionados.
- Evaluación comparativa de cuantizaciones: útil para comparar la calidad de GPTQ 4 bits frente a bf16 u otros formatos cuantizados antes de fijar una configuración de producción.
- Generación de texto por lotes en entornos con límite de memoria: la menor huella de pesos permite procesar lotes mayores o ejecutar el modelo junto a otros servicios en la misma GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no reporta métricas de rendimiento ni de calidad (ni divergencia KL, ni precisión, ni perplejidad) y que las validaciones se gestionan internamente en Positron AI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio es de 6,2 GB, lo que da una referencia del espacio en disco de los pesos cuantizados, pero no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifica hardware objetivo; la model card indica `n/a` en hardware target y runtime).
- Opciones de despliegue: `transformers` (librería declarada) y endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq | no disponible (nombre indica 8B) | no disponible | GPTQ 4 bits | Apache 2.0 | Hugging Face, 60 descargas |
| mistralai/Ministral-3-8B-Instruct-2512 (base) | no disponible (nombre indica 8B) | no disponible | bf16 | Apache 2.0 | Hugging Face (modelo base referenciado) |
| Otras alternativas de 8B instruct | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es con el modelo base del que deriva; no se dispone de datos de rendimiento ni de especificaciones detalladas de terceros en la información proporcionada.

## Limitaciones y advertencias

- La cuantización GPTQ de 4 bits introduce una pérdida de precisión frente al modelo en bf16; la model card no publica métricas que cuantifiquen esa degradación, por lo que debe validarse en el caso de uso concreto.
- La model card recomienda comparar este artefacto con el modelo original y con otros formatos cuantizados antes de desplegarlo en producción.
- Riesgo de alucinación: no disponible como dato específico; es una característica general de los modelos de generación de texto que debe evaluarse empíricamente.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible (no se documentan ni la ventana de contexto ni los idiomas soportados).
- Restricciones de licencia: Apache 2.0, con la indicación de que las restricciones de uso del modelo original siguen aplicándose.
- El artefacto tiene un uso muy limitado en la comunidad (60 descargas, 1 like) y fue publicado en 2026-12-11, por lo que la validación externa es escasa.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/positron-ai/mistralai_Ministral-3-8B-Instruct-2512-ingest-best-gptq
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
