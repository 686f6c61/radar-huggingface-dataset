# wayne-SFT/Llama-3.1-8B-Instruct-SFT-ScienceWorld

## Resumen

Llama-3.1-8B-Instruct-SFT-ScienceWorld es un checkpoint de ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario wayne-SFT. No se trata de un modelo final orientado a produccion, sino de un punto de partida deliberadamente temprano para experimentos de aprendizaje por refuerzo (RL) sobre el entorno ScienceWorld, un benchmark de tareas cientificas interactivas de multiples turnos. El autor detiene el entrenamiento de forma intencionada en el paso 190 de un schedule de 489 pasos para obtener una tasa de exito de validacion moderada (25,22%) en lugar de una politica saturada.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.1 con 8.030.261.248 parametros y una ventana de contexto nativa de 128.000 tokens (heredada del modelo base). Los pesos se distribuyen en 291 tensores safetensors en precision F32, tal y como los guardo el entrenador, sin conversion posterior. Su relevancia es metodologica: documenta con detalle el proceso de seleccion de checkpoint y la evaluacion sobre el split dev de ScienceWorld, sirviendo como referencia reproducible para estudios de RL sobre agentes.

La licencia es llama3.1, la misma del modelo base de Meta, lo que impone restricciones de uso comercial y obligaciones de atribucion. El repositorio ocupa 32,1 GB y acumula 285 descargas en el momento de la consulta, con fecha de creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (heredado del modelo base; el entrenamiento SFT uso secuencias de 1.792 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32; compatible con cuantizacion estandar de llama.cpp/vLLM al derivar del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (291 tensores, F32) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, sin modificaciones estructurales. El ajuste fino es de parametros completos (full-parameter SFT), implementado como clonacion de comportamiento sobre pares (prompt, respuesta) mediante el entrenador `fsdp_sft_trainer` de verl (commit `20bd331`, fsdp2). El dataset de entrenamiento es `sw_sft_v3_hash2`, con 10.457 filas de ScienceWorld.

El schedule planificado era de 3 epocas x 163 pasos = 489 pasos de optimizador, con batch global de 64 filas (2 GPUs, micro-batch 4 por GPU) y longitud maxima de secuencia de 1.792 tokens. El optimizador es AdamW con learning rate pico de 1e-05, betas [0,9; 0,95], weight decay 0,01, gradient clipping de 1 y schedule cosine con warm-up lineal del 10% (48 pasos). El checkpoint publicado corresponde al paso 190 (1,17 epocas), detenido con la salida temprana del propio entrenador; el schedule de learning rate no se acorto, de modo que todas las actualizaciones hasta el paso 190 son las del run completo. La semilla de entrenamiento fue 1.

La innovacion metodologica es la seleccion de checkpoint por banda de rendimiento: la regla, fijada antes de ver resultados, consistia en tomar el primer checkpoint que alcanzase el 25% de exito en validacion, o el anterior, el que quedase en la banda 20-30% y mas cerca del 25%. Los checkpoints evaluados con semilla 0 muestran una curva no monotona: paso 180 con 38,14%, paso 185 con 23,72%, paso 190 con 25,22%, paso 195 con 37,36% y paso 200 con 43,43%. Los autores eligieron el paso 190, dentro de la banda objetivo.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Instruct.
- Ejecucion de tareas de agente en entornos interactivos tipo text-world: el modelo emite acciones en formato de comandos para ScienceWorld.
- Razonamiento secuencial de multiples pasos con observaciones del entorno (episodios de hasta 200 acciones).
- Clonacion de comportamiento de trayectorias expertas del dataset `sw_sft_v3_hash2`.
- Soporte de tool calling y function calling: no verificado en la informacion disponible (el modelo base lo soporta, pero el SFT no documenta su preservacion).
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Punto de partida para experimentos de RL sobre agentes: el checkpoint ofrece una politica inicial con tasa de exito del 25,22% en ScienceWorld dev, situada en la banda 20-30% que los autores consideran adecuada para arrancar RL sin partir de una politica saturada.
- Reproduccion de estudios de clonacion de comportamiento: el repositorio documenta dataset, hiperparametros, semillas y curva de checkpoints, lo que permite replicar el pipeline SFT con verl/fsdp2.
- Evaluacion comparativa de entornos de agentes: sirve como referencia ScienceWorld junto a los checkpoints ALFWorld y WebShop del mismo autor para estudios cruzados de entorno y modelo.
- Investigacion sobre seleccion de checkpoints: la regla de seleccion por banda de rendimiento y la evaluacion con multiples semillas constituyen un caso de estudio metodologico reutilizable.
- Generacion de acciones en tareas cientificas simuladas: el modelo puede emplearse para pilotar episodios de ScienceWorld con temperatura 0,4 y top-p 1, tal como se valido.
- Baseline en benchmarks de agentes text-world: util para comparar tecnicas de RL (PPO, GRPO, etc.) contra un punto de partida SFT documentado y con semilla fija.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| ScienceWorld dev, semilla 0 (paso 190) | 453/1796 exitos = 25,22% |
| ScienceWorld dev, media (semilla 0) | 25,22% |
| ScienceWorld dev, paso 180 (semilla 0) | 38,14% |
| ScienceWorld dev, paso 185 (semilla 0) | 23,72% |
| ScienceWorld dev, paso 195 (semilla 0) | 37,36% |
| ScienceWorld dev, paso 200 (semilla 0) | 43,43% |

Condiciones de evaluacion: split dev de ScienceWorld (1.796 variaciones), episodios de hasta 200 acciones, muestreo con vLLM a temperatura 0,4, top-p 1 y sin top-k. La confirmacion con semillas adicionales (1 y 2) esta pendiente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: aproximadamente 32 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU de 40-80 GB (A100 40GB/80GB, H100).
- VRAM estimada en BF16/FP16: unos 16 GB para pesos, viable en RTX 4090 (24 GB) con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB; en 4 bits: unos 5-6 GB, viable en GPUs consumer de gama media (RTX 3060 12GB, RTX 4070).
- GPUs recomendadas: A100 80GB o H100 para entrenamiento e inferencia en precision completa; RTX 4090 para inferencia en BF16 con contexto limitado.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor), text-generation-inference (tag presente), llama.cpp/Ollama mediante conversion a GGUF (no documentada en el repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ScienceWorld dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-SFT-ScienceWorld (este) | 8,03 B | 128.000 | 25,22% (semilla 0) | llama3.1 | Hugging Face |
| Llama-3.2-3B-Instruct-SFT-ScienceWorld | 3 B (aprox.) | no disponible | 25,06% (semilla 0) | llama3.2 | Hugging Face |
| Phi-4-mini-instruct-SFT-ScienceWorld | no disponible | no disponible | 23,33% (semilla 0) | no disponible | subida pendiente |
| Llama-3.1-8B-Instruct-SFT-ALFWorld | 8,03 B | 128.000 | no aplica (ALFWorld 21,19%, media de 3 semillas) | llama3.1 | Hugging Face |

Los tres checkpoints de ScienceWorld del estudio parten de modelos base distintos y logran tasas de exito comparables (23-25%) con muy distinto numero de pasos SFT: 105 para el 3B, 145 para Phi-4-mini y 190 para el 8B. La comparacion directa con modelos generalistas no es posible porque no se publican resultados en benchmarks estandar.

## Limitaciones y advertencias

- Checkpoint deliberadamente interrumpido: no es un modelo SFT final ni un modelo listo para produccion; su tasa de exito del 25,22% es baja en terminos absolutos y esta pensada como punto de partida para RL.
- Resultados preliminares: la validacion se basa en una sola semilla (semilla 0); la confirmacion con semillas 1 y 2 esta pendiente, y la curva de checkpoints es no monotona (180: 38,14%; 185: 23,72%; 190: 25,22%), lo que sugiere alta varianza en la evaluacion.
- Uso restringido a dominios text-world: el ajuste se realizo exclusivamente sobre ScienceWorld; el rendimiento en tareas generales de texto o codigo puede haberse degradado respecto al modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base Llama 3.1 presenta alucinaciones documentadas en dominios abiertos.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base de Meta.
- Restricciones de licencia: licencia llama3.1, que impone condiciones de uso comercial, atribucion "Built with Llama" y restricciones adicionales; revisar los terminos de Meta antes de cualquier despliegue.
- Idiomas soportados no declarados: no hay garantia de comportamiento multilingue tras el SFT.
- Formato de pesos en F32: el repositorio de 32,1 GB es pesado para descarga y despliegue; se recomienda convertir a BF16 o cuantizar para inferencia practica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ScienceWorld
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint hermano Llama-3.2-3B ScienceWorld: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ScienceWorld
- Checkpoint hermano Llama-3.1-8B ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint hermano Llama-3.2-3B ALFWorld: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint hermano Phi-4-mini ALFWorld: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint hermano Llama-3.2-3B WebShop: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint hermano Phi-4-mini WebShop: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Checkpoint hermano Llama-3.1-8B WebShop: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
- Paper, blog o repositorio de verl-agent: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada
