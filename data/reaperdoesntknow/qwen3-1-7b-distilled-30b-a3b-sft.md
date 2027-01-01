# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1.700 millones de parámetros publicado por el usuario reaperdoesntknow (etiquetado como trabajo de Convergent Intelligence LLC) sobre la arquitectura Qwen3. Se construye en dos fases: primero una destilación de conocimiento desde el profesor MoE Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de cadena de pensamiento STEM, y después un ajuste supervisado (SFT) sobre datos de instrucciones legales (Alignment-Lab-AI/Lawyer-Instruct). La propuesta del autor es separar "aprender a razonar" (destilación) de "aprender sobre qué razonar" (SFT).

El resultado es un modelo pequeño, orientado a despliegue en el borde ("edge"), que conserva el conocimiento de un profesor de 30B totales y ~3B activos pero se ejecuta como un transformer denso sin enrutamiento MoE. Su interés práctico reside en la técnica de pérdida ponderada por la prueba (proof-weighted cross-entropy) combinada con divergencia KL a temperatura 2.0, y en su reducido huella de memoria: 2.031.739.904 parámetros en pesos y un repositorio de 4,1 GB en safetensors, lo que permite inferencia en GPUs de consumo.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no hay información publicada sobre benchmarks, cuantizaciones ni plantilla de chat más allá de los formatos de entrenamiento descritos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), destilado de un profesor MoE Qwen3-30B-A3B |
| Parámetros totales | 2.031.739.904 (~1,7B según el autor; 2,03B en metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso; el profesor MoE tenía 30B totales y ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B y se entrena en dos etapas secuenciales. La etapa 1 es una destilación de conocimiento desde Qwen3-30B-A3B-Instruct-2507 (MoE, 30B totales, ~3B activos) usando 6.122 muestras STEM de cadena de pensamiento procedentes de 12 subconjuntos de 0xZee (Física 2.254, Álgebra lineal 667, Ecuaciones diferenciales 636, Electromagnetismo 580, Matemáticas 576, Ingeniería 574, Mecánica clásica 343, Mecánica teórica 307, Cálculo avanzado 268, Física moderna 177, Fisiología 114 y Biología molecular 71), divididas 95/5 en entrenamiento (5.815) y evaluación (307) con semilla 42. La función de pérdida combina dos términos: cross-entropy ponderada por tokens de la derivación (55 %, con peso que decae linealmente de 2,5x a 1,5x) y divergencia KL entre las distribuciones del estudiante y del profesor a temperatura 2,0 escalada por T² (45 %). La etapa se ejecutó durante 1 época con AdamW (weight decay 0,01), tasa de aprendizaje 1,5e-5 → 1e-6 con decaimiento coseno y 30 pasos de calentamiento, batch efectivo de 8 (1 × 8 de acumulación de gradiente), clipping de gradiente 1,0 y precisión bf16. El checkpoint resultante se publica como reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled.

La etapa 2 aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct (pares instrucción/respuesta legales, split 95/5), durante 1 época, con batch efectivo de 8 (2 × 4 de acumulación de gradiente). El formato de instrucción empleado es `### Instruction:` / `### Response:`. La justificación del autor es que el razonamiento jurídico reutiliza las estructuras de encadenamiento lógico, manejo de excepciones y argumentación previamente aprendidas en las derivaciones STEM, de modo que la segunda etapa transfiere patrones de razonamiento en lugar de memorizar plantillas. No se indican datos sobre número total de tokens de entrenamiento, RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento matemático y científico orientado a derivaciones paso a paso (física, matemáticas, ingeniería, biología) aprendido en la etapa de destilación.
- Producción de cadenas de pensamiento estructuradas en el formato `Problem:` / `Proof:` / `Final Answer:`, utilizable para generar explicaciones intermedias verificables.
- Razonamiento jurídico básico e instrucciones sobre conceptos legales, análisis de casos e interpretación normativa, adquirido por SFT sobre Lawyer-Instruct.
- Seguimiento de instrucciones simples en el formato `### Instruction:` / `### Response:`.
- Capacidad multilingüe: no disponible fuera del inglés (el modelo está etiquetado exclusivamente como `en`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso autónomo: no disponibles como características documentadas; el multi-paso se limita al encadenamiento explícito dentro de la derivación generada.
- Modo de razonamiento (etiquetas think): no documentado en la información disponible.
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente de resolución de problemas STEM con explicación intermedia: el modelo genera `Problem:` / `Proof:` / `Final Answer:` y permite al usuario revisar y auditar cada paso de la derivación, lo que encaja con su entrenamiento específico en física, cálculo, mecánica y biología molecular.
- Generador de borradores de derivaciones para profesores: como herramienta de apoyo a la creación de ejercicios y soluciones comentadas de asignaturas universitarias de físicas, ingeniería o matemáticas, sujeto a revisión humana por el riesgo de alucinación.
- Tutoría interactiva en el borde: al ser un modelo denso de ~1,7B parámetros con pesos de 4,1 GB, puede desplegarse en un portátil o en una GPU de consumo para sesiones locales sin dependencia de red.
- Asistencia jurídica de primer nivel en inglés: dado su SFT sobre Lawyer-Instruct, sirve para resúmenes de conceptos legales, explicación de cláusulas o borradores de argumentación cuando no se requiere asesoría legal vinculante.
- Filtrado y razonamiento previo para cadenas de procesamiento (proxy de destilación): como modelo compacto que sigue las mismas pautas de derivación que su profesor MoE, puede usarse para etiquetar o preclasificar problemas científicos en pipelines de evaluación antes de pasar a modelos mayores.
- Generación de datos sintéticos de razonamiento en inglés: su formato de salida determinista facilita crear pares (pregunta, derivación, respuesta) en un entorno local controlado para posteriores análisis de calidad.
- Prototipado de instruct-tuning en investigación: es un ejemplo reproducible de una receta de dos etapas (destilación con pérdida ponderada + SFT de dominio) que se puede adaptar a otros dominios y fuentes de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, GSM8K, HumanEval ni de evaluaciones específicas de razonamiento científico o jurídico para este checkpoint.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 4-5 GB para los pesos (2,03B parámetros) más la caché KV, que depende de la longitud de contexto (no disponible).
- VRAM estimada en cuantización de 8 bits: ~2,5-3 GB; en 4 bits: ~1,5-2 GB (estimaciones aproximadas; el autor no publica versiones cuantizadas).
- GPU recomendadas: una RTX 3060 de 12 GB, RTX 4070/4080 o RTX 4090 lo ejecutan con holgura en bf16 o 8 bits. GPU de centro de datos (A100, H100) no aprisiona el modelo, pero puede usarse para procesado en lote. GPU integradas y CPU son posibles con cuantización de 4 bits, aunque con latencia mayor.
- Opciones de despliegue: los pesos están en safetensors, compatibles con Transformers, vLLM (si la plantilla de chat del modelo se adapta), Text Generation Inference y llama.cpp tras conversión a GGUF. El autor no publica formatos GGUF ni Ollama.
- Latencia y throughput: no disponible. No se han publicado mediciones de tokens por segundo ni tiempos de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B (base original) | ~1,7B denso | No disponible en esta ficha | Apache 2.0 | No destilado; Qwen3-1.7B es el punto de partida del entrenamiento |
| Qwen3-30B-A3B-Instruct-2507 (profesor MoE) | 30B totales / ~3B activos | No disponible en esta ficha | No disponible | Fuente de los logits en la destilación; mayor capacidad pero requiere mucha más memoria y enrutamiento MoE |
| Qwen3-1.7B-STEM-Proof-Distilled (etapa 1) | ~1,7B | No disponible en esta ficha | No disponible | Mismo autor; solo destilación STEM, sin SFT legal; publica el backbone de razonamiento intermedio |
| Este modelo (SFT) | 2,03B | No disponible | Apache 2.0 | Añade SFT jurídico e instrucciones sobre el modelo destilado |

No hay datos de rendimiento comparativo (benchmarks) publicados para ninguno de los modelos en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al estar entrenado principalmente con datos científicos y jurídicos en inglés, puede mostrar un sesgo hacia terminología académica y jurídica anglosajona.
- Riesgo de alucinación: el propio autor menciona que la destilación estándar puede producir pasos intermedios plausibles pero incorrectos; el diseño de la pérdida busca mitigar esto, pero no garantiza corrección en derivaciones fuera de las áreas cubiertas por el dataset (física, matemáticas, ingeniería, biología, derecho). No hay evaluación publicada que mida la tasa de error.
- Limitaciones de idioma: solo se soporta inglés según la etiqueta `language: en`; no hay datos de rendimiento en castellano ni en otros idiomas.
- Limitaciones de contexto: no hay longitud de contexto publicada; no asumir que hereda la ventana nativa de Qwen3 sin verificación.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo se apoya en datos y pesos de terceros (Qwen3, 0xZee, Alignment-Lab-AI/Lawyer-Instruct y KK04/LogicInference_OA) cuyas licencias deben verificarse por separado antes de utilizarlo en producción.
- Uso jurídico: el SFT sobre Lawyer-Instruct es un ajuste de dominio sobre un base de 1,7B; no debe usarse como sustituto de asesoramiento legal profesional. Las respuestas pueden ser imprecisas en jurisdicciones distintas de la contemplada en los datos.
- Plantilla de chat: no hay una plantilla de chat publicada para inferencia; los únicos formatos documentados son los de entrenamiento (`Problem:`/`Proof:`/`Final Answer:` y `### Instruction:`/`### Response:`), lo que puede complicar la integración con APIs estándar.
- Modelo de investigación: publicación de un autor individual sin métricas de evaluación ni versiones cuantizadas; riesgo bajo de mantenimiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor de destilación (Qwen3-30B-A3B-Instruct-2507): https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Perfil del proveedor de datasets STEM: https://huggingface.co/0xZee
- Dataset de SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Documentación de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
