# yunjae-won/CRISP-Qwen3-4B

## Resumen

CRISP-Qwen3-4B es un fine-tune de Qwen/Qwen3-4B publicado por yunjae-won el 22 de diciembre de 2026, orientado a razonamiento matematico mediante destilacion por contraste. El modelo implementa la perdida CRISP (Contrastive Rewards from Instruction-Steered Policies) descrita en el paper "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

La idea central es que un profesor (Qwen3-14B) puntua dos veces cada token generado por el estudiante: una con el prompt matematico estandar y otra con una instruccion que lo fuerza a razonar incorrectamente. La diferencia de log-probabilidades actua como recompensa, regularizada con una penalizacion KL inversa (beta = 0.05) hacia la politica inicial del estudiante. El entrenamiento se realizo sobre un split de OpenThoughts math (30.000 problemas) durante 100 pasos.

Con 4.022 millones de parametros, es un modelo de texto en transformers/safetensors con contexto heredado de Qwen3-4B. Es relevante porque propone una alternativa ligera de destilacion contrastiva sin necesidad de etiquetas humanas ni de un profesor mas grande que el estudiante en orden de magnitud, y publica checkpoints intermedios cada 10 pasos para analizar la dinamica del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo no publica GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de unos 4.022 millones de parametros. El ajuste se realizo con la perdida CRISP: un profesor Qwen3-14B puntua cada token del estudiante en dos condiciones (prompt matematico estandar y prompt con instruccion de razonamiento incorrecto), y la diferencia de log-probabilidades se usa como recompensa. Una penalizacion KL inversa con coeficiente beta = 0.05 regulariza al estudiante hacia su politica inicial.

Los datos de entrenamiento provienen del split `yunjae-won/openthoughts_math_30k_opsd_split`, con 30.000 problemas matematicos. Se ejecutaron 100 pasos de entrenamiento, con checkpoints publicados como tags cada 10 pasos (de `step-10` a `step-100`). El checkpoint por defecto, al que apunta `main`, es `step-60`, con una Accuracy@12 media del 42,28 %. La evaluacion se hizo con thinking desactivado, 12 muestras por problema a temperatura 1.0 y top-p 1.0, sin top-k, con un limite de 16.384 tokens nuevos.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue (idiomas no confirmados en la informacion).
- Razonamiento matematico de competicion (AMC, AIME, HMMT) en modo sin thinking.
- Destilacion contrastiva con profesor "peor" guiado por instrucciones, segun el metodo CRISP.
- Razonamiento paso a paso en cadenas de pensamiento (el modelo base Qwen3-4B soporta modo thinking; la evaluacion del fine-tune lo desactiva).
- Fine-tune ligero de 100 pasos, pensado para estudiar la dinamica de la destilacion contrastiva.
- No se documentan tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en destilacion contrastiva: replicar o extender el metodo CRISP usando los checkpoints intermedios de `step-10` a `step-100` para analizar como evoluciona la recompensa contrastiva a lo largo del entrenamiento.
- Evaluacion de metodos de destilacion sin etiquetas: usar el modelo como punto de partida para comparar CRISP frente a DPO, distillation clasica o RLHF en benchmarks de matematicas como AMC23, AIME24 o HMMT25.
- Generacion de soluciones matematicas paso a paso: el modelo esta especializado en problemas de competicion con cadenas de razonamiento largas (hasta 16.384 tokens nuevos en evaluacion).
- Destilacion de profesor a estudiante en entornos con recursos limitados: el estudiante de 4B compite con un profesor de 14B usando solo la diferencia de log-probabilidades, lo que abarata el pipeline frente a tecnicas que requieren recompensas aprendidas o juicios humanos.
- Baseline en pipelines de investigacion reproducible: al ser un fine-tune sobre Qwen3-4B con receta publica (beta = 0.05, 100 pasos, 30.000 problemas), sirve como referencia reproducible en articulos.
- Prototipado rapido con `transformers`: al cargar como `AutoModelForCausalLM` desde safetensors, puede integrarse en notebooks de investigacion con TGI o vLLM para lotes de evaluacion.

## Benchmarks y rendimiento

Evaluacion publicada por el autor (thinking desactivado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin top-k, 16.384 tokens nuevos como maximo):

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 42,28 % (step 60) |

No se desglosan los resultados por benchmark individual, y no se han publicado comparaciones numericas directas con otros modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo denso de 4.022 millones de parametros en bf16 ocupa aproximadamente 8 GB en pesos, por lo que con cache KV y overhead se situa en el rango 10-14 GB, aunque no esta publicado por el autor.
- GPU recomendadas: no disponibles; por tamano, el modelo deberia caber en GPUs consumer de gama alta (RTX 4090 24 GB, RTX 3090 24 GB) en bf16, y en menores (RTX 4070 12 GB, RTX 3060 12 GB) con cuantizacion.
- No cabe en GPUs de 8 GB o menos en bf16 sin cuantizacion; la cuantizacion GGUF no esta publicada, habria que generarla o usar tecnicas como AWQ/GPTQ por cuenta del usuario.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` y endpoints compatibles (tags del Hub); no se documenta compatibilidad con vLLM, llama.cpp u Ollama, aunque son opciones razonables al tratarse de un Qwen3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B (este) | 4,02 B | No disponible | 42,28 % Accuracy@12 media en benchmarks matematicos (step 60) | No disponible | Hugging Face (131 descargas, 1 like) |
| Qwen/Qwen3-4B (base) | ~4 B | No disponible en la info | No reportado | Licencia del modelo base | Hugging Face |
| Qwen3-14B (profesor en el paper) | ~14 B | No disponible en la info | No reportado | Licencia del modelo base | Hugging Face |

La informacion disponible no permite comparar el rendimiento numerico de CRISP-Qwen3-4B frente a estas alternativas ni frente a otros fine-tunes de Qwen3, porque solo se publica la metrica agregada Accuracy@12 del propio modelo.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; depende de la licencia de Qwen3-4B, que el autor no declara.
- Idiomas soportados no confirmados: no se documenta cobertura multilingue.
- Especializacion estrecha: el fine-tune se centra en matematicas (OpenThoughts math) y puede degradar capacidades conversacionales generales respecto al Qwen3-4B base.
- Contexto: no se documenta la longitud maxima de contexto del fine-tune; conviene no asumir mas alla de lo publicado.
- La evaluacion oficial se realizo con thinking desactivado; el rendimiento en modo thinking no esta documentado.
- Accuracy@12 media de 42,28 % es una metrica agregada sin desglose por benchmark, lo que dificulta evaluar fortalezas y debilidades concretas.
- El modelo es un checkpoint intermedio de 100 pasos; la seleccion del step 60 implica que el entrenamiento no convergio o empeoro en pasos posteriores, segun la curva del autor.
- Es un modelo reciente (subido el 22 de diciembre de 2026) con muy poca adopcion (131 descargas, 1 like): falta validacion de la comunidad y pruebas independientes.
- No se documentan sesgos especificos; al derivar de Qwen3, hereda los sesgos del modelo base.
- En evaluacion se usaron 12 muestras por problema con temperatura 1.0, lo que implica un coste computacional alto; en produccion habria que elegir una estrategia de muestreo distinta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B
- Checkpoint step-60: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B/tree/step-60
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP en Hugging Face: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Paper: https://arxiv.org/abs/2612.15491
- Cita BibTeX (Won et al., 2026): eprint 2612.15491, primaryClass cs.LG
