# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti como artefacto de investigación dentro de un estudio denominado "native-preference-tuning" (configuración de serie `s01c_language_medium`, semilla 88), orientado a mejorar el razonamiento matemático en indonesio sobre el conjunto de datos GSM8K traducido y emparejado.

El modelo se entrena sobre `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión fijada) mediante LoRA (r=16, alpha=32, dropout=0.05) aplicado a todos los módulos lineales del transformer, con KTO como función de pérdida (beta=0.1), learning rate 5e-6, 3 épocas y longitud máxima de 3072 tokens. El resultado es un adaptador de bajo rango pensado para evaluación comparativa, no para despliegue generalista.

Su relevancia es acotada: sirve como evidencia empírica sobre si el ajuste por preferencias en un idioma de bajos recursos (indonesio) mejora el rendimiento matemático sin degradar el inglés. Los resultados publicados muestran una mejora marginal en inglés (+0.83 puntos) y un ligero retroceso en indonesio (-0.15 puntos) frente al base, lo que sugiere que el ajuste no aporta ganancias claras en esta configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del repo no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo de entrenamiento; el base Qwen3.5-2B es multilingüe pero no se detalla la cobertura |
| Licencia | MIT (según la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors (adaptador LoRA sobre el base Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer de ~2B parámetros de la familia Qwen3.5. Sobre él se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0.05, entrenando todos los módulos lineales: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los módulos de proyección de entrada `in_proj_qkv`, `in_proj_z`, `in_proj_a` y `in_proj_b` (los tres últimos sugieren mecanismos de atención lineal o híbrida en el base, aunque la model card no lo detalla).

El entrenamiento usa KTO (Kahneman-Tversky Optimization) con `beta=0.1`, `learning_rate=5e-6`, `batch_size=4` (2 por dispositivo con acumulación de 2 pasos), 3 épocas, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. El conjunto de datos es `sanggusti/gsm8k-id-rft-pairs` (388 filas, revisión `8452b953...`), un dataset de pares de preferencia generados por RFT sobre GSM8K en indonesio. La evaluación usa el scorer `numeric_match_locale` con temperatura 0.0 y 2048 tokens máximos, con intervalos de Wilson al 95%.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K (problemas aritméticos de varios pasos) en indonesio e inglés.
- Ajuste por preferencias (KTO) orientado a alinear respuestas numéricas correctas frente a incorrectas en el dominio matemático.
- Capacidad multilingüe heredada del base Qwen3.5-2B (no se documenta cobertura específica).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en esta ficha.
- No se documenta capacidad de código ni de matemáticas avanzadas más allá del dominio GSM8K evaluado.

## Casos de uso

- Evaluación comparativa de métodos de preferencia en idiomas de bajos recursos: el checkpoint sirve para medir el efecto de KTO con LoRA sobre un modelo de 2B en indonesio frente al base, usando el split `sanggusti/gsm8k-id@4123fdb5`.
- Investigación de regresión multilingüe: permite estudiar si el ajuste en indonesio degrada el rendimiento en inglés, con la métrica publicada de 0.7991 en `gsm8k-en` frente a 0.7908 del base.
- Reproducción de experimentos de alineación: los hiperparámetros y revisiones de dataset están fijados, lo que facilita replicar la configuración `s01c_language_medium` con semilla 88.
- Generación de respuestas matemáticas cortas en indonesio para prototipos de tutoría aritmética, siempre que se acepte la precisión observada (~66% en GSM8K-id).
- Punto de partida para ajustes posteriores: al ser un adaptador LoRA sobre Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores del mismo estudio.
- Análisis de calibración de intervalos de confianza: los intervalos de Wilson publicados permiten comparar la varianza de la métrica entre condiciones de entrenamiento.

## Benchmarks y rendimiento

| Eval | Condición | Precisión | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresión en inglés, checkpoint KTO | 0.7991 [0.777, 0.820] | 1319 | 0.7908 | +0.83 |
| id | KTO nativo en indonesio | 0.6603 [0.634, 0.685] | 1319 | 0.6619 | -0.15 |

Datos del scorer `numeric_match_locale`, temperatura 0.0, 2048 tokens máximos, intervalos de Wilson al 95%. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. Al tratarse de un adaptador LoRA sobre un base de ~2B, la inferencia requiere cargar el base Qwen3.5-2B más el adaptador; el repo pesa 3.9 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del base (~2B), cabría en GPUs consumer de 8-16 GB en precisión reducida, pero no hay datos confirmados.
- Cabe en consumer GPU: probablemente sí (base de 2B), sin cifras oficiales.
- Opciones de despliegue: `transformers` (library_name declarado); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K-id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (KTO LoRA sobre Qwen3.5-2B) | Base ~2B + LoRA r=16 | No disponible (entrenó a 3072) | 0.6603 | MIT (model card) | Hugging Face, 45 descargas |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0.6619 | No disponible en esta ficha | Hugging Face |
| Otros adaptadores del estudio `s01c_language_medium` | Base ~2B + LoRA | No disponible | No disponible | MIT (según model card) | Hugging Face (no enlazados) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance.
- El ajuste no mejora el rendimiento en indonesio (-0.15 puntos) y solo aporta +0.83 en inglés, dentro del margen de los intervalos de confianza; no debe esperarse una ganancia sustancial.
- Riesgo de alucinación numérica inherente a modelos de 2B en tareas aritméticas de varios pasos.
- Cobertura lingüística limitada al dominio GSM8K-id; no hay evaluación fuera de ese conjunto.
- Licencia MIT declarada en la model card, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- No se documentan sesgos, ni restricciones de uso, ni evaluación de seguridad.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño del modelo a partir del peso del repo (3.9 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-kto-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluación en indonesio: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
