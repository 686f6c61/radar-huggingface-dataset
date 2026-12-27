# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-MLX-4bit` es una cuantizacion en 4 bits y formato MLX de `google/gemma-4-26B-A4B`, el modelo de arquitectura Mixture-of-Experts (MoE) de tamano medio de la familia Gemma 4 desarrollada por Google DeepMind. Xylolabs convierte los pesos originales (BF16, formato Transformers) a MLX y los cuantiza para su ejecucion con `mlx-lm` en hardware Apple Silicon, ocupando 14,468 GB frente a los 26,811 GB de la variante de 8 bits.

El modelo base es un MoE con 26B parametros totales y 4B activos por token (de ahi el sufijo A4B), ventana de contexto de hasta 256K tokens y soporte multilingue en mas de 140 idiomas. En esta variante, sin embargo, los pesos son solo de texto: las capacidades multimodales de imagen, video y audio del modelo original de Google no estan incluidas en el paquete MLX.

Su relevancia para desarrolladores esta en que permite ejecutar un modelo MoE de 26B parametros en portatiles y estaciones de trabajo con Apple Silicon usando unicamente 4 bits, con una divergencia KL media de 0,0297 y un 92,5% de acuerdo top-1 respecto a los pesos BF16 de referencia, segun las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) heredada del modelo base; atencion hibrida con ventana deslizante local intercalada con atencion global |
| Parametros totales | 26B (segun el nombre del modelo base; recuento de parametros sin verificar) |
| Parametros activos | 4B (segun el nombre del modelo base; recuento sin verificar) |
| Longitud de contexto | Hasta 256K tokens (segun la model card del modelo base) |
| Tipos de cuantizacion | 4-bit; el autor ofrece tambien una version 8-bit |
| Idiomas soportados | Mas de 140 idiomas (modelo base); no disponible especificamente para esta cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |
| Tamano del repo | 14,5 GB |
| Libreria | mlx-lm (probado con la version 0.32.2) |
| Descargas / likes | 528 descargas, 0 likes |

## Arquitectura y entrenamiento

La variante cuantizada conserva la arquitectura del modelo base `google/gemma-4-26B-A4B`: un transformer de mezcla de expertos con atencion hibrida que intercala capas de atencion local con ventana deslizante y capas de atencion global, garantizando que la ultima capa sea siempre global. Este diseno busca reducir el coste de memoria y el tiempo de procesamiento sin perder la capacidad de atender a contextos largos de hasta 256K tokens. Xylolabs no ha publicado detalles sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF o DPO), y la informacion disponible no los cubre.

La innovacion tecnica de esta publicacion concreta es el pipeline de cuantizacion de pesos directamente a formato MLX con precision de 4 bits. El autor publica una evaluacion comparativa frente a los pesos BF16 originales ejecutados con Transformers, reportando una divergencia KL media de 0,029706 en tres conjuntos (WikiText-2, chat crudo y texto reservado), un 92,52% de acuerdo top-1 y un resultado de 6/7 en el test de respuesta. La version 8-bit del mismo autor reduce la KL media a 0,004206 y eleva el acuerdo top-1 al 97,24%, lo que da al usuario un punto de control claro del compromiso entre tamano y fidelidad. Los pesos de 4 bits se reemplazaron el 2 de diciembre de 2026.

## Capacidades

- Generacion de texto autoregresiva, razonamiento y programacion (capacidades heredadas del modelo base).
- Modos de pensamiento configurable ("thinking modes"), segun la model card de Gemma 4.
- Soporte nativo de function calling y de agentes, orientado a razonamiento en multiples pasos.
- Soporte nativo de rol `system` para conversaciones estructuradas.
- Capacidades multilingues en mas de 140 idiomas.
- **Sin multimodalidad**: la model card indica explicitamente que son pesos de solo texto, por lo que no hay vision, audio ni video aunque el modelo base si los soporte (imagen en todos los modelos, video, y audio en E2B, E4B y 12B).
- Compatible con `mlx-lm` y con el flujo de generacion por linea de comandos `mlx_lm.generate`.

## Casos de uso

- **Asistencia de programacion en local**: la model card orienta esta ficha a flujos con agentes de codigo, y el prompt recomendado inicia directamente una sesion de agente sobre el modelo. Con 4B parametros activos y soporte nativo de function calling, es adecuado para autocompletar y refactorizar en un entorno de desarrollo en Mac sin salida a la nube.
- **Ejecucion de agentes autonomos en Apple Silicon**: el modelo soporta razonamiento de varios pasos y tool calling, lo que permite orquestar herramientas (ejecucion de shell, lectura de ficheros, llamadas a APIs) desde un Mac con 14,5 GB de pesos en disco o memoria unificada.
- **Analisis de documentos largos en local**: la ventana de 256K tokens del modelo base permite resumir, extraer entidades o responder preguntas sobre contratos, informes o repositorios completos sin recortar el contexto, manteniendo los datos dentro del equipo del usuario.
- **Generacion de codigo en pipelines de desarrollo**: integrar el modelo en un servicio local via `mlx-lm` para tareas de generacion de tests, explicacion de diff o revision de codigo, con coste de hardware limitado al Mac del desarrollador.
- **Chat multilingue de proposito general**: con soporte de mas de 140 idiomas y rol `system` nativo, permite construir asistentes para atencion interna o soporte con personas no angloparlantes sin depender de APIs externas.
- **Servicio de inferencia en portatil para prototipado**: el tamano de 14,5 GB cabe en discos de portatiles Apple Silicon actuales y permite prototipar aplicaciones con un MoE de nivel frontera antes de migrar a despliegues en servidor.
- **Investigacion sobre cuantizacion**: los datos de KL y acuerdo top-1 publicados por el autor frente a BF16 convierten este modelo en un punto de referencia util para validar pipelines de cuantizacion MLX en investigacion aplicada.

## Benchmarks y rendimiento

El autor publica una evaluacion de fidelidad frente a los pesos BF16 del modelo base ejecutados en Transformers, mediante divergencia KL y porcentaje de acuerdo top-1 en tres conjuntos. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros).

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat crudo KL | Top-1 | Texto reservado KL | Top-1 | Media KL | Media top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 14,468 GB | 0,030878 | 92,902% | 0,026823 | 92,961% | 0,031417 | 91,686% | 0,029706 | 92,516% | 6/7 |
| Xylolabs MLX 8-bit | 26,811 GB | 0,004689 | 97,373% | 0,004118 | 97,098% | 0,003810 | 97,255% | 0,004206 | 97,242% | 6/7 |

En terminos practicos, la cuantizacion 4-bit reduce el espacio ocupado a algo menos de la mitad respecto a la 8-bit, a costa de multiplicar por aproximadamente 7 la divergencia KL media (0,0297 frente a 0,0042) y perder unos 4,7 puntos porcentuales de acuerdo top-1.

## Requisitos de hardware

- **Memoria**: el repositorio ocupa 14,5 GB en disco; la inferencia en Apple Silicon con memoria unificada requiere espacio libre comparable al modelo mas la cache KV, que no se detalla en la informacion disponible.
- **Hardware objetivo**: `mlx-lm` esta disenado para Apple Silicon (chips de la serie M). No hay datos de rendimiento para GPUs NVIDIA, AMD o CPU en la informacion proporcionada.
- **Cabe en consumo**: si, en Macs con memoria unificada de 24 GB o superior se puede cargar el modelo completo mas el overhead del runtime; en configuraciones de 16 GB el margen es muy estrecho y no hay datos publicados al respecto.
- **Opciones de despliegue**: `mlx-lm` es el runtime indicado por el autor, con instrucciones para la version 0.32.2. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor no publica medidas de tokens por segundo ni de latencia.
- **Caveat de compatibilidad**: al ser pesos MLX con cuantizacion 4-bit, no se pueden cargar directamente con Transformers ni con runtimes GGUF.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Multimodal | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-MLX-4bit | 26B / 4B (sin verificar) | Hasta 256K | No (solo texto) | Apache 2.0 | MLX 4-bit, safetensors | 14,468 GB; media KL 0,0297 vs BF16 |
| Xylolabs gemma-4-26B-A4B-MLX-8bit | 26B / 4B (sin verificar) | Hasta 256K | No (solo texto) | Apache 2.0 | MLX 8-bit, safetensors | 26,811 GB; media KL 0,0042 vs BF16 |
| google/gemma-4-26B-A4B | 26B / 4B (sin verificar) | Hasta 256K | Si (texto e imagen) | Apache 2.0 | BF16, Transformers | Referencia de fidelidad; requiere mas memoria |

No se dispone de datos comparativos frente a modelos de otros desarrolladores en la informacion proporcionada, ni de resultados de benchmarks academicos que permitan una comparacion de calidad.

## Limitaciones y advertencias

- **Perdida de fidelidad por cuantizacion**: la version 4-bit presenta una divergencia KL media de 0,0297 y un 92,5% de acuerdo top-1 frente a BF16; el 7,5% restante de tokens predichos de forma diferente puede afectar a tareas sensibles a la exactitud, como extraccion estructurada o codigo de baja tolerancia a errores.
- **Recuento de parametros sin verificar**: la plataforma advierte de que el numero de parametros no esta verificado, por lo que no deben inferirse tamanos de pesos o de memoria a partir de esta cifra; los 14,468 GB indicados por el autor son la referencia fiable.
- **Sin multimodalidad**: a pesar de que el modelo base Gemma 4 es multimodal, estos pesos son solo de texto y no procesaran imagenes, video ni audio.
- **Solo Apple Silicon**: los pesos MLX no son utilizables de forma directa en GPUs NVIDIA, en CPU ni en runtimes GGUF (llama.cpp, Ollama), lo que limita el despliegue a macOS.
- **Riesgo de alucinacion**: no se ha publicado informacion especifica sobre tasas de alucinacion del modelo base ni de esta cuantizacion; debe tratarse como un modelo de proposito general sin garantias factuales.
- **Sesgos**: no se dispone de informacion sobre sesgos evaluados para esta publicacion ni para el modelo base.
- **Traza de gobernanza**: el autor indica que unico ha convertido y cuantizado los pesos y remite al `NOTICE`; no se detalles sobre auditoria del paquete resultante.
- **Actualizacion de pesos**: el 2 de diciembre de 2026 se reemplazaron los pesos 4-bit, por lo que cualquier evaluacion previa a esa fecha puede no corresponder al artefacto actual.
- **Licencia**: Apache 2.0 para esta cuantizacion segun la model card y el tag de licencia; debe revisarse el archivo `LICENSE` y el `NOTICE` incluidos en el repositorio antes de uso comercial.

## Enlaces

- [Xylolabs/gemma-4-26B-A4B-MLX-4bit en Hugging Face](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit)
- [Xylolabs/gemma-4-26B-A4B-MLX-8bit en Hugging Face](https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit)
- [Modelo base: google/gemma-4-26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B)
- [Revision del modelo base citada en la model card](https://huggingface.co/google/gemma-4-26B-A4B/blob/24548b62aa021d562695c04aaf7758a1ea47990b/README.md)
- [Run guide de Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-mlx-4bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio de assets y utilidades de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [Informe tecnico de Gemma 4 (arXiv:2607.02770)](https://arxiv.org/abs/2607.02770)
- [Coleccion Gemma 4 en Hugging Face](https://huggingface.co/collections/google/gemma-4)
- [GitHub de Gemma](https://github.com/google-gemma)
- [Blog de lanzamiento de Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
- [Documentacion de Gemma 4](https://ai.google.dev/gemma/docs/core)
- [Licencia de Gemma 4](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Pagina de Gemma en Google DeepMind](https://deepmind.google/models/gemma/)
