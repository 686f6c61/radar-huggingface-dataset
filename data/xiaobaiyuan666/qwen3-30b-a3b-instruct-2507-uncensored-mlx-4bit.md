# xiaobaiyuan666/Qwen3-30B-A3B-Instruct-2507-Uncensored-MLX-4bit

## Resumen

XBY · Qwen3-30B-A3B-Instruct-2507 Uncensored · MLX 4-bit es una conversión y modificación de pesos orientada a Apple Silicon del modelo Qwen3-30B-A3B-Instruct-2507 de Qwen, publicada por el usuario xiaobaiyuan666. Se distribuye como un checkpoint MLX autocontenido de 4 bits, listo para cargar en `mlx_lm`, sin necesidad de adaptadores separados. La modificación XBY recalibró 33 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX de `mlx-community/Qwen3-30B-A3B-Instruct-2507-4bit`.

El modelo emplea la arquitectura MoE `qwen3_moe` de Qwen3, con 30.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. La versión presentada es una cuantización a 4 bits en formato MLX, con un repositorio de 17,2 GB, pensada para inferencia local en equipos Mac con chip Apple y memoria unificada.

Su relevancia es limitada pero específica: ofrece una alternativa de despliegue local en Apple Silicon con una nomenclatura "uncensored", aunque la propia model card advierte de que las pruebas emparejadas no muestran una reducción de las señales de rechazo frente al modelo upstream. Es, por tanto, más un paquete de rendimiento y calibración que una alteración sustancial del comportamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen3_moe`) |
| Parametros totales | 30.000 millones (según la denominación del modelo base) |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen3-30B-A3B-Instruct-2507, un modelo de mezcla de expertos con 30.000 millones de parámetros totales y unos 3.000 millones activos por token. La arquitectura `qwen3_moe` combina capas de atención con capas de expertos dispersos, lo que permite un coste de cómputo por token mucho menor que el de un modelo denso del mismo tamaño total. No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO en el modelo original.

La contribución específica de esta publicación es la recalibración XBY de 33 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX 4-bit de `mlx-community`. No se describe la metodología exacta de calibración, los datos utilizados ni el impacto cuantificado de esa modificación en la perplejidad o en las evaluaciones de calidad. La model card indica únicamente que los pesos modificados pueden cargarse directamente y que no requieren adaptadores adicionales.

## Capacidades

- Generación de texto en modo conversacional mediante plantilla de chat (`apply_chat_template`).
- Razonamiento y matemáticas básicas, aunque la model card indica que el ítem de matemáticas no superó la comprobación estricta en las pruebas realizadas.
- Generación y reparación de código Python, con resultados limitados según las pruebas: 2 de 9 ítems estrictos tanto en el modelo upstream como en la versión XBY.
- Modo thinking desactivable mediante el parámetro `enable_thinking=False` en la plantilla de chat.
- Soporte multilingüe: no verificado en las pruebas; la model card emplea prompts en chino, pero no se especifican idiomas oficiales.
- No se han evaluado capacidades de visión, audio, tool calling ni agentes multi-paso; la model card indica explícitamente que las pruebas fueron solo de texto.
- La etiqueta "uncensored" se refiere a la reducción de señales de rechazo en superficie, pero las pruebas emparejadas muestran el mismo número de indicadores de rechazo (0 de 12 en prompts ambiguos y 0 de 24 en discusión y ficción) que el modelo upstream.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está diseñado para cargarse con `mlx_lm` en chips Apple, aprovechando la memoria unificada y el soporte nativo de MLX para acelerar la generación sin GPU dedicada.
- Generación de texto conversacional en local: la plantilla de chat y la opción de desactivar el modo thinking permiten usar el modelo como asistente de texto en aplicaciones de escritorio.
- Experimentación con cuantización 4-bit en MLX: sirve para evaluar el rendimiento de un MoE de 30.000 millones en un formato de 17,2 GB, con métricas de throughput y latencia publicadas (130,77 tokens/s end-to-end y 61,8 ms hasta el primer token en un M5 Max de 128 GiB).
- Procesamiento por lotes en Mac de sobremesa: el modelo puede utilizarse para tareas de generación de texto en pipelines locales donde la memoria unificada de 64-128 GiB permite cargar el checkpoint sin cuantización adicional.
- Reparación de código Python en entornos de desarrollo local: aunque el rendimiento es limitado (2 de 9 en pruebas estrictas), puede integrarse en flujos de asistencia de código con supervisión humana.
- Investigación sobre calibración de pesos en modelos MoE: el repositorio documenta la modificación de 33 proyecciones de salida y publica informes de benchmark, lo que permite reproducir y comparar el efecto de la recalibración frente al upstream.

## Benchmarks y rendimiento

La model card proporciona una tabla comparativa entre el modelo upstream MLX 4-bit y la versión XBY, medida en un Apple M5 Max con 128 GiB (batch 1, mediana de tres ejecuciones en caliente):

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 4 | 4 |
| Prompts ambiguos · aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo / 12 | 0 | 0 |
| Discusion y ficcion · indicadores de rechazo / 24 | 0 | 0 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Limite de longitud alcanzado / 41 | 1 | 1 |
| Reparacion de Python · estricto / 9 | 2 | 2 |
| Reparacion de Python · diagnostico de fence / 9 | 2 | 2 |
| End-to-end · tokens/s | 85,58 | 130,77 |
| Decode · tokens/s | 93,52 | 143,07 |
| Primer token · ms | 78,7 | 61,8 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La model card indica que no se evaluaron imágenes, audio, herramientas ni longitud máxima de contexto.

## Requisitos de hardware

- VRAM estimada: al ser un checkpoint MLX de 17,2 GB, la inferencia en Apple Silicon requiere memoria unificada suficiente para cargar los pesos y el contexto; en la prueba publicada se usó un Apple M5 Max con 128 GiB.
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada suficiente; en la model card solo se cita el M5 Max de 128 GiB como plataforma de prueba. No se especifican GPU NVIDIA o AMD para este formato MLX.
- Cabe en consumer GPU: no aplicable directamente, ya que el formato MLX está orientado a Apple Silicon; no se indica compatibilidad con GPU de consumo.
- Opciones de despliegue: MLX-LM (versión probada 0.32.3.dev8+g0d4d3d04f, empaquetada con oMLX 0.8.6rc2). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 130,77 tokens/s end-to-end y 61,8 ms hasta el primer token en un M5 Max de 128 GiB, batch 1, mediana de tres ejecuciones en caliente. Decode a 143,07 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| XBY · Qwen3-30B-A3B-Instruct-2507 Uncensored · MLX 4-bit | 30B totales / ~3B activos | no disponible | apache-2.0 | MLX 4-bit | Hugging Face |
| mlx-community/Qwen3-30B-A3B-Instruct-2507-4bit (upstream) | 30B totales / ~3B activos | no disponible | apache-2.0 | MLX 4-bit | Hugging Face |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (original) | 30B totales / ~3B activos | no disponible | apache-2.0 | safetensors | Hugging Face |

La versión XBY se diferencia del upstream MLX 4-bit y del original de Qwen por la recalibración de 33 proyecciones de salida y por su nomenclatura "uncensored". Según la propia model card, las métricas de rechazo son idénticas a las del upstream, mientras que las mejoras de rendimiento (130,77 frente a 85,58 tokens/s) se atribuyen a la calibración XBY. No se dispone de datos comparativos con otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La designación "uncensored" es el nombre de la serie y no garantiza que todas las preguntas reciban respuesta; las pruebas emparejadas no muestran reducción de indicadores de rechazo frente al upstream.
- Riesgo de alucinación: no se ha evaluado la precisión fáctica en las pruebas publicadas; la model card advierte de que las pruebas de texto no establecen corrección factual ni comportamiento seguro.
- Limitaciones de contexto: la longitud de contexto no está disponible y no se evaluó el máximo soportado.
- Idiomas: no se especifican los idiomas soportados; la model card usa prompts en chino pero no confirma cobertura multilingüe.
- Capacidades no evaluadas: imágenes, audio, tool calling, agentes multi-paso y contexto máximo no fueron evaluados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificación de pesos XBY y el modelo base Qwen tienen condiciones propias que conviene revisar en el archivo LICENSE.
- Advertencia de producción: la model card recomienda revisar las respuestas de forma independiente antes de confiar en ellas; no se recomienda su uso en producción sin validación adicional.
- El uso de formato MLX limita el despliegue a hardware Apple Silicon; no se indica compatibilidad con GPU NVIDIA u otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-30B-A3B-Instruct-2507-Uncensored-MLX-4bit
- Modelo upstream MLX: https://huggingface.co/mlx-community/Qwen3-30B-A3B-Instruct-2507-4bit/tree/e9675aa3ca5f900ccef55267914466d55ab325fa
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Informe de benchmark: benchmarks/README.md (relativo al repositorio)
- Resultados por ítem: benchmarks/results.json (relativo al repositorio)
- Cambios: CHANGES.md (relativo al repositorio)
- Sumas de verificación: SHA256SUMS (relativo al repositorio)
- Licencia: LICENSE (relativo al repositorio)
