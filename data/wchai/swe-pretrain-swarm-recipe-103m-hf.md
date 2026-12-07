# wchai/swe-pretrain-swarm-recipe-103m-hf

## Resumen

`swe-pretrain-swarm-recipe-103m-hf` es un modelo de lenguaje de 152,9 millones de parámetros totales (102,6 M no de embedding) desarrollado por Wenhao Chai como parte del proyecto SWE-PreTrain. Se trata de un experimento de entrenamiento desde cero sobre trazas de agentes de código exclusivamente, sin preentrenamiento general y sin modelo profesor. El objetivo es evaluar hasta qué punto un modelo pequeño puede adquirir competencias de agente de ingeniería de software cuando el corpus de entrenamiento está compuesto únicamente por interacciones agente-herramienta.

El modelo emplea una arquitectura transformer densa denominada Inkling 2 (pasada única, sin bucles recurrentes) con una ventana de contexto de 32.768 tokens y un tokenizador BPE a nivel de byte del mismo tamaño. El entrenamiento cubre una pasada sobre la mezcla de 21 fuentes de SWE-PreTrain, lo que supone 62,88B tokens bajo su propio tokenizador (64,65B con el tokenizador de Llama 3) a lo largo de 119.943 pasos.

Este repositorio contiene el formato transformers de los mismos pesos que el checkpoint original `model.pt`, con código de inferencia autocontenido en PyTorch puro. Es relevante como referencia reproducible para investigar el entrenamiento de agentes de código a pequeña escala y para estudiar el efecto de recetas arquitectónicas concretas (atención por bandas dividida, SmearGate, escalas de subcapa, MLP con softcap) en modelos de menos de 200 M de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Inkling 2 (pasada unica, sin bucle), atencion por bandas dividida, atencion deslizante/completa 5:1 |
| Parametros totales | 152.901.121 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos); codigo de modelado bajo Apache-2.0 |
| Formato de pesos | safetensors (transformers) y model.pt (checkpoint original) |

## Arquitectura y entrenamiento

El backbone es un transformer denso de tipo Inkling 2 en configuracion de pasada unica, sin mecanismos de bucle o recurrencia. Incorpora varias tecnicas validadas por el proyecto SWE-PreTrain: atencion por bandas dividida (split band attention), SmearGate, cabeza lm_head independiente, escalas por subcapa, MLP con softcap y un patron de atencion que alterna capas deslizantes y completas en proporcion 5:1. El tokenizador es un BPE a nivel de byte de 32.768 tokens, entrenado especificamente para este corpus.

El entrenamiento se realizo desde cero, sin preentrenamiento general y sin destilacion de un modelo profesor, sobre una unica pasada a la mezcla de 21 fuentes de SWE-PreTrain en ventanas de 32.768 tokens. El total asciende a 62,88B tokens bajo su tokenizador y 64,65B bajo el de Llama 3, distribuidos en 119.943 pasos. No se menciona en la informacion disponible el uso de RLHF, DPO u otras fases de alineacion posteriores al preentrenamiento.

## Capacidades

- Generacion de texto en el formato de chat especifico de SWE-PreTrain (cabeceras `user`/`assistant` con tokens especiales tipo Llama 3).
- Razonamiento orientado a tareas de ingenieria de software: interpretacion de instrucciones de correccion de tests y generacion de llamadas a herramientas.
- Generacion de argumentos JSON para tool calls, que es precisamente la metrica que reporta el autor (AgenticBPB).
- Capacidad de agente en un solo paso: el modelo produce acciones o llamadas a herramientas, no un bucle autonomo interno.
- Capacidades multilingues: no documentadas; el entrenamiento se centra en trazas de codigo.
- No se documentan modos de pensamiento explicito, vision ni audio.

## Casos de uso

- Investigacion sobre entrenamiento de agentes desde cero: sirve como linea base reproducible para estudiar como afecta la composicion del corpus (solo trazas de agente) al rendimiento en tareas de SWE, comparando con modelos preentrenados de tamano similar.
- Generacion de llamadas a herramientas en pipelines de agentes de codigo: dado un contexto de conversacion en formato SWE-PreTrain, el modelo emite los argumentos JSON de la siguiente accion, lo que permite integrarlo como policy network en un agente externo que gestione el bucle.
- Reproduccion de experimentos academicos: al publicarse pesos en float32 y codigo de inferencia en PyTorch puro, facilita la verificacion de resultados de la receta swarm sin dependencias de kernels personalizados.
- Estudio de eficiencia de tokenizadores: al ofrecerse el conteo de tokens bajo dos tokenizadores distintos (propio y Llama 3), permite analizar el impacto del vocabulario en corpus de codigo y agentes.
- Prototipado de asistentes de correccion de tests en entornos controlados: el modelo puede sugerir ediciones o comandos ante un fallo de test descrito en el prompt, con la advertencia de su baja tasa de acierto (8/91 en el subset evaluado).
- Analisis de sesgos y robustez en modelos pequenos entrenados solo con codigo: util para medir como la ausencia de preentrenamiento general afecta a la coherencia fuera del dominio de agentes.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Dev AgenticBPB (495 sesiones Dev, bits por byte UTF-8 en argumentos JSON de tool calls, menor es mejor) | 0,1061 |
| SWE-bench Verified, subset91 (pass@1, temperatura 0,7, un intento por tarea) | 8 / 91 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,61 GB solo para pesos (152,9 M parametros x 4 bytes), mas activaciones. Con 32.768 tokens de contexto las activaciones crecen de forma significativa, por lo que se recomienda al menos 8-16 GB de VRAM para contextos largos.
- El autor indica que en CUDA las activaciones se ejecutan en bfloat16, lo que reduce el consumo respecto a float32.
- GPU recomendadas: cualquier GPU consumer moderna con suficiente VRAM para el contexto deseado (RTX 3090, RTX 4090, RTX 4080). Para contextos maximos, A100 o H100 ofrecen margen holgado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para contextos moderados; para 32.768 tokens conviene 16 GB o mas.
- Opciones de despliegue: el repositorio esta pensado para `transformers` con `trust_remote_code=True` y el codigo `modeling_swe_pretrain.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Advertencia importante: el modelo no implementa KV cache, por lo que la generacion recomputa la secuencia completa en cada paso, lo que penaliza fuertemente la latencia en contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe-pretrain-swarm-recipe-103m-hf | 152,9 M | 32.768 | Solo trazas de agente de codigo, desde cero | MIT | Hugging Face |
| Modelos de codigo pequenos preentrenados de proposito general | Tipicamente 100-500 M | Variable | Preentrenamiento general + codigo | Variable | Hugging Face |
| Modelos de agente de codigo de mayor escala | Miles de millones | Variable | Preentrenamiento general + ajuste para agentes | Variable | Hugging Face / APIs |

No se dispone en la informacion proporcionada de resultados comparativos directos con alternativas concretas; la comparativa anterior es estructural y no incluye cifras de rendimiento homologadas.

## Limitaciones y advertencias

- Entrenado exclusivamente con trazas de agentes de codigo y sin preentrenamiento general: es esperable un rendimiento muy limitado fuera de ese dominio, incluido el lenguaje natural general.
- Tasa de acierto baja en SWE-bench Verified subset91 (8 de 91, pass@1), lo que refleja que no es adecuado como agente autonomo de resolucion de issues en produccion.
- Sin KV cache: la generacion recomputa toda la secuencia en cada paso, con latencia elevada en contextos largos.
- Idiomas soportados no documentados; no hay garantia de comportamiento correcto en castellano ni en otros idiomas distintos del ingles tecnico presente en las trazas.
- Riesgo de alucinacion en la generacion de argumentos JSON y de comandos, especialmente fuera de las distribuciones vistas en entrenamiento.
- Requiere el formato de chat especifico de SWE-PreTrain; un formato distinto puede degradar la calidad de las respuestas.
- Licencia MIT para los pesos, lo que permite uso comercial, pero el codigo de modelado derivado de Inkling 2 esta bajo Apache-2.0 y debe conservarse el aviso de copyright correspondiente.
- Modelo de investigacion con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-103m-hf
- Checkpoint original: https://huggingface.co/wchai/swe-pretrain-swarm-recipe-103m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Codigo y datos: https://github.com/wenhaochai/swe-pretrain
- Foro del proyecto: https://github.com/wenhaochai/swe-pretrain-swarm
