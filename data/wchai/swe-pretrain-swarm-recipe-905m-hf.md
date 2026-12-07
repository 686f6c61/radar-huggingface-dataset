# wchai/swe-pretrain-swarm-recipe-905m-hf

## Resumen

`wchai/swe-pretrain-swarm-recipe-905m-hf` es un modelo de lenguaje de 1.039,6 millones de parámetros totales (905,4 millones no de embedding) entrenado desde cero por Wenhao Chai exclusivamente sobre trazas de agentes de código. No ha recibido preentrenamiento general ni destilación de un profesor: realiza una única pasada sobre la mezcla de 21 fuentes del dataset SWE-PreTrain en ventanas de contexto de 32.768 tokens, lo que supone 62,88B tokens bajo su propio tokenizador (64,65B con el tokenizador de Llama 3).

El modelo emplea la receta "swarm" sobre el backbone Inkling 2 (pasada única, sin bucles), con una serie de técnicas validadas en el proyecto SWE-PreTrain: atención por bandas dividida (split band attention), SmearGate, `lm_head` independiente, escalas por subcapa, MLP con softcap y una proporción 5:1 entre atención deslizante y atención completa. Incorpora un tokenizador BPE a nivel de byte de 32.768 tokens.

Este repositorio es la versión en formato transformers del checkpoint original `wchai/swe-pretrain-swarm-recipe-905m`: contiene los mismos pesos en `model.safetensors` junto con código de inferencia autocontenido. Su relevancia radica en explorar si un modelo pequeño puede adquirir comportamiento agéntico de código sin preentrenamiento general, y en publicar los resultados de forma abierta (licencia MIT) para su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Inkling 2, pasada unica sin bucle), atencion por bandas dividida, proporcion 5:1 deslizante/completa |
| Parametros totales | 1.039,6 M (1.039.571.457) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (entrenado sobre trazas de codigo y agentes; no se declaran idiomas naturales) |
| Licencia | MIT (pesos); codigo de modelado derivado de Inkling 2 bajo Apache-2.0 |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en el backbone Inkling 2, configurado en pasada única (sin el bucle recurrente que admite esa familia). Sobre esa base se aplican las técnicas de la receta swarm: atención por bandas dividida, SmearGate, una cabeza `lm_head` independiente, escalas por subcapa, MLP con softcap y una mezcla de atención deslizante y completa en proporción 5:1. El tokenizador es un BPE a nivel de byte con vocabulario de 32.768 tokens.

El entrenamiento se realizó desde cero, sin preentrenamiento general y sin profesor, con una sola pasada sobre la mezcla de 21 fuentes de SWE-PreTrain en ventanas de 32.768 tokens. El cómputo total asciende a 62,88B tokens bajo su tokenizador (64,65B bajo el de Llama 3) y 59.971 pasos de entrenamiento, con pesos finales en float32. No se documentan fases de RLHF, DPO ni ajuste supervisado posteriores; el modelo aprende directamente el formato de chat de SWE-PreTrain y la generación de llamadas a herramientas a partir de las trazas. Una innovación destacable es la ausencia de caché KV: la generación recalcula la secuencia completa en cada paso, lo que simplifica la implementación a costa de mayor latencia.

## Capacidades

- Generación de texto en el formato de chat de SWE-PreTrain, orientada a tareas de ingeniería de software.
- Generación de trazas de agente: razonamiento multi-paso y encadenamiento de acciones sobre repositorios de código.
- Llamada a herramientas (tool calling / function calling): el modelo produce los argumentos JSON de las llamadas, evaluados mediante la métrica Dev AgenticBPB.
- Reparación de código y resolución de tests fallidos, según el formato de prompt documentado.
- Capacidades multilingües naturales: no disponibles (no se declaran idiomas; el entrenamiento se centra en código y trazas de agente).
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (thinking): no documentado.

## Casos de uso

- Reparación automática de tests en CI: dado un test fallido y el contexto del repositorio, el modelo genera una propuesta de parche dentro del formato de chat de SWE-PreTrain; su ventana de 32.768 tokens permite incluir varios ficheros relevantes en el prompt.
- Agente de resolución de issues: integrado en un bucle de agente que invoca herramientas (lectura de ficheros, ejecución de tests) y consume las llamadas JSON generadas por el modelo para iterar sobre el repositorio.
- Generación de argumentos de tool calls: el modelo puede usarse como componente especializado en producir los parámetros JSON de herramientas de desarrollo, evaluado con la métrica AgenticBPB (0,0796 en el conjunto Dev).
- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar si un modelo de ~1B parámetros puede adquirir comportamiento agéntico sin preentrenamiento general, con código y mezcla de datos publicados.
- Prototipado de pipelines de agentes de código en local: al pesar 4,2 GB en float32, puede ejecutarse en una GPU de consumo para experimentación y evaluación de recetas.
- Evaluación comparativa de recetas de preentrenamiento: la publicación de pesos, código y métricas permite contrastar variantes de la receta swarm frente a otras aproximaciones en tareas tipo SWE-bench.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Dev AgenticBPB (495 sesiones Dev) | 0,0796 | Bits por byte UTF-8 sobre los argumentos JSON de las llamadas a herramientas; menor es mejor |
| SWE-bench Verified, subset91 (pass@1) | 34 / 91 | Un intento por tarea a temperatura 0,7 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,2 GB en float32 para los pesos; en bfloat16 las activaciones reducen el consumo, pero los pesos publicados son float32.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float32; A100 o H100 para evaluación a mayor escala.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (código de modelado incluido, PyTorch puro sin kernels personalizados) o el paquete `swe_pretrain.models` del repositorio de código con kernels rápidos. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de caché KV limita estos backends.
- Latencia y throughput: no disponibles. La generación sin caché KV recalcula la secuencia completa en cada paso, por lo que la latencia crece con la longitud del contexto.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de tamaño similar (~1B parámetros) orientados a agentes de código, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este modelo se distingue por entrenarse exclusivamente sobre trazas de agentes sin preentrenamiento general, frente a modelos de código de propósito general que combinan preentrenamiento masivo con ajuste posterior.

| Modelo | Parametros | Contexto | Entrenamiento | Licencia |
|---|---|---|---|---|
| swe-pretrain-swarm-recipe-905m-hf | 1.039,6 M | 32.768 | Solo trazas de agente, desde cero | MIT |
| Alternativas de ~1B orientadas a codigo | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Al no haber preentrenamiento general, es previsible un rendimiento limitado fuera del dominio de trazas de agentes de código; no se declaran idiomas naturales soportados.
- Riesgo de alucinación en la generación de parches y argumentos de llamadas a herramientas; el resultado de SWE-bench subset91 (34/91) indica una tasa de fallo considerable.
- La ausencia de caché KV implica generación lenta y coste computacional creciente con la longitud del contexto.
- No se documentan sesgos conocidos, pero tampoco se ha realizado una evaluación de sesgos publicada.
- Restricciones de licencia: los pesos son MIT, lo que permite uso comercial; el código de modelado derivado de Inkling 2 está bajo Apache-2.0 y debe conservar su aviso de copyright.
- El uso requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar `modeling_swe_pretrain.py` antes de desplegarlo en producción.
- El modelo espera el formato de chat específico de SWE-PreTrain; prompts fuera de ese formato pueden degradar la calidad de forma significativa.
- No se documentan cuantizaciones oficiales; convertir los pesos a otros formatos queda a cargo del usuario y puede alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-905m-hf
- Checkpoint original: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-905m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Código y datos: https://github.com/wenhaochai/swe-pretrain
- Foro: https://github.com/wenhaochai/swe-pretrain-swarm
