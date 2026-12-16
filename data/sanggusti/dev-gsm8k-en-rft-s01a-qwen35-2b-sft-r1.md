# sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1

## Resumen

`sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` es un checkpoint de ajuste fino (fine-tuning) de tipo LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` en Hugging Face. Forma parte de un estudio de investigacion denominado "native-preference-tuning" (configuracion de serie `s01a_language_medium`) orientado a tareas de razonamiento matematico en ingles, concretamente al conjunto de datos GSM8K. El modelo se ha entrenado mediante la tecnica RFT-SFT (Rejection Fine-Tuning combinada con Supervised Fine-Tuning) con semilla 11.

El checkpoint es un experimento de investigacion de bajo perfil (60 descargas, 0 likes en el momento de la consulta) y se declara explicitamente como "dev checkpoint (pilot/smoke run)" en la propia model card. Su relevancia radica en servir como punto de referencia reproducible dentro de un estudio comparativo de tecnicas de ajuste por preferencias en modelos pequenos (2B parametros) y en escenarios de bajos recursos linguisticos, no como un modelo listo para produccion.

La arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 2B parametros, orientada a generacion de texto, con soporte de etiquetas think segun la nomenclatura del modelo base. El contexto, los idiomas y la licencia del checkpoint final no estan documentados de forma completa en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (tag `qwen3_5_text`), con adaptadores LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (tamano del repo: 3,9 GB; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) segun la model card; el resto no disponible |
| Licencia | MIT (segun la model card; el campo de licencia de la ficha de HF figura como no disponible) |
| Formato de pesos | safetensors |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | RFT-SFT (LoRA) |
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft` (914 filas, cobertura 0,914) |
| Semilla | 11 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 orientado a texto. Sobre el modelo base se ha aplicado un ajuste fino con LoRA de rango 16 (`lora_r = 16`), `lora_alpha = 32`, `lora_dropout = 0,05` y modulos objetivo que cubren todas las proyecciones lineales del transformer: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_b`, `in_proj_a`, `in_proj_z`, `in_proj_qkv` y `out_proj`. La presencia de proyecciones `in_proj_*` sugiere componentes de tipo SSM o hibridos en la arquitectura base, aunque no se detalla en la informacion disponible.

El entrenamiento se realizo durante 3 epocas con `batch_size = 4`, tasa de aprendizaje `2e-4`, planificador coseno con `warmup_ratio = 0,03`, `weight_decay = 0,0`, `max_grad_norm = 1,0` y `train_on_inputs = True`. Los datos provienen del dataset `sanggusti/gsm8k-en-rft` en su revision `5c8d0bac27dd53837dab067dc344a30ebf727b77`, con 914 filas y cobertura 0,914. No se documenta el numero total de tokens de entrenamiento ni si hubo fases adicionales de RLHF o DPO mas alla del esquema RFT-SFT.

## Capacidades

- Generacion de texto en ingles orientada a resolucion de problemas matematicos de tipo GSM8K (aritmetica de varios pasos).
- Razonamiento numerico y comparacion de respuestas mediante el scorer `numeric_match_locale`.
- Ajuste fino especifico para el formato de respuesta de GSM8K, con decodificacion a temperatura 0,0 y hasta 2048 tokens en evaluacion.
- Capacidad de seguir cadenas de razonamiento (el modelo base Qwen3.5 emplea etiquetas think, segun la nomenclatura de su familia).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modelo esta orientado a tareas de un solo turno de razonamiento matematico.
- Capacidades multilingues: limitadas al ingles segun la model card; no se documentan otros idiomas.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles en la informacion proporcionada, mas alla de la herencia del modelo base.

## Casos de uso

- Evaluacion comparativa de tecnicas de ajuste por preferencias: el checkpoint sirve como punto de referencia reproducible (semilla 11, configuracion `s01a_language_medium`) para medir el efecto de RFT-SFT frente a otros metodos en modelos de 2B parametros sobre GSM8K.
- Investigacion en modelos de bajos recursos: util como caso de estudio de ajuste fino con LoRA sobre un modelo pequeno para una tarea concreta con solo 914 ejemplos de entrenamiento.
- Generacion de soluciones paso a paso a problemas aritmeticos: el modelo puede emplearse para producir cadenas de razonamiento numerico en ingles, aunque su uso en produccion no esta recomendado al tratarse de un checkpoint de desarrollo.
- Banco de pruebas para pipelines de evaluacion: el scorer `numeric_match_locale` y la configuracion de decodificacion (temperatura 0,0, max 2048 tokens) permiten reproducir la evaluacion del autor sobre el split `sanggusti/gsm8k-en@7b1298ef`.
- Experimentos de destilacion o continuacion del ajuste: al ser un LoRA sobre Qwen3.5-2B, puede servir como inicializacion para estudios posteriores de ajuste con datos adicionales o de otras lenguas.
- Analisis de robustez y alucinacion en modelos pequenos: util para estudiar como un ajuste fino estrecho en una tarea matematica afecta al comportamiento general del modelo base.
- Docencia y formacion: ejemplo practico de configuracion LoRA (rango, alpha, modulos objetivo, hiperparametros) para explicar el flujo completo de RFT-SFT en un modelo de 2B.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card son los siguientes:

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,7983 [0,776; 0,819] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

El scorer empleado es `numeric_match_locale` (primario), con temperatura de decodificacion 0,0 y maximo de 2048 tokens. La referencia base y el delta no estan disponibles en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval, GSM8K completo ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repo es de 3,9 GB, lo que da una cota superior aproximada del espacio en disco de los pesos en safetensors; no se debe inferir de ello el numero de parametros ni la VRAM exacta.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repo, un modelo de esta categoria (familia Qwen3.5-2B) es plausible que quepa en GPUs de consumo como RTX 4090 o RTX 3090 en precision reducida, pero este dato no esta confirmado en la ficha.
- Cabe en GPU de consumo: no confirmado; no disponible.
- Opciones de despliegue: la libreria declarada es `transformers`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni existen pesos GGUF publicados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa de la misma categoria (modelos pequenos ajustados para razonamiento matematico), se podrian considerar el propio modelo base `Qwen/Qwen3.5-2B` y otros checkpoints de la misma serie de estudio (`s01a_language_medium`), pero no se han encontrado resultados publicados de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | GSM8K (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` | No disponible (base 2B) | No disponible | 0,7983 (n=1319) | MIT (segun model card) | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B (segun nombre) | No disponible | No disponible | No disponible | Hugging Face |
| Otros checkpoints de la serie `s01a_language_medium` | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de desarrollo: la propia model card lo califica como "dev checkpoint (pilot/smoke run)"; no esta pensado para uso en produccion.
- Hiperparametros no registrados: la model card indica que los hiperparametros mas alla del nombre de la ejecucion no estan registrados en el repositorio.
- Evaluacion limitada: solo se reporta una evaluacion de desarrollo (dev eval) sobre GSM8K en ingles; no hay resultados de benchmarks generales ni de otras tareas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar ajustado solo en ingles y en un dominio matematico estrecho, es esperable un sesgo hacia ese dominio y una degradacion en tareas generales, aunque no esta cuantificado.
- Riesgo de alucinacion: no cuantificado; en tareas matematicas de varios pasos, los modelos pequenos de 2B tienden a producir razonamientos erroneos, pero no hay datos especificos para este checkpoint.
- Limitaciones de contexto e idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-2B` antes de un uso comercial.
- Formato de pesos: solo safetensors; no hay versiones cuantizadas publicadas, lo que limita su despliegue en entornos con restricciones de memoria.
- Reproducibilidad: la evaluacion se realizo con un scorer especifico (`numeric_match_locale`) y una configuracion de decodificacion concreta; los resultados pueden no ser comparables con evaluaciones estandar de GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del estudio (referenciado en la model card, ruta no verificada): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` (seccion 3)
