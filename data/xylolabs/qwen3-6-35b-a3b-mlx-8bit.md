# Xylolabs/Qwen3.6-35B-A3B-MLX-8bit

## Resumen

Xylolabs/Qwen3.6-35B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs para su uso en entornos Apple Silicon mediante `mlx-lm` y `oMLX`. Se trata de una conversion de pesos (no de un modelo entrenado desde cero) que preserva la arquitectura MoE del modelo base y anade un drafter MTP de 8 bits para decodificacion especulativa.

El paquete incluye pesos en `safetensors` compatibles con la libreria MLX, un archivo `model-mtp.safetensors` de 905 MB con 44 tensores `language_model.mtp.*` para decodificacion especulativa en `oMLX >= 0.8.6rc1`, y una licencia Apache 2.0 heredada del modelo base. El repo ocupa 37,8 GB, coherente con una cuantizacion de 8 bits de un modelo MoE de 35 mil millones de parametros totales.

Su relevancia practica radica en que permite ejecutar un modelo MoE de 35B en Macs con memoria unificada de gama alta, con una divergencia KL media frente a BF16 de 0,004650 en WikiText-2 y un 97,48 % de acuerdo top-1, lo que lo situa muy cerca de la precision del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen3_5_moe`), transformer con mezcla de expertos |
| Parametros totales | 35B (segun el nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `model-mtp.safetensors` de 905 MB |
| Tamano del repo | 37,8 GB |
| Libreria | mlx (`mlx-lm==0.32.2`, `oMLX >= 0.8.6rc1`) |
| Pipeline declarado | image-text-to-text (aunque la model card indica pesos text-only) |
| Modelo base | Qwen/Qwen3.6-35B-A3B |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.6-35B-A3B, un transformer de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, segun la nomenclatura del propio modelo. Xylolabs no ha entrenado el modelo: ha convertido los pesos originales a formato MLX y los ha cuantizado a 8 bits, anadiendo un drafter MTP (multi-token prediction) de 8 bits para decodificacion especulativa, que acelera la generacion al proponer varios tokens por paso y validarlos contra el modelo principal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO, ya que la model card de esta cuantizacion no los detalla. La unica innovacion tecnica documentada en esta ficha es la decodificacion especulativa MTP y el modo de razonamiento activado por defecto (etiquetas think), que puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.

## Capacidades

- Generacion de texto conversacional en un solo turno o multiturno, con modo de razonamiento activado por defecto (etiquetas think) y opcion de respuesta directa.
- Razonamiento multi-paso mediante el modo thinking, adecuado para tareas que requieren planificacion intermedia.
- Decodificacion especulativa MTP en `oMLX >= 0.8.6rc1` mediante `mtp_enabled = true`.
- Ejecucion local en Apple Silicon mediante `mlx-lm` y `oMLX`.
- El pipeline declarado es `image-text-to-text`, aunque la model card describe los pesos como text-only; no hay confirmacion de capacidades de vision en esta cuantizacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede atender conversaciones multiturno con `mlx_lm.chat` o `oMLX serve`, aprovechando la cuantizacion de 8 bits para caber en memoria unificada de equipos Apple Silicon de gama alta sin depender de la nube.
- Razonamiento asistido con modo thinking: para tareas de analisis, planificacion o resolucion de problemas donde interesa que el modelo razone antes de responder, se deja el modo thinking activado por defecto; para respuestas rapidas se desactiva con la opcion de chat template.
- Generacion de codigo y explicaciones tecnicas en local: al ser un MoE de 35B con unos 3B activos, ofrece calidad de modelo grande con coste de computo por token reducido, adecuado para autocompletado y explicacion de fragmentos en un IDE local.
- Servidor de inferencia personal con `oMLX serve`: el drafter MTP de 8 bits permite acelerar la generacion en produccion local mediante decodificacion especulativa, util para prototipos o demos sin GPU dedicada.
- Evaluacion de cuantizaciones: investigadores que comparan precision frente a tamano pueden usar esta variante de 8 bits junto a las de 3, 4 y 6 bits del mismo autor, con metricas KL y acuerdo top-1 publicadas frente a BF16.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache 2.0, es apto para procesar texto sensible sin enviar datos a servicios externos.
- Integracion en pipelines de investigacion sobre modelos MoE: la arquitectura de mezcla de expertos y el drafter MTP lo hacen util para estudiar tecnicas de decodificacion especulativa y eficiencia en inferencia.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (divergencia KL media, menor es mejor, y acuerdo top-1) en WikiText-2, chat y texto reservado, ademas de una comprobacion de 7 preguntas:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | 7 preguntas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,73 GB | 0,004650 | 97,48 % | 0,005061 | 98,30 % | 0,006632 | 97,31 % | 6/7 (BF16: 7/7) |
| Xylolabs MLX 6-bit | 29,700 GB | 0,005390 | 97,17 % | 0,005816 | 98,02 % | 0,008581 | 96,85 % | 6/7 |
| Xylolabs MLX 4-bit | 21,627 GB | 0,018223 | 94,534 % | 0,019602 | 96,069 % | 0,033360 | 94,157 % | 6/7 |
| Xylolabs MLX 3-bit | 17,435 GB | 0,049861 | 90,91 % | 0,049752 | 93,47 % | 0,094646 | 90,19 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 37,8 GB en 8 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas margen para el contexto y el drafter MTP (905 MB adicionales). En la practica, equipos con 48 GB o 64 GB de memoria unificada son el objetivo razonable.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (Mac Studio o MacBook Pro de gama alta con 48 GB o mas). No esta disenado para GPU NVIDIA, ya que el formato es MLX y la libreria `mlx-lm` es especifica de Apple Silicon.
- Cabe en GPU de consumo: solo en equipos Apple Silicon de gama alta; no en GPUs NVIDIA de consumo con 24 GB, dado el tamano del repo.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` (`omlx serve`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede reducir la latencia, pero no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-8bit | 35B totales, ~3B activos | no disponible | 8 bits | Apache 2.0 | MLX safetensors | KL 0,004650 en WikiText-2; 97,48 % top-1 |
| Xylolabs/Qwen3.6-35B-A3B-MLX-6bit | 35B totales, ~3B activos | no disponible | 6 bits | Apache 2.0 | MLX safetensors | KL 0,005390; 97,17 % top-1 |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales, ~3B activos | no disponible | 4 bits | Apache 2.0 | MLX safetensors | KL 0,018223; 94,534 % top-1 |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | safetensors | Referencia (7/7 en la comprobacion de 7 preguntas) |

Las alternativas mas directas son las otras cuantizaciones del mismo autor y el modelo base BF16. La variante de 8 bits es la mas fiel al original, con una penalizacion de precision muy pequena frente a BF16 y un coste de memoria de 37,73 GB, mientras que la de 4 bits reduce el tamano a 21,63 GB a cambio de un aumento de la divergencia KL de aproximadamente 4x.

## Limitaciones y advertencias

- El pipeline declarado es `image-text-to-text`, pero la model card describe los pesos como text-only; conviene verificar si realmente hay soporte de vision antes de usarlo en tareas multimodales.
- La longitud de contexto no esta documentada en la informacion disponible; hay que consultar la ficha del modelo base Qwen/Qwen3.6-35B-A3B para planificar aplicaciones con contexto largo.
- Los idiomas soportados no estan declarados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion propio de los modelos generativos; el modo thinking activado por defecto anade latencia y tokens de razonamiento que conviene desactivar en tareas simples.
- El recuento de parametros no esta verificado en la ficha de Hugging Face; el tamano de 35B y los 3B activos provienen del nombre del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que solo ha convertido y cuantizado los pesos; revisar `NOTICE` y la licencia del modelo base para obligaciones de atribucion.
- Dependencia de Apple Silicon: el formato MLX no es portable a GPU NVIDIA ni a entornos Linux con CUDA sin reconversion.
- La variante de 8 bits ocupa 37,8 GB, lo que excluye equipos con menos de 48 GB de memoria unificada si se quiere margen para contexto y drafter.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-4bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-6bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.6-35b-a3b-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
