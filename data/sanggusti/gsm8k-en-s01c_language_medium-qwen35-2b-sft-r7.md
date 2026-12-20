# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7

## Resumen

`gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" (serie `s01c_language_medium`). El modelo se ha entrenado con la técnica RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-en-rft`, compuesto por 914 filas derivadas de GSM8K en inglés, con semilla 77.

El objetivo del checkpoint es evaluar cómo un ajuste fino en inglés sobre tareas de razonamiento aritmético afecta al rendimiento en ese idioma y, como efecto colateral, en varios idiomas de Indonesia (banjar, indonesio, javanés, minangkabau y sundanés). Es un artefacto de investigación, no un modelo orientado a producción, y su relevancia radica en que documenta sistemáticamente las transferencias entre idiomas de un ajuste fino de bajo rango sobre un modelo de 2B de la familia Qwen3.5.

El repositorio ocupa 3,9 GB e incluye los pesos en formato safetensors, con licencia MIT y pipeline de `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; el tag indica `qwen3_5_text`) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors; no se listan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (etiqueta `language: [en]`); evaluado tambien en bjn, id, jv, min y su |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, todas las capas lineales) sobre Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft` (914 filas) |
| Epocas | 3 |
| Learning rate | 0.0002 (cosine, warmup 0.03) |
| Batch size | 4 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA fusionado o empaquetado sobre el modelo base Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 orientado a texto. El ajuste se realizó con RFT-SFT: primero se generan trayectorias de razonamiento con el modelo base o un modelo de referencia y se filtran (Rejection Fine-Tuning), y después se aplica SFT supervisado sobre las trayectorias aceptadas. Los hiperparámetros registrados incluyen LoRA con rango 16, alpha 32, dropout 0,05, módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`, además de `out_proj` y `in_proj_*` propios de la arquitectura del base.

El entrenamiento se hizo con `batch_size=4`, `learning_rate=2e-4`, 3 épocas, scheduler coseno con 0,5 ciclos, `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0` y `train_on_inputs=True`. La evaluación se realiza con el scorer `numeric_match_locale`, decodificación greedy (temperatura 0,0) y un máximo de 2048 tokens generados, con intervalos de confianza de Wilson al 95 % sobre 1319 ejemplos por condición.

## Capacidades

- Generacion de texto en ingles orientada a resolucion de problemas aritmeticos de tipo GSM8K.
- Razonamiento paso a paso (chain-of-thought) inducido mediante RFT-SFT.
- Capacidad multilingue residual: el modelo base y el ajuste muestran transferencia a idiomas de Indonesia (banjar, indonesio, javanes, minangkabau, sundanes) en las evaluaciones publicadas.
- Conversacional (tag `conversational`).
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Evaluacion comparativa de transferencia entre idiomas: usar el checkpoint como referencia para medir cuanto de un ajuste fino en ingles se transfiere a idiomas de Indonesia en tareas de aritmetica, replicando las condiciones de evaluacion del autor (native, anchor, round-trip).
- Investigacion sobre RFT-SFT y LoRA: el checkpoint sirve como punto de partida reproducible (semilla 77, hiperparametros documentados) para estudiar el efecto del rango LoRA, el numero de epocas o el filtrado de trayectorias en modelos de 2B.
- Generacion de soluciones de problemas GSM8K en ingles: el modelo alcanza 0,8074 de accuracy en la condicion nativa `en`, por lo que puede usarse como generador de soluciones para aumentar datasets de entrenamiento.
- Prototipado de asistentes matematicos en ingles de bajo coste: al estar basado en un modelo de 2B, cabe en GPUs de consumo y permite experimentar con decodificacion greedy y contexto de 2048 tokens.
- Analisis de sesgos linguisticos: comparar las tasas de acierto en bjn, id, jv, min y su para cuantificar el sesgo hacia el ingles en modelos pequenos ajustados en un solo idioma.
- Docencia y divulgacion: ejemplo practico y trazable de pipeline de ajuste LoRA con evaluacion multilingue, util en cursos de NLP o talleres de fine-tuning.
- Baseline para estudios de "preference tuning": el checkpoint forma parte de una serie (`s01c_language_medium`) que permite comparar variantes de configuracion y semilla.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max 2048 tokens, n=1319 por condicion, intervalos de Wilson al 95 %. La columna "Base" es el modelo base evaluado en el mismo split; "Delta" es la diferencia en puntos de accuracy.

| Eval | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| en | nativa (entrenamiento y evaluacion en ingles) | 0,8074 [0,785; 0,828] | 0,7908 | +1,67 |
| en (pro1) | nativa sobre la reinstanciacion pro1 | 0,7536 [0,730; 0,776] | 0,7460 | +0,76 |
| id | ancla en ingles (entrenado en en) | 0,6929 [0,668; 0,717] | 0,6619 | +3,11 |
| id (rt) | split de evaluacion round-trip | 0,7309 [0,706; 0,754] | ? | ? |
| bjn | ancla en ingles | 0,3723 [0,347; 0,399] | 0,3450 | +2,73 |
| bjn (rt) | round-trip | 0,6482 [0,622; 0,674] | ? | ? |
| jv | ancla en ingles | 0,2942 [0,270; 0,319] | 0,2350 | +5,91 |
| jv (rt) | round-trip | 0,6816 [0,656; 0,706] | ? | ? |
| min | ancla en ingles | 0,3116 [0,287; 0,337] | 0,2775 | +3,41 |
| min (rt) | round-trip | 0,6497 [0,624; 0,675] | ? | ? |
| su | ancla en ingles | 0,2790 [0,255; 0,304] | 0,2441 | +3,49 |
| su (rt) | round-trip | 0,6770 [0,651; 0,702] | ? | ? |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks generales en la informacion disponible. Los valores "?" corresponden a condiciones para las que la model card no reporta referencia del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 2B parametros; en fp16 el peso ronda los 4-5 GB, y el repo ocupa 3,9 GB. Con cuantizacion de 4 bits (si se convierte) cabria en torno a 2-3 GB, pero no se publican cuantizaciones GGUF.
- GPU recomendadas: no especificadas por el autor. Por tamano del base, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas en fp16, y en 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (libreria declarada), endpoints de inferencia del Hub (`endpoints_compatible`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser un transformer estandar de la familia Qwen3.5 deberian ser compatibles si se exportan los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/Qwen3.5-2B LoRA) | ~2B (base) | no disponible | 0,8074 (nativa en) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | 0,7908 (nativa en) | segun Qwen | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun documentacion publica) | no disponible en la informacion | Apache 2.0 (segun documentacion publica) | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128K (segun documentacion publica) | no disponible en la informacion | Llama 3.2 Community | Hugging Face |

La comparativa con Qwen2.5-1.5B-Instruct y Llama-3.2-1B-Instruct se ofrece solo como referencia de categoria; no se dispone de sus resultados en GSM8K dentro de la informacion proporcionada, por lo que no se puede establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para el alcance; no esta pensado para produccion.
- Riesgo de alucinacion: como cualquier modelo de 2B ajustado con SFT, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio GSM8K.
- Rendimiento bajo en idiomas de Indonesia en la condicion de ancla en ingles (jv 0,2942; su 0,2790; min 0,3116; bjn 0,3723), lo que refleja sesgo hacia el ingles.
- El ajuste se realizo solo en ingles; no se garantiza calidad en otros idiomas mas alla de la transferencia medida.
- No se documenta la longitud de contexto del modelo base en la informacion proporcionada; la evaluacion usa un maximo de 2048 tokens generados, lo que no equivale a la ventana de contexto.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe respetarse; la model card no la detalla.
- No se publican cuantizaciones GGUF ni pesos convertidos para llama.cpp/Ollama, por lo que el despliegue en local requiere conversion manual.
- El recuento de parametros del Hub no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El tag `indonesian-languages` y `low-resource` describe el contexto del estudio, no una capacidad garantizada del modelo en esos idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluacion citados en la model card:
  - https://huggingface.co/datasets/sanggusti/gsm8k-en
  - https://huggingface.co/datasets/sanggusti/gsm8k-en-pro1
  - https://huggingface.co/datasets/sanggusti/gsm8k-bjn
  - https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-id
  - https://huggingface.co/datasets/sanggusti/gsm8k-id-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-jv
  - https://huggingface.co/datasets/sanggusti/gsm8k-jv-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-min
  - https://huggingface.co/datasets/sanggusti/gsm8k-min-rt
  - https://huggingface.co/datasets/sanggusti/gsm8k-su
  - https://huggingface.co/datasets/sanggusti/gsm8k-su-rt
