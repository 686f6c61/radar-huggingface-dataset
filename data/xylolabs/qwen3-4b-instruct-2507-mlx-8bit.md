# Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-4B-Instruct-2507, empaquetada en formato MLX para su ejecucion nativa en Apple Silicon a traves de la libreria `mlx-lm`. El modelo base pertenece a la familia Qwen3 de Alibaba, en su variante Instruct de julio de 2025, orientada a generacion de texto y conversacion con un tamano de 4 000 millones de parametros.

La relevancia de esta publicacion radica en que ofrece una version cuantizada a 8 bits con una degradacion minima respecto al modelo original en BF16: la model card reporta una divergencia KL de 0,000614 en WikiText-2 y un 98,63 % de acuerdo top-1, lo que la convierte en una opcion practica para desplegar el modelo en equipos con memoria unificada de Apple sin renunciar apenas a calidad. El repositorio ocupa 4,3 GB y se distribuye bajo licencia Apache 2.0.

El modelo esta pensado para desarrolladores que quieren ejecutar inferencia local en macOS con MLX, aprovechando la aceleracion de Apple Silicon, con una ventana de contexto de 32 000 tokens segun la tabla de recomendacion de hardware de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, no disponible el detalle de capas y atencion en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (existen variantes 3-bit, 4-bit y 6-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 8 bits de Qwen/Qwen3-4B-Instruct-2507, realizada por Xylolabs. La model card no detalla el metodo exacto de cuantizacion (por ejemplo, si es GPTQ, AWQ o una cuantizacion propia), aunque el repositorio del autor hace referencia a un proyecto denominado `tensix-bfp-gptq`. Los pesos se distribuyen en formato MLX, compatible con `mlx-lm`, y la cuantizacion se aplica sobre los pesos en BF16 del modelo original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO, ya que la model card de esta cuantizacion no incluye esos datos y no se ha proporcionado la ficha del modelo base. La innovacion tecnica destacable de esta publicacion es la evaluacion sistematica de la degradacion por cuantizacion: el autor publica metricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en tres conjuntos (WikiText-2, Chat y Held-out) para cada nivel de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y matematicas: capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (no se detallan en la informacion proporcionada).
- Generacion de codigo: capacidad esperable en la familia Qwen3, aunque no se documenta explicitamente en esta ficha.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta cumplimentado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en macOS: ejecutar el modelo con `mlx-lm` en un Mac con Apple Silicon y memoria unificada, aprovechando la aceleracion nativa de MLX. La cuantizacion a 8 bits reduce el peso a 4,3 GB, lo que permite cargarlo en equipos con 16 GB o mas de memoria unificada.
- Asistentes conversacionales de escritorio: integrar el modelo en aplicaciones de chat locales para macOS, con una ventana de contexto de 32K tokens que permite mantener conversaciones largas sin perder el hilo.
- Prototipado rapido de aplicaciones de texto: usar el modelo como backend de generacion en entornos de desarrollo sobre Apple Silicon, con una degradacion minima respecto al BF16 (98,63 % de acuerdo top-1 en WikiText-2).
- Procesamiento de documentos largos: gracias a los 32K tokens de contexto, el modelo puede resumir o extraer informacion de documentos extensos en local, sin enviar datos a servicios en la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de KL y top-1 para 3, 4, 6 y 8 bits, lo que permite a investigadores elegir el compromiso entre tamano y calidad segun su hardware.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con MLX, el modelo es adecuado para aplicaciones donde los datos no pueden salir del dispositivo, como analisis de texto confidencial o generacion de borradores internos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a la referencia BF16 (divergencia KL y acuerdo top-1) para distintas cuantizaciones del mismo modelo:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,27 GB | 0,000614 | 98,63 % | 0,000708 | 98,69 % | 0,000567 | 98,96 % |
| Xylolabs MLX 6-bit | 3,366 GB | 0,002537 | 97,09 % | 0,002420 | 97,57 % | 0,002365 | 97,41 % |
| Xylolabs MLX 4-bit | 2,318 GB | 0,061853 | 87,951 % | 0,051801 | 88,941 % | 0,055271 | 88,922 % |
| Xylolabs MLX 3-bit | 2,039 GB | 0,115213 | 85,83 % | 0,116386 | 85,57 % | 0,104573 | 86,02 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la fidelidad de la cuantizacion respecto al modelo BF16, no el rendimiento absoluto del modelo.

## Requisitos de hardware

- VRAM/memoria estimada: 4,3 GB para los pesos en 8 bits; el consumo total dependera del contexto y de la implementacion de MLX.
- GPU recomendadas: Apple Silicon con memoria unificada. La model card recomienda esta variante de 8 bits para equipos con 128 GB, 256 GB y 512 GB de memoria unificada, con contexto de 32K.
- Compatibilidad con GPU consumer: disenado para Apple Silicon (MLX); no se indica compatibilidad con GPU NVIDIA o AMD en la informacion proporcionada.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada en la model card) sobre MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit | 4B (sin verificar) | 32K | MLX safetensors, 8-bit | Apache 2.0 | Cuantizacion 8-bit, 4,27 GB, 98,63 % top-1 en WikiText-2 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit | 4B (sin verificar) | no disponible | MLX safetensors, 6-bit | Apache 2.0 | 3,366 GB, 97,09 % top-1 |
| Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit | 4B (sin verificar) | no disponible | MLX safetensors, 4-bit | Apache 2.0 | 2,318 GB, 87,95 % top-1 |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base Qwen3, es previsible que presente los sesgos del dataset de entrenamiento original, pero no se documentan.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; como todo modelo de lenguaje de 4B, puede generar contenido plausible pero incorrecto.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32K tokens; no se especifican los idiomas soportados, por lo que el rendimiento multilingue no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; conviene revisar los archivos `LICENSE` y `NOTICE` del repositorio.
- Caveats para produccion: el formato MLX esta orientado a Apple Silicon, por lo que no es portable directamente a entornos con GPU NVIDIA; la cuantizacion a 8 bits introduce una degradacion pequena pero medible (KL de 0,000614 en WikiText-2); el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el.
- El repositorio tiene un numero bajo de descargas (283) y cero likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
