# SusanHill/zils-mini-vl1

## Resumen

zils-mini-vl1 es un ajuste fino mediante LoRA del modelo Valen-Team/Valen-Decision-1.5-4B, que a su vez es un fine-tune de Qwen/Qwen3.5-4B. Lo desarrolla el usuario SusanHill y se publica bajo licencia Apache-2.0. El modelo está orientado a tareas de decisión: tool calling, razonamiento, clasificación de texto y recuperación de información, según se desprende de la composición del conjunto de datos de entrenamiento declarado en la model card.

El modelo cuenta con 4.539.265.536 parámetros (aproximadamente 4,5 mil millones) almacenados en formato safetensors, con un repositorio de 9,1 GB. La nomenclatura "vl" en el identificador sugiere capacidades de visión-lenguaje, aunque la model card no documenta explícitamente ningún componente de visión ni arquitectura multimodal, por lo que esta capacidad no puede confirmarse con la información disponible.

La relevancia del modelo radica en su especialización en tareas de decisión y clasificación sobre una base Qwen3.5, con licencia permisiva para uso comercial. No obstante, la información publicada es muy escasa: no se detallan hiperparámetros de entrenamiento, composición exacta del dataset, idiomas soportados ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B, según model card); detalles no disponibles |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.5-4B, según indica la model card al describir el modelo base como un fine-tune de Qwen/Qwen3.5-4B. Sobre esa base, zils-mini-vl1 se entrena mediante LoRA (Low-Rank Adaptation) sobre Valen-Team/Valen-Decision-1.5-4B. No se especifican el rango del adaptador, la tasa de aprendizaje, el número de pasos ni el número total de tokens de entrenamiento.

El conjunto de datos de entrenamiento declarado se compone de ítems de decisión de la partición de train pública, agrupados en cinco categorías: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se documenta si hubo RLHF, DPO ni ninguna otra fase de alineación posterior al ajuste supervisado, ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento sobre preguntas de sentido común y matemáticas (GSM8K figura en el dataset de entrenamiento).
- Tool calling / function calling, entrenado con datos de Glaive.
- Clasificación de texto en dominios de lenguaje natural (inferencia textual, similitud semántica) y de recuperación de intención (CLINC, Banking77).
- Análisis de sentimiento, emoción, ironía y sarcasmo.
- Tareas de recuperación y clasificación de documentos (20 Newsgroups, QNLI).
- Capacidad multimodal (visión): no confirmada; el identificador "vl" lo sugiere pero la model card no lo documenta.
- Soporte multilingüe: no disponible.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Clasificación de intenciones en asistentes conversacionales: el ajuste sobre CLINC y Banking77 lo hace adecuado para enrutar consultas de usuario a la intención correcta en dominios bancarios y de atención al cliente.
- Enrutamiento de herramientas en agentes: al haberse entrenado con Glaive, puede seleccionar y emitir llamadas a funciones dentro de un pipeline de agentes con tool calling.
- Análisis de sentimiento y detección de sarcasmo en redes sociales o reseñas: el entrenamiento en datos de emoción, ironía y sarcasmo permite usarlo como clasificador de tonalidad en moderación de contenido.
- Verificación de coherencia textual (NLI): útil para detectar contradicciones entre documentos, por ejemplo en pipelines de control de calidad documental con MNLI/ANLI/RTE.
- Respuesta a preguntas de sentido común: adecuado para tareas de QA corto donde se requiere razonamiento sobre conocimiento cotidiano (SIQA, PIQA, CSQA).
- Clasificación temática de documentos: el entrenamiento en 20 Newsgroups permite categorizar noticias o tickets por temática en sistemas de gestión documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54 mil millones de parámetros, en fp16 requiere aproximadamente 9 GB de VRAM; en cuantización de 8 bits, unos 4,5-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para fp16 con contexto largo; RTX 4090, RTX 3090 o A10G para fp16 en contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB o más, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: al incluir código personalizado (tag custom_code) y derivar de Qwen3.5, se recomienda usar transformers con trust_remote_code; vLLM, TGI, llama.cpp u Ollama requerirían conversión a GGUF o soporte específico de la arquitectura, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-vl1 | 4,54 B | No disponible | Apache-2.0 | Hugging Face |
| Valen-Team/Valen-Decision-1.5-4B (base) | ~4 B | No disponible | Apache-2.0 (según model card) | Hugging Face |
| Qwen/Qwen3.5-4B (base raíz) | ~4 B | No disponible | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La información publicada es mínima: no hay evaluación de calidad, benchmarks ni documentación de hiperparámetros, lo que dificulta validar su rendimiento real.
- Riesgo de alucinación inherente a los modelos de 4 B de parámetros, especialmente en tareas de razonamiento abierto y matemáticas.
- Idiomas soportados no documentados; no se garantiza un comportamiento correcto fuera del inglés, dado el origen de los datasets de entrenamiento.
- La capacidad de visión no está confirmada pese al sufijo "vl" del identificador; no debe asumirse en producción.
- El uso de código personalizado (custom_code) implica ejecutar código del autor al cargar el modelo; conviene revisarlo antes de desplegarlo.
- Aunque la licencia es Apache-2.0, el modelo base y su predecesor podrían imponer condiciones adicionales; conviene verificar las licencias de Valen-Decision-1.5-4B y Qwen3.5-4B antes de un uso comercial.
- Con solo 23 descargas y 0 likes, el modelo carece de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-vl1
- Modelo base: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-4B
