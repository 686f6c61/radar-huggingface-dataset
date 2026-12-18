# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.4

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.4 es un ajuste fino de investigación publicado por el usuario `sympo-paper` sobre `meta-llama/Llama-3.2-3B-Instruct`, entrenado con el método SymPO (optimización de política con pérdidas simétricas) sobre el conjunto UltraFeedback binarizado. El modelo forma parte del material reproducible del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026), y su propósito principal es demostrar que las pérdidas simétricas permiten alinear un modelo de lenguaje cuando una fracción significativa de las etiquetas de preferencia está corrupta.

La particularidad de esta variante concreta es que se entrenó con un 40 % de pares de preferencia con las etiquetas invertidas aleatoriamente (semilla 0), usando una pérdida sigmoide con recorte del recompensa implícita en el intervalo [−10, 10] y β = 0,1. Se inicializa desde `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT`, un ajuste supervisado previo sobre el mismo conjunto de datos, y conserva la plantilla de chat de Llama 3.

Con 3.212.749.824 parámetros (aproximadamente 3,2 mil millones) y pesos en safetensors de 6,4 GB en bfloat16, es un modelo pequeño orientado a experimentación en alineación robusta al ruido, no a despliegue comercial en producción. Su relevancia radica en que ofrece un punto de comparación reproducible para estudiar cómo degradan el ruido de etiquetas en RLHF/DPO y qué métodos lo mitigan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 (aproximadamente 3,2 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Llama 3.2 3B-Instruct soporta 128 K tokens, pero la model card no lo especifica) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | no disponible en la model card (heredados de Llama 3.2, oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3,2 mil millones de parámetros, inicializado desde `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT` (que a su vez parte de `meta-llama/Llama-3.2-3B-Instruct`). No emplea mezcla de expertos ni arquitecturas híbridas SSM/atención lineal: es la arquitectura estándar de Llama 3.2 con atención por grupos (GQA) y tokenizador Llama 3.

El entrenamiento aplica SymPO con pérdida sigmoide sobre el split `train_prefs` de `HuggingFaceH4/ultrafeedback_binarized`. Los hiperparámetros documentados son: β = 0,1; recorte de la recompensa implícita β·log(π/π_ref) al intervalo [−10, 10]; ruido de etiquetas del 40 % (los pares elegido/rechazado se intercambian de forma independiente con probabilidad 0,4, semilla 0); 1 época; tasa de aprendizaje 5e-6; 150 pasos de calentamiento; optimizador AdamW; tamaño de lote 64; longitud máxima 512 tokens y longitud máxima de prompt 256; precisión bfloat16; semilla 0. La innovación técnica es precisamente el uso de una pérdida simétrica (sigmoid) combinada con recorte del reward, que en teoría tolera etiquetas corruptas sin sesgar la política hacia las preferencias erróneas, a diferencia de DPO estándar.

## Capacidades

- Generación de texto conversacional en formato chat, con la plantilla de Llama 3 conservada por el tokenizador.
- Razonamiento de propósito general y respuesta a instrucciones, heredados del modelo base Llama 3.2 3B-Instruct.
- Generación de código y matemáticas básicas a nivel de un modelo de 3 B parámetros (capacidad heredada del base, no evaluada específicamente en esta variante).
- Capacidad multilingüe heredada de Llama 3.2 (8 idiomas oficiales), aunque la model card no declara idiomas explícitamente.
- No se documenta soporte de tool calling, function calling, modo de razonamiento extendido, visión ni audio en la información proporcionada.
- No se documenta capacidad de agentes multi-paso específica para esta variante.

## Casos de uso

- Investigación en alineación robusta al ruido: el modelo sirve como punto de referencia reproducible para medir cómo afecta un 40 % de etiquetas invertidas al rendimiento de un ajuste con pérdida simétrica frente a DPO estándar, usando el código de `nissymori/SymPO`.
- Reproducción de experimentos del artículo TMLR 2026: permite verificar los resultados de la Tabla de comparativas del paper ejecutando el pipeline `train.sample` con este checkpoint como entrada.
- Estudio de métodos de preferencia alternativos: al compartir base y datos con otras variantes del mismo autor (distintos recortes, β o niveles de ruido), facilita comparaciones controladas de hiperparámetros de SymPO.
- Evaluación de robustez de recompensas implícitas: el recorte [−10, 10] hace de este modelo un caso de estudio para analizar cómo el clipping estabiliza el entrenamiento cuando las preferencias son ruidosas.
- Generación de texto conversacional de bajo coste en entornos de laboratorio: con 3,2 B parámetros puede ejecutarse en una GPU de consumo para pruebas cualitativas de respuestas antes de escalar a modelos mayores.
- Docencia y formación en RLHF: el modelo ilustra de forma práctica el efecto del ruido de etiquetas en la optimización de políticas, con hiperparámetros y semilla completamente documentados.
- Base para ajustes posteriores en dominios concretos: al ser un fine-tune de Llama 3.2 3B-Instruct con licencia comunitaria, puede servir de punto de partida para experimentos de alineación en nichos específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de preferencia (por ejemplo, win rate frente a DPO) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 8-10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits (GGUF Q4_K_M): alrededor de 2-2,5 GB.
- GPU recomendadas para bfloat16 completo: A100 40 GB, H100, L40S o RTX 4090 (24 GB) con holgura para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) sin cuantizar y en RTX 3060 12 GB, RTX 4070 o incluso GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); también es convertible a GGUF para llama.cpp/Ollama y a formatos AWQ/GPTQ, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.4 | 3,2 B | no disponible (familia: 128 K) | SymPO con pérdida sigmoide y 40 % de ruido de etiquetas | Llama 3.2 Community License | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K | SFT + RLHF estándar de Meta | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2 B | no disponible | SFT sobre UltraFeedback binarizado (punto de partida de este modelo) | Llama 3.2 Community License | Hugging Face |
| Modelos DPO sobre Llama 3.2 3B (comunidad) | 3,2 B | 128 K | DPO estándar sin tratamiento de ruido | Llama 3.2 Community License | Hugging Face, múltiples variantes |

La comparación relevante es frente al modelo base y al checkpoint SFT del que parte: esta variante añade el entrenamiento SymPO con ruido controlado del 40 %, lo que la hace adecuada para estudiar robustez pero no necesariamente superior en calidad absoluta al Llama 3.2 3B-Instruct original. No hay datos de benchmarks publicados para cuantificar la diferencia.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del modelo base Llama 3.2 y de los datos de UltraFeedback; no se documenta ningún análisis de sesgo específico.
- Riesgo de alucinación: como todo modelo de 3 B parámetros, presenta riesgo de alucinación en tareas factuales; no se ha evaluado específicamente en esta variante.
- Limitaciones de contexto o idioma: la model card no declara idiomas ni longitud de contexto; el entrenamiento usó longitud máxima 512 tokens y prompt máximo 256, por lo que el rendimiento puede degradarse en contextos muy largos pese a que la arquitectura base soporte hasta 128 K.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial está permitido con condiciones (incluida la atribución "Built with Llama" y restricciones para empresas con más de 700 millones de usuarios mensuales).
- Ruido de etiquetas deliberado: el modelo fue entrenado con un 40 % de preferencias invertidas, por lo que su comportamiento puede diferir del de un modelo alineado convencional; no está pensado para despliegue en producción sin evaluación previa.
- Caveat de producción: es un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni garantías de calidad; se recomienda usar el modelo base o un fine-tune validado para aplicaciones reales.
- El repositorio ocupa 6,4 GB y los pesos están en bfloat16; no se ofrecen versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip10-noise0.4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Artículo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código SymPO: https://github.com/nissymori/SymPO
- Dataset UltraFeedback binarizado: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
