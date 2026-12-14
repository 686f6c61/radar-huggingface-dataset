# Xylolabs/gemma-4-26B-A4B-it-MLX-8bit

## Resumen

Gemma-4-26B-A4B-it MLX 8-bit es una cuantizacion en 8 bits del modelo google/gemma-4-26B-A4B-it, publicada por Xylolabs para su uso con la libreria MLX de Apple en hardware Apple Silicon. El nombre del repositorio indica una arquitectura de mezcla de expertos (MoE) con 26B parametros totales y 4B parametros activos por token, aunque el recuento de parametros no esta verificado por la plataforma. La conversion se ha realizado con la herramienta tensix-bfp-gptq del propio autor y prescinde de la torre de vision del modelo original, por lo que el resultado es un modelo exclusivamente de texto.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de la familia Gemma 4 de gran tamano en equipos Mac con memoria unificada abundante, manteniendo una fidelidad alta respecto al modelo de referencia en BF16. Segun los datos del autor, la cuantizacion 8-bit alcanza un 97,60% de coincidencia top-1 y una divergencia KL de 0,005099 frente al GGUF BF16 de llama.cpp, lo que la situa muy cerca de la precision original.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para generacion de texto y conversacion. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks estandar en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun nomenclatura del modelo base; detalles internos no disponibles |
| Parametros totales | 26B (segun nombre del repositorio; recuento sin verificar) |
| Parametros activos | 4B (segun nombre del repositorio; sin verificar) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit (esta version); existe variante 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, del que no se proporcionan en la informacion disponible detalles sobre composicion del dataset, numero de tokens de entrenamiento ni proceso de alineacion (RLHF/DPO). La nomenclatura "A4B" sugiere una arquitectura de mezcla de expertos con aproximadamente 4B parametros activos por token sobre un total de 26B, patron habitual en modelos MoE eficientes en inferencia.

La aportacion de Xylolabs consiste en la conversion de los pesos a formato MLX y su cuantizacion a 8 bits mediante su herramienta tensix-bfp-gptq, eliminando la torre de vision. El autor reporta metricas de fidelidad frente al GGUF BF16 de llama.cpp sobre texto con plantilla de chat: divergencia KL de 0,005099 y coincidencia top-1 del 97,60%. La variante 4-bit del mismo autor presenta KL de 0,076783 y top-1 del 90,142%, lo que evidencia el salto de calidad de la version 8-bit.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es una pregunta de cultura general).
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque plausibles en un modelo de esta familia; no se aportan datos.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision: no soportada en esta version, ya que el autor elimino la torre de vision.
- Modo thinking: no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos Apple Silicon con 128 GB o mas de memoria unificada, sin depender de servicios en la nube.
- Procesamiento de documentos largos: con 32K de contexto es adecuado para resumir o extraer informacion de contratos, informes o transcripciones extensas en local.
- Generacion de codigo en flujos de desarrollo: puede integrarse en tareas de autocompletado o explicacion de codigo dentro de entornos MLX, aunque la ausencia de datos sobre tool calling limita su uso en pipelines agenticos complejos.
- Prototipado e investigacion: sirve para experimentar con modelos MoE de gran tamano en hardware de consumo Apple sin necesidad de GPUs dedicadas.
- Analisis de texto y clasificacion: su contexto largo y fidelidad alta frente a BF16 lo hacen util para tareas de etiquetado, moderacion o extraccion de entidades sobre lotes de documentos.
- Evaluacion comparativa de cuantizaciones: al existir versiones 4-bit y 8-bit del mismo autor con metricas publicadas, es un banco de pruebas para estudiar el impacto de la cuantizacion en calidad.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit | MLX 4-bit | Referencia BF16 (llama.cpp) |
|---|---|---|---|
| Tamano | 26,81 GB | 14,47 GB | no disponible |
| Divergencia KL | 0,005099 | 0,076783 | 0 (referencia) |
| Coincidencia top-1 | 97,60% | 90,142% | 100% (referencia) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica 128 GB, 256 GB o 512 GB de memoria unificada en Apple Silicon para ejecutar esta version con contexto de 32K.
- GPU: exclusivamente Apple Silicon (M-series); no es compatible con CUDA ni con GPUs NVIDIA.
- GPU de consumo: si cabe en equipos Mac con memoria unificada suficiente; no aplica a RTX 4090 ni similares por incompatibilidad de framework.
- Despliegue: mlx-lm version 0.32.2 o superior, mediante el comando `mlx_lm.generate`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B totales / 4B activos (sin verificar) | 32K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B totales / 4B activos (sin verificar) | 32K | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (sin verificar) | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en benchmarks estandar para establecer comparaciones cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de vision ha sido eliminada, por lo que no procesa imagenes.
- Exclusivo para Apple Silicon y la libreria MLX; no es desplegable en infraestructura NVIDIA ni en frameworks habituales de servidor.
- El recuento de parametros del repositorio no esta verificado por la plataforma; no deben inferirse tamanos de pesos ni requisitos de VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base en la informacion disponible.
- No se especifican los idiomas soportados, lo que dificulta planificar su uso en produccion multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por las condiciones de la conversion.
- La fidelidad del 97,60% top-1 implica que aproximadamente 1 de cada 40 tokens puede diferir del modelo original, algo relevante en tareas de alta precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit/blob/main/BENCHMARKS.md
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
