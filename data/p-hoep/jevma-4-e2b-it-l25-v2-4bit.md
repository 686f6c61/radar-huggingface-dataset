# p-hoep/jevma-4-E2B-it-L25-v2-4bit

## Resumen

jevma-4-E2B-it-L25-v2-4bit es una cuantizacion de 4 bits (NF4, via bitsandbytes) del modelo jevma-4-E2B-it-L25-v2, publicado por el autor independiente p-hoep. No se trata de un modelo generativo de proposito general, sino de un modelo de decision de "Sistema 1" (single-pass): recibe un contexto y una lista de opciones y devuelve una eleccion calibrada, sin cadena de razonamiento explicita. La arquitectura parte de Gemma 4 E2B con 25 capas y anade componentes propios como una cabeza de opciones equivariante en float32, seis tokens de pausa latentes y una temperatura aprendida por prompt.

El modelo tiene 3.303.875.865 parametros totales (segun los safetensors del repo) y se distribuye en safetensors con cuantizacion NF4 de 4 bits para ejecucion en CUDA mediante PyTorch y bitsandbytes. El repositorio ocupa 4,8 GB en disco. Esta pensado para tareas de clasificacion y seleccion entre alternativas con requisitos de baja latencia y alta validez de esquema, no para generacion libre de texto.

Su relevancia actual reside en el nicho: ofrece decisiones con probabilidad calibrada (metricas ECE y Brier publicadas), latencias de decenas de milisegundos en una RTX 5090 y soporte de un numero ilimitado de opciones, algo poco habitual en modelos de clasificacion basados en LLM. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B, 25 capas, con EquivariantOptionHead (float32), 6 tokens de pausa latentes y temperatura aprendida por prompt |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048+ tokens (contextos truncados por el medio) |
| Tipos de cuantizacion | 4 bits NF4 (bitsandbytes); la familia incluye variantes 8 bits, MLX 4/6/8 bits y ONNX Q4 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion NF4 para PyTorch/bitsandbytes) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Gemma 4 E2B con 25 capas, orientada a decision de un solo paso en lugar de generacion autoregresiva abierta. Incorpora una EquivariantOptionHead en float32 que puntua cada opcion de forma equivariante respecto al conjunto de alternativas, lo que permite manejar un numero ilimitado de opciones sin reentrenar la cabeza. Se anaden seis tokens de pausa latentes que actuan como capacidad de computo interno antes de emitir la decision, y una temperatura aprendida por prompt que ajusta la calibracion de la distribucion de salida segun el contexto de entrada. Los contextos se truncan por el medio para conservar informacion del inicio y del final cuando superan la ventana.

El modelo base se entreno con el corpus SargeDev/jev-distill-corpus-v3 mediante destilacion, segun indican los tags del repositorio. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La model card menciona calibracion explicita (single-pass calibrated) y evaluacion de calibracion mediante ECE y Brier, lo que sugiere un proceso de ajuste orientado a probabilidades bien calibradas mas que a maxima precision bruta.

## Capacidades

- Decision entre opciones: dado un contexto y una lista de alternativas, devuelve una eleccion con puntuacion calibrada; soporta un numero ilimitado de opciones.
- Clasificacion de un solo paso (System 1): no genera cadenas de razonamiento largas; produce la decision directamente.
- Calibracion de confianza: expone probabilidades con ECE y Brier medidos en el benchmark JevBench.
- Salida con esquema estricto: 100,0% de validez estricta de esquema en las 231 tareas publicas de JevBench.
- Manejo de contextos medios: truncado por el medio para contextos de 2048+ tokens.
- Uso via API compatible: la model card referencia un endpoint `/v1/systemone` para servir el modelo.
- Capacidades multilingues: limitadas al ingles.
- No se documentan capacidades de generacion de codigo, matematicas, vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Triaje de alertas en operaciones: el modelo recibe el estado de un sistema (por ejemplo, CPU de replica al 100% y pool de conexiones agotado) y elige entre acciones como failover, reinicio o silenciar alertas; su latencia de 27,8 ms p50 en RTX 5090 permite integrarlo en bucles de monitorizacion en tiempo real.
- Enrutamiento de tickets de soporte: clasificar cada incidencia entre un conjunto variable de colas o equipos, aprovechando el soporte de opciones ilimitadas y la validez de esquema del 100%.
- Seleccion de siguiente accion en agentes: dado el estado actual de un agente y una lista de herramientas o acciones disponibles, elegir la mas adecuada en un solo paso, encajando en arquitecturas de planificacion jerarquica donde un modelo mayor aporta el plan y este modelo decide el paso inmediato.
- Moderacion y policy enforcement: decidir si un contenido cae en una categoria de politica entre muchas posibles, con confianza calibrada para escalar los casos dudosos a revision humana.
- Control de calidad en pipelines de datos: elegir la etiqueta o categoria correcta para cada registro entre un conjunto amplio, con umbrales de confianza derivados de la calibracion.
- Experimentacion A/B y decision de variantes: seleccionar la variante a servir segun el contexto de la peticion, con decisiones de decenas de milisegundos que no anaden latencia perceptible.
- Evaluacion de respuestas en RLHF: puntuar o elegir la mejor respuesta entre varias candidatas con probabilidades calibradas, util como reward model ligero.

## Benchmarks y rendimiento

Resultados oficiales de JevBench (231 tareas publicas: 48 easy, 72 original, 111 hard) sobre RTX 5090, con 100,0% de validez estricta de esquema:

| Split | Precision | ECE (menor mejor) | Brier (menor mejor) | Parafraseo | Latencia p50 | Latencia p95 |
|---|---|---|---|---|---|---|
| easy | 100,00% | 0,0366 | 0,0211 | no disponible | 27,9 ms | 31,3 ms |
| original | 75,00% | 0,1058 | 0,2741 | 88,9% | 27,8 ms | 28,4 ms |
| hard | 40,54% | 0,2327 | 0,7480 | no disponible | 30,0 ms | 63,2 ms |

Comparacion dentro de la familia L25-v2:

| Variante | Hardware | Disco (GB) | easy Acc | original Acc | original ECE | hard Acc | orig p50/p95 |
|---|---|---|---|---|---|---|---|
| L25-v2 (base) | RTX 5090 | 6,28 | 100,00% | 84,72% | 0,0682 | 45,95% | 17,1/17,5 ms |
| L25-v2-8bit | RTX 5090 | 5,06 | 100,00% | 83,33% | 0,0517 | 45,05% | 74,9/76,0 ms |
| L25-v2-4bit (esta) | RTX 5090 | 4,51 | 100,00% | 75,00% | 0,1058 | 40,54% | 27,8/28,4 ms |
| L25-v2-MLX-4bit | Apple Silicon | 1,78 | 100,00% | 80,56% | 0,0944 | 46,85% | 395,2/4035,6 ms |
| L25-v2-ONNX-Q4 | RTX 5090 (ORT CPU) | 2,02 | 100,00% | 81,94% | 0,0464 | 47,75% | 353,8/444,1 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,51 GB en disco; en inferencia con bitsandbytes NF4 se necesita aproximadamente esa cifra mas overhead de activaciones y contexto, del orden de 5-6 GB en GPU.
- GPU recomendadas: RTX 5090 (hardware de referencia en los benchmarks); cualquier GPU CUDA con al menos 6-8 GB de VRAM deberia poder alojar los pesos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti/4060 Ti en adelante), aunque no se han publicado mediciones en esas tarjetas.
- Opciones de despliegue: PyTorch con bitsandbytes (runtime oficial); la familia ofrece variantes MLX para Apple Silicon y ONNX Q4 para CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,8 ms p50 y 28,4 ms p95 en el split original sobre RTX 5090; 30,0 ms p50 y 63,2 ms p95 en hard. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (original) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-4bit | 3,30 B | 2048+ | 75,00% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2 (base) | no disponible | 2048+ | 84,72% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-8bit | no disponible | 2048+ | 83,33% | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-L25-v2-ONNX-Q4 | no disponible | 2048+ | 81,94% | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores (mismo tamano o misma tarea de decision) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el modelo no soporta castellano ni otros idiomas, lo que limita su uso en produccion en Espana sin traduccion previa.
- Precision limitada en tareas dificiles: 40,54% en el split hard y 75,00% en original, con ECE de 0,2327 en hard, lo que indica calibracion degradada en casos complejos.
- Perdida respecto al modelo base: la cuantizacion 4 bits reduce la precision de 84,72% a 75,00% en original y de 45,95% a 40,54% en hard; si la precision es critica, conviene usar la variante 8 bits o el modelo base.
- No es un modelo generativo: no produce texto libre, codigo ni razonamiento multi-paso; su uso esta acotado a seleccion entre opciones.
- Riesgo de alucinacion: aunque la tarea es de clasificacion, la cabeza de opciones puede asignar alta probabilidad a opciones incorrectas en contextos ambiguos o fuera de distribucion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el corpus de destilacion SargeDev/jev-distill-corpus-v3 no se describe en detalle.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base Gemma 4 y del corpus de destilacion.
- Madurez: 44 descargas y 0 likes en el momento de la consulta; es un modelo de autor individual sin validacion externa independiente.

## Enlaces

- Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2
- Variante MLX 4 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-MLX-4bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-ONNX-Q4
- Repositorio de codigo, notebooks y exportadores: https://github.com/P-Hoep/Jevma-2b
- Benchmark JevBench: https://huggingface.co/fstandhartinger/jevbench
- Dataset de destilacion: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3
