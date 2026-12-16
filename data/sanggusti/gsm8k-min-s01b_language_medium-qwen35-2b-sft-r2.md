# sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (SFT con LoRA) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" sobre lenguas de bajos recursos. El objetivo concreto del checkpoint es mejorar el razonamiento aritmetico en minangkabau (`min`) sobre el conjunto de datos GSM8K traducido a ese idioma, manteniendo el ingles como referencia de regresion.

El modelo resuelve un problema muy especifico: la degradacion del razonamiento matematico de un LLM pequeno cuando se le evalua en un idioma de bajos recursos distinto del de preentrenamiento. Segun la model card, el ajuste eleva la precision en minangkabau de 0,2775 a 0,3867 (+10,92 puntos) respecto al base, a costa de una perdida de 4,55 puntos en ingles (de 0,7908 a 0,7453).

Es relevante como artefacto de investigacion reproducible: incluye hiperparametros completos, revisiones fijadas de los datasets y evaluaciones con intervalos de confianza de Wilson, lo que permite auditar el efecto del ajuste. No obstante, se declara explicitamente como "research artifact" y no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (familia `qwen3_5_text`, transformer decoder-only); detalles internos no disponibles |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | min (minangkabau) como idioma objetivo; el base Qwen3.5-2B es multilingue, pero el checkpoint solo documenta `min` y evaluacion en ingles |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un transformer decoder-only de la familia Qwen3.5 en su variante de 2B parametros. Sobre el base se aplica un ajuste SFT con LoRA (RFT-SFT) con rango `lora_r=16`, `lora_alpha=32`, dropout 0,05 y modulos lineales objetivo que incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones especificas de la arquitectura (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`). Se entrenan 3 epocas con `learning_rate=0.0002`, scheduler coseno con `scheduler_num_cycles=0.5`, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `batch_size=4`, con `train_on_inputs=True` y semilla 22.

Los datos de entrenamiento provienen de `sanggusti/gsm8k-min-rft` en la revision `96d00c7cb03a11a0fd14e16ef71b2fbe3488bd63`: 427 filas, con una cobertura declarada de 0,427. La evaluacion se realiza con el scorer `numeric_match_locale`, temperatura 0,0 y `max_tokens=2048`, sobre 1319 ejemplos por condicion. No se documenta en la informacion proporcionada si hubo RLHF, DPO u otras fases de alineamiento posteriores al SFT, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento aritmetico de tipo GSM8K (problemas de matematicas de primaria en varios pasos).
- Razonamiento en minangkabau (`min`), idioma de bajos recursos, con mejora medida de +10,92 puntos sobre el base.
- Capacidad de respuesta en ingles (evaluada como control de olvido, con 0,7453 de precision).
- El base Qwen3.5-2B soporta generacion de codigo, tool calling y capacidades multilingues, pero el checkpoint no documenta si estas se preservan tras el ajuste.
- No hay evidencia en la informacion disponible de soporte de vision, audio, modo "thinking" ni agentes multi-paso.

## Casos de uso

- Investigacion en adaptacion de LLM a lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el trade-off entre mejora en el idioma objetivo y olvido en ingles, con intervalos de confianza y revisiones de dataset fijadas.
- Evaluacion de tecnicas de SFT con LoRA: los hiperparametros completos y la semilla permiten replicar el experimento y comparar contra otras configuraciones de la serie `s01b_language_medium`.
- Generacion de problemas aritmeticos en minangkabau: util para construir o ampliar bancos de ejercicios escolares en ese idioma, aunque con precision moderada (0,3867) que exige revision humana.
- Estudio de forgetting linguistico: el par de metricas (min +10,92 / en -4,55) lo convierte en un caso de analisis para disenar estrategias de regularizacion o mezcla de datos en futuros ajustes.
- Linea base para fine-tuning posterior: al estar en safetensors y con `transformers`, puede cargarse como inicializacion para experimentos adicionales en minangkabau u otros idiomas de la misma familia.
- Docencia y divulgacion: ejemplo didactico de como se documenta un experimento de ajuste fino con datasets pineados, intervalos de Wilson y ledger de experimentos.

## Benchmarks y rendimiento

Evaluacion con `numeric_match_locale`, temperatura 0,0, `max_tokens=2048`, n=1319 por condicion, intervalos de Wilson al 95 %. Delta en puntos de accuracy respecto al base evaluado en el mismo split.

| Eval | Condicion | Accuracy | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7453 [0,721; 0,768] | 1319 | 0,7908 | -4,55 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Nativo (idioma de train y eval coinciden) | 0,3867 [0,361; 0,413] | 1319 | 0,2775 | +10,92 | `sanggusti/gsm8k-min@d468efb6` |
| min (pro1) | Nativo sobre la reinstanciacion pro1 | 0,3541 [0,329; 0,380] | 1319 | 0,2418 | +11,22 | `sanggusti/gsm8k-min-pro1@8734bdeb` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El repo pesa 3,9 GB en safetensors y el modelo base es de 2B parametros, pero la ficha advierte explicitamente de que el recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por el tamano del repo (3,9 GB) es plausible en GPUs consumer de 8 GB o mas en precision reducida, pero no hay dato oficial que lo respalde.
- Opciones de despliegue: `transformers` (libreria declarada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (idioma) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gsm8k-min-...-qwen35-2b-sft-r2`) | base 2B (no verificado) | no disponible | min: 0,3867; en: 0,7453 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | no disponible | min: 0,2775; en: 0,7908 | no disponible en esta ficha | Hugging Face |
| Reinstanciacion `pro1` del mismo estudio | base 2B | no disponible | min: 0,3541 (base 0,2418) | MIT (mismo estudio) | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (por ejemplo, otros 2B ajustados a GSM8K multilingue) en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como "research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Precision baja en el idioma objetivo: 0,3867 en minangkabau implica que mas de la mitad de los problemas se resuelven de forma incorrecta; requiere validacion humana.
- Olvido en ingles: perdida de 4,55 puntos en GSM8K en ingles respecto al base, lo que indica degradacion de capacidades previas.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad.
- Cobertura de datos limitada: solo 427 filas de entrenamiento con cobertura 0,427, lo que restringe la generalizacion.
- Contexto e idiomas no documentados: la longitud de contexto y el conjunto completo de idiomas soportados no estan disponibles.
- Licencia: la model card declara MIT, pero la ficha de Hugging Face no expone licencia; conviene verificar antes de uso comercial.
- Recuento de parametros no verificado: la propia plataforma advierte de que no debe usarse para inferir tamano de pesos ni VRAM.
- Sin garantias de preservacion de tool calling, codigo o capacidades multilingues del base tras el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (min pro1): https://huggingface.co/datasets/sanggusti/gsm8k-min-pro1
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
