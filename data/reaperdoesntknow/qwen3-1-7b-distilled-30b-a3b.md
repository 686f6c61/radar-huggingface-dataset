# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B STEM Proof Distilled (DISC v3) es un modelo de lenguaje causal de aproximadamente 2.031 millones de parámetros desarrollado por el usuario reaperdoesntknow (Reaperdoesntrun) bajo la división de investigación de Convergent Intelligence LLC. Se trata de un destilado del modelo profesor Qwen3-30B-A3B-Instruct-2507 sobre el modelo base Qwen3-1.7B, entrenado específicamente con 6.122 muestras de cadena de razonamiento (chain-of-thought) de dominios STEM: física, álgebra lineal, electromagnetismo, biología molecular, fisiología, mecánica clásica, ecuaciones diferenciales, ingeniería y matemáticas.

El modelo aborda un problema concreto de la destilación de conocimiento clásica: el tratamiento uniforme de todos los tokens durante el entrenamiento. La propuesta del autor es una destilación informada por discrepancia (DISC) que identifica los "pivotes de razonamiento" mediante un operador de discrepancia discreta aplicado a la secuencia de divergencia KL token a token, amplificando el peso de destilación en esos puntos de transición estructural. Se complementa con suavizado de límites en tokens de alta entropía del estudiante y una regularización basada en energía de discrepancia.

Es relevante para quienes necesitan un modelo pequeño (1.7B) orientado a razonamiento estructurado en STEM y desplegable en entornos de borde, con licencia Apache 2.0 y compatible con el ecosistema transformers. La longitud de contexto de entrenamiento es de solo 1.024 tokens, lo que limita su uso a derivaciones relativamente cortas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal language model (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2.031M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (contexto de entrenamiento); contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo no documenta GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3 causal language model, un transformer decoder-only con atención causal estándar, heredada directamente de Qwen/Qwen3-1.7B. El modelo se entrenó en precisión bf16 con un contexto de 1.024 tokens. El profesor es Qwen3-30B-A3B-Instruct-2507, un modelo MoE, pero el estudiante es denso.

El entrenamiento emplea una metodología propietaria denominada destilación de conocimiento informada por discrepancia (DISC v3), con tres componentes. Primero, una entropía cruzada ponderada por prueba: los tokens dentro del tramo de derivación (delimitado por `Proof:` hasta `Final Answer:`) reciben mayor peso, con un énfasis que decae linealmente de 2,5× a 1,5× a lo largo del entrenamiento. Segundo, una destilación ponderada por discrepancia: se calcula la divergencia KL token a token entre profesor y estudiante, se aplica un operador de discrepancia discreta para detectar saltos locales (pivotes de razonamiento, umbral media + 2σ) y se amplifica su peso de destilación 3,0×, mientras los tokens de desacuerdo suave mantienen peso estándar. Tercero, una regularización de energía de discrepancia (λ = 0,02) que penaliza la degradación estructural en los pivotes incluso cuando la pérdida media baja. Adicionalmente, se aplica suavizado de límites en tokens del estudiante con entropía superior a media + 1σ, sustituyendo sus logits por una media de vecindad de 3 tokens antes de calcular la KL.

El objetivo combinado es L = 0,55 · CE_weighted + 0,45 · KD_disc + 0,02 · E_disc, con temperatura de destilación 2,0. Hiperparámetros: 1 época, 5.815 muestras de entrenamiento y 307 de evaluación, batch efectivo 8 mediante acumulación de gradiente, optimizador AdamW, weight decay 0,01, learning rate 1,5e-5 con decaimiento coseno y 30 pasos de warmup, gradient clipping 1,0. El dataset agrega 10 conjuntos CoT de 0xZee, con predominio de física (2.254 muestras) y álgebra lineal (667).

## Capacidades

- Generación de texto causal con énfasis en cadenas de razonamiento estructuradas (derivaciones tipo prueba).
- Razonamiento matemático y físico: álgebra lineal, mecánica clásica, electromagnetismo, ecuaciones diferenciales.
- Razonamiento en ingeniería, biología molecular y fisiología a nivel de resolución de problemas con CoT.
- Producción de derivaciones con estructura explícita `Proof:` / `Final Answer:`.
- Conversación multi-turno básica (el autor etiqueta el modelo como "conversational").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible; el modelo genera CoT pero no se documenta un modo agente.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documenta modo thinking con etiquetas think, visión ni audio.

## Casos de uso

- Tutoría de resolución de problemas STEM: el modelo genera derivaciones paso a paso con estructura de prueba, adecuado para asistir a estudiantes en física o cálculo donde se valora el procedimiento y no solo la respuesta final.
- Generación de explicaciones técnicas en documentación: puede redactar derivaciones de conceptos de mecánica o electromagnetismo para manuales y material didáctico, dado su entrenamiento en CoT de esas áreas.
- Preprocesamiento de razonamiento en pipelines educativos: al ser un modelo de 1.7B, puede ejecutarse localmente para generar borradores de soluciones que luego se validan con un modelo mayor o con un verificador simbólico.
- Despliegue en borde y dispositivos con recursos limitados: sus ~2.031M de parámetros y licencia Apache 2.0 permiten integrarlo en aplicaciones de escritorio o entornos embebidos con GPU modesta para asistencia matemática offline.
- Filtrado y clasificación de problemas STEM: puede usarse para generar cadenas de razonamiento que ayuden a etiquetar o priorizar problemas en un corpus, aprovechando su especialización en dominios concretos.
- Prototipado rápido de asistentes de ingeniería: para pruebas de concepto donde se necesita un modelo pequeño que razone sobre ecuaciones diferenciales o álgebra lineal sin infraestructura de servidor grande.
- Investigación en destilación: sirve como referencia reproducible de la técnica DISC v3 para estudiar el efecto de la ponderación por pivotes de razonamiento en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos (2.031M parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, alrededor de 5-6 GB para contextos de 1.024 tokens.
- VRAM en cuantización de 8 bits: no disponible oficialmente; estimación orientativa de ~2,1 GB para pesos, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; en fp16 el requisito es similar.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag del repo), endpoints compatibles; llama.cpp, Ollama y vLLM no están documentados en la información disponible, aunque al ser safetensors de Qwen3 podrían requerir conversión.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este) | ~2.031M | 1.024 (entrenamiento) | CoT STEM destilado | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | ~1.7B | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales (MoE) | no disponible en la información | Instrucción general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Contexto de entrenamiento muy corto (1.024 tokens): las derivaciones largas o conversaciones extensas pueden truncarse o degradarse.
- Modelo entrenado exclusivamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Entrenado con solo 6.122 muestras y 1 época: riesgo de sobreajuste a los estilos de los datasets CoT de 0xZee y de menor generalización fuera de esos dominios.
- Riesgo de alucinación en pasos intermedios de derivaciones: el énfasis en estructura de prueba no garantiza corrección matemática; conviene validar con herramientas simbólicas.
- No se documentan evaluaciones de sesgo, seguridad ni robustez adversarial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia de los datasets de entrenamiento si se usa en producción.
- No se publican cuantizaciones GGUF ni versiones para llama.cpp/Ollama, lo que puede complicar el despliegue en entornos sin GPU.
- El nombre del modelo ("Distilled-30B-A3B") puede inducir a confusión: el modelo tiene ~2.031M de parámetros, no 30B; el 30B-A3B corresponde al profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de mecánica teórica: https://huggingface.co/datasets/0xZee/dataset-CoT-Theoretical-Mechanics-307
- Dataset de álgebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
- Dataset de electromagnetismo: https://huggingface.co/datasets/0xZee/dataset-CoT-Electromagnetism-580
- Dataset de biología molecular: https://huggingface.co/datasets/0xZee/dataset-CoT-Molecular-Biology-71
- Dataset de fisiología: https://huggingface.co/datasets/0xZee/dataset-CoT-Physiology-114
- Dataset de mecánica clásica: https://huggingface.co/datasets/0xZee/dataset-CoT-Classical-Mechanics-343
- Dataset de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset de física: https://huggingface.co/datasets/0xZee/dataset-CoT-Physics-2254
- Dataset de ingeniería: https://huggingface.co/datasets/0xZee/dataset-CoT-Engineering-574
- Dataset de matemáticas: https://huggingface.co/datasets/0xZee/dataset-CoT-mathematics
