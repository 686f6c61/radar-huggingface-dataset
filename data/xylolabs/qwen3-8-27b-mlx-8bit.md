# Xylolabs/Qwen3.8-27B-MLX-8bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs en formato MLX (safetensors) para su uso con `mlx-lm` y `oMLX` en hardware Apple Silicon. El repositorio pesa 29,1 GB e incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 500 MB) para decodificacion especulativa. Su proposito es ofrecer una version de alta fidelidad respecto a los pesos BF16 del modelo base, con perdidas medidas muy bajas (KL de 0,000384 en WikiText-2 y 99,186 % de coincidencia top-1), pensada para entornos donde se prioriza la precision frente al ahorro de memoria.

El modelo base se etiqueta como `image-text-to-text`, aunque el autor describe estos pesos como "text-only MLX weights", es decir, la cuantizacion cubre la parte de lenguaje del modelo multimodal. La relevancia de esta version radica en que permite ejecutar un modelo de la familia Qwen3.5/3.8 de 27.000 millones de parametros en Macs con memoria unificada suficiente, usando un formato nativo de MLX y un ecosistema de cuantizacion propio de Xylolabs con comparativas detalladas frente a sus variantes de 6, 4 y 3 bits y a una referencia GGUF Q4_K_M.

La informacion publicada es limitada en cuanto a arquitectura interna, datos de entrenamiento, idiomas y benchmarks de capacidad; esta ficha recoge exclusivamente los datos verificables del repositorio y de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la model card; referencia de familia qwen3_5) |
| Parametros totales | 27B (segun el identificador del modelo base Qwen/Qwen3.8-27B; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el repositorio incluye tambien variantes 6-bit, 4-bit, 3-bit y la referencia GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | mlx safetensors (repositorio de 29,1 GB) |

## Arquitectura y entrenamiento

No se detalla en la model card la arquitectura interna del modelo base, ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si hubo RLHF o DPO. La etiqueta `qwen3_5` en los tags y el nombre del modelo base (`Qwen3.8-27B`) indican que pertenece a la familia Qwen, pero no se aportan datos concretos de capas, atencion o expertos. El pipeline declarado es `image-text-to-text`, aunque la descripcion del autor matiza que estos pesos son "text-only MLX weights" para `mlx-lm` y `oMLX`.

La innovacion destacable de esta publicacion es el proceso de cuantizacion y la inclusion de un drafter MTP (multi-token prediction) de 8 bits, `model-mtp.safetensors`, de 500 MB y 29 tensores `language_model.mtp.*`, que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. El modelo "piensa" por defecto y puede desactivarse el modo de razonamiento con `--chat-template-config '{"enable_thinking": false}'` en `mlx_lm.generate`. La cuantizacion se referencia contra los pesos BF16 del modelo base, con KL y coincidencia top-1 medidos sobre WikiText-2, chat y un conjunto held-out.

## Capacidades

- Generacion de texto y conversacion multirrol (`conversational`).
- Pipeline `image-text-to-text` declarado en los metadatos, si bien el autor restringe estos pesos a la parte de texto.
- Modo de razonamiento por defecto ("thinking"), desactivable mediante configuracion de plantilla de chat.
- Decodificacion especulativa mediante el drafter MTP incluido (en `oMLX >= 0.8.6rc1`).
- Compatible con `mlx-lm` (version 0.32.2 en el quickstart) y con `oMLX`.
- Capacidades de tool calling, agentes, math o codigo: no disponibles en la informacion publicada.
- Idiomas: no disponibles en la informacion publicada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se carga con `mlx_lm.generate --model Xylolabs/Qwen3.8-27B-MLX-8bit`, aprovechando la memoria unificada y el backend MLX para ejecutar un modelo de 27B en 8 bits (29,1 GB) sin dependencias de CUDA.
- Aplicaciones de chat interactivo: `mlx_lm.chat` ofrece una interfaz conversacional lista para usar; la fidelidad del 99,294 % top-1 en chat respecto a BF16 reduce el riesgo de degradacion en respuestas.
- Razonamiento con modo de pensamiento: por defecto el modelo activa etiquetas think; para tareas de analisis (resumen, explicacion tecnica, depuracion logica) se obtienen mejores resultados que desactivandolo.
- Generacion con decodificacion especulativa en `oMLX`: al activar `mtp_enabled = true` con el drafter MTP de 500 MB se reduce la latencia de generacion en produccion local, manteniendo 8 bits.
- Evaluacion y referencia de fidelidad: el 29,1 GB y las metricas KL/top-1 frente a BF16 (0,000384 / 99,186 % en WikiText-2) lo convierten en una referencia cuantizada para tareas sensibles a la precision.
- Comparativa de cuantizaciones: el autor publica una tabla con KL y top-1 frente a sus variantes de 6, 4 y 3 bits y a GGUF Q4_K_M, util para elegir entre fidelidad y tamaño en despliegues Apple.
- Integracion en agentes de codigo: el quickstart incluye un prompt para que un agente de programacion ejecute el modelo con `mlx-lm`, orientado a flujos de trabajo automatizados de desarrollo.

## Benchmarks y rendimiento

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % |
| Xylolabs MLX 6-bit | 22,356806 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % |
| Xylolabs GGUF Q4_K_M (ref.) | 16,564259 GB | 0,007451 | 96,123 % | 0,014151 | 96,510 % | 0,018714 | 95,804 % |
| Xylolabs MLX 4-bit | 15,633467 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % |
| Xylolabs MLX 3-bit | 13,901351 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores comparan fidelidad frente a los pesos BF16 del modelo base, no rendimiento de tareas.

## Requisitos de hardware

- VRAM/memoria estimada: 29,1 GB para los pesos en 8 bits, mas el drafter MTP de 500 MB si se usa decodificacion especulativa, mas overhead de contexto y runtime. El autor no indica cifras exactas de memoria total.
- Hardware: el formato MLX es especifico de Apple Silicon; el quickstart requiere `mlx-lm==0.32.2`. No se indica compatibilidad con GPU NVIDIA.
- Inferencia en consumer: no disponible; depende de que el Mac disponga de memoria unificada suficiente para ~30 GB de pesos mas contexto.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) y `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models`).
- Latencia y throughput: no disponibles en la informacion publicada.
- El drafter MTP requiere `mtp_enabled = true` en los ajustes del modelo en `oMLX`.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | Formato | Licencia | Fidelidad (WikiText-2 top-1) |
|---|---:|---:|---|---|---:|
| Xylolabs/Qwen3.8-27B-MLX-8bit (este) | 27B | 29,080 GB | MLX safetensors | Apache 2.0 | 99,186 % |
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B | 22,356806 GB | MLX safetensors | Apache 2.0 | 97,304 % |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B | 15,633467 GB | MLX safetensors | Apache 2.0 | 92,245 % |
| Xylolabs/Qwen3.8-27B-GGUF (Q4_K_M) | 27B | 16,564259 GB | GGUF | Apache 2.0 | 96,123 % |

La comparativa se limita a las variantes del mismo modelo publicadas por Xylolabs; no se dispone de datos comparativos frente a otras familias ni frente a otros formatos de terceros.

## Limitaciones y advertencias

- Licencia Apache 2.0, permisiva para uso comercial, con aviso `NOTICE` de conversion y cuantizacion a MLX; debe conservarse `LICENSE`.
- Arquitectura, datos de entrenamiento, contexto, idiomas y capacidad de tool calling no estan documentados en la informacion disponible; evaluar antes de produccion.
- El modelo declara `image-text-to-text` pero los pesos son text-only; no presuponer capacidades de vision.
- La cuantizacion introduce una perdida de fidelidad medible (KL 0,000384 en WikiText-2); aunque pequena, evaluar en tareas sensibles antes de desplegar.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion publicada.
- El formato MLX limita el despliegue a Apple Silicon; no es portable directamente a CUDA ni a servidores x86 convencionales.
- La decodificacion especulativa MTP solo esta soportada en `oMLX >= 0.8.6rc1` y requiere activar `mtp_enabled = true`.
- El recuento de parametros de 27B en el identificador esta marcado como no verificado; no inferir tamaños de pesos o VRAM a partir de el.
- El modo "thinking" esta activado por defecto y aumenta los tokens generados; desactivarlo con `--chat-template-config '{"enable_thinking": false}'` si no es necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3 bits: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/qwen3.8-27b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
