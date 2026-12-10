# Weijiafudan/SlotMemory

## Resumen

SlotMemory es un mecanismo de memoria KV centrado en objetos para la generación de vídeo largo en streaming, desarrollado por investigadores de la Universidad de Fudan, el Shanghai Innovation Institute, Meta Superintelligence Labs y Baidu. El modelo aborda un problema concreto de los modelos de difusión de vídeo en streaming: la memoria organizada por ventanas temporales o tokens comprimidos pierde la identidad de las entidades cuando estas desaparecen de la escena o cuando el prompt cambia de forma interactiva.

La propuesta desplaza la organización de la memoria desde "cuándo aparece la información" hacia "qué información representa". Para ello descompone las representaciones KV del transformer en slots semánticos reutilizables que actúan como direcciones de enrutamiento para recuperar los tokens KV originales, combinados con un banco persistente de entidades y un ensamblado de memoria acotado.

El repositorio ocupa 8,8 GB e incluye checkpoints de inferencia y de entrenamiento. La licencia es MIT. El modelo está pensado para generación de vídeo, no para generación de texto, y requiere hardware de gama alta (GPU de 80 GB, probado en H200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video en streaming con memoria KV object-centric (slots semanticos + banco de entidades persistente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; soporta generacion de video de 30 y 60 segundos en streaming |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionamiento textual; idiomas no declarados) |
| Licencia | MIT |
| Formato de pesos | no disponible (checkpoints de inferencia y entrenamiento en el repo de 8,8 GB) |

## Arquitectura y entrenamiento

SlotMemory se construye sobre un generador de vídeo causal (difusión) e introduce tres componentes: compresión KV semántica basada en slots, un banco persistente de entidades y un ensamblado de memoria acotado. Los slots semánticos se obtienen descomponiendo las representaciones KV históricas del transformer y se usan como direcciones de enrutamiento, mientras que el contenido de memoria recuperado son los tokens KV originales, evitando el cuello de botella de información de las representaciones latentes comprimidas. El banco de entidades mantiene identidades, estados de ciclo de vida y snapshots KV de cada entidad a través de los chunks de streaming, lo que permite recuperar apariciones históricas fuera de la ventana temporal local. La recuperación es prompt-aware: el banco y los estados de slots persisten entre transiciones de prompt, refrescando solo el condicionamiento textual y el contexto local reciente.

El entrenamiento se organiza en dos fases. La fase A es una inicialización opcional del generador causal. La fase B es el ajuste para vídeo largo de SlotMemory, dividida en dos etapas: adaptación con el grouper congelado (1.000 pasos) y optimización end-to-end de slots (2.000 pasos). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. El repositorio incluye el submódulo SlotContrast y requiere FlashAttention, PyTorch 2.6.0 con CUDA 12.4 y Python 3.10.

## Capacidades

- Generación de vídeo corto y largo en streaming, con horizontes evaluados de 30 y 60 segundos.
- Generación interactiva de vídeo largo con transiciones de prompt sin perder la identidad de las entidades.
- Memoria a nivel de entidad: recuperación de apariciones históricas de objetos que han salido de la escena.
- Recuperación de memoria prompt-aware: mantiene el banco de entidades y los slots al cambiar la instrucción textual.
- Ensamblado de memoria acotado bajo un presupuesto fijo, lo que permite horizontes de generación extendidos.
- Alineación texto-segmento evaluada de forma específica (segment-wise text alignment).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni visión más allá de la propia generación de vídeo.

## Casos de uso

- Generación de vídeo largo en streaming para narrativa: el modelo mantiene la identidad de personajes y objetos a lo largo de 60 segundos gracias al banco persistente de entidades, lo que lo hace adecuado para secuencias con reapariciones de entidades.
- Producción de vídeo interactivo con cambios de prompt: al preservar slots y entidades entre transiciones, permite reescribir la instrucción a mitad de secuencia sin reiniciar la generación ni perder la coherencia de los objetos ya mostrados.
- Previsualización de storyboards con continuidad: util para estudios que necesitan generar tomas encadenadas donde un mismo objeto debe reaparecer con consistencia semántica.
- Investigación en memoria para difusión de vídeo: el diseño de slots como direcciones de enrutamiento sobre KV originales sirve de base para experimentar con mecanismos de memoria alternativos.
- Generación de clips de producto con entidad persistente: mantener un objeto (por ejemplo, un artículo) reconocible a lo largo de varios segmentos y cambios de plano.
- Evaluación comparativa de métodos de streaming: el modelo incluye scripts de evaluación de calidad, grado dinámico y alineación texto-segmento, util para benchmarking interno frente a métodos como MemFlow.
- Ajuste fino sobre dominios propios: el repo incluye checkpoints de entrenamiento y un pipeline de dos etapas que permite adaptar el mecanismo de memoria a nuevos dominios de vídeo.

## Benchmarks y rendimiento

Resultados reportados en la model card para generación de vídeo en streaming:

| Metrica | Horizonte | SlotMemory | Referencia |
|---|---|---|---|
| Dynamic Degree | 60 s interactivo | 81,38 (el mejor entre metodos de streaming evaluados) | no disponible el resto de metodos |
| Quality Score agregado | 60 s interactivo | 81,61 (segundo mejor) | no disponible |
| Total Score | 30 s | 83,79 (el mejor) | no disponible |
| Quality Score | 30 s | 84,86 (el mejor) | no disponible |
| Dynamic Degree | 30 s | 79,30 (mejora del 31,2% sobre MemFlow) | MemFlow como referencia |

No se han publicado en la informacion disponible resultados de benchmarks de texto (MMLU, HumanEval, GSM8K) por tratarse de un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entorno probado requiere GPU NVIDIA de 80 GB (H200).
- GPU recomendadas: H200 (probada); por capacidad de memoria, H100 de 80 GB y A100 de 80 GB son las opciones equivalentes razonables, aunque no se confirman en la documentación.
- GPU de consumo: no cabe en GPU de consumo (RTX 4090 con 24 GB) según los requisitos declarados de 80 GB.
- Software: Linux, Python 3.10, PyTorch 2.6.0 con CUDA 12.4, FlashAttention y el submódulo SlotContrast.
- Opciones de despliegue: el repositorio oficial en GitHub (clonado con submódulos) y los checkpoints de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Memoria | Contexto de generación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlotMemory | Difusión de vídeo en streaming | KV object-centric con slots y banco de entidades | 30 y 60 s evaluados | MIT | Hugging Face + GitHub |
| MemFlow | Difusión de vídeo en streaming | Memoria basada en flujo (referencia de comparación) | no disponible | no disponible | no disponible |
| Métodos con ventanas temporales | Difusión de vídeo en streaming | Memoria temporal por ventanas | no disponible | no disponible | no disponible |
| Métodos con tokens comprimidos | Difusión de vídeo en streaming | Contexto comprimido | no disponible | no disponible | no disponible |

La model card solo identifica a MemFlow como referencia cuantitativa (mejora del 31,2% en Dynamic Degree a 30 s). No se dispone de parámetros, contexto ni licencia de los métodos comparados en la información proporcionada.

## Limitaciones y advertencias

- Requiere GPU de 80 GB; no es desplegable en hardware de consumo, lo que limita su uso a entornos de investigación o producción con infraestructura dedicada.
- No se declaran los idiomas soportados para el condicionamiento textual; el comportamiento multilingüe es desconocido.
- No se especifican parámetros totales, número de tokens de entrenamiento ni composición del dataset, lo que dificulta evaluar sesgos de los datos.
- Riesgo de alucinación visual y de deriva semántica en horizontes muy largos pese al mecanismo de memoria; los benchmarks solo cubren hasta 60 segundos.
- El rendimiento reportado procede de la propia model card y de la comparación con MemFlow; no hay una evaluación independiente disponible.
- La licencia MIT permite uso comercial, pero el modelo depende de submódulos de terceros (SlotContrast, FlashAttention) cuyas licencias deben verificarse por separado.
- El repositorio tiene 14 descargas y 0 likes, lo que indica una adopción muy temprana y poca validación externa.
- No apto para tareas de texto, código o razonamiento: es un modelo de generación de vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/Weijiafudan/SlotMemory
- Paper (arXiv): https://arxiv.org/abs/2605.31033
- Repositorio GitHub: https://github.com/tj12323/SlotMemory
