# yujie11112222/evo-decision-text-4b-v1

## Resumen

evo-decision-text-4b-v1 es un modelo de 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) publicado por el usuario yujie11112222 en Hugging Face. No es un modelo generativo de propósito general, sino un motor de decisiones tipadas ("typed decision engine"): recibe un estado (`state`) y un conjunto de preguntas tipadas —primitivas de elección múltiple (`choice`) o de sí/no (`noul`) con criterios explícitos— y devuelve una respuesta por pregunta junto con una probabilidad para cada opción suministrada. Esta especialización lo aleja de los asistentes conversacionales habituales y lo orienta a tareas de clasificación y enrutamiento estructurado.

El modelo se construye como un ajuste fino continuado sobre PelaAI/KnowLine-4B-Gen5.5, usando LoRA de rango 32 sobre todos los targets, con una tasa de aprendizaje de 1e-4, schedule coseno y 400 pasos, fusionado posteriormente en los pesos base. El entrenamiento emplea un conjunto curado de aproximadamente 195.000 filas de tareas de decisión provenientes de fuentes públicas, con procedencia registrada por fila.

Su relevancia actual radica en el enfoque de producto: en lugar de competir en generación abierta, empaqueta el modelo con un servidor propio (`torchcast_decision/`) que expone endpoints `/v1/systemone`, `/health` y `/v1/models`, y publica resultados de una suite de evaluación propia (Decision Index 0.3) con 140.620 peticiones. La licencia Apache-2.0 tanto del modelo base como del paquete de servido facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de Qwen3.5, tag `qwen3_5`); no se detalla si es densa o MoE |
| Parametros totales | 4.539.265.536 (dato real de safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la configuracion de servido usa `MAX_BATCH_TOKENS=65536` por lote, no por secuencia) |
| Tipos de cuantizacion | no disponible (la model card solo menciona ejecucion en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base y paquete de servido) |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de PelaAI/KnowLine-4B-Gen5.5, un transformer de la familia Qwen3.5 (tag `qwen3_5`), y se ajusta mediante LoRA de rango 32 aplicado a todos los targets, con learning rate 1e-4, schedule coseno y 400 pasos de entrenamiento; los adaptadores se fusionan en los pesos base, por lo que el artefacto publicado es un modelo denso completo de 4,54 mil millones de parámetros. El pipeline declarado es `image-text-to-text`, lo que sugiere capacidad de entrada multimodal, aunque la model card no describe el tratamiento de imágenes.

El conjunto de entrenamiento es un dataset curado de tareas de decisión de unas 195.000 filas, construido a partir de fuentes públicas con procedencia por fila y sin filas de evaluación de leaderboards. La innovación técnica destacable no está en el entrenamiento sino en el motor de inferencia empaquetado (`torchcast_decision`): renderizado bidireccional de una sola pasada, soporte de `flash-linear-attention` y `causal_conv1d`, y un formato de salida tipado con probabilidades por opción. El autor reporta una latencia de aproximadamente 43 ms por petición en una RTX PRO 5000 Blackwell de 48 GB con transformers 5.2.0, torch 2.11.0+cu130 y bf16.

## Capacidades

- Decisión tipada: responde preguntas `choice` (elección múltiple) y `noul` (sí/no) devolviendo la opción elegida y una probabilidad para cada opción ofrecida.
- Salida estructurada con probabilidades: permite umbralizar, calibrar y auditar decisiones, no solo obtener una etiqueta.
- Procesamiento de estado y criterios: incorpora un `state` libre y `criteria` explícitos por pregunta, lo que permite condicionar la decisión sin reentrenar.
- Servido como API: paquete `torchcast_decision` con endpoints `/v1/systemone`, `/health` y `/v1/models`.
- Procesamiento por lotes: configuración de referencia con `MAX_BATCH_TOKENS=65536` y chunk de batch de 64.
- Entrada multimodal: el pipeline declarado es `image-text-to-text`, aunque no se documenta el uso práctico de imágenes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo está orientado a una pasada de decisión).
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible (salvo la mención genérica a image-text-to-text).

## Casos de uso

- Enrutamiento de tickets de soporte: dado el texto de una incidencia como `state` y preguntas tipadas como "¿es una solicitud de reembolso?" (`noul`) o "¿tono del cliente?" (`choice` entre enfadado, neutro, satisfecho), el modelo devuelve probabilidades que permiten derivar a colas distintas con umbrales configurables.
- Moderación y clasificación de contenido: usar preguntas `noul` con criterios explícitos ("¿contiene datos personales?", "¿es spam?") para obtener señales probabilísticas auditables en lugar de etiquetas opacas.
- Triaje en atención al cliente automatizada: el motor devuelve en una sola llamada varias decisiones (intención, urgencia, tono), lo que reduce el número de invocaciones frente a un LLM generativo y encaja en pipelines de baja latencia (≈43 ms por petición reportados).
- Validación de formularios y datos: preguntas `choice` sobre campos de un registro para detectar inconsistencias o clasificar categorías antes de persistir en base de datos.
- Sistemas de recomendación con reglas: combinar la probabilidad por opción con reglas de negocio para decidir la siguiente acción en un flujo (por ejemplo, ofrecer descuento, escalar a humano o cerrar el caso).
- Evaluación de políticas internas: dado un caso como `state`, plantear preguntas de cumplimiento normativo con criterios documentados y registrar las probabilidades como evidencia de la decisión.
- Investigación en calibración: el formato de salida con probabilidades por opción y la publicación de la suite Decision Index 0.3 (140.620 peticiones) permiten reproducir y re-puntuar resultados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo se reportan resultados de la suite propia Decision Index 0.3, con las filas completas en el dataset `yujie11112222/evo-decision-text-4b-v1-runs` y el fichero `scores.json`; los valores numéricos no se incluyen en la información disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| Decision Index 0.3 (suite propia) | resultados publicados en el dataset de runs; cifras no incluidas en la información disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 4,54 mil millones de parámetros ocupan aproximadamente 9,1 GB de pesos, más overhead de activaciones y del motor de inferencia; se recomienda un mínimo de 16 GB de VRAM para bf16 con margen.
- GPU validadas: el autor verificó el servido en una RTX PRO 5000 Blackwell de 48 GB con torch 2.11.0+cu130 y transformers 5.2.0.
- GPU consumer: por tamaño de pesos, debería caber en GPUs de 16-24 GB (RTX 4080/4090, RTX 5080/5090) en bf16; no se han publicado pruebas en estas tarjetas.
- Despliegue: el paquete propio `torchcast_decision` con `python -m torchcast_decision.server`; requiere `transformers==5.2.0`, `accelerate`, `flash-linear-attention` y `causal_conv1d`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: aproximadamente 43 ms por petición reportados en la RTX PRO 5000 Blackwell con `TC_GRAPHS=0`; no se publica throughput agregado.
- Nota de despliegue: hay que ejecutar desde la raíz del repositorio o añadirla a `PYTHONPATH`, porque `--model` no añade el paquete a la ruta de módulos.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables de otros motores de decisión tipada en la información proporcionada. Como referencia estructural, se compara con el modelo base y con un LLM generativo de tamaño similar.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| evo-decision-text-4b-v1 | 4,54 B | no disponible | Decisiones tipadas con probabilidades | Apache-2.0 | Hugging Face, 44 descargas |
| PelaAI/KnowLine-4B-Gen5.5 (base) | ~4 B (no confirmado) | no disponible | Generación de texto | no disponible | Hugging Face |
| LLM generativo denso de ~4 B (por ejemplo, Qwen3-4B) | ~4 B | 32k-128k típicamente | Generación abierta, tool calling | Apache-2.0 en varias variantes | Amplia |

La comparación de rendimiento frente a alternativas no está disponible porque el autor solo publica la suite propia y no benchmarks estándar.

## Limitaciones y advertencias

- Modelo de nicho: no es un asistente conversacional general; fuera del formato `state` + `questions` tipadas su comportamiento no está documentado.
- Idiomas: no se declaran idiomas soportados; el rendimiento fuera del inglés (si el dataset de entrenamiento era mayoritariamente inglés) es desconocido.
- Contexto: no se publica la longitud máxima de contexto por secuencia; el valor `MAX_BATCH_TOKENS=65536` es de lote, no de secuencia, y no debe interpretarse como ventana de contexto.
- Sesgos: al entrenarse con un dataset curado de fuentes públicas de tareas de decisión, puede heredar sesgos de esas fuentes; no se documenta ningún análisis de sesgo.
- Alucinación: al ser un motor de decisión restringido a opciones suministradas, el riesgo de texto inventado es bajo, pero las probabilidades pueden estar mal calibradas y no se publica estudio de calibración.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base PelaAI/KnowLine-4B-Gen5.5, que la model card afirma Apache-2.0 sin más detalle.
- Madurez: 44 descargas y 0 likes en el momento de la consulta; autor individual, sin revisión independiente de los resultados del Decision Index.
- Dependencias frágiles: requiere transformers 5.2.0 exacto y paquetes CUDA específicos (`flash-linear-attention`, `causal_conv1d`), lo que complica la reproducibilidad en otros entornos.
- Fecha de creación futura (2026-11-30) en los metadatos de Hugging Face, lo que conviene tener en cuenta al evaluar la trazabilidad del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujie11112222/evo-decision-text-4b-v1
- Dataset de resultados (Decision Index 0.3): https://huggingface.co/datasets/yujie11112222/evo-decision-text-4b-v1-runs
- Modelo base: https://huggingface.co/PelaAI/KnowLine-4B-Gen5.5
