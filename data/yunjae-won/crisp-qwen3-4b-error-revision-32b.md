# yunjae-won/CRISP-Qwen3-4B-Error-Revision-32B

## Resumen

CRISP-Qwen3-4B-Error-Revision-32B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, desarrollado por el usuario yunjae-won en el marco del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se obtiene mediante destilacion contrastiva de conocimiento: se emplea Qwen3-32B como "profesor peor" (teacher que revisa pasos intermedios y corrige errores) y Qwen3-14B como denominador de la recompensa, comparando sus log-probabilidades por token bajo un prompt matematico estandar. El resultado es un modelo de 4.022 millones de parametros especializado en razonamiento matematico.

El modelo se entrena sobre una division del dataset OpenThoughts math (30.000 muestras) durante 50 pasos con un coeficiente KL de 5, y se publica como paso de investigacion asociado al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027). Su relevancia radica en que demuestra que un profesor de mayor tamano que comete errores controlados puede generar senales de recompensa mas utiles que un profesor perfecto, permitiendo destilar capacidades de razonamiento matematico en un modelo de 4B.

El checkpoint publicado reporta una Accuracy@12 media del 25,33 % en el paso 50 sobre un conjunto de evaluacion de matematicas de competicion (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre). Es un modelo de investigacion, con licencia no disponible y sin datos declarados de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto largo, pero no se declara en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Tamano del repositorio | 40,2 GB |
| Checkpoint principal | step-50 (tags step-10 a step-50 cada 10 pasos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-4B, con 4.022 millones de parametros. El entrenamiento sigue el metodo Error-Revision (32B) del proyecto CRISP: se pide a Qwen3-32B que verifique pasos intermedios y corrija errores, y la recompensa se calcula comparando las log-probabilidades por token de Qwen3-32B frente a las de Qwen3-14B bajo el prompt matematico estandar. Esta formulacion contrastiva (numerador Qwen3-32B, denominador Qwen3-14B) busca aprovechar un "profesor peor" que falla de forma controlada para producir senales de destilacion mas informativas que un profesor perfecto.

El ajuste se realiza sobre la division de matematicas de OpenThoughts (30.000 muestras) durante 50 pasos de entrenamiento con un coeficiente KL (beta) de 5. Se publican checkpoints cada 10 pasos (step-10 a step-50), y la rama `main` apunta a step-50. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases adicionales, ni el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico en el dominio de competiciones (AMC, AIME, HMMT).
- Resolucion de problemas de matematicas paso a paso, con capacidad de revision de pasos intermedios heredada del proceso de destilacion.
- Generacion conversacional (pipeline text-generation, tag conversational).
- Compatibilidad con transformers y text-generation-inference, y con endpoints compatibles.
- Modo "thinking" del modelo base Qwen3-4B (la evaluacion del autor lo desactiva explicitamente, lo que indica que el modelo base lo soporta; no se confirma que el finetune lo preserve).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Evaluacion de investigacion en destilacion contrastiva: el modelo sirve como referencia reproducible para comparar metodos de destilacion con profesores imperfectos sobre Qwen3-4B, dado que se publican checkpoints intermedios cada 10 pasos.
- Generacion de soluciones matematicas paso a paso: util para prototipar tutores o asistentes que expliquen la resolucion de problemas de competicion, aprovechando el entrenamiento sobre OpenThoughts math.
- Benchmarking de razonamiento matematico en modelos pequenos: sirve como punto de comparacion (Accuracy@12 del 25,33 % en el paso 50) frente a otros finetunes de Qwen3-4B en tareas AMC/AIME/HMMT.
- Filtrado o generacion de datos sinteticos de matematicas: el modelo puede producir cadenas de razonamiento para aumentar datasets de entrenamiento, aunque con verificacion posterior recomendada por el riesgo de alucinacion.
- Experimentos de decodificacion con muestreo multiple: el protocolo de evaluacion del autor (12 completions por problema, temperatura 1,0, top-p 1,0, hasta 16.384 tokens nuevos) es directamente replicable para medir Accuracy@12 en pipelines propios.
- Base para ajustes adicionales en dominios STEM: al estar construido sobre Qwen3-4B y con pesos en safetensors, puede servir como punto de partida para finetunes especificos en fisica, quimica o ingenieria.
- Integracion en entornos de inferencia estandar: al ser compatible con text-generation-inference y endpoints compatibles, puede desplegarse en infraestructura existente de generacion de texto sin adaptadores personalizados.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (paso 50) | 25,33 % |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | Thinking desactivado, 12 completions por problema, temperatura 1,0, top-p 1,0, sin top-k, maximo 16.384 tokens nuevos |

No se han publicado en la informacion disponible resultados desglosados por benchmark individual ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-10 GB para los 4,02B parametros, mas overhead de contexto y KV cache.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 4-5 GB; con 4 bits: aproximadamente 2,5-3,5 GB (estimaciones genericas para un modelo de 4B; no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion o evaluacion con lotes grandes; RTX 4090, RTX 3090 y GPUs con 12-24 GB para inferencia local en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 para contexto moderado, y en tarjetas de 6-8 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles segun los tags del Hub; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible (el repo solo contiene safetensors).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Error-Revision-32B | 4,02B | no disponible | Accuracy@12 media 25,33 % en AMC23/AIME24/AIME25/HMMT25 | no disponible | Hugging Face, safetensors, checkpoints step-10 a step-50 |
| Qwen/Qwen3-4B (base) | 4,02B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-14B (profesor denominador) | 14B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3-32B (profesor numerador) | 32B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de resultados numericos comparativos publicados en la informacion proporcionada para completar la comparativa con cifras.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe consultarse la licencia del modelo base Qwen3-4B y la del propio repositorio antes de desplegar en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real del finetune, aunque el modelo base Qwen3-4B es multilingue.
- Especializacion estrecha: el entrenamiento se limita a 50 pasos sobre matematicas de OpenThoughts, por lo que el rendimiento en tareas generales o de codigo puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo modelo de generacion de texto, puede producir razonamientos plausibles pero incorrectos; el protocolo de evaluacion con 12 muestras sugiere variabilidad alta entre completions.
- El modelo es un artefacto de investigacion asociado a un articulo (ICLR 2027) y no se presentan garantias de robustez en produccion.
- La evaluacion se realiza con thinking desactivado; no se reporta el rendimiento con el modo thinking activado.
- El tamano del repositorio (40,2 GB) indica que contiene multiples checkpoints, lo que puede complicar la descarga y el almacenamiento.
- No se declaran cuantizaciones oficiales ni resultados de latencia/throughput, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Error-Revision-32B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Error-Revision-32B/tree/step-50
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
