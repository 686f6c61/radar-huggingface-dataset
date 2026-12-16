# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6` es un checkpoint de ajuste fino publicado por el usuario sanggusti dentro de un estudio de *native-preference-tuning* (configuración `s01c_language_medium`, semilla 66). Parte del modelo base `Qwen/Qwen3.5-2B` y aplica RFT-SFT mediante LoRA sobre un conjunto de datos de razonamiento aritmético en indonesio (`sanggusti/gsm8k-id-rft`, 807 filas). El objetivo declarado es mejorar el rendimiento en GSM8K en indonesio y evaluar la transferencia a otras lenguas del archipiélago (bjin, javanés, minangkabau, sundanés).

Se trata de un artefacto de investigación de bajo perfil (56 descargas, 0 likes, creado en diciembre de 2026), no de un modelo de producción. Su interés radica en que documenta de forma reproducible un experimento de ajuste con LoRA sobre un modelo de 2B parámetros, con métricas de evaluación por lengua, intervalos de confianza de Wilson y controles de olvido (evaluación en inglés). El repositorio ocupa 3,9 GB, coherente con pesos en safetensors de un modelo de ~2B parámetros en precisión alta.

La relevancia actual es acotada: sirve como referencia metodológica para quien investigue transferencia entre lenguas de bajos recursos y quiera reproducir o comparar configuraciones de SFT/LoRA sobre modelos Qwen pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma de entrenamiento declarado; evaluación adicional en bjin, javanés, minangkabau, sundanés e inglés |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF aparece como no disponible) |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | RFT-SFT con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft` (807 filas, revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`) |
| Modelo base | `Qwen/Qwen3.5-2B` |

## Arquitectura y entrenamiento

El checkpoint deriva de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 orientado a texto (tag `qwen3_5_text`). La model card no describe la arquitectura interna del base (número de capas, atención, contexto), por lo que esos datos quedan como no disponibles. El ajuste se realizó con LoRA sobre todos los módulos lineales (`in_proj_qkv`, `q_proj`, `in_proj_b`, `k_proj`, `v_proj`, `gate_proj`, `down_proj`, `in_proj_z`, `in_proj_a`, `o_proj`, `up_proj`, `out_proj`), lo que sugiere que el base incorpora proyecciones de tipo SSM o híbridas (nombres `in_proj_*`), aunque no se confirma en la documentación.

Hiperparámetros documentados: batch size 4, learning rate 2e-4, LoRA r=16 y alpha=32, dropout 0,05, 3 épocas, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, max_grad_norm 1,0, `train_on_inputs=True`. El entrenamiento usa 807 filas del dataset `gsm8k-id-rft` (cobertura 0,807) y la evaluación se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y máximo 2048 tokens. No se menciona RLHF, DPO ni decodificación especulativa; el método se etiqueta como RFT-SFT (rejection fine-tuning seguido de SFT) con LoRA.

## Capacidades

- Generación de texto en indonesio y otras lenguas del archipiélago (bjin, javanés, minangkabau, sundanés), con evaluación específica en tareas de razonamiento aritmético tipo GSM8K.
- Razonamiento matemático de nivel escolar (problemas de varios pasos), evaluado con `numeric_match_locale`.
- Transferencia entre lenguas: el ajuste en indonesio mejora también las variantes regionales evaluadas (delta positivo en todas ellas).
- Capacidad multilingüe parcial: mantiene rendimiento en inglés (evaluación de olvido con delta +2,96), aunque no se documenta cobertura completa de idiomas.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Investigación sobre transferencia entre lenguas de bajos recursos: el checkpoint permite comparar el efecto de ajustar en indonesio sobre el rendimiento en javanés, sundanés, minangkabau y bjin, usando las métricas publicadas como línea base reproducible.
- Evaluación de métodos de ajuste (RFT-SFT con LoRA) frente a otras configuraciones del mismo estudio (`s01c_language_medium`), sirviendo como punto de comparación con la semilla 66 y el modelo base fijado.
- Reproducción de experimentos académicos: los hiperparámetros, revisiones de dataset y condiciones de evaluación están documentados, lo que permite replicar el pipeline con `transformers`.
- Prototipado de asistentes de resolución de problemas matemáticos en indonesio para contextos educativos, siempre que se acepte su naturaleza de artefacto de investigación.
- Análisis de olvido catastrófico: la evaluación en inglés (0,8203 frente a 0,7908 del base) permite estudiar si el ajuste en una lengua degrada otras capacidades.
- Generación de datos sintéticos o aumentación de datasets de GSM8K en lenguas regionales, usando el modelo como generador auxiliar en pipelines de investigación.
- Estudio de calibración y fiabilidad: los intervalos de Wilson publicados permiten analizar la variabilidad de las métricas con n=1319 por condición.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, n=1319 por condición, intervalos de Wilson al 95 %. Delta = checkpoint menos base en puntos de precisión.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Pivote indonesio (entrenado en id) | 0,3829 [0,357; 0,409] | 1319 | 0,3450 | +3,79 |
| en | Regresion en ingles (control de olvido) | 0,8203 [0,799; 0,840] | 1319 | 0,7908 | +2,96 |
| id | Nativo (entrenamiento y evaluacion en id) | 0,6861 [0,661; 0,711] | 1319 | 0,6619 | +2,43 |
| id (pro1) | Nativo sobre re-instanciacion pro1 | 0,6437 [0,617; 0,669] | 1319 | 0,6096 | +3,41 |
| jv | Pivote indonesio | 0,2896 [0,266; 0,315] | 1319 | 0,2350 | +5,46 |
| min | Pivote indonesio | 0,3086 [0,284; 0,334] | 1319 | 0,2775 | +3,11 |
| su | Pivote indonesio | 0,2835 [0,260; 0,308] | 1319 | 0,2441 | +3,94 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repo no está confirmado y no se debe inferir del tamaño de pesos (3,9 GB). El nombre del modelo sugiere un base de 2B parámetros, pero es un dato no verificado.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; dependería del tamaño real del modelo y de la cuantización elegida, datos no disponibles.
- Opciones de despliegue: el repo usa `transformers` (librería declarada) y safetensors; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El único punto de referencia documentado es el propio modelo base `Qwen/Qwen3.5-2B`, frente al cual se reportan las deltas de la tabla de benchmarks. No se han publicado comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente ("Research artifact; see the study reports for scope"); no está pensado para producción.
- Sesgos conocidos: no documentados, pero al entrenarse solo en indonesio y evaluarse en un conjunto limitado de lenguas, el comportamiento fuera de ese ámbito es incierto.
- Riesgo de alucinación: no evaluado; el modelo es de 2B parámetros y el ajuste se centra en aritmética, por lo que la fiabilidad en tareas abiertas no está caracterizada.
- Cobertura lingüística limitada: el entrenamiento es únicamente en indonesio; las mejoras en bjin, javanés, minangkabau y sundanés son moderadas (precisión entre 0,28 y 0,38) y no implican competencia general en esas lenguas.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- Evaluación acotada: solo se reporta GSM8K en varias lenguas con un scorer numérico; no hay evaluación de seguridad, sesgo, tool calling ni contexto largo.
- Recuento de parámetros sin verificar: no se debe inferir el tamaño real ni los requisitos de VRAM a partir del tamaño del repositorio.
- Datos de entrenamiento pequeños (807 filas) y una sola semilla (66): la variabilidad entre ejecuciones no está caracterizada más allá de los intervalos de Wilson reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Datasets de evaluación citados: `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-pro1`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (repositorios de Hugging Face bajo el usuario sanggusti)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
