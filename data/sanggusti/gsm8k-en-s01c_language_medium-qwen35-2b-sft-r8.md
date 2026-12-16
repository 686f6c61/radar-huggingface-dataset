# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8` es un checkpoint de ajuste fino mediante LoRA (SFT) sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 88). El modelo está especializado en razonamiento aritmético de tipo GSM8K y se entrena exclusivamente con datos en inglés procedentes del dataset `sanggusti/gsm8k-en-rft` (914 filas, revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`).

El interés del checkpoint radica en su carácter experimental: evalúa cómo el ajuste fino en inglés (LoRA, rango 16) afecta al rendimiento aritmético en inglés y en varios idiomas de Indonesia (bjn, id, jv, min, su), incluyendo evaluaciones "round-trip". Los resultados publicados muestran mejoras moderadas sobre el modelo base (por ejemplo, +1,29 puntos en GSM8K inglés nativo, hasta +4,85 en jv). Es un artefacto de investigación de bajo número de descargas (45) y sin likes, orientado a reproducibilidad de estudios de preferencia/idioma, no a despliegue en producción.

El repositorio ocupa 3,9 GB y los pesos están en formato safetensors con arquitectura `qwen3_5_text`. La model card declara licencia MIT y etiquetas de "low-resource", "indonesian-languages", "preference-tuning", "research", "lora" y "sft".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_text (transformer, segun tag de Hugging Face) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | ingles (declarado en la model card: `language: [en]`); evaluado tambien en bjn, id, jv, min y su |
| Licencia | MIT (segun la model card del autor) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino LoRA con `lora_r = 16`, `lora_alpha = 32`, `lora_dropout = 0.05` y modulos entrenables `all-linear` (entre ellos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y las proyecciones `in_proj_*` de la arquitectura Qwen3.5). El entrenamiento usa SFT sobre 914 filas de `sanggusti/gsm8k-en-rft`, con `batch_size = 4`, `learning_rate = 2e-4`, 3 epocas, scheduler coseno (`scheduler_num_cycles = 0.5`), `warmup_ratio = 0.03`, `max_grad_norm = 1.0`, `weight_decay = 0.0` y `train_on_inputs = True`.

La evaluacion emplea el scorer `numeric_match_locale` con temperatura 0.0 y `max_tokens = 2048`, con intervalos de confianza Wilson al 95% y `n = 1319` por condicion. Se comparan condiciones "English anchor" (entrenado en ingles) y "round-trip" (split de evaluacion de ida y vuelta). No se documenta en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF/DPO; el metodo se describe como RFT-SFT (LoRA).

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K (razonamiento matematico elemental en varios pasos).
- Razonamiento en ingles como idioma de entrenamiento principal.
- Evaluacion y transferencia parcial a idiomas de Indonesia (bjn, id, jv, min, su) en tareas aritmeticas.
- Evaluacion en modo "round-trip" (traduccion ida y vuelta) para medir robustez multilingue.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Investigacion academica sobre transferencia entre idiomas: el checkpoint permite reproducir el estudio `s01c_language_medium` y comparar el efecto del ajuste fino en ingles sobre el rendimiento en bjn, id, jv, min y su mediante el scorer `numeric_match_locale`.
- Analisis de preferencias y SFT en modelos pequenos: sirve como punto de referencia para estudiar como LoRA de rango 16 modifica el comportamiento aritmetico de `Qwen/Qwen3.5-2B` con solo 914 filas de datos.
- Evaluacion de robustez mediante round-trip: los splits `gsm8k-*-rt` permiten medir si las mejoras en ingles se mantienen tras traduccion de ida y vuelta, util en estudios de sesgo linguistico.
- Generacion de lineas base para ablaciones: al fijar semilla 88 y una configuracion concreta, es util como control en comparaciones de hiperparametros (rango LoRA, tasa de aprendizaje, numero de epocas).
- Prototipado docente de ajuste fino con `transformers` y LoRA: el repositorio incluye hiperparametros completos y pines de dataset, lo que facilita reproducir el pipeline en entornos de investigacion con recursos limitados.
- Evaluacion comparativa de modelos de 2B en tareas GSM8K: permite contrastar el delta frente al base (+1,29 puntos en ingles nativo) y frente a otras configuraciones del mismo estudio.

## Benchmarks y rendimiento

Resultados publicados en la model card (scorer `numeric_match_locale`, temperatura 0.0, `max_tokens = 2048`, intervalos Wilson 95%, `n = 1319`):

| Eval | Condicion | Accuracy | Base | Delta |
|---|---|---|---|---|
| bjn | English anchor (entrenado en en) | 0.3692 [0.344, 0.396] | 0.3450 | +2.43 |
| bjn (rt) | round-trip eval split | 0.6467 [0.621, 0.672] | no disponible | no disponible |
| en | native (entrenamiento y evaluacion en en) | 0.8036 [0.781, 0.824] | 0.7908 | +1.29 |
| en (pro1) | native en re-instanciacion pro1 | 0.7574 [0.734, 0.780] | 0.7460 | +1.14 |
| id | English anchor (entrenado en en) | 0.6801 [0.654, 0.705] | 0.6619 | +1.82 |
| id (rt) | round-trip eval split | 0.7354 [0.711, 0.759] | no disponible | no disponible |
| jv | English anchor (entrenado en en) | 0.2835 [0.260, 0.308] | 0.2350 | +4.85 |
| jv (rt) | round-trip eval split | 0.6785 [0.653, 0.703] | no disponible | no disponible |
| min | English anchor (entrenado en en) | 0.2987 [0.275, 0.324] | 0.2775 | +2.12 |
| min (rt) | round-trip eval split | 0.6391 [0.613, 0.665] | no disponible | no disponible |
| su | English anchor (entrenado en en) | 0.2737 [0.250, 0.298] | 0.2441 | +2.96 |
| su (rt) | round-trip eval split | 0.6785 [0.653, 0.703] | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K estandar fuera de los splits citados ni comparativas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta verificado y la model card no indica tamano de pesos; no debe inferirse VRAM a partir del tamano del repo (3,9 GB, que incluye pesos y posibles artefactos de entrenamiento).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU consumer: no disponible; depende del tamano real del modelo base `Qwen/Qwen3.5-2B` y de la cuantizacion aplicada, datos no publicados.
- Opciones de despliegue: `transformers` (indicado en la model card, `library_name: transformers`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/...-qwen35-2b-sft-r8) | no disponible | no disponible | 0.8036 (split `gsm8k-en`, n=1319) | MIT | Hugging Face, 45 descargas |
| Qwen/Qwen3.5-2B (base) | no disponible | no disponible | 0.7908 (mismo split) | no disponible | Hugging Face |
| Otras configuraciones del estudio s01c | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas externas de la misma categoria (mismo tamano o misma tarea); la unica comparativa documentada es frente al modelo base en los splits del propio estudio.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente ("Research artifact; see the study reports for scope"); no esta pensado para produccion.
- Sesgos conocidos: no documentados en la informacion disponible; el entrenamiento se limita a 914 filas en ingles, lo que puede introducir sesgos de dominio y de idioma.
- Riesgo de alucinacion: no evaluado; al tratarse de un ajuste fino sobre un modelo de 2B en tareas aritmeticas, el riesgo en generacion abierta no esta cuantificado.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada; el entrenamiento es solo en ingles y el rendimiento en idiomas de Indonesia (jv, min, su, bjn) es bajo en la condicion English anchor (0,27-0,37), aunque mejora en round-trip.
- Restricciones de licencia: la model card declara MIT, pero la licencia del modelo base `Qwen/Qwen3.5-2B` no se especifica en la informacion disponible; conviene verificar la compatibilidad antes de uso comercial.
- Caveats para produccion: 45 descargas y 0 likes; sin garantias de mantenimiento, sin datos de cuantizacion ni de despliegue en servidores de inferencia; los intervalos de confianza Wilson indican solapamiento entre base y checkpoint en varias condiciones, por lo que las mejoras deben interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluacion citados en la model card: `sanggusti/gsm8k-bjn@87328ed9`, `sanggusti/gsm8k-bjn-rt@48154ba2`, `sanggusti/gsm8k-en@7b1298ef`, `sanggusti/gsm8k-en-pro1@aea87643`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-rt@8f456925`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-jv-rt@7412f485`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-min-rt@32a21140`, `sanggusti/gsm8k-su@f1708e79`, `sanggusti/gsm8k-su-rt@83cd9ad4`
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
