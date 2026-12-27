# PGRG/Qwen3-8B-FinQA-AttnGr-FFNGp-step150

## Resumen

Qwen3-8B-FinQA-AttnGr-FFNGp-step150 es un checkpoint experimental publicado por el usuario PGRG que no ha sido entrenado de forma independiente, sino ensamblado mediante la copia de tensores completos en BF16 procedentes de tres repositorios públicos. Concretamente, las proyecciones de atención (Q, K, V, O y las normas de Q/K) provienen de Qwen3-8B-FinQA-Gr-step150, las proyecciones FFN (gate, up y down) proceden de Qwen3-8B-FinQA-Gp-step150 y el resto de parámetros (embeddings, layer norms y LM head), así como el tokenizer y la configuración, se toman de Qwen/Qwen3-8B.

El modelo se presenta explícitamente como una herramienta para estudios de atribución de módulos, es decir, para analizar qué componente (atención frente a FFN) contribuye a un comportamiento determinado. Hereda la arquitectura y el tamaño de Qwen3-8B, con 8.190.735.360 parámetros en pesos completos y un repositorio de 16,4 GB en safetensors BF16.

Su relevancia es metodológica más que de rendimiento: permite comparar variantes de ajuste fino (denominadas "Gr" y "Gp" en el paso 150) de forma aislada por bloque funcional, sin necesidad de reentrenar. No obstante, al no existir evaluación publicada ni datos de entrenamiento propios, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (atención y FFN ensamblados de checkpoints distintos) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones GGUF/INT8 no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3-8B: un transformer denso de 8.190.735.360 parámetros. No obstante, no ha sido entrenado como modelo separado. Según la model card, el autor copió tensores BF16 íntegros de tres checkpoints públicos: las proyecciones Q, K, V, O y las normas de Q/K provienen de PGRG/Qwen3-8B-FinQA-Gr-step150 (commit 49dbc911821e3878ca258674559ccf9c12214eff), las proyecciones gate, up y down del FFN provienen de PGRG/Qwen3-8B-FinQA-Gp-step150 (commit 53f45d655bd485df339ccc3d3926b7267f4229d1), y los embeddings, layer norms, LM head, tokenizer y configuración se toman de Qwen/Qwen3-8B (commit b968826d9c46dd6066d109eabc6255188de91218).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si los checkpoints de origen emplearon RLHF, DPO u otras técnicas de alineamiento. El propósito declarado del ensamblaje es el estudio de atribución de módulos: al mantener fijos los tensores no implicados, se puede aislar el efecto de la atención frente al del FFN en un ajuste fino dado (paso 150). No se documentan innovaciones técnicas adicionales, como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y conversación, heredadas del modelo base Qwen3-8B.
- Capacidades de razonamiento y modo "thinking" implícitas en Qwen3-8B, aunque no verificadas para este ensamblaje.
- Atención multivariante propia, ya que las proyecciones Q, K, V y O provienen de un checkpoint distinto al del FFN; se desconoce si el modelo resultante conserva coherencia funcional.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; depende de que el ensamblaje preserve las capacidades del base.
- Capacidades multilingües: no disponibles; los idiomas no están documentados.
- Uso experimental para análisis de módulos (atención vs. FFN y variantes Gr/Gp), que es la capacidad explicitada por el autor.

## Casos de uso

- Estudios de atribución de módulos: comparar el efecto de la atención frente al del FFN en un ajuste fino en el paso 150, ejecutando el modelo en tareas de evaluación y aislando cada componente.
- Reproducción de experimentos de ablación: el ensamblaje permite replicar experimentos de intercambio de módulos entre checkpoints Gr y Gp sin reentrenar desde cero.
- Análisis de sensibilidad a cambios en la cabeza de atención: al fijar la FFN al checkpoint Gp, cualquier variación observada puede atribuirse a las proyecciones Q/K/V/O y a las normas Q/K.
- Investigación de modelos "Frankenstein" o ensamblados: este caso sirve de referencia para métodos de intercambio de tensores entre checkpoints y para estudiar si la discontinuidad entre módulos degrada la generación.
- Evaluación de coherencia funcional tras ensamblaje: contrastar las salidas del modelo ensamblado con Qwen3-8B para detectar degradaciones en generación de texto.
- Docencia y formación: ejemplo real y reproducible de construcción de un checkpoint híbrido a partir de safetensors, trazando cada tensor a su commit de origen.
- No recomendado para producción, atención al cliente, código, matemáticas, ni tareas multilingües, dado que no se ha entrenado ni evaluado como modelo independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB para pesos pesados en el repositorio más overhead de activaciones; se requieren GPU de 24 GB o más para ejecución cómoda.
- GPU recomendadas: A100/H100 para investigación reproducible, RTX 4090 (24 GB) para inferencia BF16 con activaciones limitadas, o GPUs con 16 GB usando cuantización.
- Cabe en GPU de consumo si se cuantiza a 8 bits (unos 8-9 GB) o 4 bits (unos 4-5 GB); no se publican cuantizaciones oficiales GGUF/INT8 para este checkpoint.
- Opciones de despliegue: transformers en Python (compatible con text-generation-inference según los tags del repositorio y endpoints compatibles). Alterntivas como vLLM o llama.cpp dependerían de la conversión manual a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Naturaleza | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-8B | 8.190.735.360 | no disponible en la fuente | Apache 2.0 | Base oficial | Hugging Face |
| PGRG/Qwen3-8B-FinQA-Gr-step150 | no disponible | no disponible | no especificada en la ficha | Checkpoint ajustado | Hugging Face |
| PGRG/Qwen3-8B-FinQA-Gp-step150 | no disponible | no disponible | no especificada en la ficha | Checkpoint ajustado | Hugging Face |
| Qwen3-8B-FinQA-AttnGr-FFNGp-step150 | 8.190.735.360 | no disponible | Apache 2.0 | Ensamblaje de tensores | Hugging Face |

No se dispone de datos públicos de rendimiento ni de evaluaciones de los checkpoints de origen, por lo que la comparativa se limita a parámetros, licencia y naturaleza del artefacto.

## Limitaciones y advertencias

- El modelo no ha sido entrenado como una entidad separada; el autor advierte explícitamente que su propósito son estudios de atribución de módulos.
- No hay resultados de evaluación publicados (MMLU, HumanEval, GSM8K u otros), por lo que se desconoce su rendimiento.
- La discontinuidad entre las proyecciones de atención (del checkpoint Gr) y las de FFN (del checkpoint Gp) puede introducir incoherencias en la generación, aunque el autor no documenta mediciones al respecto.
- No se informa de sesgos; al derivarse de Qwen3-8B y de dos ajustes de procedencia desconocida, los sesgos subyacentes probablemente se heredan, pero no hay documentación.
- Riesgo de alucinación desconocido; no hay calibración ni evaluación tranquilizadora.
- Longitud de contexto e idiomas no documentados en la ficha del modelo.
- Licencia Apache 2.0 declarada en el modelo, pero los checkpoints de origen (Gr y Gp) no documentan su licencia, lo que puede condicionar el uso comercial.
- Uso en producción desaconsejado dado que no es un modelo validado ni evaluado.

## Enlaces

- Repositorio principal: https://huggingface.co/PGRG/Qwen3-8B-FinQA-AttnGr-FFNGp-step150
- Checkpoint de atención (Gr): https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gr-step150/tree/49dbc911821e3878ca258674559ccf9c12214eff
- Checkpoint de FFN (Gp): https://huggingface.co/PGRG/Qwen3-8B-FinQA-Gp-step150/tree/53f45d655bd485df339ccc3d3926b7267f4229d1
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- No constan papers, blogs, repos ni demos adicionales en la información proporcionada.
