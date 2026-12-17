# Zephyr271828/loop-rua-qwen35-mix-vlm-0.8b-loop-m0

## Resumen

`loop-rua-qwen35-mix-vlm-0.8b-loop-m0` es un checkpoint experimental de vision-lenguaje desarrollado por el usuario Zephyr271828 dentro del proyecto loop-rua. Se trata de un ajuste continuado (continued training) del modelo base Qwen/Qwen3.5-0.8B-Base sobre una mezcla de datos vision-lenguaje, con un total de 853 millones de parametros y un checkpoint de 2.000 millones de tokens de entrenamiento (paso 4071).

La principal singularidad tecnica es su arquitectura LoopRes (looped transformer): las capas 6 a 17 de las 24 totales se ejecutan tres veces con residuales de atencion por bloque, manteniendo el mismo numero de pesos que el modelo base mas unos pocos vectores de bucle. Esto permite aumentar la profundidad efectiva de computo sin incrementar el recuento de parametros.

El modelo es relevante como ejemplo de investigacion abierta en arquitecturas recurrentes/looped aplicadas a modelos pequenos multimodales (0.8B). Su licencia Apache 2.0 y la publicacion del codigo de modelado en el propio repositorio facilitan la reproducibilidad, aunque su naturaleza experimental y sus resultados irregulares en benchmarks lo sitúan lejos de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoopRes (looped transformer), `model_type: loopres_qwen3_5`; 24 capas, con las capas 6-17 ejecutadas 3 veces con block attention residuals |
| Parametros totales | 853.180.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16; soporte de cuantizacion no documentado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y `transformers==5.13.0`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base (24 capas, torre de vision incluida) y aplica la arquitectura LoopRes: las capas 6 a 17 se recorren tres veces mediante residuales de atencion por bloque, con inicializacion nativa. El recuento de pesos es el mismo que el del modelo base mas unos pocos vectores de bucle. La torre de vision permanece congelada durante el entrenamiento, salvo el merger.

El entrenamiento continuado se realizo sobre la mezcla `m0` con las siguientes proporciones de tokens: `broad=0.32`, `spatial=0.20`, `reasoning=0.20`, `text=0.28`. La receta emplea learning rate 3e-5 con decaimiento coseno hasta el 10% tras un 3% de warmup, AdamW (beta 0.9/0.95), weight decay 0.01, gradient clipping 1, aproximadamente 524.000 tokens con padding por paso y precision bf16. El checkpoint publicado corresponde a 2.000 millones de tokens de entrenamiento (paso 4071). El codigo de modelado (`configuration_loopres_qwen35.py`, `modeling_loopres_qwen35.py`) se exporta desde el modulo `loopres.qwen35` del proyecto loop-rua; la pasada LoopRes se ejecuta en PyTorch estandar, mientras que el kernel Triton de entrenamiento calcula lo mismo.

## Capacidades

- Generacion de texto y conversacion (pipeline `image-text-to-text`, etiqueta `conversational`).
- Comprension de imagenes y texto combinados (vision-lenguaje): descripcion, respuesta a preguntas visuales y razonamiento espacial.
- Razonamiento con cadena de pensamiento (evaluado en MMMU-Pro con CoT).
- Matematicas y razonamiento numerico (GSM8K, MathVista).
- Generacion de codigo (HumanEval+).
- Tool calling / function calling (BFCL non-live AST).
- Capacidades de agente en interfaz grafica: grounding y control de pantalla (ScreenSpot-v2, Mind2Web, AndroidControl).
- Seguimiento de instrucciones (IFEval).
- Capacidades multilingues: no disponibles / no documentadas.

## Casos de uso

- Investigacion en arquitecturas recurrentes: el modelo sirve como banco de pruebas para estudiar el efecto del bucle de capas (LoopRes) frente a un transformer estandar del mismo tamano, comparando precisión y coste de computo.
- Prototipado de asistentes visuales de bajo coste: con 853M de parametros, puede desplegarse en una GPU de consumo para experimentar con descripcion de imagenes y Q&A visual en entornos de desarrollo.
- Evaluacion de razonamiento espacial: sus resultados en CV-Bench (82.8) y EmbSpatial (71.4) lo hacen util para tareas de comprension de relaciones espaciales en imagenes dentro de proyectos de investigacion.
- Agentes de automatizacion de interfaz grafica: las capacidades de grounding (ScreenSpot-v2 41.0) permiten experimentar con localizacion de elementos UI y control de pantalla, aunque con fiabilidad limitada.
- Generacion de codigo asistida en pipelines internos: con HumanEval+ de 41.5 y soporte de tool calling (BFCL 62.7), puede integrarse en prototipos de asistencia a programacion, siempre con revision humana.
- Razonamiento matematico visual: MathVista de 53.7 y GSM8K de 78.3 lo hacen adecuado para demos de resolucion de problemas matematicos a partir de imagenes en contextos educativos experimentales.
- Fine-tuning posterior: al estar bajo Apache 2.0 y con codigo de modelado incluido, es una base para experimentos de ajuste especifico en dominios visuales concretos.

## Benchmarks y rendimiento

Resultados publicados por el autor (protocolo de evaluacion v4, decodificacion greedy, checkpoint 2B; scoring basado en reglas, submuestreado donde se indica; no comparables con numeros de leaderboards publicados):

| Benchmark | Score | stderr |
|---|---|---|
| CV-Bench | 82.8 | 0.7 |
| EmbSpatial | 71.4 | 1.4 |
| ERQA | 38.2 | 2.4 |
| RefSpatial | 42.0 | 3.5 |
| MMMU-Pro (CoT) | 27.6 | 1.1 |
| MathVista | 53.7 | 1.6 |
| GSM8K | 78.3 | 1.1 |
| IFEval | 28.1 | 1.9 |
| HumanEval+ | 41.5 | 3.9 |
| BFCL (non-live AST) | 62.7 | 1.5 |
| ScreenSpot-v2 | 41.0 | 1.4 |
| Mind2Web (step SR) | 2.6 | 0.7 |
| AndroidControl (step SR) | 13.2 | 1.5 |

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 1.7-2 GB solo para pesos (el tamano del repo es de 1.7 GB); con overhead de activaciones y procesador de vision, entre 3 y 5 GB en funcion de la resolucion de imagen y la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) es suficiente en bf16; para lotes grandes o contexto largo, A100/H100 no son necesarias pero ofrecen margen.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 8 GB o mas.
- Opciones de despliegue: al requerir `trust_remote_code=True` y `transformers==5.13.0`, la via principal es la libreria Transformers con `AutoModelForImageTextToText`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (el formato GGUF no esta disponible y la arquitectura personalizada no es compatible con esos motores sin adaptacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| loop-rua-qwen35-mix-vlm-0.8b-loop-m0 | 853M | no disponible | Apache 2.0 | LoopRes, vision-lenguaje, experimental |
| Qwen/Qwen3.5-0.8B-Base | ~0.8B | no disponible | Apache 2.0 | Modelo base del que deriva; solo texto |
| Modelos VLM de ~1B (p. ej. familia SmolVLM) | ~1-2B | no disponible | Apache 2.0 / otras | Alternativas de vision-lenguaje de tamano comparable |

La comparativa directa con otros VLM de ~1B no puede establecerse con rigor porque los benchmarks del autor usan un protocolo propio (v4, scoring basado en reglas y submuestreo) no comparable con numeros publicados de leaderboards.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el autor indica explicitamente que los resultados no son comparables con leaderboards publicados; no debe usarse como referencia de rendimiento frente a modelos establecidos.
- Riesgo de alucinacion: al ser un modelo de 0.8B con entrenamiento continuado limitado (2B tokens), la fidelidad factual y la coherencia en tareas complejas son limitadas; IFEval de 28.1 sugiere un seguimiento de instrucciones debil.
- Rendimiento muy bajo en tareas de agente GUI: Mind2Web (2.6) y AndroidControl (13.2) indican que el control de interfaz no es fiable en produccion.
- Contexto e idiomas no documentados: no hay informacion sobre longitud de contexto efectiva ni sobre cobertura multilingue; no asumir soporte de espanol.
- Dependencia de codigo remoto: requiere `trust_remote_code=True` y una version concreta de Transformers (5.13.0), lo que implica ejecutar codigo del repositorio y limita la portabilidad a otros motores de inferencia.
- Compatibilidad de despliegue restringida: sin GGUF ni integracion en vLLM/Ollama/TGI documentada, el despliegue en produccion requeriria trabajo adicional.
- Licencia Apache 2.0: permite uso comercial, pero el caracter experimental y la ausencia de garantias de calidad desaconsejan su uso en produccion sin validacion exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zephyr271828/loop-rua-qwen35-mix-vlm-0.8b-loop-m0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
