# Xylolabs/Ora-BF16-MLX-6bit

## Resumen

Ora-BF16-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9B parametros desarrollado por Amazon FAR. Ora combina razonamiento en lenguaje natural con el control de dos brazos roboticos a 30 Hz, lo que lo convierte en una politica de robotica que razona y actua en bucle cerrado. El modelo base esta construido sobre Qwen3.5-9B y procesa entradas de imagen y texto para generar tanto texto como acciones motoras.

Esta variante concreta, publicada por Xylolabs, aplica cuantizacion afin de 6 bits (`group_size=64`) sobre los pesos del policy, manteniendo intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones. El resultado ocupa 8.214 GB frente a los 10.460 GB de la version de 8 bits, con una degradacion medida de KL media de 0.003243 y un 97.06% de acuerdo Top-1 respecto a BF16. Es relevante porque permite ejecutar un VLA de 9B en Apple Silicon con memoria unificada moderada sin renunciar practicamente a la fidelidad numerica del modelo de referencia.

La ficha describe tanto el modelo base como la cuantizacion, indicando explicitamente cuando un dato no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5-9B, con codificador de vision (333 tensores) y tokenizador de acciones |
| Parametros totales | 9B (segun la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine MLX (`group_size=64`); existen variantes 8-bit, 4-bit y 3-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

Ora es un modelo vision-language-action de 9B parametros derivado de Qwen3.5-9B. La arquitectura separa un codificador de vision (333 tensores, no cuantizados en esta variante) de la parte de lenguaje/accion, e incluye un tokenizador de acciones especifico para emitir comandos motores. El modelo genera texto y acciones a 30 Hz, lo que indica un diseno orientado a control en tiempo real de dos brazos roboticos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL se publicaran proximamente.

La cuantizacion de esta variante es una cuantizacion afin de 6 bits con `group_size=64` aplicada con MLX sobre la revision `88b958391a` del modelo base. Las metricas de fidelidad se midieron en PyTorch contra BF16 sobre tres conjuntos: WikiText-2 (80x512), chat nativo (39x512) y held-out (40x512). Los 6 bits se evaluaron en BF16 y los 8 bits en FP16 para preservar las escalas float16. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural como parte del bucle de control del robot.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) mediante el codificador de vision.
- Generacion de acciones motoras para el control de dos brazos roboticos a 30 Hz mediante el tokenizador de acciones.
- Razonamiento multimodal: la model card describe que Ora "razona en palabras y controla dos brazos roboticos", por lo que combina cadena de razonamiento textual con salida de accion.
- Soporte de conversacion multi-turno (tag `conversational`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita, aunque el bucle razonamiento-accion es intrinsecamente multi-paso.
- Modo thinking, vision o audio: vision confirmada por el pipeline; modo thinking y audio no disponibles.

## Casos de uso

- Control de manipulacion robotica de doble brazo: el modelo recibe imagenes de camara y una instruccion en lenguaje natural y emite acciones a 30 Hz, adecuado para tareas de pick-and-place o ensamblaje donde se requiere razonamiento previo a la accion.
- Prototipado en Apple Silicon: al estar en formato MLX de 6 bits (8.214 GB), permite iterar sobre politicas VLA en portatiles y equipos con memoria unificada de 16-32 GB sin acceso a GPU NVIDIA.
- Investigacion en robotica con hardware limitado: la cuantizacion de 6 bits mantiene un 97.06% de acuerdo Top-1 con BF16, lo que la hace valida para experimentos academicos donde el presupuesto de memoria es la restriccion principal.
- Evaluacion de fidelidad de cuantizacion: el autor publica metricas KL y Top-1 por tamano, util para comparar el impacto de la cuantizacion en tareas de control antes de desplegar en produccion.
- Integracion en demos interactivas: el modelo base tiene una demo en Hugging Face Spaces, y esta variante permite ejecutar localmente el mismo pipeline `mlx_vlm.generate` para pruebas de concepto.
- Benchmarking de politicas VLA: sirve como referencia cuantizada para comparar rendimiento frente a las variantes 8-bit, 4-bit y 3-bit del mismo modelo, o frente a formatos GGUF y NVFP4.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (KL respecto a BF16 y acuerdo Top-1) para las cuatro precisiones MLX publicadas por Xylolabs:

| Repo | Bits | Group | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8-bit | 64 | 10.460 GB | 0.000582 | 0.000499 | 0.000474 | 0.000518 | 98.64% |
| Ora-BF16-MLX-6bit | 6-bit | 64 | 8.214 GB | 0.003531 | 0.003115 | 0.003082 | 0.003243 | 97.06% |
| Ora-BF16-MLX-4bit | 4-bit | 64 | 5.968 GB | 0.044688 | 0.040213 | 0.035504 | 0.040135 | 89.75% |
| Ora-BF16-MLX-3bit | 3-bit | 64 | 4.845 GB | 0.173720 | 0.162653 | 0.151198 | 0.162524 | 80.76% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, exito en tareas roboticas, etc.) en la informacion disponible. Las metricas anteriores miden unicamente la fidelidad numerica de la cuantizacion frente al modelo BF16, no el rendimiento funcional del modelo.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 8.214 GB de pesos en 6 bits; con overhead de runtime MLX se recomienda al menos 10-12 GB de memoria unificada para contexto corto, y 16 GB o mas para contextos mayores o procesamiento de imagen.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; el formato MLX esta optimizado para chips Apple. No se indica soporte para GPU NVIDIA en esta variante concreta (existen variantes GGUF y NVFP4 para otros entornos).
- Cabe en consumer GPU: si, en equipos Apple Silicon con 16 GB o mas de memoria unificada. En GPU NVIDIA consumer no aplica directamente por el formato MLX.
- Opciones de despliegue: `mlx_vlm` (comando `python -m mlx_vlm.generate --model Xylolabs/Ora-BF16-MLX-6bit --prompt "..."`). Para otros entornos, el autor publica variantes GGUF y NVFP4.
- Latencia y throughput estimados: no disponibles. La model card indica que el modelo base controla dos brazos roboticos a 30 Hz, pero no se proporcionan cifras de latencia o throughput para esta cuantizacion en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Ora-BF16-MLX-6bit (este) | 9B | no disponible | MLX safetensors 6-bit | Apache 2.0 | Cuantizacion 6-bit, 8.214 GB, 97.06% Top-1 vs BF16 |
| Ora-BF16-MLX-8bit | 9B | no disponible | MLX safetensors 8-bit | Apache 2.0 | 10.460 GB, 98.64% Top-1 vs BF16 |
| Ora-BF16-MLX-4bit | 9B | no disponible | MLX safetensors 4-bit | Apache 2.0 | 5.968 GB, 89.75% Top-1 vs BF16 |
| Ora-BF16 (base) | 9B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar, sobre Qwen3.5-9B |

No se dispone de informacion sobre modelos VLA comparables de otros autores en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al derivar de Qwen3.5-9B, puede heredar sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no cuantificado para esta variante; la cuantizacion de 6 bits introduce una degradacion medible (Mean KL 0.003243, Top-1 97.06%) que puede afectar a tareas sensibles.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con obligacion de mantener avisos de licencia y NOTICE. La model card indica que el modelo base es Apache 2.0 y que Xylolabs modifico los pesos mediante cuantizacion.
- Caveat para produccion: esta variante esta orientada a Apple Silicon (MLX); para despliegue en GPU NVIDIA o entornos CUDA debe usarse otra variante (GGUF o NVFP4). Las metricas publicadas miden fidelidad de cuantizacion, no exito en tareas de robotica, por lo que no garantizan el rendimiento funcional en control real.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B proviene de la model card del modelo base.
- El modelo base indica que el paper, el codigo de entrenamiento y la infraestructura de RL "coming soon", por lo que la reproducibilidad del entrenamiento no esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Variante 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Web del proyecto: https://ora-omni.github.io
- Repositorio GitHub: https://github.com/amazon-far/Ora
- Checkpoints del modelo base: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Modelo Qwen3.5-9B (base arquitectonica): https://huggingface.co/Qwen/Qwen3.5-9B
- Detalles de benchmark: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit/blob/main/MANIFEST
