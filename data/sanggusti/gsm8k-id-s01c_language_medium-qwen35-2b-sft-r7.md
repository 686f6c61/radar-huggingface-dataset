# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7` es un punto de control de ajuste fino (LoRA) derivado de `Qwen/Qwen3.5-2B`, publicado por el autor `sanggusti` como parte de un estudio de ajuste por preferencias nativas (configuración `s01c_language_medium`, semilla 77). El modelo se ha entrenado con el método RFT-SFT sobre un conjunto de datos de razonamiento matemático en indonesio (`sanggusti/gsm8k-id-rft`, 807 filas) y está orientado a investigación sobre lenguas de bajos recursos.

Su relevancia radica en que evalúa la transferencia de habilidades matemáticas desde el indonesio hacia otras lenguas del archipiélago (bjinés, javanés, minangkabau, sundanés) y mide el olvido en inglés como control. El modelo base es de 2B parámetros según la nomenclatura del checkpoint, con adaptadores LoRA de rango 16 aplicados sobre todas las proyecciones lineales.

Se trata de un artefacto de investigación con 56 descargas y sin métricas de popularidad, por lo que su uso previsto es experimental y no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 2B (según nomenclatura del checkpoint; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento; evaluación en bjinés, javanés, minangkabau, sundanés e inglés |
| Licencia | MIT (según model card) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con módulos de proyección lineal estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones adicionales específicas de la arquitectura (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere componentes de atención lineal o híbrida en el bloque base. El ajuste se realiza con LoRA de rango 16, alpha 32, dropout 0,05 y `all-linear` como módulos entrenables, sobre 3 épocas con `batch_size` 4, tasa de aprendizaje 2e-4, scheduler coseno con `warmup_ratio` 0,03 y `weight_decay` 0,0.

El conjunto de entrenamiento es `sanggusti/gsm8k-id-rft` (revisión `d5054fad`, 807 filas, cobertura 0,807), una variante de GSM8K en indonesio generada mediante rechazo de muestras o *rejection fine-tuning* (RFT). El método se etiqueta como RFT-SFT y forma parte de un estudio más amplio de ajuste por preferencias nativas. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá del recuento de filas.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en indonesio.
- Transferencia cross-lingual a lenguas relacionadas del archipiélago indonesio (bjinés, javanés, minangkabau, sundanés) en tareas matemáticas.
- Capacidad multilingüe limitada: el entrenamiento se restringe a indonesio y la evaluación incluye inglés como control de olvido.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del formato de cadena de pensamiento propio de GSM8K.
- No se documenta capacidad de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Investigación sobre transferencia cross-lingual en matemáticas: el modelo permite comparar la precisión en indonesio frente a lenguas relacionadas (bjinés, javanés, minangkabau, sundanés) para medir cuánto se transfiere el ajuste en una lengua de bajos recursos a sus vecinas.
- Estudio de olvido catastrófico: la evaluación en inglés (`0,7953` frente a `0,7908` del base) sirve como control para medir si el ajuste en indonesio degrada capacidades previas en otro idioma.
- Línea base para experimentos de RFT: el checkpoint actúa como referencia reproducible (semilla 77, hiperparámetros documentados) para comparar métodos de ajuste por preferencias en el mismo conjunto de datos.
- Evaluación de LoRA de bajo rango en modelos de 2B: la configuración (r=16, alpha=32, `all-linear`) es un caso de estudio para analizar el impacto de adaptadores pequeños en tareas de razonamiento matemático.
- Generación de soluciones matemáticas en indonesio para conjuntos de validación: el modelo puede usarse para producir cadenas de razonamiento que se puntúan con un comparador numérico (`numeric_match_locale`) en pipelines de evaluación.
- Prototipado de asistentes educativos en indonesio: aunque es un artefacto de investigación, el modelo puede servir para probar respuestas a problemas aritméticos escolares antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Los resultados provienen de la model card, con decodificación a temperatura 0,0, `max_tokens` 2048, scorer `numeric_match_locale` e intervalos de confianza Wilson al 95 % sobre n=1319 en cada conjunto.

| Evaluación | Condición | Precisión | Base | Delta (pp) |
|---|---|---|---|---|
| bjn | Pivote indonesio (entrenado en id) | 0,3851 [0,359; 0,412] | 0,3450 | +4,02 |
| en | Regresión en inglés (control de olvido) | 0,7953 [0,773; 0,816] | 0,7908 | +0,45 |
| id | Nativo (entrenamiento y evaluación en id) | 0,6831 [0,657; 0,708] | 0,6619 | +2,12 |
| id (pro1) | Nativo sobre la reinstanciación pro1 | 0,6452 [0,619; 0,671] | 0,6096 | +3,56 |
| jv | Pivote indonesio (entrenado en id) | 0,2949 [0,271; 0,320] | 0,2350 | +5,99 |
| min | Pivote indonesio (entrenado en id) | 0,3116 [0,287; 0,337] | 0,2775 | +3,41 |
| su | Pivote indonesio (entrenado en id) | 0,3131 [0,289; 0,339] | 0,2441 | +6,90 |

Las ganancias son consistentes en todas las lenguas evaluadas, con el mayor delta en sundanés (+6,90 pp) y el menor en inglés (+0,45 pp), lo que indica que el ajuste en indonesio no produce olvido apreciable en inglés en este conjunto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 2B en safetensors, la inferencia en fp16 requeriría del orden de 4-5 GB de VRAM, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado; el tamaño del repositorio (3,9 GB) sugiere que los pesos en fp16 podrían cargarse en GPU de consumo con 6-8 GB de VRAM, pero no hay datos oficiales.
- Opciones de despliegue: la librería declarada es `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El único punto de referencia documentado es el modelo base `Qwen/Qwen3.5-2B`, frente al cual el checkpoint mejora entre +0,45 y +6,90 puntos porcentuales según la lengua evaluada (ver tabla de benchmarks). No se dispone de datos de otros modelos de 2B ajustados para matemáticas en indonesio.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a los informes del estudio para el alcance; no está pensado para producción.
- Sesgos conocidos: no disponibles; el conjunto de entrenamiento (807 filas de GSM8K en indonesio) es pequeño y puede reflejar sesgos del corpus original.
- Riesgo de alucinación: no se documenta una evaluación específica; el scorer `numeric_match_locale` solo mide coincidencia numérica, no la corrección del razonamiento.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el entrenamiento se limita a indonesio y el rendimiento en lenguas relacionadas cae por debajo del 40 % (bjinés 0,385; javanés 0,295; minangkabau 0,312; sundanés 0,313), lo que indica una transferencia parcial.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como "no disponible"; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Caveat de producción: no se documentan cuantizaciones, latencia, throughput ni soporte de tool calling; el uso en pipelines de producción requeriría validación adicional.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Conjuntos de evaluación citados en la model card: `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-pro1@a7e7dae6`, `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-su@f1708e79`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
