# Xylolabs/Ora-BF16-MLX-3bit

## Resumen

Ora-BF16-MLX-3bit es una cuantizacion de 3 bits (afina, `group_size=64`) del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parametros desarrollado por Amazon FAR y basado en Qwen3.5-9B. La cuantizacion la publica Xylolabs dentro de su Model Zoo, con el formato MLX para Apple Silicon, y conserva intactos los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones. El objetivo es convertir el razonamiento en palabras y el control de hardware robótico —dos brazos a 30 Hz— en algo desplegable en equipos Apple con memoria unificada limitada.

El modelo resuelve la brecha entre inferencia multimodal de codigo abierto y control robotico de baja latencia: recibe una imagen y genera texto junto con acciones discretizadas mediante un tokenizador especifico. Su relevancia ahora radica en que reduce el tamano de pesos de 10,460 GB (8-bit) a 4,845 GB (3-bit) con una degradacion medible: KL medio de 0,162524 y acuerdo top-1 del 80,76% frente a la referencia BF16.

Es una ficha de evaluacion practica: aporta metricas de cuantizacion por precision, codigo de arranque para `mlx-vlm` y alternativas del mismo zoo. No hay informacion publicada sobre datos de entrenamiento, benchmarks academicos ni requisitos de idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language-action (VLA) basada en Qwen3.5-9B, con codificador de vision (333 tensores) y tokenizador de acciones |
| Parametros totales | 9B (indicado en la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit afin, `group_size=64`; otras variantes del zoo: MLX 8-bit, 6-bit, 4-bit, GGUF y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 4,845 GB; tamano de repo 5,0 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer multimodal de 9B parametros derivado de Qwen3.5-9B, exportado en BF16 sin cuantizar y adaptado como policy VLA: procesa imagenes de camara y emite texto y acciones para dos brazos roboticos a 30 Hz. Incluye un procesador de camara y tokenizadores separados para texto y acciones. Esta variante aplica una cuantizacion afina de 3 bits con `group_size=64` en MLX, manteniendo sin modificar los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones; el resto del peso se cuantiza a 3 bits.

No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO. El autor declara que el paper, el codigo de entrenamiento y la infraestructura de RL estan "coming soon". No se documentan tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Razonamiento en lenguaje natural junto a la generacion de acciones de control.
- Control de dos brazos roboticos a 30 Hz mediante un tokenizador de acciones dedicado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Generacion de texto conversacional.
- Capacidades multimodales orientadas a la percepcion de escenas de camara.
- Inferencia en Apple Silicon mediante la libreria MLX y `mlx-vlm`.
- Se desconoce si soporta tool calling, function calling, agentes o razonamiento multi-paso.

## Casos de uso

- **Control de manipuladores roboticos en laboratorio**: el modelo recibe la imagen de camara y emite comandos de accion a 30 Hz para dos brazos, por lo que encaja en entornos de investigacion que necesiten una policy VLA cuantizada y ejecutable en un Mac.
- **Prototipado rapido en Apple Silicon**: al reducir el peso a 4,845 GB en formato MLX, permite probar la policy con `mlx-vlm` en un portatil o estacion con memoria unificada sin GPU dedicada.
- **Evaluacion de degradacion por cuantizacion**: el zoo de Xylolabs incluye 8, 6, 4 y 3 bits con metricas KL por ventana (WikiText-2, chat y held-out) y acuerdo top-1, lo que facilita elegir la precision minima aceptable para la tarea robotica.
- **Generacion asistida de descripciones de escena**: la tarea `image-text-to-text` permite pedir "describe la escena y la siguiente accion del robot" como paso previo de razonamiento.
- **Integracion en pipelines de investigacion sobre VLA**: el modelo base esta bajo Apache-2.0 y dispone de variantes GGUF y NVFP4, de modo que la policy cuantizada se integra en cadenas de evaluacion existentes con licencia permisiva.
- **Despliegue offline en entornos de bajo consumo energetico**: la cuantizacion a 3 bits reduce el coste de memoria y ancho de banda frente a la referencia BF16 de 18 GB (10.460 GB en 8-bit), adecuada para robots moviles con recursos restringidos.
- **Comparativa de formatos en inferencia local**: el mismo modelo se ofrece en MLX, GGUF y NVFP4, lo que permite medir el compromiso entre eventual aceleracion y precision de la policy en distintos runtimes.

## Benchmarks y rendimiento

Las unicas metricas publicadas son propias de la cuantizacion, comparadas contra una referencia BF16 y con 80, 39 y 40 ventanas de 512 tokens para WikiText-2, chat y held-out respectivamente. El run de 8 bits empleo FP16 para conservar sus escalas; el resto uso BF16. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Precision | Bits | Grupo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8-bit | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Xylolabs MLX 6-bit | 6-bit | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Xylolabs MLX 4-bit | 4-bit | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| **Xylolabs MLX 3-bit** | 3-bit | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

## Requisitos de hardware

- **VRAM estimada**: los pesos en 3 bits ocupan 4,845 GB; el repo completo pesa 5,0 GB. Habria que anadir la memoria para el codificador de vision, la cache de activaciones y la ventana de contexto, cantidades no publicadas.
- **GPU o entorno recomendado**: Apple Silicon con memoria unificada, ya que la libreria de inferencia es MLX y los tags declaran `apple-silicon`.
- **Consumer GPU**: no esta documentado para GPU dedicadas; el mismo modelo se distribuye en GGUF y NVFP4 si se opta por runtimes no Apple.
- **Opciones de despliegue**: `mlx-vlm` (`python -m mlx_vlm.generate`), con variantes GGUF y NVFP4 publicadas en el mismo zoo.
- **Latencia y throughput**: no disponibles. La policy base declara control a 30 Hz en BF16, pero no se ofrecen mediciones de rendimiento para la variante 3-bit.
- **Reproducibilidad**: el `model-00001-of-00001.safetensors` se corrigio el 2026-12-22; conviene volver a descargar la version vigente.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano de pesos | KL medio / top-1 | Licencia | Plataforma |
|---|---|---:|---:|---|---|---|
| Xylolabs Ora-BF16-MLX-3bit | 9B | 3-bit MLX, grupo 64 | 4,845 GB | 0,162524 / 80,76% | Apache-2.0 | MLX, Apple Silicon |
| Xylolabs Ora-BF16-MLX-4bit | 9B | 4-bit MLX, grupo 64 | 5,968 GB | 0,040135 / 89,75% | Apache-2.0 | MLX, Apple Silicon |
| Xylolabs Ora-BF16-MLX-8bit | 9B | 8-bit MLX, grupo 64 | 10,460 GB | 0,000518 / 98,64% | Apache-2.0 | MLX, Apple Silicon |
| Amazon-FAR/Ora-BF16 | 9B | BF16 sin cuantizar | no disponible | referencia | Apache-2.0 | GPU / referencia |

No se dispone de comparativas con otros VLA de parametros o tarea similares en la informacion proporcionada.

## Limitaciones y advertencias

- **Perdida de fidelidad por 3 bits**: el KL medio asciende a 0,162524 y el acuerdo top-1 cae al 80,76%, frente a 0,000518 y 98,64% en 8-bit; para control robotico fino puede ser insuficiente.
- **Sin datos de entrenamiento ni evaluacion academica**: no hay MMLU, HumanEval, GSM8K ni metricas de tareas roboticas publicadas.
- **Sesgos y alucinacion**: no documentados; es previsible que el modelo herede sesgos de Qwen3.5-9B y de los datos de mezcla del VLA, pero no se cuantifican.
- **Idiomas**: el campo de idiomas no esta disponible, por lo que no se garantiza cobertura multilingue.
- **Contexto**: no se especifica la longitud de contexto.
- **Revision de ficheros**: la correccion del 2026-12-22 en `model-00001-of-00001.safetensors` obliga a verificar la descarga antes de produccion.
- **Dependencia de Apple Silicon**: el formato MLX no ejecuta en GPU NVIDIA sin recompilar o usar las variantes GGUF/NVFP4.
- **Licencia Apache-2.0**: permisiva para uso comercial, pero debe conservarse el aviso de modificacion (LICENSE y NOTICE) y reconstruir ficheros del modelo base sin alterar el codificador de vision ni el tokenizador de acciones.
- **Paper y codigo de entrenamiento pendientes**: el autor indica "coming soon", por lo que la reproducibilidad del entrenamiento no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16 (revision `88b958391af7f29bcbbd166727d104d45391b713`)
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/ora-bf16-mlx-3bit/
- Variantes MLX: 8-bit (https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit), 6-bit (https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit), 4-bit (https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit)
- Variantes GGUF y NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-GGUF · https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio GitHub de la policy: https://github.com/amazon-far/Ora (README: https://github.com/amazon-far/Ora#usage)
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web del proyecto: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Checkpoints de la coleccion Ora: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Documentos de la ficha: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `NOTICE` en el repositorio del modelo
