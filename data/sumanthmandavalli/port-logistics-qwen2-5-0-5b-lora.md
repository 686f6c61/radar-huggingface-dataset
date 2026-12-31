# sumanthmandavalli/port-logistics-qwen2.5-0.5b-lora

## Resumen

port-logistics-qwen2.5-0.5b-lora es un adaptador LoRA publicado por el usuario sumanthmandavalli sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, orientado a responder preguntas sobre puertos, transporte marítimo y logística. El adaptador se entrenó con el conjunto de datos sumanthmandavalli/port-logistics-qa y se distribuye en formato PEFT con pesos safetensors, bajo licencia Apache 2.0.

El problema que resuelve es la especialización de un modelo pequeño (0,5B parámetros) para vocabulario técnico del sector portuario (por ejemplo, demurrage, VGM), donde el modelo base sin ajuste tiene un rendimiento muy bajo en precisión factual (20,7% en términos vistos) y en generación (2,9% de aprobados). Tras el ajuste LoRA, el adaptador eleva la precisión en opción múltiple al 97,8% en términos vistos y al 91,5% en términos no vistos, y la tasa de aprobados en generación al 96,4%.

Es relevante porque demuestra que un ajuste LoRA de solo 8,8 millones de parámetros entrenables (1,75% del modelo) y unos 30 minutos en una GPU de portátil de 6 GB puede convertir un modelo de 0,5B en un asistente de dominio funcional para consultas concisas en inglés. No obstante, su utilidad queda limitada a inglés y a los términos cubiertos en el entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 0,5B en el modelo base; 8,8M entrenables en el adaptador (1,75% del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado sobre todas las proyecciones de atención y MLP del modelo base Qwen2.5-0.5B-Instruct. El adaptador contiene 8,8 millones de parámetros entrenables, un 1,75% del total del modelo. El entrenamiento usó una tasa de aprendizaje de 2e-4, 3 épocas y un tamaño de lote de 8 con 2 pasos de acumulación de gradiente. La pérdida se calculó únicamente sobre los tokens de respuesta, con un 50% de texto de dominio mezclado en los datos. El proceso completo requirió aproximadamente 30 minutos en una GPU RTX 4050 de portátil con 6 GB de VRAM.

El conjunto de datos de entrenamiento es sumanthmandavalli/port-logistics-qa, un dataset de preguntas y respuestas sobre puertos, transporte marítimo y logística. La model card indica que, para la evaluación, se reservaron términos "no vistos" que se excluyeron del ajuste fino, lo que permite medir la generalización a vocabulario de dominio no memorizado. No se mencionan técnicas de RLHF, DPO ni otros métodos de alineación adicionales.

## Capacidades

- Generación de texto conversacional en inglés sobre dominio portuario y logístico.
- Respuesta a preguntas técnicas sobre términos del sector (por ejemplo, demurrage, VGM).
- Formato de chat mediante plantilla de conversación de Qwen2.5 (`apply_chat_template`).
- Respuestas concisas con un mensaje de sistema de dominio ("port and logistics domain assistant").
- Fusión del adaptador en el modelo base para obtener un modelo independiente sin PEFT (`--merge-to merged_model`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Consultas de glosario portuario: el modelo responde preguntas directas sobre términos como demurrage o VGM con alta precisión en términos vistos (86,2%), adecuado para asistentes internos de consulta rápida.
- Formación de personal nuevo en logística: puede actuar como tutor de preguntas frecuentes sobre vocabulario de transporte marítimo, reduciendo la carga de consultas repetitivas al equipo senior.
- Integración en herramientas de atención al cliente: dado su pequeño tamaño (0,5B) y su formato conversacional, puede desplegarse en entornos con recursos limitados para resolver dudas de primer nivel en inglés.
- Clasificación y respuesta en opción múltiple: su rendimiento del 97,8% en opción múltiple en términos vistos permite usarlo como componente de sistemas de evaluación o cribado de preguntas de dominio.
- Prototipado rápido de asistentes especializados: el adaptador se entrenó en 30 minutos en una GPU de 6 GB, lo que lo convierte en una plantilla viable para crear adaptadores de dominio similares con pocos recursos.
- Modo interactivo local: el repositorio incluye `inference.py` con modo interactivo, útil para pruebas locales en equipos sin infraestructura de servidor.

## Benchmarks y rendimiento

Resultados en evaluaciones con datos reservados; los términos "unseen" se excluyeron del ajuste fino.

| Modelo | Bits/char ↓ | MC all | MC unseen | Fact acc seen | Fact acc unseen | Gen pass all |
|---|---|---|---|---|---|---|
| Qwen2.5-0.5B zero-shot | 0,783 | 62,5% | 66,2% | 20,7% | 18,2% | 2,9% |
| + LoRA (este adaptador) | 0,304 | 97,8% | 91,5% | 86,2% | 9,1% | 96,4% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento se realizó en una GPU de 6 GB, por lo que la inferencia en precisión completa del modelo de 0,5B debería caber holgadamente en 6 GB, aunque no se publican cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada; el único dato es la RTX 4050 de portátil (6 GB) usada para entrenar.
- Cabe en GPU de consumo: sí, según el dato de entrenamiento en RTX 4050 (6 GB); no se especifican otras GPU de consumo.
- Opciones de despliegue: PEFT con `AutoPeftModelForCausalLM` y `transformers`; el repositorio incluye `inference.py` y una opción de fusión del adaptador (`--merge-to merged_model`) para producir un modelo independiente sin PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| port-logistics-qwen2.5-0.5b-lora | 0,5B base + 8,8M LoRA | No disponible | Apache 2.0 | Hugging Face (PEFT) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de dominio logístico | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es frente al modelo base Qwen2.5-0.5B-Instruct sin ajuste, con los resultados de la tabla de benchmarks. No se dispone de información sobre otros adaptadores o modelos comparables de dominio logístico.

## Limitaciones y advertencias

- Alucinación en términos no vistos: en hechos sobre términos que nunca aparecieron en el ajuste fino, el modelo suele inventar respuestas en el estilo aprendido (solo 1 de 11 correctas; precisión factual del 9,1% en términos no vistos).
- Confusión de conceptos: la model card señala que confundió demurrage con detention en una pregunta reformulada.
- Idioma: solo soportado en inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto: no se especifica; depende del modelo base.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento.
- Advertencia de producción: el rendimiento decae drásticamente fuera del vocabulario de entrenamiento, por lo que no debe usarse como fuente autoritativa para términos o normativa no cubiertos en el dataset.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sumanthmandavalli/port-logistics-qwen2.5-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sumanthmandavalli/port-logistics-qa
- Script de inferencia: `inference.py` incluido en el repositorio del adaptador
- Resultados de evaluación: carpeta `eval/` del repositorio del adaptador
