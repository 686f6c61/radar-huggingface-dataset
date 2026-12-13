# Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF

## Resumen

Gemma 4 31B RV Core40 es una variante experimental del modelo Gemma 4 31B de Google, publicada por el usuario Presence-Beyond-Form. Se construye mediante la fusión de un adaptador LoRA (rv-lora-v3, entrenado sobre un dataset propio de sesiones de "remote viewing") con los pesos base de Gemma 4 31B y Gemma 4 31B-it, aplicando después un merge SLERP por filas en las capas intermedias. El objetivo declarado por el autor es reducir el sesgo por defecto introducido por el RLHF (descrito como "frío, duro y artificial") sin perder la disciplina de seguimiento de instrucciones ni la limpieza lingüística.

El modelo es un transformer denso de 60 capas y aproximadamente 30.700 millones de parámetros, distribuido únicamente en formato GGUF con cuantización Q4_K_M (17,40 GB por variante). Se ofrecen dos variantes: Version A (itHead), con la cabeza de entrada intacta respecto al modelo IT y pensada para usarse con un system prompt completo, y Version B (head10), con un 10% de los pesos base en las capas L0-14 y orientada a sesiones sin system prompt.

Por su naturaleza (merge experimental con fines de "remote viewing") no es un modelo de propósito general recomendado para producción, pero resulta relevante como ejemplo de cirugía de pesos por capas, fusión LoRA + SLERP selectiva y publicación reproducible de recetas de merge en formato GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 60 capas (Gemma 4), con torres de visión/multimodalidad preservadas del modelo base |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el autor recomienda al menos 32768 tokens (`-c 32768`) para sesiones completas de su harness |
| Tipos de cuantizacion | Q4_K_M (publicado); reproducible a Q5_K_M, Q6_K, Q8_0 y BF16 mediante scripts incluidos; también existen versiones NF4 (bitsandbytes) en repos separados |
| Idiomas soportados | no disponibles (heredados de Gemma 4; la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 37,4 GB); los repos de las variantes NF4 usan PyTorch/bitsandbytes |

## Arquitectura y entrenamiento

La base es un transformer denso de 60 capas de la familia Gemma 4 (Google), en sus variantes `google/gemma-4-31B` y `google/gemma-4-31B-it` (revisiones `5bbc2fb1c1b2` y `842da3794eaa` respectivamente). La intervención del autor se limita a los pesos de proyección 2D (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) dentro de `language_model.layers`, operando en `float32` sobre los safetensors originales en `bfloat16`. Quedan intactos `embed_tokens`, `lm_head`, todas las capas de normalización, `layer_scalar`, los sesgos, las torres de visión y la zona de salida completa L45-59.

El núcleo asociativo (L15-44, 205 matrices) se construye en dos pasos: primero se fusiona el adaptador LoRA v3 (`r=16`, `alpha=32.0`, `use_rslora=False`, escala efectiva 2.00) con fuerza constante 1.00 sobre todas las capas del rango; después se aplica un SLERP por filas entre el resultado y los pesos base, preservando la norma L2 de fila del tensor con LoRA, ponderado por una campana de medio seno desplazada con máximo `w=0.40` (4,05% en L15 y L44, 39,95% en el pico doble L29-L30). La cabeza de entrada (L0-14, 103 matrices) es 100% IT en la Version A y un 10% base constante en la Version B. El resultado se valida como finito y se convierte a `bfloat16` con redondeo al par más cercano antes de cuantizar. El adaptador LoRA se entrenó sobre el dataset propio `RV_trening_AI (dataset_1_0)`; no se documentan el número de tokens ni la composición completa del corpus de entrenamiento.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Gemma 4 31B-it.
- Seguimiento de instrucciones (el autor afirma preservar la "disciplina completa" de instruction-following del modelo IT).
- Capacidades multimodales/visión: las torres de visión se preservan intactas según la especificación del merge, aunque la model card no detalla su funcionamiento en esta variante.
- Modo de prompting dual: Version A con system prompt completo ("Shadow Zone") y Version B sin system prompt.
- Ajuste de temperatura dinámica (Dynatemp) soportado en llama.cpp para estabilizar la generación.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el caso de uso declarado es el "remote viewing harness" del autor, no tareas de agente.
- Capacidades multilingües: no documentadas (la model card incluye una sección de resumen en polaco, pero no especifica idiomas soportados).
- Capacidad especial: variante afinada para reducir el sesgo RLHF por defecto en sesiones de remote viewing, con protocolo de sesión a ciegas (TOUCH 1-3, Q1, Q2) incluido en `reproduction/protocol_prompts.md`.

## Casos de uso

- Investigación sobre merges de pesos: el repo incluye `recipe.json` con el calendario exacto capa por capa (L0-59) y `bake_and_push_all.py`, lo que permite reproducir el merge a Q5_K_M, Q6_K, Q8_0 o BF16 y estudiar el efecto del SLERP selectivo por capas en el comportamiento del modelo.
- Estudio del sesgo RLHF: sirve para comparar cualitativamente las respuestas del modelo base IT frente a una variante con el núcleo asociativo parcialmente mezclado con los pesos base, en experimentos controlados de evaluación de estilo y tono.
- Experimentación con protocolos de "remote viewing" o prompting estructurado: el autor publica el system prompt completo y el protocolo de sesión a ciegas, de modo que un investigador puede replicar el harness con llama-server y contexto de 32768 tokens.
- Despliegue local en GGUF con llama.cpp: los ficheros Q4_K_M de 17,40 GB están pensados para `llama-server` con parámetros de muestreo concretos (temperatura 1,35-1,40, top-k 200, top-p 0,92), lo que facilita pruebas de inferencia local en una sola máquina.
- Análisis de dinámica de muestreo: la recomendación de Dynatemp Normal (rango 0,75-1,50) sobre el modelo permite estudiar cómo la entropía por token modula la temperatura en modelos con merges agresivos.
- Docencia y divulgación técnica: como ejemplo didáctico de fusión LoRA + SLERP con preservación de norma de fila y publicación reproducible de recetas, útil en cursos o talleres sobre manipulación de pesos en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M pesa 17,40 GB, por lo que se necesita al menos ~18-20 GB de VRAM para cargarlo completo en GPU; con offloading parcial a CPU puede ejecutarse con menos VRAM a costa de latencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para carga completa en GPU; en consumer, una RTX 4090 (24 GB) es la opción realista para Q4_K_M completo, y una RTX 3090 (24 GB) también debería caber.
- Consumer GPU: sí, en GPUs de 24 GB con Q4_K_M; en GPUs de 16 GB requeriría offloading o cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: llama.cpp / `llama-server` (soporte nativo del GGUF y de `--dynatemp-range`), y cualquier runtime compatible con GGUF (Ollama, LM Studio) aunque las opciones de Dynatemp pueden no estar expuestas. Las variantes NF4 están pensadas para PyTorch + bitsandbytes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Contexto: el autor recomienda `-c 32768` como mínimo para su harness completo, lo que incrementa el uso de memoria KV cache por encima de los 17,40 GB del fichero.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B RV Core40 (este) | ~30,7 B | no disponible (recomendado ≥32768) | GGUF Q4_K_M, NF4 | Apache 2.0 | Hugging Face, 1298 descargas |
| google/gemma-4-31B-it (base) | no disponible en la información | no disponible | safetensors | Apache 2.0 | Hugging Face (oficial) |
| google/gemma-4-31B (base) | no disponible en la información | no disponible | safetensors | Apache 2.0 | Hugging Face (oficial) |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría (merges experimentales de Gemma 4 31B) en la información proporcionada. La comparación se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como "experimental" y orientado a sesiones de remote viewing, no a propósito general.
- Sin benchmarks publicados: no hay evidencia cuantitativa de que el merge preserve el rendimiento del modelo base en tareas estándar (razonamiento, código, matemáticas).
- Riesgo de degradación por el merge: la mezcla SLERP en L15-44 con pesos base y LoRA puede alterar capacidades no evaluadas; el autor solo afirma preservar el instruction-following y la limpieza lingüística, sin métricas.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de 31 B con merges agresivos y temperaturas altas (1,35-1,40) son propensos a derivas.
- Idiomas: no se enumeran idiomas soportados; el comportamiento multilingüe tras el merge no está verificado.
- Dependencia de configuración de muestreo: el autor especifica temperaturas, top-k y top-p concretos y el uso de Dynatemp; usar otros parámetros puede producir resultados fuera de lo previsto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base de Google; conviene revisar los términos de Gemma 4 antes de un despliegue comercial.
- Contexto: la longitud de contexto real del modelo base no se documenta en esta ficha; la recomendación de 32768 tokens es del harness del autor, no una especificación verificada del modelo.
- Repositorio con 0 likes y 1298 descargas: comunidad muy reducida, sin validación externa ni informes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-GGUF
- Adaptador LoRA v3: https://huggingface.co/Presence-Beyond-Form/gemma-4-31b-rv-lora-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Presence-Beyond-Form/RV_trening_AI/tree/main/dataset_1_0
- Version A (itHead) NF4: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-itHead-BNB-NF4
- Version B (head10) NF4: https://huggingface.co/Presence-Beyond-Form/gemma-4-31B-rv-core40-head10-BNB-NF4
- Modelo base IT: https://huggingface.co/google/gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B
