# rrivera1849/style-aware-paraphraser-mistral7b

## Resumen

Style-Aware Paraphraser (Mistral-7B + DPO) es un modelo de parafraseo con conciencia de estilo desarrollado por rrivera1849 como publicación oficial del artículo *Attacks on Machine-Text Detectors Retain Stylistic Fingerprints* (ICML, arXiv:2505.14608). Parte de `mistralai/Mistral-7B-Instruct-v0.3` y se entrena en dos etapas sobre el Reddit Million Users Dataset para reescribir paráfrasis generadas por Mistral-7B imitando el estilo de un autor humano concreto, especificado mediante 16 textos de referencia.

El problema que aborda es la detección de texto generado por máquina: el modelo actúa como parafraseador adversarial capaz de reducir la AUROC de una suite de nueve detectores hasta aproximadamente 0,55 a escala de un documento por autor, evadiendo también detectores basados en estilo. Es relevante ahora porque la investigación sobre límites de la detección de texto sintético y el desarrollo de defensas (incluido el régimen de detección multi-documento) dependen de ataques realistas y reproducibles.

El modelo tiene 7.248.023.552 parámetros, una ventana de contexto heredada de Mistral-7B-Instruct-v0.3, licencia Apache 2.0 y está orientado exclusivamente al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3) con ajuste LoRA (r=32, α=64, dropout=0.1) y posterior DPO |
| Parametros totales | 7.248.023.552 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste de `mistralai/Mistral-7B-Instruct-v0.3`, un transformer decoder-only denso de 7.248 millones de parámetros. El entrenamiento consta de dos etapas sobre el Reddit Million Users Dataset (Khan et al. 2021): primero un SFT con LoRA (r=32, α=64, dropout=0.1, lr=2e-5, 1 epoch) sobre triples de instrucción que mapean paráfrasis de Mistral-7B de un comentario de vuelta al estilo del autor original, condicionado a 16 ejemplares del autor; después un DPO guiado por detector (β=5, lr=1e-6, 3 epochs, cosine decay), donde la señal de recompensa proviene de un clasificador `roberta-base` entrenado para discriminar las salidas del modelo SFT de texto humano genuino.

La innovación técnica principal es el uso de un detector como función de recompensa dentro del DPO: el candidato "más humano" según el clasificador se convierte en `chosen` y un candidato aleatorio distinto en `rejected`. El modelo está diseñado para invocarse de forma iterativa (3 rondas, 10 candidatos por ronda, top-5 por similitud coseno SBERT), según el recetario de inferencia de la model card y el notebook de demostración del repositorio.

## Capacidades

- Parafraseo con conciencia de estilo: reescribe texto generado por máquina imitando el estilo de un autor humano definido por 16 textos de referencia.
- Transformación adversarial de texto máquina: reduce la detectabilidad del texto sintético frente a detectores automáticos, incluidos los basados en estilo.
- Refinamiento iterativo: soporta un bucle de generación y reranking (3 iteraciones, 10 muestras, top-5 por SBERT) para mejorar la fidelidad estilística.
- Condicionamiento por ejemplares: acepta 16 textos de referencia del autor objetivo como contexto de estilo.
- Generación de texto en inglés: pipeline `text-generation` con `transformers` y compatibilidad con `text-generation-inference` y endpoints.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Investigación sobre detección de texto sintético: stress-testing de detectores de texto máquina, midiendo cómo cae la AUROC de una suite de nueve detectores cuando se aplica este parafraseador adversarial a escala de un documento por autor.
- Estudio de rasgos estilísticos supervivientes: análisis de qué características de estilo persisten tras un parafraseo agresivo, usando las salidas del modelo y los conjuntos de datos publicados de salidas en tres dominios (Reddit, Amazon, Blogs).
- Desarrollo de defensas: generación de datos adversarios para entrenar detectores más robustos, incluido el régimen de detección multi-documento que el artículo argumenta como necesario.
- Evaluación de autenticidad en plataformas: simulación de ataques controlados para calibrar umbrales y políticas de moderación antes de desplegarlas.
- Reproducción de resultados académicos: ejecución del pipeline de inferencia con el banco de autores publicado (36.000 filas, 12.000 autores × 3 generadores) para replicar la Tabla 1 y la Figura 1 del artículo.
- Análisis forense de estilo: comparación de paráfrasis generadas con el texto original para estudiar la transferencia de estilo entre dominios (funciona bien en reseñas de Amazon, peor en blogs).

## Benchmarks y rendimiento

La model card reporta la evaluación del ataque a N=1 documento por autor (Reddit), con el detector más fuerte de la suite de nueve:

| Método | Max AUROC(1) (menor = mejor ataque) |
|---|---:|
| Sin ataque | ≈ 1.00 |
| Ours (este modelo) | ≈ 0.55 |

Fuente: Figura 1, panel izquierdo del artículo. El mismo hallazgo se mantiene en Amazon y Blogs (dominios no vistos en entrenamiento). El ataque es el único método evaluado que evade todos los detectores, incluidos los basados en estilo, a escala de documento único. Cuando N crece por encima de ~25, las distribuciones vuelven a ser separables y la detección se recupera. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 14,5 GB en safetensors (pesos en precisión completa/bf16), por lo que la inferencia en bf16 requiere aproximadamente 14-16 GB de VRAM.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU de 24 GB (RTX 4090, A10G, L4) o superior (A100 40/80 GB, H100) permite inferencia en bf16 sin cuantizar.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090 en bf16; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan soportes para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. El pipeline de ataque completo (5 paráfrasis de Mistral-7B más 3 iteraciones de 10 muestras con reranking SBERT) multiplica el coste de inferencia respecto a una generación única.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| style-aware-paraphraser-mistral7b | 7,25 B | No disponible (heredado de Mistral-7B-Instruct-v0.3) | Parafraseo adversarial con conciencia de estilo (SFT + DPO guiado por detector) | Apache 2.0 | Hugging Face, 387 descargas, 1 like |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32.768 tokens (modelo base) | Instrucción general | Apache 2.0 | Hugging Face |
| Parafraseadores genéricos basados en LLM (p. ej. prompts de parafraseo con Mistral-7B) | 7,25 B | 32.768 tokens | Parafraseo sin condicionamiento de estilo | Apache 2.0 | Uso mediante prompt |

No se dispone de datos comparativos de rendimiento frente a alternativas específicas de parafraseo adversarial en la información proporcionada; la comparación se limita al modelo base y a enfoques de parafraseo por prompt.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado sobre Reddit Million Users Dataset, por lo que hereda los sesgos de ese corpus y de Mistral-7B-Instruct-v0.3.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un parafraseador condicionado a ejemplares, puede desviarse del contenido original en favor del estilo.
- Limitaciones de contexto e idioma: solo inglés; mejor rendimiento en texto tipo redes sociales (comentarios de Reddit de 32-128 tokens). La transferencia a reseñas de Amazon es buena y a blogs peor; para texto largo se recomienda dividir en párrafos y refinar cada uno (Chunk & Merge, Apéndice L del artículo).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card declara usos prohibidos: producir contenido para engañar a lectores, evaluadores o plataformas sobre si fue escrito por un humano (deshonestidad académica, ghostwriting, evasión de sistemas de moderación o autenticidad cuyos términos lo prohíban), suplantar a una persona real concreta y producción masiva de contenido sintético para spam, manipulación o abuso.
- Caveat para producción: es un modelo de doble uso; la responsabilidad del uso posterior recae en el usuario. El ataque deja de ser efectivo cuando N supera ~25 documentos por autor, momento en que la detección se recupera.
- Dependencia de pipeline: el uso previsto requiere un proceso de dos etapas (paráfrasis previa con Mistral-7B y refinamiento iterativo con este modelo), lo que incrementa la complejidad y el coste de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/style-aware-paraphraser-mistral7b
- Artículo (arXiv): https://arxiv.org/abs/2505.14608v3
- Repositorio de código: https://github.com/rrivera1849/style-aware-paraphrasing
- Dataset author bank: https://huggingface.co/datasets/rrivera1849/style-aware-paraphraser-author-bank-reddit
- Dataset de salidas: https://huggingface.co/datasets/rrivera1849/style-aware-paraphraser-outputs
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
