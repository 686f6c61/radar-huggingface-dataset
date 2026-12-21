# Xylolabs/gemma-4-E4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-6bit` es una cuantizacion a 6 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it`, desarrollado por Google DeepMind y redistribuido por Xylolabs. El modelo base pertenece a la familia Gemma 4, disenada para ejecucion en dispositivo (laptops y moviles) con soporte nativo de texto, imagen, video y audio, y una ventana de contexto de 128K tokens en los modelos pequenos de la familia.

La version cuantizada reduce el peso del repositorio a 6,3 GB (6,28 GB segun la tabla de precision del autor) frente a los 7,93 GB de la variante de 8 bits, manteniendo una divergencia KL media de 0,012042 respecto a la referencia BF16 y una concordancia top-1 del 95,60% en WikiText-2. Esta pensada para inferencia local en hardware Apple Silicon mediante la libreria `mlx` y `mlx-lm`.

Su relevancia practica radica en que permite desplegar un modelo multimodal instruction-tuned con capacidad de razonamiento y function calling en equipos de consumo, con una perdida de precision medida y documentada frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion local de ventana deslizante intercalada con atencion global completa (ultima capa siempre global), RoPE proporcional (p-RoPE) en capas globales |
| Parametros totales | No disponible en la informacion proporcionada (la model card trunca la tabla de parametros) |
| Parametros activos | No disponible (el modelo base E4B es de la familia Gemma 4; no se confirma si es denso o MoE en la informacion disponible) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia Gemma 4) |
| Tipos de cuantizacion | 6 bits (esta release); el autor publica tambien variantes de 4 y 8 bits |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` |
| Tamano del repositorio | 6,3 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-E4B-it |
| Modalidades de entrada | Texto, imagen, video y audio (audio nativo en E2B, E4B y 12B) |
| Modalidades de salida | Texto |

## Arquitectura y entrenamiento

El modelo base Gemma 4 E4B emplea un mecanismo de atencion hibrido que intercala capas de atencion local con ventana deslizante y capas de atencion global completa, garantizando que la ultima capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales unifican Keys y Values y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 incluye variantes densas y Mixture-of-Experts, con tamanos E2B, E4B, 12B, 26B A4B y 31B.

La model card del modelo base indica que Gemma 4 esta disenado como razonador con modos de pensamiento configurables y soporte nativo del rol `system`. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs se ha realizado sobre el checkpoint `4ecc2ba63bca` de `google/gemma-4-E4B-it` y se evalua frente a la referencia BF16 mediante divergencia KL y concordancia top-1.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal de entrada: texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio (audio nativo en E2B, E4B y 12B).
- Generacion de codigo y capacidades agenticas mejoradas respecto a generaciones anteriores.
- Function calling nativo y soporte de agentes autonomos.
- Soporte multilingue en mas de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Capacidad de conversacion multi-turno con contexto de hasta 128K tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto y soporte nativo del rol `system`, lo que permite inyectar politicas de empresa y mantener coherencia en hilos largos.
- Asistentes locales en portatil con Apple Silicon: al ejecutarse con `mlx_lm` y pesar 6,28 GB, puede correr en un Mac con 16 GB de memoria unificada, habilitando asistentes privados sin conexion a la nube.
- Analisis de imagenes y documentos escaneados: el pipeline `image-text-to-text` permite extraer informacion de capturas, facturas o graficos mediante entrada de imagen con resolucion variable.
- Transcripcion y comprension de audio en dispositivo: el soporte nativo de audio en el modelo E4B permite resumir reuniones o notas de voz localmente.
- Agentes con function calling: la mejora en capacidades agenticas y el function calling nativo permiten construir flujos que invocan APIs externas en varios pasos.
- Generacion de codigo asistida en IDE local: con 128K de contexto puede mantener archivos completos y contexto de repositorio en sesiones de programacion.
- Procesamiento de video para resumenes o deteccion de eventos: la entrada de video del modelo base permite tareas de comprension temporal sin infraestructura en la nube.

## Benchmarks y rendimiento

La model card del autor publica metricas de fidelidad de cuantizacion frente a la referencia BF16 del modelo base:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,28 GB | 0,012042 | 95,60% | 0,006540 | 96,78% | 0,009959 | 95,45% | 7/7 |
| Xylolabs MLX 8-bit | 7,93 GB | 0,007859 | 96,41% | 0,007557 | 97,24% | 0,006249 | 96,75% | no disponible |
| Xylolabs MLX 4-bit | 5,28 GB | 0,040110 | 91,70% | 0,029162 | 93,96% | 0,036326 | 91,98% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 6,28 GB de pesos en 6 bits; el pico de memoria debe sumar la cache KV para el contexto elegido (hasta 128K tokens), cuyo coste exacto no esta disponible.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), ya que el formato MLX requiere el framework de Apple.
- Encaje en GPU de consumo: no aplica a GPU NVIDIA/AMD directamente, porque MLX esta orientado a Apple Silicon; en Mac con 16 GB de memoria unificada deberia caber con margen para contexto moderado.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y el Model Zoo de Xylolabs; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Precision medida (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Xylolabs gemma-4-E4B-it MLX 6-bit | 6,28 GB | 128K | 95,60% | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E4B-it MLX 8-bit | 7,93 GB | 128K | 96,41% | Apache 2.0 | Hugging Face |
| Xylolabs gemma-4-E4B-it MLX 4-bit | 5,28 GB | 128K | 91,70% | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B-it (BF16, referencia) | no disponible | 128K | referencia | Apache 2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, de tamano similar en el rango 4B-8B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una degradacion medible frente a BF16 (KL de 0,012042 en WikiText-2, concordancia top-1 del 95,60%), que puede acumularse en tareas de razonamiento largo o codigo sensible a precision.
- El formato MLX es especifico de Apple Silicon; no es directamente portable a GPU NVIDIA, CUDA, ROCm ni a stacks como vLLM o TGI sin reconversion.
- La model card del modelo base no detalla sesgos conocidos; como modelo entrenado con datos web masivos, cabe esperar sesgos de genero, origen y cultura no cuantificados en la informacion disponible.
- Riesgo de alucinacion propio de un modelo instruction-tuned de 4B parametros; no hay evaluaciones de fidelidad factual publicadas.
- El contexto maximo es de 128K tokens en los modelos pequenos de la familia, inferior a los 256K de los modelos medianos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base por si existieran condiciones adicionales no reflejadas en la informacion disponible.
- La tabla de parametros del modelo base aparece truncada en la model card, por lo que no se puede confirmar si E4B es denso o MoE a partir de los datos proporcionados.
- El recuento de parametros del repositorio no esta verificado por Hugging Face y no debe usarse para inferir el tamano real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
