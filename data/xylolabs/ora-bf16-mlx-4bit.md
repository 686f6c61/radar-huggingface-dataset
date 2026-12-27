# Xylolabs/Ora-BF16-MLX-4bit

## Resumen

Ora-BF16-MLX-4bit es una cuantizacion a 4 bits en formato MLX (afín, con `group_size=64`) del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9B parámetros orientado a robotica que razona en lenguaje natural y controla dos brazos roboticos a 30 Hz. La cuantizacion la publica Xylolabs y mantiene intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones, de modo que la rama de accion del modelo no se degrada por la cuantizacion.

El modelo base esta construido sobre Qwen3.5-9B, por lo que hereda la arquitectura transformer de esa familia adaptada a un pipeline `image-text-to-text` con tokens de accion especificos. La relevancia de esta version concreta es de despliegue: reduce el peso de 10,460 GB (8-bit) a 5,968 GB (4-bit) manteniendo una concordancia top-1 del 89,75% frente a la referencia BF16, lo que permite ejecutar un VLA de 9B en Apple Silicon con MLX.

El repositorio ocupa 6,1 GB en disco, usa licencia Apache 2.0 (igual que el modelo base) y la libreria `mlx`. Es relevante ahora porque permite prototipar politicas roboticas con vision y accion en portatiles y estaciones Mac sin GPU dedicada, algo que en BF16 requiere bastante mas memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B, tag `qwen3_5`) adaptado a vision-language-action (VLA) |
| Parametros totales | 9B (segun la model card del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit afin MLX con `group_size=64`; el repo ofrece tambien variantes 3-bit, 6-bit, 8-bit y formatos GGUF y NVFP4 de Xylolabs |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), repo de 6,1 GB |

## Arquitectura y entrenamiento

El modelo base es Ora-BF16, descrito por Amazon FAR como un modelo vision-language-action de 9B construido sobre Qwen3.5-9B y exportado en BF16 sin cuantizar. El repositorio incluye el procesador de camara y los tokenizadores de texto y de acciones. La arquitectura concreta del VLA (numero de capas, atencion, modulo de fusion vision-lenguaje-accion) no se detalla en la informacion disponible.

Sobre el entrenamiento no se aportan datos: la model card del upstream indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan "coming soon", por lo que no hay informacion sobre volumen de tokens, composicion del dataset ni uso de RLHF o DPO. En esta variante 4-bit, Xylolabs aplica cuantizacion afin MLX a los pesos del language model dejando sin modificar los 333 tensores del encoder de vision y el tokenizador de acciones. La evaluacion de fidelidad se hizo contra una referencia BF16 en PyTorch sobre WikiText-2, chat y un conjunto held-out (80, 39 y 40 ventanas de 512 tokens), midiendo divergencia KL y concordancia top-1.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural integrada con control robotico.
- Entrada imagen-texto (`image-text-to-text`): procesa imagenes de camara mediante el encoder de vision no cuantizado.
- Salida de acciones roboticas mediante un tokenizador de acciones dedicado, con control de dos brazos a 30 Hz segun la descripcion del modelo base.
- Razonamiento previo a la accion ("reasons in words and controls two robot arms").
- Conversacional: soporta dialogos multi-turno con imagenes.
- Capacidad vision-language-action (VLA) para politicas de robotica.
- Tool calling, agentes multi-paso, audio y modo de razonamiento extendido: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de politicas VLA en Apple Silicon: con 6,1 GB de pesos en disco y 5,968 GB en memoria, el modelo se carga en un Mac con 16 GB de RAM unificada usando `mlx-vlm` directamente, sin GPU dedicada.
- Control de brazos roboticos en laboratorio: la model card indica control de dos brazos a 30 Hz; se puede usar en bancos de pruebas con camaras sincronizadas para evaluar politicas antes de pasar a hardware caro.
- Evaluacion de cuantizaciones para produccion: la tabla de KL y top-1 por bit-width (8/6/4/3 bits) permite decidir el compromiso entre memoria y fidelidad; con 4-bit se conserva ~89,75% de top-1.
- Replicacion de experimentos con imagenes: el encoder de vision y el tokenizador de acciones estan sin modificar, por lo que el comportamiento sobre vision coincide con el modelo base y sirve para comparar cuantizaciones de la rama de texto.
- Demos interactivas en portatil: el quickstart con `python -m mlx_vlm.generate --model Xylolabs/Ora-BF16-MLX-4bit --image scene.jpg --prompt "..."` permite describir una escena y proponer la siguiente accion del robot en local.
- Integracion en agentes de codigo para pipelines de investigacion: la model card incluye un prompt para que un agente de codigo ejecute el slowstart, util para automatizar benchmarks internos.
- Alternativa GGUF/NVFP4: si el objetivo es CUDA o llama.cpp, la misma cuantizacion de Xylolabs existe en formatos GGUF y NVFP4, lo que facilita portabilidad entre entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni tareas roboticas. La informacion aportada incluye metricas de fidelidad de cuantizacion (KL y top-1) del autor de la cuantizacion, no de calidad de tarea. Se reproducen a continuacion por completitud:

| Repo | Bits | Group | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8-bit | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6-bit | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4-bit | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3-bit | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

La referencia PyTorch es BF16; la ejecucion 8-bit se evaluo en FP16 por preservar sus escalas.

## Requisitos de hardware

- VRAM estimada en inferencia: 5,968 GB de pesos cuantizados en 5,968 GB de tamano medido; con activaciones, KV cache y encoder de vision, prever del orden de 7-9 GB para ventanas cortas. No hay mediciones de VRAM total en la informacion disponible.
- GPU recomendadas: el repositorio esta empaquetado para Apple Silicon con MLX; no hay recomendaciones de A100/H100 en la informacion disponible. Para CUDA, la version GGUF o NVFP4 del mismo autor es la ruta indicada por la model card.
- Consumer GPU: cabe en Apple Silicon con 16 GB de memoria unificada (macOS con MLX); en GPUs NVIDIA consumer solo seria desplegable via los formatos GGUF/NVFP4, no con esta version MLX.
- Opciones de despliegue: `mlx-vlm` (libreria declarada `mlx`) es la via principal; alternativas del mismo autor: MLX 3/6/8-bit, GGUF y NVFP4. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo concreto.
- Latencia y throughput: no disponibles; el modelo base se describe con control a 30 Hz, pero no hay cifras de tokens/s ni de latencia por accion para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Ora-BF16-MLX-4bit | 9B (base) | No disponible | Apache 2.0 | Cuantizacion 4-bit MLX, 5,968 GB, top-1 89,75% |
| Ora-BF16-MLX-8bit | 9B (base) | No disponible | Apache 2.0 | 10,460 GB, top-1 98,64%, mayor fidelidad |
| Ora-BF16-MLX-6bit | 9B (base) | No disponible | Apache 2.0 | 8,214 GB, top-1 97,06%, compromiso intermedio |
| Ora-BF16 (base) | 9B | No disponible | Apache 2.0 | BF16 sin cuantizar, menor portabilidad en Mac |
| Ora-BF16-GGUF / NVFP4 | 9B (base) | No disponible | Apache 2.0 | Mismas rutas para llama.cpp y CUDA |

Comparativa con otros modelos VLA de la misma categoria (por ejemplo, pi0, OpenVLA): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es una cuantizacion 4-bit: frente a 8-bit, el Mean KL sube de 0,000518 a 0,040135 y el top-1 baja de 98,64% a 89,75%, por lo que cerca de un 10% de predicciones cambian respecto a la referencia.
- Los 333 tensores del encoder de vision y el tokenizador de acciones no se cuantizan; las metricas publicadas cubren principalmente la rama de texto, no la calidad de la accion robotica.
- La calibratura y evaluacion se hicieron sobre ventanas de 512 tokens (80/39/40), sin datos para contextos largos; la longitud de contexto maxima no esta indicada.
- Idiomas soportados no disponibles: no hay garantia de cobertura multilingue, probablemente orientado a ingles.
- Entrenamiento y evaluacion de tareas roboticas no documentados (paper y codigo de RL "coming soon"); no hay benchmarks de tarea que avalen el rendimiento real en brazos fisicos.
- La fecha del changelog indica que el 2026-12-22 se corrigieron nombres de tensores de vision en `model-00002-of-00002.safetensors`: versiones descargadas antes deben rehacerse.
- El repositorio tiene 106 descargas y 0 likes, lo que indica una exposicion muy reducida; no hay informes de terceros sobre el comportamiento en produccion.
- En produccion, el uso de control roboticos con 30 Hz exige medidas de seguridad independientes del modelo (limites de par, sensores de colision); no se documenta ninguna.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE de Xylolabs por las condiciones de redistribucion del modelo modificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Otras cuantizaciones MLX: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit , https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit , https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Otros formatos: https://huggingface.co/Xylolabs/Ora-BF16-GGUF , https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio GitHub upstream: https://github.com/amazon-far/Ora y https://github.com/amazon-far/Ora#usage
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Demo en Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Coleccion de checkpoints de Ora: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Web del proyecto: https://ora-omni.github.io
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
