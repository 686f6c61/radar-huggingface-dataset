# Xylolabs/Ora-BF16-MLX-4bit

## Resumen

Ora-BF16-MLX-4bit es una cuantizacion de 4 bits en formato MLX (cuantizacion afin con `group_size=64`) del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de aproximadamente 9B parametros orientado al control de robots. Lo publica Xylolabs, que toma la revision upstream `88b958391a` de Amazon-FAR/Ora-BF16 y la convierte a MLX para su ejecucion en Apple Silicon, dejando intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones.

El modelo base, desarrollado por Amazon FAR, esta construido sobre Qwen3.5-9B y razona en texto mientras genera acciones de control para dos brazos roboticos a 30 Hz. La version de 4 bits ocupa 5.968 GB en disco y conserva el pipeline `image-text-to-text`, con soporte conversational y etiquetado como `robotics` y `vla`.

Es relevante ahora porque permite ejecutar un VLA de 9B en hardware Apple Silicon con un peso de menos de 6 GB, a costa de una degradacion medible de la precision frente al BF16 de referencia: la KL media frente a la referencia pasa de 0.000518 en 8 bits a 0.040135 en 4 bits, y la concordancia Top-1 baja de 98.64 % a 89.75 %. Publicada el 20 de diciembre de 2026 y actualizada el 29 de diciembre de 2026, acumula 174 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3.5-9B, VLA vision-language-action (modelo base: Amazon-FAR/Ora-BF16) |
| Parametros totales | No disponible de forma verificada (el modelo base se describe como 9B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine MLX, `group_size=64` (variantes del mismo autor: 8-bit, 6-bit, 3-bit; GGUF; NVFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 6.1 GB; variante 4-bit: 5.968 GB) |

## Arquitectura y entrenamiento

Ora-BF16 es un modelo vision-language-action de aproximadamente 9B parametros exportado en BF16 a partir de Qwen3.5-9B. El repositorio upstream incluye el procesador de camara y los tokenizadores de texto y de acciones. La variante de Xylolabs aplica cuantizacion afin de 4 bits con `group_size=64` mediante MLX, manteniendo sin modificar los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones. El modelo opera con un pipeline `image-text-to-text` y genera tanto texto descriptivo como acciones de control.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La model card upstream indica que el paper, el codigo de entrenamiento y la infraestructura de RL estan "coming soon", por lo que esos detalles no estan disponibles. Como innovacion verificable, el modelo controla dos brazos roboticos a 30 Hz mientras razona en palabras, lo que lo situa en la categoria de VLA con salida textual y de accion acopladas.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural como parte del bucle de control del robot.
- Generacion de acciones de control para dos brazos roboticos a 30 Hz mediante el tokenizador de acciones.
- Procesamiento de imagen: entrada de imagen con procesador de camara propio (los 333 tensores del codificador de vision se conservan sin cuantizar).
- Pipeline `image-text-to-text` con soporte marcado como conversational.
- Uso como VLA: descripcion de una escena a partir de una imagen y propuesta de la siguiente accion del robot.
- Capacidades multimodales de idioma no especificadas: los idiomas soportados figuran como no disponibles en la informacion proporcionada.
- No hay informacion disponible sobre soporte de tool calling o function calling, ni sobre capacidades de agente o razonamiento multi-paso.

## Casos de uso

- Control de brazo robotico en tiempo real: el modelo recibe imagenes de camara y genera acciones a 30 Hz para dos brazos, usando el tokenizador de acciones incluido en el repo. Es adecuado porque el modelo base esta disenado explicitamente para ese bucle de control, y la variante MLX permite ejecutarlo en un Mac con menos de 6 GB de pesos.
- Descripcion de escenas y planificacion de la siguiente accion: el quickstart oficial ejecuta `mlx_vlm.generate` con una imagen y el prompt "Describe the scene and next robot action", devolviendo texto y accion en una sola pasada. Util para prototipado rapido en estaciones Apple Silicon.
- Investigacion en VLA en hardware de consumo: un investigador sin GPUs de datacenter puede cargar el modelo cuantizado en Apple Silicon para experimentar con ingenieria de prompts sobre imagenes y acciones, aceptando la perdida de precision de la cuantizacion de 4 bits (KL media 0.040135, Top-1 89.75 %).
- Evaluacion comparativa de cuantizaciones: el autor publica KL de WikiText-2, chat y held-out junto a la concordancia Top-1 para 8, 6, 4 y 3 bits, lo que permite elegir el equilibrio tamano-precision adecuado para cada despliegue.
- Demostraciones interactivas y notebooks: la libreria `mlx-vlm` y el formato MLX simplifican la carga y la generacion con imagenes en entornos locales, util para demos reproducibles.
- Integracion en pipelines de robotica en macOS: al mantener intactos el codificador de vision y el tokenizador de acciones, la logica de preprocesado de imagen y decodificacion de acciones se puede reutilizar tal cual respecto al modelo base BF16.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son las metricas de fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch. Se midieron con 80, 39 y 40 ventanas de 512 tokens para WikiText-2, chat y held-out, respectivamente. La ejecucion de 8 bits uso FP16 para preservar sus escalas; las demas usaron BF16.

| Cuantizacion | Bits | Grupo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8 | 64 | 10.460 GB | 0.000582 | 0.000499 | 0.000474 | 0.000518 | 98.64 % |
| Xylolabs MLX 6-bit | 6 | 64 | 8.214 GB | 0.003531 | 0.003115 | 0.003082 | 0.003243 | 97.06 % |
| Xylolabs MLX 4-bit | 4 | 64 | 5.968 GB | 0.044688 | 0.040213 | 0.035504 | 0.040135 | 89.75 % |
| Xylolabs MLX 3-bit | 3 | 64 | 4.845 GB | 0.173720 | 0.162653 | 0.151198 | 0.162524 | 80.76 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) ni metricas de exito en tareas roboticas en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 5.968 GB solo de pesos en 4 bits, mas las activaciones del codificador de vision y el estado KV; el total no esta publicado. La variante de 8 bits ocupa 10.460 GB, la de 6 bits 8.214 GB y la de 3 bits 4.845 GB.
- Hardware objetivo: Apple Silicon, dado que la libreria es MLX y los tags incluyen `mlx` y `apple-silicon`. No se especifican modelos concretos de chip.
- Cabe en hardware de consumo: si, en Mac Apple Silicon con memoria unificada suficiente para ~6 GB de pesos mas activaciones; la informacion disponible no detalla configuraciones minimas.
- Opciones de despliegue: `mlx-vlm` para esta variante MLX. El autor publica tambien variantes GGUF y NVFP4 para otros runtimes, y cuantizaciones MLX de 8, 6 y 3 bits.
- Latencia y throughput: no disponibles. El modelo base controla dos brazos a 30 Hz, pero no se han publicado mediciones de latencia de esta variante cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento cuantizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ora-BF16-MLX-4bit | No disponible (base: 9B) | No disponible | KL media 0.040135, Top-1 89.75 % | Apache 2.0 | HF, 4-bit MLX, 5.968 GB |
| Xylolabs/Ora-BF16-MLX-8bit | No disponible (base: 9B) | No disponible | KL media 0.000518, Top-1 98.64 % | Apache 2.0 | HF, 8-bit MLX, 10.460 GB |
| Xylolabs/Ora-BF16-MLX-3bit | No disponible (base: 9B) | No disponible | KL media 0.162524, Top-1 80.76 % | Apache 2.0 | HF, 3-bit MLX, 4.845 GB |
| Amazon-FAR/Ora-BF16 | ~9B (segun model card) | No disponible | Referencia BF16 | Apache 2.0 | HF (revision `88b958391a`) |

No se dispone de datos para comparar contra modelos VLA de terceros (mismas tareas de control roboticos); no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de precision de la cuantizacion: la KL media frente a BF16 es 0.040135 con Top-1 del 89.75 %, frente a 0.000518 y 98.64 % en 8 bits. Para control fisico de robots conviene validar la politica antes de usarla en produccion.
- La model card indica un changelog del 22 de diciembre de 2026 que corrige los nombres de tensores de vision en `model-00002-of-00002.safetensors`; quien descargara ficheros anteriores debe volver a descargarlos.
- No hay informacion disponible sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion especifico.
- El recuento de parametros no esta verificado; no se deben inferir tamano de pesos o VRAM a partir de el.
- Licencia Apache 2.0 con fichero NOTICE: permite uso comercial, pero se deben respetar las obligaciones de atribucion de Apache 2.0 y los avisos de modificacion de Xylolabs.
- El modelo esta orientado a Apple Silicon via MLX; para otros entornos haria falta recurrir a las variantes GGUF o NVFP4 del mismo autor.
- No hay datos publicados de entrenamiento, paper ni infraestructura de RL, lo que limita la trazabilidad y la evaluacion independiente.
- El tokenizador de acciones y el codificador de vision no estan cuantizados; el consumo de memoria total en ejecucion sera mayor que los 5.968 GB de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391a
- Variante 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/ora-bf16-mlx-4bit/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Checkpoints de Amazon-FAR: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
