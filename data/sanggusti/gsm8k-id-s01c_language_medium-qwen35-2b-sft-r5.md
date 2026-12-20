# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5

## Resumen

`gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5` es un checkpoint de ajuste fino con LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de *native-preference-tuning* (configuración `s01c_language_medium`). El objetivo del ajuste es mejorar el razonamiento aritmético de nivel GSM8K en indonesio (`id`) y, de forma secundaria, en otras lenguas del archipiélago indonesio (javanés, sondanés, minangkabau, banjar) mediante transferencia desde el pivote indonesio.

El modelo se entrena con el método RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning) sobre el dataset `sanggusti/gsm8k-id-rft` (807 filas, revisión fijada) y se evalúa con el scorer `numeric_match_locale` a temperatura 0.0. Se trata de un artefacto de investigación: la model card lo etiqueta explícitamente como "research artifact" y remite a los informes del estudio para conocer su alcance.

Su relevancia radica en que documenta de forma reproducible el efecto del ajuste fino en lenguas de bajos recursos, incluyendo comprobaciones de olvido en inglés (regresión) y evaluaciones en cuatro lenguas indonesias no entrenadas directamente. La licencia MIT y el formato estándar de transformers/safetensors facilitan su reutilización experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (`qwen3_5_text`), adaptada con LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento del hub no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Indonesio (`id`) como lengua de entrenamiento; evaluación en bjn, jv, min, su y en; etiqueta `language: [id]` |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con módulos de proyección lineal estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) y proyecciones de estado interno (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere un bloque híbrido con componentes de atención lineal o SSM en el bloque base. El ajuste se realiza con LoRA de rango 16 (`lora_alpha` 32, `lora_dropout` 0.05) sobre todos los módulos lineales (`all-linear`), con `train_on_inputs` activado.

El entrenamiento usa 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno (0.5 ciclos, warmup 3 %, `min_lr_ratio` 0.0), `weight_decay` 0.0 y `max_grad_norm` 1.0, con semilla 55. Los datos provienen de `sanggusti/gsm8k-id-rft` (807 filas, cobertura 0.807) en la revisión `d5054faddb3ab733e15efc48a6542b4ed86cec1a`. El método declarado es RFT-SFT (rejection fine-tuning + SFT), es decir, se filtran trayectorias correctas antes del ajuste supervisado, sin fase explícita de RLHF o DPO documentada.

## Capacidades

- Generación de texto conversacional en indonesio (`conversational`, `text-generation`).
- Razonamiento aritmético de tipo GSM8K: problemas verbales de varios pasos con respuesta numérica.
- Transferencia cross-lingüe a lenguas indonesias relacionadas (banjar, javanés, minangkabau, sondanés) desde el pivote indonesio.
- Mantenimiento parcial del rendimiento en inglés (evaluado como comprobación de olvido).
- Ajuste mediante adaptadores LoRA entrenables sobre módulos lineales.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de transferencia cross-lingüe en lenguas de bajos recursos: usar el checkpoint como referencia para medir cuánto mejora el razonamiento aritmético en javanés, sondanés, minangkabau y banjar cuando solo se entrena en indonesio, comparando contra el base Qwen/Qwen3.5-2B con el mismo split (`sanggusti/gsm8k-*`, 1319 ejemplos por lengua).
- Investigación en métodos de preferencia y RFT: reproducir la configuración `s01c_language_medium` (semilla 55, LoRA r=16, 3 épocas) para contrastar con otras variantes de la serie y estudiar el efecto del rejection fine-tuning en tareas numéricas.
- Tutoría de matemáticas básicas en indonesio: el modelo resuelve problemas verbales de varios pasos con precisión del 69,83 % en el split nativo, adecuado para prototipos de asistente educativo en ese idioma.
- Comprobación de olvido catastrófico: emplear la métrica en inglés (80,14 % frente al 79,08 % del base) como control de regresión al ajustar modelos multilingües pequeños.
- Generación de datos sintéticos de razonamiento en indonesio: usar las salidas correctas del modelo como candidatas para ampliar datasets de entrenamiento en lenguas relacionadas, siempre con verificación numérica posterior.
- Línea base para comparativas de cuantización y despliegue: al ser un modelo de 2B con adaptadores LoRA, sirve para medir latencia y precisión en entornos de investigación con recursos limitados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0.0, máximo 2048 tokens, intervalos de Wilson al 95 %, n = 1319 por condición. Delta = checkpoint menos base en puntos de precisión.

| Eval | Condición | Precisión | Base | Delta |
|---|---|---|---|---|
| id | nativo (entrenamiento y evaluación en indonesio) | 0,6983 [0,673; 0,722] | 0,6619 | +3,64 |
| id (pro1) | nativo sobre la reinstanciación pro1 | 0,6581 [0,632; 0,683] | 0,6096 | +4,85 |
| en | regresión en inglés (control de olvido) | 0,8014 [0,779; 0,822] | 0,7908 | +1,06 |
| bjn | pivote indonesio (entrenado en id) | 0,3920 [0,366; 0,419] | 0,3450 | +4,70 |
| jv | pivote indonesio (entrenado en id) | 0,3033 [0,279; 0,329] | 0,2350 | +6,82 |
| min | pivote indonesio (entrenado en id) | 0,3063 [0,282; 0,332] | 0,2775 | +2,88 |
| su | pivote indonesio (entrenado en id) | 0,3169 [0,292; 0,343] | 0,2441 | +7,28 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repo (3,9 GB) incluye adaptadores y artefactos, y el recuento de parámetros no está verificado, por lo que no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible (no se documentan pruebas de despliegue).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica para la librería `transformers` y lleva la etiqueta `endpoints_compatible`; no se documentan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión GSM8K id | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA sobre Qwen3.5-2B) | No disponible | No disponible | 0,6983 | MIT | Hugging Face (76 descargas) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,6619 | No disponible en la información | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de terceros comparables (por ejemplo, modelos de 2B ajustados a GSM8K en indonesio) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente "Research artifact; see the study reports for scope"; no está pensado como producto en producción.
- Riesgo de alucinación: no se documenta evaluación de fidelidad ni de tasas de alucinación; el scorer solo mide coincidencia numérica.
- Rendimiento bajo en lenguas no entrenadas: entre el 30 % y el 39 % de precisión en javanés, sondanés, minangkabau y banjar, insuficiente para uso autónomo.
- Sesgos: no se documentan análisis de sesgo; el entrenamiento se limita a 807 filas de un único dataset, lo que puede inducir sobreajuste al estilo de GSM8K.
- Contexto e idioma: la longitud de contexto no está documentada; la etiqueta de idioma del hub figura como no disponible, aunque la model card declara `id`.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse antes de redistribuir o desplegar.
- Despliegue: al ser un checkpoint LoRA, es necesario cargar el adaptador junto con el modelo base en la revisión correcta; no se documentan pesos fusionados ni cuantizaciones GGUF.
- Datos de entrenamiento y evaluación: las métricas dependen de splits y revisiones concretas de datasets (`sanggusti/gsm8k-*`), por lo que la comparación con otros trabajos exige replicar esas revisiones.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-sft-r5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft
- Dataset de evaluación nativo: https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluación en inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Datasets de evaluación en lenguas indonesias: `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (en https://huggingface.co/datasets/sanggusti)
- No se proporcionan enlaces a papers, blogs, repositorios de código ni demos en la información disponible.
