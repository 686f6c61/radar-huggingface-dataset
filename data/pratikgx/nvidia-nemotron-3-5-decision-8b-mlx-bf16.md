# pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-bf16

## Resumen

NVIDIA-Nemotron-3.5-Decision-8B es un modelo denso de 8.490 millones de parametros desarrollado por NVIDIA, disenado especificamente como **modelo de decision** y no como modelo conversacional. Su funcion es leer un estado (`state`) junto con una pregunta y devolver una decision en un unico pase hacia delante: una opcion elegida, una probabilidad si/no o una puntuacion de rubrica. Utiliza la arquitectura Ministral 3 con atencion completamente bidireccional y una ventana de contexto de 128K tokens, leyendo los logits en un token especial de lectura (*readout token*).

La ficha que nos ocupa corresponde a una conversion no oficial a formato MLX en precision BF16 realizada por el usuario `pratikgx`, orientada a Apple Silicon (M1/M2/M3/M4/M5). El modelo original es de NVIDIA y se publica bajo licencia OpenMDW 1.1, que permite uso, modificacion y redistribucion. Esta conversion mantiene los pesos en BF16 sin cuantizar (16,98 GB en disco) y anade scripts de ejemplo para ejecutar decisiones correctamente en MLX.

La relevancia actual radica en que los modelos de decision son una categoria emergente para enrutamiento, seleccion de herramientas, evaluacion automatica y politicas de seguridad, donde no se necesita generar texto libre sino tomar una eleccion calibrada. La conversion a MLX permite ejecutar este tipo de modelo en portatiles Apple Silicon sin GPU NVIDIA, algo relevante para desarrolladores que trabajan en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral 3 (transformer denso con atencion bidireccional completa) |
| Parametros totales | 8.489.553.920 (8,49B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | BF16 sin cuantizar en este repo (el autor referencia comparativas BF16 / 8-bit / 4-bit en su dataset) |
| Idiomas soportados | ingles (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | safetensors (formato MLX, `mlx_lm`) |
| Libreria | `mlx` / `mlx-lm` 0.32.2 sobre MLX 0.32.4 |
| Pipeline | text-classification |
| Tamano del repo | 17,0 GB |
| Modelo base | `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` |
| Precision | BF16 (16 bits por peso, sin cuantizar) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Ministral 3, un transformer denso de 8,49B de parametros con una innovacion clave: **atencion completamente bidireccional** en lugar de la mascara causal habitual. En lugar de generar tokens secuencialmente, el modelo lee todo el contexto (estado + pregunta) y extrae los logits en un token especial de lectura para producir directamente la decision. Esto permite obtener en un solo pase hacia delante una opcion entre candidatos, una probabilidad o una puntuacion.

Segun el NOTICE del repositorio, los origenes upstream son `nvidia/Nemotron-Labs-Diffusion-8B` (bajo NVIDIA Nemotron Open Model License) y `mistralai/Ministral-3-8B-Instruct-2512-BF16` (Apache-2.0). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no documenta estos extremos.

La conversion a MLX se realizo con el comando `python -m mlx_lm convert --hf-path src --mlx-path ... --dtype bfloat16` a partir del checkpoint BF16 original de NVIDIA, sin cuantizaciones comunitarias intermedias.

## Capacidades

- Toma de decisiones en un unico pase: seleccion de una opcion entre candidatos, probabilidad si/no y puntuacion de rubrica.
- Enrutamiento de consultas (routing) hacia opciones predefinidas.
- Seleccion de herramientas (*tool choice*) en pipelines de agentes.
- Evaluacion de politicas y reglas de seguridad.
- Clasificacion de urgencia y prioridad.
- Razonamiento sobre contextos largos tipo *needle-in-a-log* (verificado hasta ~16K tokens en la validacion del autor, con contexto nominal de 128K).
- Capacidad de leer estados estructurados acompanados de una pregunta.
- No es un modelo conversacional: no genera texto libre de forma fiable con `mlx_lm.generate`, ya que esa ruta aplica mascara causal y produce respuestas incorrectas.
- Soporte multilingue: solo ingles.

## Casos de uso

- **Enrutamiento de consultas en un asistente multi-herramienta**: el modelo recibe el estado de la conversacion mas la pregunta del usuario y devuelve que herramienta o flujo debe activarse. Su atencion bidireccional y su contexto de 128K permiten incluir historial largo y descripciones de herramientas sin truncar.
- **Seleccion de herramienta en agentes**: en un pipeline con decenas de funciones disponibles, el modelo elige la mas adecuada en un solo pase, con menor latencia que un modelo generativo que deba emitir un nombre de funcion token a token.
- **Clasificacion de seguridad y moderacion**: dado un texto y una politica, devuelve una probabilidad si/no de incumplimiento. Util para filtros previos a la generacion en productos con requisitos de cumplimiento.
- **Evaluacion automatica con rubricas**: asignar una puntuacion a respuestas generadas por otros modelos (LLM-as-a-judge) usando el modo de rubrica, con menor coste que un juez generativo.
- **Deteccion de urgencia en atencion al cliente**: clasificar tickets o mensajes como urgentes/no urgentes antes de encolarlos, con latencias de decenas o centenas de milisegundos en Apple Silicon.
- **Recuperacion de informacion en documentos largos (needle-in-a-log)**: localizar el fragmento relevante en logs o contratos de hasta decenas de miles de tokens y decidir si contiene la informacion buscada.
- **Politicas de acceso y control**: decidir si una accion solicitada cumple una politica dada, devolviendo la opcion permitida o denegada con probabilidad calibrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica explicitamente que la validacion realizada por el autor de la conversion no es comparable con los Decision Index publicados por NVIDIA, que se midieron sobre el checkpoint NVFP4 en modo throughput en GPU NVIDIA.

La unica verificacion disponible es una comparacion de la conversion MLX frente al codigo PyTorch de referencia de NVIDIA sobre 36 decisiones fijas (30 de enrutamiento, eleccion de herramienta, politica, seguridad y urgencia; 6 de needle-in-a-log a ~4K y ~16K tokens):

| Metrica | Resultado |
|---|---|
| Coincidencia con la respuesta elegida por PyTorch | 36/36 |
| Diferencia maxima en cualquier probabilidad de opcion | 0,0011 |
| Diferencia media de los maximos por item | 0,0001 |
| Precision frente a respuestas esperadas (cortas) | 29/30 |
| Precision frente a respuestas esperadas (needles) | 6/6 |

Rendimiento medido en un Mac mini con Apple M5 Pro, 64 GB, macOS 27.2.1, MLX 0.32.4, mlx-lm 0.32.2, una pregunta por lectura, mediana de 3 ejecuciones tras 1 calentamiento (latencia = pase hacia delante, sin tokenizacion; memoria = pico reportado por MLX, pesos + activaciones):

| Longitud de lectura (tokens) | Latencia por decision (mediana) | Tokens/s de prompt | Memoria pico MLX (GB) |
|---|---|---|---|
| 512 | 0,31 s | 1.650 | 17,3 |
| 4.105 | 2,81 s | 1.461 | 18,4 |
| 16.417 | 16,12 s | 1.018 | 19,1 |
| 32.666 | 46,26 s | 706 | 21,1 |

## Requisitos de hardware

- **VRAM/RAM estimada**: en BF16 sin cuantizar, el modelo ocupa 16,98 GB en disco y requiere al menos ~17,3 GB de memoria pico en MLX para lecturas cortas (512 tokens), subiendo a ~21,1 GB con lecturas de 32K tokens.
- **GPU recomendadas**: en el ecosistema MLX, Apple Silicon con memoria unificada de 24 GB o superior (M-series Pro/Max/Ultra). El autor lo ejecuto en un Mac mini M5 Pro con 64 GB.
- **Cabe en GPU consumer**: si, en Apple Silicon con >=24 GB de memoria unificada. En GPU NVIDIA consumer no aplica directamente porque este repo es MLX; para NVIDIA habria que usar el checkpoint original con vLLM/TGI/transformers.
- **Opciones de despliegue**: `mlx-lm` 0.32.2 sobre MLX 0.32.4 con el script `decide_example.py` incluido. No usar `mlx_lm.generate` porque aplica mascara causal y da respuestas incorrectas. Para el checkpoint original de NVIDIA, el despliegue se haria con transformers/PyTorch o con el stack de inferencia de NVIDIA.
- **Latencia y throughput estimados**: 0,31 s por decision con 512 tokens de lectura y 46,26 s con 32K tokens en el equipo citado; throughput de prompt entre 706 y 1.650 tokens/s segun longitud.
- **Cuantizaciones**: el autor referencia comparativas BF16 / 8-bit / 4-bit en su dataset de benchmarks, lo que permitiria reducir el requisito de memoria a costa de precision.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Como referencia estructural, se puede comparar con:

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Decision-8B (este repo, MLX BF16) | 8,49B | 128K | Modelo de decision, atencion bidireccional | OpenMDW 1.1 | HF (conversion no oficial de pratikgx) |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (original) | 8,49B | 128K | Modelo de decision | OpenMDW 1.1 | HF (NVIDIA) |
| Ministral-3-8B-Instruct-2512 | 8B | no disponible | Modelo conversacional causal | Apache-2.0 | HF (Mistral AI) |
| Nemotron-Labs-Diffusion-8B | 8B | no disponible | Modelo de difusion | NVIDIA Nemotron Open Model License | HF (NVIDIA) |

La comparativa de rendimiento frente a alternativas no esta disponible; los Decision Index de NVIDIA no se han publicado en la informacion proporcionada.

## Limitaciones y advertencias

- **No es un modelo conversacional**: no debe usarse para generar texto libre. `mlx_lm.generate` aplica mascara causal y produce respuestas incorrectas; es obligatorio usar el script `decide_example.py` o replicar la logica de lectura sin mascara.
- **Solo ingles**: el modelo esta etiquetado como `en`; el rendimiento en castellano u otros idiomas no esta verificado.
- **Conversion no oficial**: este repositorio no esta respaldado ni afiliado por NVIDIA. Aunque la verificacion frente a PyTorch muestra coincidencia 36/36, se trata de una comprobacion pequena (36 decisiones) y no de una evaluacion completa.
- **Riesgo de alucinacion en decisiones**: aunque el modelo devuelve probabilidades, no hay garantia de calibracion fuera de las tareas evaluadas; en produccion conviene fijar umbrales y validar con datos propios.
- **Sesgos**: no se documentan sesgos conocidos en la informacion disponible, pero el modelo hereda los sesgos de sus datos de entrenamiento (no detallados).
- **Restricciones de licencia**: OpenMDW 1.1 permite uso, modificacion y redistribucion, pero si se distribuye cualquier parte del material hay que conservar una copia del acuerdo y los avisos de origen originales. El repositorio incluye `LICENSE` y `NOTICE` sin modificar.
- **Contexto**: aunque la ventana nominal es de 128K, la validacion del autor solo cubre hasta ~16K tokens en needles; el rendimiento mas alla de esa longitud no esta verificado.
- **Dependencias**: requiere `mlx-lm` 0.32.2 y `transformers>=5.23`; versiones distintas pueden romper la carga del modelo.
- **Memoria**: en BF16 necesita ~17-21 GB de memoria unificada; en equipos con 16 GB no cabe sin cuantizar.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/pratikgx/NVIDIA-Nemotron-3.5-Decision-8B-mlx-bf16
- Modelo base original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Dataset de benchmarks del autor (BF16 / 8-bit / 4-bit en M5 Pro): https://huggingface.co/datasets/pratikgx/nemotron-3.5-decision-8b-m5-pro-mac-mini-bench
- Upstream Nemotron-Labs-Diffusion-8B: https://huggingface.co/nvidia/Nemotron-Labs-Diffusion-8B
- Upstream Ministral-3-8B-Instruct-2512-BF16: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
