# Pavelbotev/bg-qwen3-1.7b-think-v0.1-preview

## Resumen

BG-Qwen3-1.7B-Think (v0.1-preview) es un ajuste fino (finetune) del modelo Qwen/Qwen3-1.7B desarrollado por Pavelbotev, orientado a que el modelo razone de forma nativa en bulgaro dentro de bloques de etiquetas think en lugar de hacerlo en ingles. El modelo tiene 1.720.574.976 parametros y se distribuye bajo licencia Apache 2.0, con soporte para búlgaro (bg) e inglés (en).

Su relevancia principal radica en que demuestra una receta de ajuste para modelos pequenos (1.7B) orientada a inferencia en el borde (edge), con una reduccion sustancial de la perplejidad en búlgaro: de 8.310 a 3.833 en texto búlgaro retenido, manteniendo además una perplejidad en inglés inferior a la del modelo base (12.644 frente a 16.277). El autor lo presenta como una vista previa de investigación (v0.1-preview) que valida la receta antes de un futuro lanzamiento de 4B.

El modelo es compatible con el ecosistema transformers, incluye formatos GGUF para Ollama y está etiquetado como compatible con endpoints y text-generation-inference. Se distribuye en 6.4 GB en el repositorio, aunque las cuantizaciones GGUF permiten ejecutarlo en menos de 2 GB de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-1.7B); no disponible mas detalle de la arquitectura interna |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~1.1 GB) y Q8_0 (GGUF, ~1.8 GB); pesos en safetensors en BF16 |
| Idiomas soportados | Búlgaro (bg), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B (base) y aplica un entrenamiento en tres etapas. La etapa 1 es un preentrenamiento continuo (continual pre-training) de 1.000 millones de tokens sobre texto búlgaro publico curado —FineWeb-2 bul_Cyrl filtrado por calidad, Wikipedia en búlgaro, Wikisource en búlgaro y `lexifina/bulgaria-law` (leyes y jurisprudencia del consejo de estado)— mezclado con un 28–30% de replays de inglés/matematicas/codigo (FineWeb-Edu, FineMath-4plus), con `lr = 3.0e-5` y redondeo estocastico en BF16. Esta etapa reduce la perplejidad en búlgaro un 34.6% manteniendo el olvido en inglés por debajo del +4.5%.

La etapa 2 aplica un transplante de vector de chat: fusiona el vector de tarea de instrucción/razonamiento de Qwen3 sobre los pesos del CPT en búlgaro mediante `θ_cpt + 0.7 · (θ_instruct - θ_base)`. La etapa 3 realizó un SFT híbrido de 0.5 epoch en tres modos (respuesta concisa sin think, razonamiento nativo en búlgaro con etiquetas think + respuesta concisa, y explicaciones detalladas bajo peticion explicita), sobre aproximadamente 5.400 ejemplos sinteticos en búlgaro destilados usando BgGPT-4-Q3.8-27B de INSAIT bajo licencia Apache-2.0.

No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Razonamiento nativo en búlgaro dentro de bloques de etiquetas think, con trazas compactas y sin deriva hacia caracteres CJK.
- Modo híbrido de razonamiento: `enable_thinking=True` (etiquetas think) o respuestas rapidas con `enable_thinking=False`.
- Generacion de texto conversacional (pipeline `text-generation`).
- Razonamiento matematico y aritmetico (ejemplo documentado de calculo de IVA y multiplicaciones).
- Resolucion de tareas de gramatica y morfologia búlgara con correccion (ejemplo documentado de formacion de plural).
- Capacidades de bilingüismo búlgaro/inglés.
- Soporte para despliegue en Ollama mediante GGUF.
- Se etiqueta como compatible con endpoints y text-generation-inference.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistentes de atencion al cliente en búlgaro: el modelo razona y responde de forma nativa en búlgaro sin cambiar a inglés en las trazas, lo que reduce latencia y errores de idioma en conversaciones multi-turno; es adecuado por su tamano de 1.7B que permite despliegue local.
- Calculo de facturacion e impuestos con explicacion: puede calcular subtotales, IVA y totales en búlgaro siguiendo un razonamiento paso a paso dentro de etiquetas think, util en herramientas internas de contabilidad.
- Generacion de explicaciones tecnicas o legales en búlgaro: al haber sido entrenado con leyes y jurisprudencia búlgara, puede redactar resumenes o explicaciones de normativa en búlgaro; es adecuado para borradores internos, no para asesoramiento definitivo.
- Procesamiento en el borde (edge) y dispositivos con memoria limitada: con las cuantizaciones Q4_K_M (~1.1 GB) o Q8_0 (~1.8 GB) mediante Ollama, se puede integrar en portatiles o sistemas locales con poca VRAM.
- Correccion y asistencia en gramatica y morfologia búlgara: el modelo demuestra corregir errores de formacion de plural en búlgaro frente al modelo base; puede usarse como corrector interno en entornos de contenidos.
- Generacion de datos sinteticos y ampliacion de textos en búlgaro: la receta de ajuste y su buen rendimiento en perplejidad búlgara lo hacen utilizable en pipelines de generacion de texto búlgaro controlado.
- Evaluacion de recetas de ajuste de modelos pequeños: util como referencia tecnica para experimentar con preentrenamiento continuo y transplante de vectores en modelos 1.7B.

## Benchmarks y rendimiento

La información disponible solo publica resultados de perplejidad en texto retenido:

| Modelo | BG PPL (↓) | EN PPL (↓) |
|---|---:|---:|
| Qwen/Qwen3-1.7B (vanilla) | 8.310 | 16.277 |
| BG-Qwen3-1.7B-Think v0.1 | 3.833 | 12.644 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB en GGUF Q4_K_M, 1.8 GB en GGUF Q8_0, y alrededor de 3.5–4 GB en BF16 (1.72B parametros a 2 bytes por parametro mas overhead).
- GPU recomendadas: no especificadas; dado el tamano, es adecuado para GPU de consumo como RTX 3060/4060/4090, portatiles y sistemas con poca memoria, y potencialmente para CPU mediante Ollama/llama.cpp.
- Si cabe en consumer GPU: si, previsiblemente en practicamente cualquier GPU moderna con al menos 2 GB de VRAM libre en cuantizacion Q4_K_M; no se han publicado pruebas especificas.
- Opciones de despliegue: Ollama (GGUF), transformers (safetensors), text-generation-inference (etiquetado como compatible con endpoints).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad BG | Perplejidad EN | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BG-Qwen3-1.7B-Think v0.1 | 1.72B | No disponible | 3.833 | 12.644 | Apache 2.0 | Hugging Face, Ollama GGUF |
| Qwen/Qwen3-1.7B (base) | 1.7B | No disponible | 8.310 | 16.277 | Apache 2.0 | Hugging Face |
| BgGPT-4-Q3.8-27B (INSAIT) | 27B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La diferencia principal frente al Qwen3-1.7B base es la reduccion de perplejidad en búlgaro y la capacidad de razonar en búlgaro; BgGPT-4-Q3.8-27B se compara solo por ser un modelo búlgaro de referencia y fuente de destilacion, no por rendimiento directo (no hay datos disponibles de comparacion).

## Limitaciones y advertencias

- Estado de vista previa de investigación (v0.1-preview): el propio autor advierte de que es una prueba temprana y no deberia usarse en produccion sin evaluacion previa.
- Riesgo de alucinacion: como todo modelo de 1.7B, puede generar contenido incorrecto; los ejemplos documentados muestran errores en el razonamiento intermedio (por ejemplo, el paso "20% de 15 cajones = 3" es incorrecto conceptualmente aunque el resultado final sea 432).
- Idiomas limitados: el modelo esta entrenado principalmente para búlgaro e inglés; no hay datos de rendimiento en otros idiomas.
- Sesgos: no se documentan evaluaciones de sesgos; los datos de entrenamiento incluyen leyes y jurisprudencia búlgara, lo que puede introducir sesgo en ese dominio.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el BgGPT-4-Q3.8-27B usado para destilacion tambien son Apache 2.0, sin restricciones adicionales documentadas.
- Contexto y rendimiento en tareas de largo alcance no documentados.
- Uso de etiquetas think requiere que el runtime las soporte; el modelo puede fallar si el parser no las gestiona correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Pavelbotev/bg-qwen3-1.7b-think-v0.1-preview
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo de destilacion: https://huggingface.co/INSAIT/BgGPT-4-Q3.8-27B (referencia en la model card como BgGPT-4-Q3.8-27B de INSAIT, Apache-2.0)
- Datasets citados: FineWeb-2 bul_Cyrl, Bulgarian Wikipedia, Bulgarian Wikisource, lexifina/bulgaria-law, FineWeb-Edu, FineMath-4plus
