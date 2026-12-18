# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de "native preference tuning" orientado a lenguas con pocos recursos, en concreto el banjar (codigo ISO `bjn`), una lengua regional de Indonesia. El modelo se entrena con pares de preferencia derivados del dataset `sanggusti/gsm8k-bjn-rft-pairs` (422 filas) para mejorar el razonamiento aritmetico en banjar sin degradar el rendimiento en ingles.

El checkpoint se distribuye como adaptador LoRA (r=16, alpha=32, modulos lineales) en formato safetensors, con un tamano de repositorio de 3,9 GB. La evaluacion del autor reporta una precision de 0,3700 en el split de banjar (frente a 0,3450 del base, +2,50 puntos) y 0,8021 en ingles (frente a 0,7908, +1,14 puntos), medidos con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos.

Su relevancia es metodologica: documenta de forma reproducible un pipeline completo (pines de revision de datasets, hiperparametros, intervalos de Wilson al 95 % y exportaciones de evaluacion) para aplicar DPO a un modelo de 2B en una lengua de bajos recursos, con licencia MIT y compatibilidad con endpoints de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) con adaptador LoRA |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa `max_length` = 3072) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se ajusta mediante LoRA con `r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05 y `lora_trainable_modules` = all-linear. Los modulos objetivo incluyen `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos de proyeccion de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, lo que indica que el bloque base incorpora componentes de tipo SSM o hibridos ademas de atencion estandar.

El ajuste usa DPO con perdida sigmoide (`beta` = 0,1), 3 epocas, `learning_rate` = 5e-6, `batch_size` = 4 con `gradient_accumulation_steps` = 4 (`per_device_batch_size` = 1), scheduler coseno con `warmup_ratio` = 0,03, `weight_decay` = 0,0, `max_grad_norm` = 1,0 y truncado `keep_end` con `train_on_inputs` = True. La semilla es 33. Los datos de preferencia provienen de `sanggusti/gsm8k-bjn-rft-pairs` en la revision `ef600368cdfda4fadea303c982d21a5baa44e185`, con 422 filas y una cobertura de 0,422.

## Capacidades

- Generacion de texto conversacional en banjar y en ingles.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, evaluado con el scorer `numeric_match_locale` (comparacion numerica sensible a la configuracion regional).
- Ajuste por preferencias para alinear las respuestas hacia formatos y resultados correctos en el dominio de matematicas escolares.
- Capacidad multilingue limitada: banjar como idioma objetivo y ingles como idioma de control de regresion.
- Soporte conversacional (`conversational` en los tags) y compatibilidad con endpoints de transformers.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en alineacion de lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de DPO sigmoide frente al modelo base en banjar, con intervalos de Wilson y evaluacion en ingles para detectar olvido catastrofico.
- Evaluacion de tecnicas de preferencia: util para replicar el barrido de configuraciones de la serie `s01c_language_medium` (distintos metodos de perdida, semillas y tasas de datos) y comparar deltas de precision.
- Generacion de respuestas matematicas en banjar: puede emplearse para producir soluciones paso a paso a problemas aritmeticos en contextos educativos locales, aunque con precision moderada (0,37).
- Filtrado y aumento de datos: las respuestas generadas pueden usarse como candidatos para construir nuevos pares de preferencia o para preetiquetar datasets de banjar antes de revision humana.
- Banco de pruebas de regresion multilingue: el par de evaluacion banjar/ingles permite monitorizar si un ajuste posterior en una lengua minoritaria degrada el rendimiento en ingles.
- Integracion en pipelines de transformers: al ser un adaptador LoRA sobre un base de 2B con licencia MIT, puede cargarse en entornos de investigacion y servirse mediante endpoints compatibles con la API de transformers.
- Prototipado de asistentes educativos regionales: como base para experimentos de tutoria matematica en banjar, siempre con validacion humana dado el nivel de precision.

## Benchmarks y rendimiento

Evaluacion del autor con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048 e intervalos de Wilson al 95 %.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoide nativo | 0,3700 [0,344; 0,396] | 1319 | 0,3450 | +2,50 |
| en | Regresion en ingles, checkpoint DPO | 0,8021 [0,780; 0,823] | 1319 | 0,7908 | +1,14 |

Datos de evaluacion: `sanggusti/gsm8k-bjn@87328ed9` para banjar y `sanggusti/gsm8k-en@7b1298ef` para ingles. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el. El modelo base es Qwen/Qwen3.5-2B y el repo ocupa 3,9 GB, pero no se documenta el desglose entre pesos base y adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; depende del tamano real del base y de la cuantizacion, dato no documentado.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (`endpoints_compatible` en los tags). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3 | No verificado (base Qwen3.5-2B + LoRA) | No disponible | bjn 0,3700; en 0,8021 (GSM8K, numeric_match_locale) | MIT | Hugging Face, 71 descargas |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre del modelo) | No disponible | bjn 0,3450; en 0,7908 en la misma evaluacion | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie s01c_language_medium | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que la deteccion de idioma (LID) queda por debajo del umbral de 0,90 (`pool_exclude`), por lo que la calidad de los datos en banjar no esta plenamente validada.
- Precision moderada en banjar (0,3700): un 63 % de respuestas incorrectas en el split evaluado, insuficiente para uso autonomo en produccion.
- Riesgo de alucinacion en razonamiento aritmetico: el scorer `numeric_match_locale` solo comprueba la coincidencia numerica, no la validez del razonamiento intermedio.
- Cobertura de datos baja: 422 filas con cobertura 0,422 sobre el dataset de pares, lo que limita la generalizacion.
- El checkpoint es un adaptador LoRA: requiere cargar el modelo base Qwen/Qwen3.5-2B para su uso.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base puede tener condiciones propias no detalladas en la informacion disponible; conviene revisar la licencia de Qwen/Qwen3.5-2B antes de desplegar.
- No hay datos de cuantizacion, latencia ni requisitos de hardware verificados, lo que dificulta planificar un despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de pares de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
