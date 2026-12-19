# OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit

## Resumen

OpenInline TypeScript FIM 1.5B MLX-4bit es una cuantización de 4 bits del modelo ajustado OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16, desarrollado por OpenInline sobre la base Qwen2.5-Coder-1.5B. Está especializado en generación de código TypeScript y TSX mediante relleno en el hueco (fill-in-the-middle, FIM): el modelo recibe el código anterior y posterior al cursor y genera la inserción intermedia. La cuantización emplea pesos afines de 4 bits en grupos de 64 y está pensada para inferencia local en Apple silicon con la librería MLX.

El modelo se distribuye como un único archivo `model.safetensors` de 868,6 MB (repo de 0,9 GB) y se integra en la extensión de VS Code OpenInline para autocompletado en línea sin servicios en la nube. La versión corresponde a v0.1.0 y deriva de un ajuste LoRA ya fusionado en el modelo base BF16. Su relevancia práctica radica en ofrecer autocompletado de código TypeScript de baja latencia y ejecución completamente local en equipos con memoria unificada de Apple, a costa de una pérdida de precisión frente a la versión de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (etiqueta `qwen2`), ajuste LoRA fusionado para FIM sobre Qwen2.5-Coder-1.5B |
| Parametros totales | 1,5B (según nombre del modelo; recuento de parámetros no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afín en grupos de 64 (MLX); existen variantes BF16, MLX-8bit, GGUF y LoRA |
| Idiomas soportados | No disponible en la metadata; orientado a código TypeScript y TSX |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 1 archivo de 868,6 MB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer denso de la familia Qwen2, y se ha ajustado mediante LoRA para la tarea de fill-in-the-middle en TypeScript y TSX usando el conjunto de datos OpenInline/OpenInline-FIM. El adaptador LoRA está fusionado en los pesos del modelo BF16, por lo que la cuantización MLX-4bit se aplica directamente sobre el modelo ajustado sin necesidad de cargar el adaptador por separado.

La cuantización es afín de 4 bits con grupos de 64, implementada con MLX para Apple silicon. La model card indica que el modelo se evaluó con 720 prompts por build a través de los filtros del editor OpenInline usando MLX con la misma precisión, midiendo inserciones visibles exactas y paradas correctas. En el panel de desarrollo de 2.256 casos TypeScript y TSX, la versión ajustada TypeScript v0.1.0 obtiene un OpenInline Quality Score (OQS) de 51,3 frente a 42,9 del Qwen2.5-Coder Base en la comparativa de 8 bits.

## Capacidades

- Generación de código TypeScript y TSX mediante fill-in-the-middle con marcadores `fim_prefix`, `fim_suffix` y `fim_middle`.
- Autocompletado en línea integrado en el editor OpenInline para VS Code, con selección del modelo por lenguaje (typescript y typescriptreact).
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Inferencia local en Apple silicon mediante `mlx-lm`, con generación en streaming.
- Decodificación determinista con `temp=0.0` para completados reproducibles.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Autocompletado en VS Code: el modelo se conecta al endpoint `/v1` de un servidor local oMLX con la plantilla `qwen` y sugiere inserciones en TypeScript y TSX al pulsar Tab, manteniendo el código en la máquina del desarrollador.
- Relleno de funciones incompletas: dado un prefijo y un sufijo de código, el modelo genera el cuerpo intermedio (por ejemplo, el retorno de una suma en una función `add`), útil para completar stubs o implementaciones parciales.
- Asistentes de código con privacidad: al ejecutarse localmente en Apple silicon no requiere servicio en la nube ni suscripción, lo que encaja en entornos con requisitos de confidencialidad del código fuente.
- Prototipado de extensiones de editor: los desarrolladores pueden integrar el modelo mediante `mlx-lm` y `huggingface-hub` en sus propios flujos de autocompletado con los marcadores FIM documentados.
- Evaluación de calidad de completado: el modelo sirve como referencia para medir inserciones exactas y paradas correctas con el conjunto de comprobaciones de OpenInline (720 prompts por build).
- Experimentación con cuantización: al existir variantes BF16, MLX-8bit, MLX-4bit y GGUF, permite comparar el impacto de la cuantización de 4 bits frente a 8 bits en la calidad de las inserciones.

## Benchmarks y rendimiento

La model card publica dos conjuntos de resultados. El primero es una comprobación de formato con 720 prompts por build usando MLX con precisión coincidente:

| Run | Natural /240 | Supported facts /160 | Intact /96 | Existing name /48 | Missing /80 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Base | 43 | 17 | 61 | 32 | 0 |
| MLX-4bit | 66 | 43 | 89 | 25 | 1 |

El segundo es la comparativa de desarrollo de 1.5B MLX 8-bit sobre 2.256 casos TypeScript y TSX, con OpenInline Quality Score (OQS) de 0 a 100 y OQS-250 que solo acredita decisiones completadas en 250 ms:

| Model | OQS | OQS-250 |
| --- | ---: | ---: |
| Qwen2.5-Coder Base | 42.9 | 42.9 |
| TypeScript v0.1.0 | 51.3 | 51.3 |

La model card indica que, en un panel fresco separado, la ganancia ponderada fue de 5,96 puntos (intervalo del 95 % de 2,32 a 10,01). No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 0,9 GB y el archivo de pesos 868,6 MB en 4 bits; la memoria real de inferencia no está publicada.
- Plataforma: MLX está diseñado para Apple silicon (memoria unificada); la model card menciona un Mac Studio para las pruebas de comparación.
- GPU recomendadas: no se especifican; el formato MLX no es directamente ejecutable en GPU NVIDIA.
- Ejecución en GPU de consumo: no disponible para MLX; existe una variante GGUF para otros entornos.
- Despliegue: `mlx-lm` con `huggingface-hub` para carga y streaming; servidor local oMLX 0.8.5 con OpenInline 0.11.0 para VS Code.
- Latencia y throughput: no se publican cifras de latencia; la métrica OQS-250 sugiere que las decisiones se completan dentro de 250 ms en el entorno de prueba, pero depende del dispositivo y del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline TypeScript FIM 1.5B MLX-4bit | 1,5B | No disponible | OQS 51,3 en 8-bit (comparativa de desarrollo) | Apache 2.0 | Hugging Face, MLX |
| OpenInline TypeScript FIM 1.5B MLX-8bit | 1,5B | No disponible | OQS 51,3 en la comparativa de 8-bit | Apache 2.0 | Hugging Face, MLX |
| Qwen2.5-Coder Base 1.5B | 1,5B | No disponible | OQS 42,9 en la comparativa de desarrollo | Apache 2.0 | Hugging Face |
| OpenInline TypeScript FIM 1.5B GGUF | 1,5B | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias

- La cuantización de 4 bits puede alterar completados individuales; la model card recomienda preferir 8 bits cuando la memoria lo permita.
- El modelo a veces devuelve un objeto en lugar de un literal cuando falta información o esta aparece después del cursor, y puede añadir texto extra antes de un identificador existente.
- En la comprobación de formato, la categoría "Existing name" baja de 32/48 en Base a 25/48 en MLX-4bit, y "Missing" solo acierta 1/80.
- El decodificador en streaming de MLX usado en las comprobaciones omitió en ocasiones un espacio inicial; conviene verificar la indentación con el runtime propio.
- El modelo está orientado a TypeScript y TSX; no hay datos de idiomas naturales soportados.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales del autor.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-BF16
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-LoRA
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-TypeScript-FIM-MLX-4bit/blob/main/SHA256SUMS
- Documentación: https://docs.openinline.dev/
- Proveedor oMLX: https://docs.openinline.dev/providers/omlx/
- Guía de inicio: https://docs.openinline.dev/getting-started/
- Configuración de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Especificación OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extensión VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
