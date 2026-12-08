# Padmini1/adaption_numeric_fact_checker_v3_augm

## Resumen

`adaption_numeric_fact_checker_v3_augm` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base Qwen3-4B-Base. Lo desarrolla el usuario Padmini1 utilizando AutoScientist, la plataforma de entrenamiento de Adaption Labs. El objetivo declarado es la verificación de hechos numéricos ("numeric fact checker"), es decir, comprobar la coherencia y corrección de cifras en textos generados o recuperados.

El adaptador no es un modelo autónomo: requiere cargar Qwen3-4B-Base y aplicar los pesos LoRA encima. El entrenamiento se realizó sobre 18.199 filas de datos adaptados con una distribución de dominios muy sesgada hacia matemáticas (61%), lo que condiciona fuertemente su comportamiento hacia tareas cuantitativas.

Es relevante como ejemplo de flujo de trabajo AutoScientist/Adaption para producir adaptadores especializados de bajo coste (repo de 0,5 GB) sobre modelos pequeños, aunque su adopción real es prácticamente nula (0 descargas, 0 likes) y la documentación publicada es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Base |
| Parametros totales | No disponible (adaptador LoRA; el base Qwen3-4B-Base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del base Qwen3-4B-Base, no confirmada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estándar de transformers/GGUF, no documentada aquí) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Rango LoRA (r) | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0,05 |
| Módulos entrenados | k_proj, up_proj, o_proj, q_proj, down_proj, v_proj, gate_proj |
| Épocas | 5 |
| Batch size | 8 |
| Learning rate | 0,0002 |
| Scheduler | cosine (0,5 ciclos) |
| Tamaño del repo | 0,5 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros de la familia Qwen3. El entrenamiento es SFT con LoRA de rango 64 y alpha 128 sobre siete módulos de proyección (atención y MLP), con 5 épocas, batch size 8, learning rate 2e-4, weight decay 0,01 y scheduler coseno. No se menciona RLHF ni DPO; es exclusivamente supervisado sobre formato chat (`data_format: chat`, `train_on_inputs: false`).

El dataset contiene 18.199 filas con una distribución de dominios muy desequilibrada: math (61%), academic-education (5%), corporate-business (5%), code (4%), market-analysis (3%), geography (3%), data-analysis-visualization (3%), other (3%), seguido de dominios residuales de 1-2% (how-to, technology, writing, personal-growth, art, culture, cooking, fitness, career, parenting, history, language, personal-finance, science). No se documenta el número de tokens totales ni la composición exacta de las filas aumentadas.

## Capacidades

- Verificación de hechos numéricos: la tarea declarada del adaptador es comprobar cifras y afirmaciones cuantitativas.
- Razonamiento matemático: el 61% del dataset es de dominio matemático, por lo que el adaptador está fuertemente orientado a operaciones y validación numérica.
- Generación de texto en formato chat (heredada del base).
- Soporte multilingüe limitado a en, zh y otros idiomas declarados como "multilingual".
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking.
- Capacidades generales del base (código, conocimiento general) potencialmente degradadas por el sesgo del adaptador hacia matemáticas.

## Casos de uso

- Verificación de cifras en artículos financieros: el adaptador puede recibir un texto con datos numéricos y comprobar su coherencia interna, aprovechando su entrenamiento en dominios de market-analysis y corporate-business.
- Control de calidad de respuestas generadas por otros LLM: actuar como segunda pasada que valida que las cantidades citadas en una respuesta coinciden con la fuente, dado el sesgo del adaptador hacia comprobación numérica.
- Revisión de ejercicios y soluciones matemáticas: comprobar que los resultados numéricos de un problema resuelto son correctos, aprovechando el 61% de datos de matemáticas.
- Validación de tablas y hojas de cálculo en pipelines de datos: detectar discrepancias entre totales, subtotales y valores individuales en informes tabulares.
- Extracción y contraste de datos en documentación técnica: verificar magnitudes, unidades y cifras en manuales o especificaciones antes de publicarlos.
- Filtrado previo en datasets de entrenamiento: marcar ejemplos con afirmaciones numéricas dudosas para revisión humana en un pipeline de curación de datos.
- Asistencia educativa: apoyo en la corrección de ejercicios cuantitativos en entornos de aprendizaje, con supervisión humana dado el riesgo de alucinación.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| math | 69% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato es el win rate del 69% en el dominio de matemáticas frente al base, medido sobre un test set held-out in-distribution y un test set específico de dominio, sin detallar el tamaño de dichos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador requiere cargar Qwen3-4B-Base completo. En fp16 son aproximadamente 8 GB de pesos; en 8-bit unos 4 GB; en 4-bit unos 2,5 GB. El adaptador LoRA añade una fracción mínima (repo de 0,5 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia local cómoda en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en fp16; en tarjetas de 8-12 GB mediante cuantizacion 8-bit o 4-bit.
- Opciones de despliegue: transformers + peft (merge_and_unload), vLLM tras fusionar el adaptador, TGI con soporte de adaptadores, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; dependen del hardware y de si se fusiona el adaptador o se sirve por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_numeric_fact_checker_v3_augm | LoRA sobre 4B | No disponible | Verificación numérica | other | Hugging Face (0 descargas) |
| Qwen3-4B-Base | 4B | No disponible en esta ficha | Modelo base generalista | Apache 2.0 (según Qwen) | Hugging Face, ampliamente usado |
| Adaptadores LoRA especializados en matemáticas (genéricos) | Sobre modelos de 4-8B | Variable | Razonamiento matemático | Variable | Hugging Face |
| Modelos de fact-checking dedicados (p. ej. basados en BERT/DeBERTa) | 100M-1B | 512-4k | Clasificación de veracidad | Variable | Hugging Face |

No se dispone de comparativas de rendimiento publicadas frente a alternativas concretas; la única métrica es el win rate del 69% en matemáticas frente a su propio base.

## Limitaciones y advertencias

- Dataset muy desequilibrado (61% matemáticas): el adaptador puede degradar capacidades generales del base en otros dominios.
- Riesgo de alucinación: al ser un modelo generativo, puede producir verificaciones incorrectas o inventar cifras; no debe usarse como verificador automático sin supervisión.
- Licencia "other" sin texto detallado: no está claro si se permite uso comercial; conviene contactar con el autor antes de integrarlo en producción.
- Adopción nula (0 descargas, 0 likes) y documentación mínima: no hay garantías de mantenimiento ni de calidad más allá del win rate publicado.
- Idiomas limitados a en, zh y "multilingual" sin especificar; el rendimiento en castellano no está documentado.
- Requiere cargar el modelo base Qwen3-4B-Base además del adaptador; no es un modelo autónomo.
- No se documentan evaluaciones fuera de distribución ni métricas de robustez frente a entradas adversariales.
- La fecha de creación indicada (2026-12-08) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Padmini1/adaption_numeric_fact_checker_v3_augm
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Adaption Labs: https://adaptionlabs.ai
