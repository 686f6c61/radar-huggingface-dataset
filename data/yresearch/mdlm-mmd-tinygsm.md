# yresearch/MDLM-MMD-TinyGSM

## Resumen

MDLM-MMD-TinyGSM es un modelo de lenguaje de tipo masked diffusion language model (MDLM) desarrollado por el usuario yresearch, resultado del post-entrenamiento del punto de control MDLM de jdeschena/s-flm sobre el conjunto de datos TinyGSM. Su tarea principal es generar soluciones en Python a problemas matematicos enunciados en lenguaje natural (math word problems) y la evaluacion asociada mide exactitud en el conjunto de test de GSM8K junto con el numero medio de pasadas hacia adelante por ejemplo.

El modelo tiene 167.930.370 parametros, una longitud de contexto de 512 tokens y utiliza el tokenizador de SmolLM-135M. Frente a los transformers autorregresivos convencionales, propone un paradigma de generacion no autoregresivo mediante difusion enmascarada con decodificacion paralela, afinado con recompensas MMD en el espacio de representaciones (representation-space MMD rewards, con tamano de grupo 4).

Es relevante ahora porque explora una combinacion poco frecuente de tecnicas: fine-tuning por refuerzo sobre un MDLM con recompensas distribucionales (MMD) en el espacio latente, aplicado a razonamiento matematico. El punto de control publicado corresponde a pesos FP32 con EMA en el paso 8.000 del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Masked diffusion language model (MDLM), no autoregresivo |
| Parametros totales | 167.930.370 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint PyTorch (`.ckpt`), pesos FP32 con EMA |
| Tokenizador | SmolLM-135M |
| Tamano del repositorio | 1,3 GB |
| Modelo base | jdeschena/s-flm (relacion: finetune) |
| Dataset de entrenamiento | TinyGSM/TinyGSM |
| Criterio de post-entrenamiento | Recompensas MMD en el espacio de representaciones, tamano de grupo 4 |
| Paso del checkpoint | 8.000 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MDLM (masked diffusion language model), un transformer para el que "no disponible" se especifica el detalle de capas, dimensiones o mecanismo de atencion en la informacion proporcionada, pero cuyos parametros totales son 167.930.370 y cuyo contexto es de 512 tokens. En lugar de generar token a token de forma autoregresiva, un MDLM adapta el objetivo de difusion por difusion enmascarada: el modelo aprende a denoismascar secuencias, lo que permite decodificacion paralela y un numero variable de pasadas hacia delante por ejemplo.

El proceso de post-entrenamiento parte del checkpoint MDLM de jdeschena/s-flm y aplica optimizacion con recompensas MMD (maximum mean discrepancy) calculadas en el espacio de representaciones, con un tamano de grupo de 4. Esta combinacion convierte el ajuste en una forma de RL por preferencias a nivel de grupo sin necesidad de un modelo de recompensa reward model explicito, alineando la distribucion de salidas con el espacio latente de representaciones. El entrenamiento se realiza sobre el dataset TinyGSM, orientado a problemas matematicos de tipo GSM, y la evaluacion se hace sobre el split de test de GSM8K, incluyendo el numero medio de pasadas hacia adelante por ejemplo.

## Capacidades

- Generacion de codigo Python que resuelve problemas matematicos enunciados en lenguaje natural (math word problems estilo GSM8K).
- Razonamiento matematico de corto alcance limitado a un contexto de 512 tokens.
- Decodificacion no autoregresiva mediante difusion enmascarada, con un numero variable de pasadas hacia adelante por ejemplo (util para analizar coste/computo).
- Generacion paralela de tokens, posibilitando en principio un compromiso latencia/calidad distinto al de los modelos autoregresivos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: no disponible.
- Modo de pensamiento o reasoning explicito: no disponible.

## Casos de uso

- Evaluacion de razonamiento matematico en investigacion: usar el modelo como linea base para reproducir el benchmark de GSM8K con el script `scripts/generation_mmd_mdlm_tinygsm.sh` y comparar accuracy con MDLM base y modelos autorregresivos del mismo tamano (SmolLM-135M, Qwen2.5-0.5B).
- Experimentacion con post-entrenamiento via RL y MMD: el checkpoint permite estudiar como cambia la accuracy y las pasadas hacia adelante por ejemplo tras 8.000 pasos de fine-tuning con recompensas MMD en el espacio latente frente al checkpoint original.
- Generacion de soluciones de codigo para problemas escolares de aritmetica: el modelo emite scripts Python autocontenidos que pueden ejecutarse en un entorno aislado para validar la respuesta numerica, idoneo en investigacion sobre generacion-execution verification.
- Investigacion en decoding paralelo: al ser un MDLM, permite medir la calidad frente al numero de pasadas hacia delante, util para estudiar trade-offs latencia/precision en modelos de difusion de lenguaje.
- Estudio de reward hacking y estabilidad de RL en espacio representacional: con tamano de grupo 4 y MMD latente, el modelo sirve para analizar sensibilidad al tamano de grupo y a la metrica de divergencia.
- Prototipado de evaluadores execution-based: aprovechando que el evaluador oficial ejecuta el codigo Python generado, se puede usar el modelo para alimentar suites de pruebas automatizadas de correctitud aritmetica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el script de evaluacion guarda en `tinygsm_eval.json` la accuracy en el test de GSM8K y el numero medio de pasadas hacia adelante por ejemplo, pero no incluye cifras concretas. No se dispone de valores de MMLU, HumanEval, GSM8K u otros en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 167,9 M de parametros en FP32 se requieren aproximadamente 0,67 GB solo para los pesos, mas activaciones y estado del proceso de difusion; en FP16/BF16 rondaria 0,34 GB de pesos. Los datos exactos de cuantizacion no estan disponibles.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamano, cualquier GPU con 2-4 GB de VRAM libre deberia ser suficiente para FP32 en inferencia con batch pequeño; GPUs como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo, pero no se especifica cual se uso en la evaluacion.
- Cabe en GPU de consumo: si, dado su tamano (167,9 M de parametros), cabe en cualquier GPU consumer razonablemente reciente; no se ha verificado con un hardware concreto en la informacion disponible.
- Opciones de despliegue: el repositorio de evaluacion oficial es yandex-research/dlm-mmd (rama `mdlm-mmd`). No se documentan versiones GGUF, soporte en vLLM, llama.cpp, Ollama o TGI. El formato publicado es un checkpoint `.ckpt` de PyTorch (no safetensors).
- Latencia y throughput estimados: no disponibles. La evaluacion reporta el numero medio de pasadas hacia adelante por ejemplo, pero no se incluyen valores en la informacion proporcionada.
- Nota de entorno: el evaluador ejecuta el codigo Python generado, por lo que se recomienda un entorno aislado (contenedor, sandbox).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yresearch/MDLM-MMD-TinyGSM | 167,9 M | 512 | MDLM (difusion enmascarada) | no disponible | Hugging Face (repo de 1,3 GB) |
| jdeschena/s-flm | no disponible | no disponible | MDLM base | no disponible | Hugging Face |
| SmolLM-135M | 135 M | no disponible | Transformer autoregresivo | no disponible | Hugging Face (tokenizador compartido) |
| Soluciones GSM8K via modelos de 0.5B (p. ej. Qwen2.5-0.5B) | ~0,5 B | no disponible | Transformer autoregresivo | no disponible | no disponible |

No se dispone de resultados de benchmarks que permitan comparar rendimiento numerico entre estas alternativas. La comparativa se limita a tamano, contexto, paradigma de generacion y disponibilidad.

## Limitaciones y advertencias

- Contexto reducido de 512 tokens: descarta problemas matematicos largos, enunciados extensos y conversaciones multi-turno extensas.
- Solo ingles: no hay soporte documentado de castellano ni de otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar al autor o consultar el repositorio antes de usarlo en produccion.
- Ejecucion de codigo: la evaluacion oficial ejecuta el codigo Python generado, lo que supone riesgo de ejecucion de codigo arbitrario; es obligatorio usar un entorno aislado o sandbox.
- Riesgo de alucinacion: al ser un modelo de 167,9 M parametros y de generacion tipo difusion enmascarada, es esperable generar codigo Python sintacticamente valido pero incorrecto en la logica o en el resultado, sin deteccion de errores incorporada.
- Sesgos: no hay informacion publicada sobre sesgos; el dataset TinyGSM esta centrado en problemas escolares de aritmetica en ingles, lo que limita la generalizacion a otros dominios o estilos.
- Despliegue: el formato publicado es un checkpoint `.ckpt` y no se documentan conversiones a GGUF ni integracion con servidores de inferencia habituales (vLLM, TGI, llama.cpp, Ollama).
- Estado del proyecto: el modelo tiene 0 descargas y 0 "likes" en el momento de la consulta, y el repositorio corresponde a una investigacion con una tarjeta breve; no hay garantia de mantenimiento ni de soporte a comunidad.
- Reproducibilidad: el script de evaluacion descarga `model.ckpt` y guarda `tinygsm_eval.json`, pero no se incluyen cifras publicadas de los resultados en la tarjeta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yresearch/MDLM-MMD-TinyGSM
- Repositorio de evaluacion (yandex-research/dlm-mmd, rama `mdlm-mmd`): https://github.com/yandex-research/dlm-mmd/tree/mdlm-mmd
- Modelo base jdeschena/s-flm: https://huggingface.co/jdeschena/s-flm
- Checkpoint MDLM de base: https://huggingface.co/jdeschena/s-flm/blob/main/tinygsm/mdlm.ckpt
- Dataset de entrenamiento TinyGSM: https://huggingface.co/datasets/TinyGSM/TinyGSM
- Dataset GSM8K (evaluacion): https://huggingface.co/datasets/openai/gsm8k
- Tokenizador SmolLM-135M: https://huggingface.co/HuggingFaceTB/SmolLM-135M
