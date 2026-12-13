# rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw

## Resumen

Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw es una conversión de cuantización en formato FITQ 1.0 del fine-tune japonés de Aikimi sobre la familia Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) con 35 000 millones de parámetros totales y aproximadamente 3 000 millones activos por token. Lo publica el usuario rariruluis y deriva de una cadena de transformaciones: el Qwen4-35B-A3B original de Qwen, la versión "abliterated" de huihui-ai (que elimina los mecanismos de rechazo del modelo), el ajuste fino japonés de Aikimi en GGUF y, finalmente, esta re-cuantización a 4.0 bits por peso del tronco transformer.

El modelo resuelve el problema de desplegar un MoE de 35B con requisitos de memoria reducidos manteniendo la fidelidad respecto al original. La innovación principal es el uso del formato FITQ, que separa los pesos del transformer (17,074 GiB en GPU) de una tabla Engram alojada en el host (19,372 GiB), lo que permite ejecutar el modelo con un consumo de VRAM notablemente inferior al de una carga BF16 completa. Está especializado en conversación en japonés e inglés y conserva la plantilla de chat, la tabla Engram y el bloque de predicción multi-token (MTP) del modelo fuente.

Es relevante para desarrolladores que necesitan un modelo conversacional japonés sin restricciones de contenido (abliterated) y con un perfil de memoria ajustado a GPUs de gama alta para consumo, siempre que su runtime soporte FITQ 1.0 y las búsquedas Engram en el host. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con bloque MTP y tabla Engram |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | ~3B (aproximado, segun nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 1.0: tronco a 4.0 bpw; expertos enrutados a 3, 3.5, 4, 5 o 6 bpw; embeddings/output head en int8row/plain8; MTP en packed4; tabla Engram en INT8 por filas |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ 1.0 (`model.fitq`, 39,58 GB en disco); no compatible con cargadores solo GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos por token, heredado de Qwen4-35B-A3B. Incluye un bloque de predicción multi-token (MTP) y una tabla Engram (lookup table) que se conserva del GGUF fuente y que en esta conversión se cuantiza a INT8 por filas. La cadena de entrenamiento es: Qwen4-35B-A3B base → versión abliterated de huihui-ai (que elimina las direcciones de rechazo mediante edición de pesos) → ajuste fino japonés de Aikimi → re-cuantización FITQ de rariruluis. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La innovación técnica destacable es el formato FITQ 1.0, que descompone el modelo en pesos del transformer en GPU y tabla Engram en el host, permitiendo un uso de VRAM de 17,074 GiB para el tronco. La conversión se realizó con FITQ 1.0.5 en una RTX PRO 6000 Blackwell con `--quality max --bpw 4.0 --table int8row --vision omit`. Es importante señalar que se trata de una re-cuantización: ambos fragmentos GGUF `UD-IQ4_XS` se des-cuantizaron a BF16 intermedio antes de la conversión, por lo que no se recupera la precisión perdida en la primera cuantización. La compatibilidad nativa de tensor-parallel es TP=1.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con plantilla de chat integrada.
- Razonamiento y respuesta multi-turno (la evaluación incluye conversaciones de HelpSteer3).
- Generación de prosa y texto libre (evaluado con documentos de FineWeb2).
- Modelo "abliterated": no aplica rechazos de contenido por alineación, lo que permite respuestas sin filtros de seguridad.
- Soporte de predicción multi-token (MTP) heredado del modelo fuente.
- Tabla Engram para recuperación de conocimiento en el host.
- Capacidades multilingües limitadas a japonés e inglés.
- No se dispone de información sobre tool calling, function calling, agentes o visión (de hecho, la visión se omitió en la conversión: `--vision omit`).

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno en japonés con la plantilla de chat integrada, adecuado para empresas que atienden a usuarios japoneses y necesitan respuestas sin filtros de contenido corporativo.
- Generación de contenido editorial en japonés: útil para redactar prosa y textos largos, dado que la evaluación de prosa muestra una perplejidad de 17,47 en el conjunto de referencia.
- Investigación sobre alineación y seguridad: al ser abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo y comparar con versiones alineadas.
- Despliegue en GPUs de gama alta para consumo: con 17,074 GiB de pesos en GPU, cabe en GPUs como RTX PRO 6000 Blackwell o A100 80GB, permitiendo inferencia local de un MoE de 35B.
- Traducción japonés-inglés: el modelo maneja ambos idiomas y puede usarse en pipelines de traducción, aunque la evaluación solo cubre japonés.
- Prototipado de asistentes conversacionales sin restricciones: para entornos de investigación donde se requiere un modelo que no rechace peticiones por políticas de contenido.
- Evaluación de técnicas de cuantización: el modelo sirve como caso de estudio de FITQ 1.0 y su impacto en la fidelidad respecto a BF16.

## Benchmarks y rendimiento

La model card incluye una evaluación en japonés sobre 35 186 predicciones (22 registros: 11 conversaciones de HelpSteer3 y 11 documentos de FineWeb2), comparando FITQ frente a la reconstrucción BF16 de Aikimi.

| Subconjunto japonés | Tokens evaluados | PPL referencia | PPL FITQ | Cambio relativo | Acuerdo top-1 | KL media (nats/token) |
|---|---:|---:|---:|---:|---:|---:|
| Chat | 19 225 | 2,16772 | 2,16701 | −0,0324% | 96,24% | 0,01643 |
| Prosa | 15 961 | 17,45843 | 17,46966 | +0,0643% | 90,35% | 0,04395 |
| **Global** | **35 186** | **5,58446** | **5,58510** | **+0,0114%** | **93,57%** | **0,02892** |

La primera opción del modelo de referencia apareció en el top-5 de FITQ el 99,85% de las veces. De 15 147 posiciones donde la referencia asignaba al menos 90% de probabilidad a un token, FITQ eligió otro token en 2 ocasiones (0,0132%).

Comparación directa con GGUF (llama.cpp b13145, hasta 24 tokens por prompt, decodificación greedy, razonamiento desactivado):

| Prompt | BF16 reconstruido vs. GGUF | FITQ vs. GGUF |
|---|---:|---:|
| 日本の首都を一言で答えてください。 | 2/2 | 2/2 |
| 次の文を自然な日本語に訳してください。The train will arrive ten minutes late. | 24/24 | 23/24 |
| 一本120円のペンを3本買い、500円を払いました。お釣りはいくらですか。 | 24/24 | 23/24 |
| **Coincidencias top-1** | **50/50** | **48/50** |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,074 GiB para los pesos del transformer en GPU (según `fitq verify`), más KV cache, bloque MTP y buffers del runtime no incluidos en esa cifra.
- Memoria del host: 19,372 GiB para la tabla Engram (incluyendo escalas por fila).
- Espacio en disco: 39,58 GB para `model.fitq`.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada para la conversión), A100 80GB, H100. La cifra de 17 GiB sugiere que podría caber en GPUs de 24 GB, pero el dato no se confirma y hay que sumar KV cache y buffers.
- Compatibilidad nativa de tensor-parallel: TP=1.
- Opciones de despliegue: runtime que soporte FITQ 1.0, Qwen4 MoE y búsquedas Engram en el host. Un cargador solo GGUF (llama.cpp, Ollama) no puede abrir `model.fitq`. Se usó la implementación de referencia de FITQ.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw | 35B totales / ~3B activos | no disponible | FITQ 1.0 | Apache 2.0 | Hugging Face (0 descargas) |
| Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF (fuente) | 35B totales / ~3B activos | no disponible | GGUF (UD-IQ4_XS) | no disponible | Hugging Face |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B totales / ~3B activos | no disponible | GGUF | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | safetensors | no disponible | Hugging Face |

La comparativa se limita a la cadena de procedencia, ya que no se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Es una re-cuantización: la des-cuantización a BF16 no recupera la precisión perdida en la cuantización GGUF original; la evaluación mide solo el cambio adicional introducido por FITQ.
- El archivo es más grande que los dos fragmentos GGUF fuente combinados, debido a que los 128 shards Engram usan INT8 por filas.
- La cifra de 17,074 GiB en GPU excluye KV cache, bloque MTP y buffers del runtime; no es un requisito mínimo de VRAM.
- Requiere un runtime específico con soporte FITQ 1.0, Qwen4 MoE y búsquedas Engram en el host; no funciona con cargadores solo GGUF.
- Compatibilidad nativa de tensor-parallel limitada a TP=1.
- Modelo abliterated: no aplica rechazos de contenido, lo que implica riesgos de generar contenido inapropiado o dañino y sesgos no mitigados.
- Idiomas limitados a japonés e inglés; no se dispone de información sobre otros idiomas.
- No se dispone de datos sobre sesgos conocidos, tasa de alucinación ni longitud de contexto.
- La evaluación se limita a fidelidad respecto al modelo de referencia, no a precisión en tareas ni fluidez general en japonés.
- El modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validación por la comunidad.
- Aunque la licencia es Apache 2.0, la cadena de modelos base podría tener restricciones adicionales no documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw
- README en japonés: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw/blob/main/README_ja.md
- Archivos: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw/tree/main
- Informe de evaluación: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw/blob/main/eval-ja.json
- Comparación con GGUF: https://huggingface.co/rariruluis/Huihui-Qwen4-35B-A3B-Abliterated-JP-FITQ-4.0bpw/blob/main/gguf-comparison.txt
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Modelo base (Aikimi): https://huggingface.co/Aikimi/Huihui-Qwen4-35B-A3B-Abliterated-JP-GGUF
- Modelo abliterated de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Release llama.cpp b13145: https://github.com/ggml-org/llama.cpp/releases/tag/b13145
