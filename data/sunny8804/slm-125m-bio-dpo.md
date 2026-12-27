# Sunny8804/slm-125m-bio-dpo

## Resumen

`slm-125m-bio-dpo` es un modelo de lenguaje de 125,8 millones de parametros entrenado desde cero por el usuario Sunny8804 (cuenta individual de Hugging Face) sobre un corpus biomedico en ingles. Se trata de un checkpoint de optimizacion de preferencias directa (DPO) inicializado a partir del modelo SFT de la misma familia, `Sunny8804/slm-125m-bio-sft`, y entrenado con tripletas de preferencia biomedicas filtradas por sesgo de posicion del juez.

Su proposito concreto es la respuesta a preguntas ancladas en contexto (grounded context QA) dentro del dominio biomedico: recibe un fragmento de contexto y una pregunta, y debe responder exclusivamente con informacion contenida en dicho contexto o rechazar la respuesta cuando no hay datos suficientes. El modelo forma parte de una familia de seis checkpoints publicados para demostrar buenas practicas de un pipeline completo de entrenamiento (pretraining, SFT, DPO, GRPO, RLAIF/PPO y RAFT) con un coste total acumulado de 23,33 dolares en Modal.

Es relevante ahora por dos motivos: por un lado, ejemplifica un flujo de alineamiento de bajo coste reproducible en hardware muy limitado (1x H100 para el paso DPO, 26 pasos de entrenamiento); por otro, documenta de forma inusual la antesala estadistica de los resultados, incluyendo intervalos de confianza del 95% y advertencias explicitas sobre la ausencia de significancia estadistica frente a la version SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia `llama` en transformers), entrenado desde cero |
| Parametros totales | 125.848.320 (125,8 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (no declarada en la model card; la evaluacion usa `seq=128`, `gen=64`) |
| Tipos de cuantizacion | No disponible (no se publican checkpoints cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamano del repo: 0,3 GB; compatible con `transformers` y `text-generation-inference`) |

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo denso de 125,8 M de parametros, con arquitectura de la familia Llama y tokenizer propio, inicializado desde el checkpoint base `slm-125m-bio-base`, que fue preentrenado durante 2 epocas sobre 1,63 B de tokens (3,26 B de tokens vistos) con una perplejidad de validacion de 14,48. Sobre el base se aplico un SFT multitarea orientado a QA anclada en contexto y refusal, y sobre ese checkpoint SFT se ejecuto el paso DPO aqui descrito.

El entrenamiento DPO utilizo tripletas de preferencia del conjunto `Pool B_rl` (516 prompts). El proceso de curacion aplico un juez Gemini con intercambio de posiciones (A,B)/(B,A): de las parejas no empatadas, se descartaron 34 por invertirse la preferencia del juez al cambiar el orden (47,9 %), se conservaron 37 preferencias on-policy consistentes y se anadieron 188 negativos duros sinteticos de tipo numerico, polaridad y rechazo, resultando en 225 tripletas limpias (202 de entrenamiento y 23 de validacion). Los hiperparametros fueron `beta=0.1`, tasa de aprendizaje `5e-6`, 1 epoca (26 pasos), batch de 8 y 1x H100. Las metricas de entrenamiento reportadas son `val_reward_acc=82,61%` y `val_mean_margin=+0.0411`, con un gasto de 0,008 dolares en GPU. El checkpoint SFT inicial tiene 125.848.320 parametros y sus pesos quedan muy cerca del resultado de DPO (perplejidad de validacion 28,930 frente a 28,929), lo que se traduce en una alineacion deliberadamente conservadora.

## Capacidades

- Generacion de texto en ingles con plantilla de chat propia basada en tokens especiales `bos`, `system`, `eos`, `user` y `assistant`.
- Respuesta a preguntas ancladas en contexto: el prompt de referencia exige responder usando unicamente el contexto proporcionado.
- Rechazo calibrado ante preguntas no respondibles: exige responder que no dispone de informacion suficiente cuando el contexto no contiene la respuesta.
- Razonamiento numerico dentro del contexto: la evaluacion mide numeric grounding (97,69 % en DPO, con n=36).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- El modelo no dispone de ventana de contexto larga documentada; la evaluacion se realizo con secuencias cortas.

## Casos de uso

- Extraccion de respuestas factuales sobre textos cientificos: dado un fragmento de un articulo biomedico y una pregunta concreta ("How many fibroblast cultures were cultured?"), el modelo responde de forma concisa y literal a partir del texto, gracias a su comportamiento de grounded QA.
- Filtrado y estructura de informes de laboratorio: procesar bloques de texto con valores numericos y obtener respuestas cortas extraidas directamente del contexto, con la ventaja de la salida breve (15,0 tokens de media) que reduce el coste de postprocesado.
- Deteccion de informacion ausente: como componente de un pipeline que necesita saber cuando un documento no contiene la respuesta, el modelo incorpora un comportamiento de rechazo entrenado de forma explicita (F1 de 0,900 en el conjunto de evaluacion).
- Investigacion academica sobre pipelines de RLHF a escala reducida: sirve como referencia reproducible para comparar DPO, GRPO, RLAIF y RAFT sobre ascendientes, porches y autoconcordancias, con codigo y datos de la evaluacion.
- Benchmarking de higiene de jueces LLM: el modelo documenta un metodo para detectar sesgo de posicion en jueces de preferencia (47,9 % de inversiones detectadas), aplicable al diseno de procesos de anotacion automatica.
- Experimentos de alineamiento de bajo presupuesto: con un coste de entrenamiento DPO de 0,008 dolares y un pipeline completo de 23,33 dolares, es adecuado para prototipar tecnicas de preferencia en un unico H100 antes de escalar a modelos mayores.
- Base educativa para construir modelos de dominio: puede servir como ejemplo didactico de construccion desde cero de un SLM de 125 M con tokenizer propio, datos proprietarios y evaluacion con intervalos de confianza.

## Benchmarks y rendimiento

Evaluacion en el pool de validacion retenido `D_eval` (n=240), con juez Gemini con intercambio de posiciones y tasa de victoria frente al checkpoint SFT (n=60) e intervalo de confianza del 95 %:

| Modelo | Perplejidad val compartida | Numeric grounding % (n) | Refusal (Precision / Recall / F1) | Tokens de salida medios | Tasa de victoria vs SFT (n=60, ±95 % CI) | Respondibles (n=30) | No respondibles (n=30) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `slm-125m-bio-base` | 23,813 | 72,29 % (16) | 0,000 / 0,000 / 0,000 | 107,8 | 10,0 % ± 5,1 % (peor, significativo) | 20,0 % ± 8,9 % | 0,0 % ± 0,0 % |
| `slm-125m-bio-sft` | 28,929 | 97,69 % (36) | 0,931 / 0,900 / 0,915 | 15,0 | Línea base | Línea base | Línea base |
| `slm-125m-bio-dpo` | 28,930 | 97,69 % (36) | 0,900 / 0,900 / 0,900 | 15,0 | 50,0 % ± 2,3 % (no significativo) | 50,0 % ± 4,7 % | 50,0 % ± 0,0 % |
| `slm-125m-bio-grpo` | 28,915 | 96,08 % (34) | 0,923 / 0,900 / 0,911 | 15,4 | 50,8 % ± 1,6 % (no significativo) | 51,7 % ± 3,3 % | 50,0 % ± 0,0 % |
| `slm-125m-bio-rlaif` | 28,925 | 97,47 % (33) | 0,878 / 0,900 / 0,889 | 15,2 | 52,5 % ± 3,6 % (no significativo) | 55,0 % ± 7,2 % | 50,0 % ± 0,0 % |
| `slm-125m-bio-raft` | 28,379 | 93,14 % (34) | 0,841 / 0,925 / 0,881 | 15,1 | 51,7 % ± 4,0 % (no significativo) | 53,3 % ± 8,1 % | 50,0 % ± 0,0 % |

No se reportan resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K, PubMedQA ni MedMCQA); el autor indica que el pool `D_eval` no presenta solapamiento de 13-gramas con los pools de entrenamiento ni con PubMedQA/MedMCQA. Tampoco se publican metricas de velocidad de KV-cache mas alla de la nota metodologica: en 1x H100 con `batch=1, seq=128, gen=64`, los seis checkpoints estan limitados por lanzamiento de kernels en Python, con aproximadamente 190-209 tokens por segundo y un `kv_speedup_x` de 0,98-1,00x.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,25 GB en bfloat16 para los pesos (125,8 M de parametros), mas el coste de activaciones y KV-cache; el repositorio ocupa 0,3 GB en disco.
- GPU recomendadas: cualquier GPU con suficiente memoria para cargar 0,3 GB, desde GPUs de consumo; el autor uso 1x H100 para entrenamiento (DPO) y 8x H100 para el preentrenamiento del modelo base.
- Cabe sobradamente en GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU, dado el reducido tamano.
- Opciones de despliegue: `transformers` (ejemplo oficial con `AutoModelForCausalLM` y `torch_dtype=torch.bfloat16`, `device_map="auto"`), `text-generation-inference` (etiqueta `text-generation-inference` presente) y endpoints compatibles (`endpoints_compatible`). No se mencionan conversiones a GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput: aproximadamente 190-209 tokens por segundo en 1x H100 con batch 1 y secuencias cortas; no se reportan mediciones en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `Sunny8804/slm-125m-bio-dpo` | 125,8 M | No disponible | Numeric grounding 97,69 %; refusal F1 0,900; 50,0 % frente a SFT (no significativo) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `Sunny8804/slm-125m-bio-sft` | 125,8 M | No disponible | Numeric grounding 97,69 %; refusal F1 0,915; línea base | Apache 2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-base` | 125,8 M | No disponible | Numeric grounding 72,29 %; refusal F1 0,000; peor que SFT de forma significativa | Apache 2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-grpo` | 125,8 M | No disponible | Numeric grounding 96,08 %; refusal F1 0,911; 50,8 % frente a SFT (no significativo) | Apache 2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-rlaif` | 125,8 M | No disponible | Numeric grounding 97,47 %; refusal F1 0,889; 52,5 % frente a SFT (no significativo) | Apache 2.0 | Hugging Face |
| `Sunny8804/slm-125m-bio-raft` | 125,8 M | No disponible | Numeric grounding 93,14 %; refusal F1 0,881; 51,7 % frente a SFT (no significativo) | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos externos de la misma categoria (por ejemplo, otros SLM biomedicos de ~125 M) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el modelo es una vitrina de investigacion e ingenieria y no un consejo medico; puede alucinar hechos, dosis o mecanismos y no debe usarse para decisiones clinicas.
- Solo soporta ingles; no se documenta rendimiento en otros idiomas.
- No se publica una longitud de contexto oficial; la evaluacion se hizo con secuencias cortas (128 tokens de entrada, 64 de generacion), por lo que el comportamiento con contextos largos es desconocido.
- El paso DPO no produce mejoras estadisticamente significativas frente al SFT: 50,0 % ± 2,3 % de tasa de victoria en 60 prompts, con 54-59 empates de cada 60 pares codiciosos; los pesos quedan practicamente identicos (perplejidad 28,930 frente a 28,929).
- Coste de alineacion (alignment tax): la perplejidad bruta de validacion empeora de 23,813 (base) a 28,930 (DPO) tras adaptarse a respuestas cortas de chat.
- El recall de rechazo se mantiene en 0,900 pero la precision baja de 0,931 en SFT a 0,900; el modelo puede rechazar preguntas respondibles en mayor medida que su predecesor.
- El pipeline de DPO se entreno con 225 tripletas, de las cuales solo 23 se reservaron para validacion; el conjunto es muy pequeno y los intervalos de confianza sobre n=60 son amplios.
- No hay descargas ni valoraciones en el repositorio (0 descargas, 0 likes) y este se creo el 26 de diciembre de 2026, por lo que no existe evidencia comunitaria de uso.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre uso clinico deben respetarse por responsabilidad profesional.
- No se dispone de checkpoints cuantizados publicados ni de pruebas en llama.cpp, Ollama o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sunny8804/slm-125m-bio-dpo
- Modelo base: https://huggingface.co/Sunny8804/slm-125m-bio-base
- Checkpoint SFT: https://huggingface.co/Sunny8804/slm-125m-bio-sft
- Checkpoint GRPO: https://huggingface.co/Sunny8804/slm-125m-bio-grpo
- Checkpoint RLAIF/PPO: https://huggingface.co/Sunny8804/slm-125m-bio-rlaif
- Checkpoint RAFT: https://huggingface.co/Sunny8804/slm-125m-bio-raft
