# Xylolabs/gemma-4-26B-A4B-it-MLX-8bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-8bit` es una cuantizacion de 8 bits en formato MLX de los pesos de `google/gemma-4-26B-A4B-it`, la variante instruct de la familia Gemma 4 de Google con arquitectura de mezcla de expertos (MoE). El modelo ha sido convertido y cuantizado por Xylolabs para su uso con `mlx-lm` en Apple Silicon, y conserva la licencia Apache 2.0 del modelo base.

El problema que resuelve es el despliegue local en equipos Apple con memoria unificada: el checkpoint en 8 bits ocupa 26,8 GB, lo que permite ejecutarlo en Mac con 64 GB o mas de RAM unificada, algo inviable con los pesos en BF16. Segun la model card, la cuantizacion mantiene una divergencia KL de 0,005099 y un 97,60 % de acuerdo top-1 frente al GGUF BF16 de referencia en texto con plantilla de chat.

Su relevancia actual es doble: por un lado, Gemma 4 introduce un modelo MoE de ~26B parametros totales con ~4B activos por token, y por otro, esta conversion demuestra que la cuantizacion de 8 bits en MLX conserva practicamente el comportamiento del modelo original, a diferencia de la variante de 4 bits del mismo autor, que cae hasta un 90,142 % de acuerdo top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) del modelo base Gemma 4; detalles de capas y atencion no disponibles |
| Parametros totales | 26B (segun el identificador del modelo base `gemma-4-26B-A4B-it`; recuento no verificado) |
| Parametros activos | 4B (segundo campo `A4B` del identificador; no verificado) |
| Longitud de contexto | 32K segun la tabla de la model card |
| Tipos de cuantizacion | 8 bits (MLX); el mismo autor publica una variante de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-lm`) |

Datos adicionales del repositorio: tamano total de 26,8 GB, 540 descargas, 0 likes, pipeline `text-generation`, etiquetas `mlx`, `safetensors`, `gemma4`, `quantized`, `conversational`, `8-bit`, `region:us`. Fecha de creacion 2026-11-27 y ultima actualizacion 2026-12-26.

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-26B-A4B-it`, una arquitectura MoE con 26B parametros totales y 4B activos por token segun el identificador. La model card de esta conversion no documenta el numero de capas, cabezas, expertos por capa, dimension de atencion ni si se emplea atencion lineal o ventana deslizante; tampoco detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el ajuste instruct.

En cuanto a la cuantizacion, Xylolabs convierte los pesos originales a MLX y los cuantiza a 8 bits. La evaluacion de calidad se realiza comparando contra el GGUF BF16 de llama.cpp sobre texto con plantilla de chat, reportando divergencia KL y acuerdo top-1. La variante de 8 bits obtiene KL 0,005099 y top-1 del 97,60 % con 26,81 GB, mientras que la variante de 4 bits del mismo autor obtiene KL 0,076783 y top-1 del 90,142 % con 14,47 GB. Es decir, la reduccion a 8 bits introduce una perturbacion medida muy baja en la distribucion de salida.

## Capacidades

- Generacion de texto conversacional en un solo turno y en multi-turno, con la plantilla de chat del modelo instruct.
- Razonamiento y respuesta a preguntas derivados del modelo base `-it` de Google; el alcance concreto de razonamiento no esta documentado en esta card.
- Capacidad de codigo y matematicas heredada del modelo base; no se publican resultados especificos en la informacion disponible.
- No se documenta soporte de vision ni audio: la card indica explicitamente que son pesos "text-only" de un modelo cuyo identificador (`gemma-4-26B-A4B-it`) y pipeline (`text-generation`) apuntan a texto.
- No se documenta tool calling, function calling ni uso como agente en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la card no lista idiomas ni evaluaciones por idioma.
- Ejecucion mediante `mlx-lm` en Apple Silicon, con instrucciones de arranque rapido en dos comandos.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con una ventana de 32K tokens ejecutandose integramente en memoria unificada, sin enviar datos a la nube.
- Prototipado de aplicaciones off-line: desarrolladores que trabajen en entornos sin conectividad o con requisitos de privacidad estrictos pueden usar `mlx_lm.generate` para validar prompts y plantillas de chat antes de llevar el modelo a produccion.
- Investigacion sobre cuantizacion: la card publica metricas KL y top-1 frente a BF16, por lo que sirve como referencia reproducible para estudiar el impacto de 8 bits frente a 4 bits en un MoE de 26B.
- Evaluacion de calidad de asistentes en castellano y otros idiomas: con contexto de 32K puede procesarse documentacion larga y medir respuestas, aunque no hay evaluaciones multilingues publicadas que lo respalden.
- Generacion de texto en pipelines de procesamiento por lotes en equipos Apple: usando la libreria `mlx-lm` se pueden encadenar llamadas a `mlx_lm.generate` sobre conjuntos de prompts con un modelo de un solo archivo de pesos local.
- Comparacion de formatos de despliegue: el mismo checkpoint base existe en formatos alternativos (MLX 4-bit del propio autor, GGUF BF16 de referencia), lo que permite construir una matriz de comparacion de rendimiento y fidelidad en un mismo banco de pruebas.
- Docencia y formacion: al ocupar 26,8 GB y requerir `pip install mlx-lm==0.32.2`, es un caso practico para explicar cuantizacion de 8 bits y ejecucion local en un aula con equipos Apple.

## Benchmarks y rendimiento

La unica evaluacion publicada en la informacion disponible es la fidelidad de la cuantizacion frente al GGUF BF16 de llama.cpp sobre texto con plantilla de chat:

| Modelo | Tamano | KL | Top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 26,81 GB | 0,005099 | 97,60 % |
| Xylolabs MLX 4-bit | 14,467865 GB | 0,076783 | 90,142 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 26,8 GB; la model card recomienda Apple Silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K. No se dan cifras para configuraciones menores.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (SoC M-series con memoria unificada). No se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no hay indicacion de ello; el requisito minimo explicitado en la card es memoria unificada de 128 GB en Apple Silicon.
- Opciones de despliegue: `mlx-lm` 0.32.2 (comando `mlx_lm.generate`). El formato safetensors MLX no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponibles; la card no publica tokens por segundo ni tiempos por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | 26B totales / 4B activos (no verificado) | 32K | KL 0,005099; top-1 97,60 % vs BF16 GGUF | Apache 2.0 | Hugging Face, libreria mlx |
| Xylolabs MLX 4-bit | 26B totales / 4B activos (no verificado) | no disponible | KL 0,076783; top-1 90,142 % | Apache 2.0 | Hugging Face, libreria mlx |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (no verificado) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun este repo) | Hugging Face |

No se dispone de datos suficientes para comparar con otros modelos MoE de tamano similar (por ejemplo alternativas de otros laboratorios), ya que la informacion proporcionada no incluye sus especificaciones ni resultados.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos conocidos especificos en la informacion disponible; al tratarse de un modelo derivado de un modelo de Google, hereda los sesgos del base, que no se detallan.
- Alucinacion: no hay evaluaciones publicadas de tasas de alucinacion en la informacion disponible.
- Contexto e idiomas: la ventana declarada es de 32K en la tabla de hardware; no se listan idiomas soportados ni evaluaciones por idioma, por lo que el rendimiento fuera del ingles no esta verificado.
- Licencia: Apache 2.0 copiada en `LICENSE`. Al ser una cuantizacion derivada, conviene revisar el archivo `NOTICE` del repositorio para conocer las condiciones de atribucion y redistribucion.
- Compatibilidad de formato: los pesos estan en formato MLX y requieren `mlx-lm` 0.32.2 o compatible; no se garantiza su uso con otros motores de inferencia.
- Recuento de parametros: el aviso de la informacion de Hugging Face indica que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el. Las cifras de 26B y 4B proceden del identificador del modelo base y deben tratarse como orientativas.
- Hardware: el modelo no esta pensado para ejecutarse en GPU de consumo convencionales segun la documentacion; el requisito minimo indicado es memoria unificada de 128 GB.
- Produccion: no hay datos publicados de latencia, throughput, estabilidad en cargas concurrentes ni comportamiento en contextos cercanos a los 32K tokens.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante MLX 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-8bit/
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (herramientas de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
