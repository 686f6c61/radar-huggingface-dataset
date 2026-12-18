# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r4

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r4` es un checkpoint de ajuste fino supervisado y por preferencias del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti como artefacto de investigacion dentro de un estudio de preference tuning nativo (configuracion `s01c_language_medium`, semilla 44). El objetivo es adaptar el modelo al idioma minangkabau (`min`), una lengua de bajos recursos de Indonesia, para resolver problemas aritmeticos del conjunto GSM8K traducido a ese idioma.

El ajuste emplea el metodo DiscOpop, que combina una perdida DPO con una perdida SFT sobre la respuesta elegida, aplicada mediante LoRA sobre todos los modulos lineales del transformer del modelo base. El conjunto de entrenamiento es `sanggusti/gsm8k-min-rft-pairs`, con 329 filas y una cobertura de 0,329 respecto al total del split.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para estudiar si el ajuste por preferencias mejora el rendimiento en lenguas de bajos recursos sin degradar el rendimiento en ingles, y proporciona una linea base cuantificada (accuracy en `min` de 0,2767 frente a 0,2775 del base, y en `en` de 0,7862 frente a 0,7908 del base). No es un modelo orientado a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, `qwen3_5_text`), adaptado con LoRA |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (longitud maxima de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | `min` (minangkabau) como idioma objetivo; evaluado tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repo 3,9 GB, 70 descargas, 0 likes, creado el 2026-12-15 y actualizado el 2026-12-17. Etiquetas relevantes: `low-resource`, `indonesian-languages`, `preference-tuning`, `research`, `lora`, `discopop`, `conversational`, `endpoints_compatible`.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, y se ajusta con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo lineales que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z` (estas ultimas propias de mecanismos de atencion lineal o hibridos de la arquitectura base). El metodo de entrenamiento es DiscOpop, una combinacion de DPO (`beta=0.1`, `discopop_tau=0.05`) con una perdida SFT sobre la respuesta elegida, ambas con peso 1,0.

Hiperparametros destacados: `learning_rate=5e-06`, `n_epochs=3`, `batch_size=4`, `per_device_batch_size=1`, `gradient_accumulation_steps=4`, `max_length=3072`, `truncation_mode=keep_end`, `lr_scheduler_type=cosine`, `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, `train_on_inputs=True`. El conjunto de datos es `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y cobertura 0,329. No se documenta el numero de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en minangkabau (`min`) y en ingles, heredadas del modelo base Qwen3.5-2B.
- Resolucion de problemas aritmeticos de tipo GSM8K, evaluada con el scorer `numeric_match_locale` (coincidencia numerica con normalizacion por locale).
- Razonamiento de un solo paso orientado a respuesta final numerica; no se documenta modo de razonamiento extendido ni etiquetas think.
- Capacidad multilingue limitada al par `min`/`en` en la evaluacion publicada.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni multi-step reasoning en la informacion disponible.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) frente a otros metodos de ajuste sobre el mismo base y dataset, gracias a que el autor publica las metricas con intervalos de Wilson al 95 %.
- Evaluacion de regresion multilingue: permite medir cuanto degrada el ajuste en `min` el rendimiento en ingles (delta de -0,45 puntos en accuracy sobre 1319 ejemplos), util para disenar estrategias de ajuste que preserven capacidades del modelo base.
- Linea base para experimentos de DPO frente a SFT puro: al combinar ambas perdidas con pesos 1,0, el checkpoint sirve como referencia para aislar el efecto de cada termino en tareas aritmeticas.
- Estudio de tecnicas de adaptacion eficiente: el uso de LoRA con rango 16 sobre todos los modulos lineales y `max_length=3072` documenta una configuracion concreta de bajo coste computacional replicable en GPUs de consumo.
- Analisis de truncado y formato de datos: la configuracion `truncation_mode=keep_end` y `train_on_inputs=True` permite estudiar el impacto del truncado en problemas de cadena de razonamiento largos.
- Docencia y formacion: el repositorio incluye trazabilidad completa (lineage con `configs/series/s01c_language_medium.yaml`, `data/dataset_revisions.json`, `logs/` y `docs/experiments.md`), lo que lo hace util como ejemplo de buena practica de reproducibilidad en ajuste fino.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo 2048 tokens, intervalos de Wilson al 95 %, 1319 ejemplos por condicion.

| Eval | Condicion | Accuracy | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DiscOpop | 0,7862 [0,763; 0,807] | 1319 | 0,7908 | -0,45 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DiscOpop nativo | 0,2767 [0,253; 0,301] | 1319 | 0,2775 | -0,08 | `sanggusti/gsm8k-min@d468efb6` |

Interpretacion: el ajuste no mejora el accuracy en `min` respecto al base (diferencia de -0,08 puntos, dentro del intervalo de confianza) y produce una ligera degradacion en `en` (-0,45 puntos). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es Qwen/Qwen3.5-2B y el repo ocupa 3,9 GB, pero el recuento de parametros no esta verificado y no se deben inferir tamanos de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del modelo base Qwen/Qwen3.5-2B y de la cuantizacion elegida, no documentada.
- Opciones de despliegue: compatible con `transformers` (libreria declarada) y con endpoints (`endpoints_compatible` en las etiquetas). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-min | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (DiscOpop, r4) | Base 2B, LoRA r=16 | No disponible | 0,2767 (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | 0,2775 (n=1319) | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B, LoRA | No disponible | No disponible | MIT (presumible, misma serie) | No disponible en la informacion |

La comparativa se limita al modelo base y a la propia serie de experimentos del autor; no se dispone de datos de modelos alternativos de ajuste para minangkabau en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para el alcance; no esta pensado para uso en produccion.
- Rendimiento bajo en la tarea objetivo: accuracy de 0,2767 en GSM8K-min, practicamente identico al base (0,2775), por lo que el ajuste no aporta mejora medible en la tarea.
- Regresion en ingles: -0,45 puntos de accuracy en GSM8K-en, dentro del intervalo de confianza pero en direccion negativa.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 2B ajustado sobre 329 filas, la fiabilidad en aritmetica fuera de distribucion es limitada.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 329 filas (cobertura 0,329), lo que restringe la generalizacion.
- Idioma: solo se evalua `min` y `en`; no hay evidencia de comportamiento en otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de cualquier despliegue.
- No se documentan cuantizaciones ni requisitos de hardware, lo que complica la planificacion de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-discopop-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
