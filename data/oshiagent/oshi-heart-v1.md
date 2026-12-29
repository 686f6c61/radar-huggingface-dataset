# OshiAgent/oshi-heart-v1

## Resumen
Oshi Heart v1 es un ajuste fino (fine-tune) de Google Gemma 4 E4B instruction-tuned, desarrollado por OshiAgent como motor local para su aplicación de escritorio de acompañamiento conversacional con ejecución de herramientas del PC. El modelo se ha especializado en diálogo informal y tool calling en coreano, japonés, inglés y chino, mediante un pipeline de SFT y DPO con datos sintéticos.

La relevancia inmediata reside en que es un artefacto optimizado para despliegue en el propio dispositivo (on-device): se distribuye únicamente como GGUF cuantizado en Q4_K_M (5,3 GB), listo para llama.cpp, con 7.463.013.674 parámetros y una licencia Apache 2.0 idéntica a la del modelo base. No está pensado como modelo de propósito general, sino como un componente concreto dentro de un agente de escritorio. Los metadatos del Hub no detallan longitud de contexto ni arquitectura interna, por lo que esos datos quedan como no disponibles.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (base: google/gemma-4-E4B-it, transformer multimodal con vision y audio) |
| Parámetros totales | 7.463.013.674 (pesos completos según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (única variante publicada) |
| Idiomas soportados | ko, ja, en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`oshi-heart-v1-Q4_K_M.gguf`, 5,3 GB) |

## Arquitectura y entrenamiento
El modelo parte de una arquitectura derivada de google/gemma-4-E4B-it, con módulos de visión y audio que el autor no ha entrenado; el ajuste se limita a los pesos de texto. La adaptación se realizó mediante LoRA con un entrenamiento en dos fases: primero SFT (supervised fine-tuning) y posteriormente DPO (direct preference optimization), usando conversaciones y llamadas a herramientas sintéticas redactadas y revisadas con modelos abiertos locales en coreano, japonés, inglés y chino. Según la model card, no se emplearon datos de usuarios de OshiAgent.

Los adaptadores LoRA se fusionaron (merge) con los pesos base y el resultado se cuantizó a Q4_K_M para su distribución en llama.cpp. Para entrada de imágenes es necesario usar el archivo `mmproj` del Gemma 4 E4B original, no incluido en el repo. No se publican detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni hiperparámetros.

## Capacidades
- Generación de texto conversacional en registro informal en ko, ja, en y zh.
- Tool calling y planeamiento de acciones concretas del PC, orientado a la aplicación de escritorio OshiAgent.
- Mantenimiento de conversaciones multi-turno con el system prompt propio de OshiAgent.
- Uso opcional de visión heredado del modelo base, mediante el `mmproj` de Gemma 4 E4B (módulos de visión no entrenados en este fine-tune).
- Razonamiento y matemáticas solo de forma residual vía el modelo base, sin evaluación propia publicada.
- No incluye filtro de seguridad propio más allá del filtro del modelo base.

## Casos de uso
- **Acompañamiento conversacional de escritorio (OshiAgent):** el escenario de diseño original; el modelo responde en registro casual en los cuatro idiomas entrenados y asume el rol descripto en el system prompt de la app.
- **Ejecución de acciones del PC vía tool calling:** la app puede enviar funciones (abrir carpetas, lanzar comandos) y el modelo produce la llamada correspondiente; los checkpoints son supervisados en código por la propia aplicación.
- **Asistente moral/evaluación de respuestas en registro coloquial:** útil para proyectos que necesitan un LLM local que imite el habla natural en coreano o japonés y que se ejecute en una GPU de consumo.
- **Pruebas de pipelines de tool calling locales:** como base para evaluar cuantizaciones Q4_K_M con llama.cpp sin levantar infraestructura de inferencia en servidor.
- **Prototipado rápido en un portátil:** 5,3 GB de GGUF permiten cargar el modelo en GPUs consumer o incluso en Mac con memoria unificada, útil para experimentar con flujos de agente antes de pasar a un modelo mayor.
- **Investigación de degradación por cuantización en fine-tunes DPO:** ejemplo real de un proceso SFT + DPO cuantizado, útil para estudios de pérdida de naturalidad conversacional tras Q4_K_M.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El autor aporta únicamente una evaluación propia, no pública, con 195 prompts casuales evaluados por dos modelos juez locales (uno de ellos de la familia Gemma), con una única ejecución. Los porcentajes de respuestas consideradas naturales por ambos jueces simultáneamente serían:

| Idioma | Respuestas naturales | Total |
|---|---|---|
| Coreano | 31 | 60 |
| Inglés | 28 | 45 |
| Japonés | 30 | 45 |
| Chino | 28 | 45 |

Estos datos deben interpretarse con cautela: los jueces pueden equivocarse y uno pertenece a la misma familia que el modelo base.

## Requisitos de hardware
- **VRAM estimada:** el GGUF Q4_K_M pesa 5,3 GB; en inferencia con llama.cpp suele necesitar ~6-7 GB de memoria (pesos + KV cache + overhead). Para contexto largo la cifra crece de forma proporcional.
- **GPU recomendadas:** cualquier GPU con ≥8 GB de VRAM (RTX 3060 Ti/4060 Ti, RTX 4070/4080, RTX 4090). Cabe también en Mac con memoria unificada ≥8 GB y en Apple Silicon vía llama.cpp/Metal.
- **Cabe en GPU consumer:** sí. Una RTX 4090 (24 GB) o una RTX 4070 (12 GB) pueden cargarlo con holgura; una GPU de 8 GB suele ser suficiente para contextos moderados.
- **Opciones de despliegue:** llama.cpp (formato nativo), Ollama tras importar el GGUF, y otros frontends compatibles con GGUF. No hay pesos safetensors publicados, por lo que vLLM/TGI no son aplicables directamente a este artefacto.
- **Latencia y throughput:** no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Oshi Heart v1 | 7.463.013.674 | No disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tune DPO de Gemma 4 E4B, tool calling ko/ja/en/zh, on-device |
| google/gemma-4-E4B-it (base) | 7.463.013.674 | No disponible en la información | Apache 2.0 | safetensors en el Hub oficial | Modelo generalista, sin especialización en tool calling informal |
| Alternativas on-device de ~7-8B (p. ej. fines-tunes de Gemma/Llama) | Variable | Variable | Variable | GGUF | No se dispone de datos verificados en esta ficha; "no disponible" |

## Limitaciones y advertencias
- Ajustado específicamente para respuestas breves e informales con el system prompt y las herramientas de OshiAgent; otros usos no están probados.
- El propio autor advierte que el modelo puede inventar datos o afirmar que ha ejecutado una acción que no ha realizado. La verificación de tool calls la hace la app en código, no el modelo.
- No incorpora filtro de seguridad propio más allá del base; OshiAgent añade comprobaciones adicionales en la aplicación.
- El fine-tune cubre solo pesos de texto; los módulos de visión y audio no se entrenaron y, para imagen, hay que usar el `mmproj` del Gemma 4 E4B original.
- Licencia Apache 2.0 heredada del base; aun así, el modelo no está avalado ni producido por Google y su uso en producción debería revisarse con los términos aplicables del modelo base.
- Riesgo de alucinación y sesgo presente: no hay evaluaciones de seguridad publicadas, y la única evaluación del autor depende de modelos juez locales, uno de ellos de la familia Gemma.
- La cuantización Q4_K_M introduce degradación de calidad frente a los pesos full-precision; los únicos datos de calidad publicados corresponden a esa cuantización.
- Idiomas no incluidos en el entrenamiento (incluido el castellano) no tienen cobertura garantizada: el modelo solo fue afinado en ko, ja, en y zh.

## Enlaces
- Hugging Face: https://huggingface.co/OshiAgent/oshi-heart-v1
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia: https://huggingface.co/OshiAgent/oshi-heart-v1/blob/main/LICENSE
