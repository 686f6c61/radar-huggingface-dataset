# Xylolabs/Ora-BF16-MLX-6bit

## Resumen

Ora-BF16-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-lenguaje-accion (VLA) de 9.000 millones de parametros orientado a robotica. Lo publica Xylolabs, un tercero que toma los pesos de referencia BF16 de Amazon FAR y los convierte con cuantizacion afin de 6 bits y `group_size=64`, pensada para ejecucion en Apple Silicon mediante la libreria `mlx`. El codigo de la arquitectura base proviene de Qwen3.5-9B y el modelo recibe imagen y texto para producir razonamiento en lenguaje natural y acciones de control.

El problema que resuelve es el despliegue de un VLA de ~9B en equipos con memoria unificada limitada: el repo ocupa 8,3 GB frente al BF16 original, y el 6 bits se situa en el punto de equilibrio entre calidad y huella (error KL medio de 0,003243 y 97,06% de coincidencia top-1 frente a BF16). La model card conserva 333 tensores del codificador de vision y los ficheros del tokenizador de acciones sin modificar, de modo que solo se cuantifica la parte de lenguaje.

Su relevancia ahora es doble: por un lado, la cuantizacion se midio rigurosamente frente al BF16 original en splits de WikiText-2, chat nativo y held-out; por otro, ofrece una ruta practica para probar politicas roboticas en portatiles y Macs de sobremesa con Apple Silicon, algo poco habitual en modelos VLA de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) derivada de Qwen3.5-9B, con codificador de vision y tokenizador de acciones |
| Parametros totales | 9B (segun la model card upstream; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit MLX affine, `group_size=64` (existen variantes 8-bit, 4-bit y 3-bit, ademas de GGUF y NVFP4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (carpeta MLX); tambien GGUF y NVFP4 en repos hermanos |

## Arquitectura y entrenamiento

Ora parte de Qwen3.5-9B y se exporta como politica VLA que combina un codificador de vision, un modelo de lenguaje que razona en palabras y una cabeza de acciones con su propio tokenizador. En esta variante de Xylolabs se han cuantizado los pesos del modelo a 6 bits affine con `group_size=64`, mientras que los 333 tensores del codificador de vision y los ficheros del tokenizador de acciones se mantienen intactos respecto a la revision `88b958391a` del repo upstream Amazon-FAR/Ora-BF16.

La cuantizacion se ha evaluado en PyTorch contra BF16 en tres splits (WikiText-2 80x512, chat nativo 39x512 y held-out 40x512), con 8-bit puntuado en FP16 para conservar las escalas float16 y las variantes 6/4/3-bit en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el paper, el codigo de entrenamiento y la infraestructura de RL se anuncian como "coming soon".

## Capacidades

- Generacion de texto razonado en palabras (modo "reasoning") antes de emitir acciones.
- Procesamiento de imagen y texto (`image-text-to-text`) para interpretar escenas de camara.
- Control de robot: generacion de acciones de dos brazos a 30 Hz mediante un tokenizador de acciones dedicado.
- Uso conversacional multi-turno (el repo incluye un split de evaluacion de chat nativo).
- Ejecucion en Apple Silicon mediante MLX (`mlx_vlm`).
- No se indica soporte explicito de tool calling, function calling ni capacidades de audio en la informacion disponible.

## Casos de uso

- Teleoperacion y supervision de robots manipuladores: el modelo traduce una imagen de camara y una instruccion textual en acciones para dos brazos a 30 Hz, lo que permite pilotar una politica aprendida desde un Mac con Apple Silicon.
- Prototipado rapido de politicas VLA en laboratorio: al ocupar 8,214 GB y ejecutarse con `mlx_vlm.generate`, sirve para validar prompts y escenas antes de llevar el checkpoint a un entorno de inferencia con GPU dedicada.
- Investigacion en robotica con presupuesto de hardware modesto: la cuantizacion 6-bit conserva un 97,06% de acuerdo top-1 con BF16, suficiente para comparar configuraciones de camara, consignas e instrucciones sin depender de un cluster.
- Evaluacion de razonamiento multimodal previo a la accion: el modelo verbaliza el plan antes de actuar, lo que ayuda a depurar por que una politica elige una trayectoria concreta.
- Generacion de conjuntos de datos sinteticos para entrenamiento: usando la salida conversacional del modelo con imagenes de escena se pueden etiquetar pares imagen-descripcion-accion para reentrenamiento.
- Despliegue en estaciones de trabajo Mac para demos y pruebas con usuarios, dado que la licencia Apache 2.0 permite distribuir el checkpoint y la app de demostracion.
- Integracion en pipelines de investigacion reproducibles: el repo incluye `MANIFEST`, CSV de precision y scripts de benchmark para replicar la comparativa entre cuantizaciones.

## Benchmarks y rendimiento

La model card publica una comparativa de precision de cuantizacion frente a BF16 (error KL y coincidencia top-1), no benchmarks generales tipo MMLU o HumanEval:

| Repo | Bits | Group | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8-bit | 64 | 10.460 GB | 0.000582 | 0.000499 | 0.000474 | 0.000518 | 98.64% |
| Ora-BF16-MLX-6bit | 6-bit | 64 | 8.214 GB | 0.003531 | 0.003115 | 0.003082 | 0.003243 | 97.06% |
| Ora-BF16-MLX-4bit | 4-bit | 64 | 5.968 GB | 0.044688 | 0.040213 | 0.035504 | 0.040135 | 89.75% |
| Ora-BF16-MLX-3bit | 3-bit | 64 | 4.845 GB | 0.173720 | 0.162653 | 0.151198 | 0.162524 | 80.76% |

De esta tabla se desprende que 6-bit reduce un 21,5% el peso respecto a 8-bit con un aumento de error KL de aproximadamente 6,3x (0,000518 a 0,003243), mientras que bajar a 4-bit multiplica el error por mas de 12 respecto a 6-bit. No hay resultados de benchmarks de tareas publicados.

## Requisitos de hardware

- Inferencia en Apple Silicon: el checkpoint pesa 8,214 GB en 6-bit, por lo que cabe en Macs con 16 GB de memoria unificada dejando margen para el codificador de vision y activaciones; 32 GB o mas es lo recomendable para contexto largo o lotes.
- GPU dedicadas: no hay una ruta oficial de este repo para CUDA; para NVIDIA conviene usar el repo NVFP4 o GGUF del mismo autor, o el BF16 original en A100, H100 o RTX 4090 (la model card upstream recomienda BF16 si la GPU no acelera FP8 o NVFP4).
- Alternativas de tamano por cuantizacion: 4,845 GB (3-bit), 5,968 GB (4-bit), 8,214 GB (6-bit), 10,460 GB (8-bit).
- Opciones de despliegue: `mlx_vlm.generate` (libreria `mlx`); tambien `GGUF` (llama.cpp/Ollama compatible) y `NVFP4` en repos hermanos.
- Latencia y throughput estimados: no disponibles; la upstream si indica que la politica controla los brazos a 30 Hz, pero este repo no reporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma |
|---|---|---|---|---|
| Ora-BF16-MLX-6bit (este) | 9B | no disponible | Apache 2.0 | MLX safetensors, Apple Silicon |
| Ora-BF16-MLX-4bit | 9B | no disponible | Apache 2.0 | MLX safetensors, 5,968 GB, 89,75% top-1 |
| Ora-BF16-MLX-8bit | 9B | no disponible | Apache 2.0 | MLX safetensors, 10,460 GB, 98,64% top-1 |
| Ora-BF16 (upstream) | 9B | no disponible | Apache 2.0 | BF16 en PyTorch |

No se dispone de datos para comparar con otros modelos VLA publicos (por ejemplo, alternativas de 7-9B de robotica de otros fabricantes) en la informacion proporcionada, por lo que esa comparativa queda como "no disponible".

## Limitaciones y advertencias

- No hay especificaciones de idiomas ni de longitud de contexto en la model card, por lo que el soporte multilingue y contextos largos no deben asegurarse.
- La evaluacion de cuantizacion se hizo en PyTorch y no en `mlx`; el rendimiento practico en Apple Silicon puede diferir de esas medidas.
- 6-bit introduce un error KL medio de 0,003243 y un 2,94% de perdida de coincidencia top-1 frente a BF16, lo que puede acumularse en tareas roboticas sensibles a precision.
- Riesgo de alucinacion no cuantificado: el modelo razona en palabras antes de actuar y no se reportan tasas de error en politicas de accion.
- El recuento de parametros del repo no esta verificado; los 9B proceden de la model card upstream y no deben usarse para inferir requisitos de VRAM.
- El paper, el codigo de entrenamiento y la infraestructura de RL estan anunciados pero no publicados, lo que limita la reproducibilidad del entrenamiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y NOTICE; revisar el fichero `LICENSE` y `NOTICE` del repo por los cambios introducidos por Xylolabs.
- Es una cuantizacion de terceros: la calidad final depende de la revision upstream `88b958391a`; cambios posteriores en Amazon-FAR/Ora-BF16 no estan reflejados.

## Enlaces

- Repo en Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revision upstream: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Repo GitHub upstream: https://github.com/amazon-far/Ora
- Web del proyecto: https://ora-omni.github.io
- Coleccion de checkpoints Ora: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Variante 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Detalles de benchmark: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit/blob/main/MANIFEST
- Repo de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
