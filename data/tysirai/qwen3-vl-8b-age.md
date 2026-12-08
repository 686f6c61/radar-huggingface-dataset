# tysirai/Qwen3-VL-8B-Age

## Resumen

tysirai/Qwen3-VL-8B-Age es un modelo alojado (hosted) publicado por TysirAI que implementa la tarea `face/age/real`: estimación de la edad aparente a partir de una imagen de rostro. No se trata de un modelo entrenado desde cero, sino de un grafo de inferencia que envuelve los pesos de Qwen/Qwen3-VL-8B-Instruct (commit `0c351dd01ed8`) y aplica un prompt fijo (`age_integer_v1`) con decodificación greedy para extraer un entero de edad de la respuesta del VLM.

El modelo subyacente, Qwen3-VL-8B-Instruct, es un transformer multimodal de aproximadamente 8 mil millones de parámetros desarrollado por el equipo Qwen de Alibaba, descrito en el informe técnico arXiv:2511.21631 (2025). La contribución de este repositorio es la especialización del pipeline: entrada de tipo `face` (recorte de rostro alineado) y dos salidas, `age:years` (tensor de edades reales) y `text:clean` (indicador booleano de limpieza del texto generado).

Es relevante ahora porque ejemplifica un patrón creciente de reutilización de VLMs generalistas como extractores estructurados mediante prompts y envoltorios ligeros, sin reentrenamiento. La licencia Apache-2.0 y la separación explícita entre código y pesos facilitan su integración, aunque el conjunto de datos de entrenamiento del ajuste no se declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3-VL-8B-Instruct (transformer multimodal); envoltorio hosted de TysirAI |
| Parametros totales | ~8 mil millones (modelo base Qwen3-VL-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | pesos en bfloat16; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (cargados desde el repositorio Qwen/Qwen3-VL-8B-Instruct) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-VL-8B-Instruct, un modelo de lenguaje y vision (VLM) de tipo transformer con codificador visual y decodificador de lenguaje, descrito en el informe técnico de Bai et al. (arXiv:2511.21631, 2025). Este repositorio no entrena ni modifica los pesos: los carga en tiempo de ejecución desde su repositorio de origen en el commit `0c351dd01ed8`, por lo que las innovaciones técnicas (mecanismos de atención, composición del dataset, etapas de RLHF/DPO) son las del modelo base y no se detallan en la información disponible.

El ajuste específico consiste en un prompt fijo (`age_integer_v1`), decodificación greedy con un máximo de 8 tokens nuevos y pesos en bfloat16. La edad se obtiene como el primer entero de la respuesta; si la respuesta no contiene ningún número, se contabiliza como fallo y no se puntúa. La entrada es el recorte de rostro alineado del prefijo del protocolo. Los datos de entrenamiento del ajuste están declarados como no divulgados.

## Capacidades

- Estimación de edad aparente a partir de un recorte de rostro alineado, devuelta como tensor `age:years` de tipo real.
- Salida auxiliar `text:clean` (booleano) que indica limpieza del texto generado.
- Inferencia zero-shot sobre el VLM Qwen3-VL-8B-Instruct, sin fine-tuning adicional.
- Decodificación determinista (greedy) con límite de 8 tokens, lo que reduce la variabilidad de la salida.
- Capacidades del modelo base (generación de texto, razonamiento visual, multilingüismo) no están expuestas en esta interfaz, que solo devuelve edad y texto limpio.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido en esta interfaz.

## Casos de uso

- Verificación de edad en procesos de registro: el modelo recibe el recorte de rostro alineado del usuario y devuelve una estimación numérica que puede usarse como señal adicional en un flujo de control de acceso, siempre con revisión humana.
- Moderación de contenido con temática de edad: clasificar imágenes de rostros para detectar posibles menores en plataformas que restringen contenido, usando la edad estimada como filtro previo.
- Análisis demográfico agregado: procesar lotes de recortes de rostros para estimar distribuciones de edad en estudios de audiencia, aprovechando la salida tensorial por lote.
- Investigación en percepción de edad: comparar la estimación automática con etiquetas humanas en conjuntos de datos de rostros, usando la salida determinista como línea base reproducible.
- Preprocesado en pipelines biométricos: enriquecer un pipeline de reconocimiento facial con un atributo de edad estimada para segmentación o búsqueda.
- Control de calidad de captura: detectar recortes de rostro anómalos cuando la respuesta no contiene un entero (fallo contabilizado), señalando imágenes que requieren recaptura.
- Filtrado en conjuntos de datos: etiquetar automáticamente la edad aparente de rostros en corpus de imágenes para tareas de curación y balanceo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de fidelidad del envoltorio (tolerancias `atol=0`, `rtol=0` para `age:years`), que mide la reproducibilidad de la salida en CUDA sobre rostros dibujados, no la precisión de la estimación de edad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un VLM de ~8 mil millones de parámetros en bfloat16 se requiere aproximadamente 16 GB de VRAM solo para pesos, más memoria para el codificador visual y el KV cache.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del modelo base, serían adecuadas GPU con 24 GB o más (por ejemplo, A100, H100, L40S o RTX 4090), aunque no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 8B en bfloat16 no cabe en GPUs de 8-12 GB sin cuantización.
- Opciones de despliegue: la interfaz documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-8B-Age@v1")`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que la fidelidad se midió en CUDA y que un VLM puede responder de forma distinta en otro dispositivo o versión de librería.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-8B-Age | ~8B (base Qwen3-VL-8B) | no disponible | Edad aparente desde rostro | Apache-2.0 | Hugging Face (hosted) |
| Qwen/Qwen3-VL-8B-Instruct | ~8B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Otros estimadores de edad facials | no disponible | no disponible | Edad aparente | no disponible | no disponible |

La comparación directa con estimadores de edad dedicados no está disponible en la información proporcionada. Frente a su modelo base, la diferencia es de especialización de interfaz, no de pesos.

## Limitaciones y advertencias

- La estimación de edad es zero-shot sobre un VLM generalista; no hay evidencia publicada de su precisión frente a estimadores dedicados.
- La salida depende del prompt fijo `age_integer_v1` y de la decodificación greedy; cambios en el prompt o en la versión del modelo base pueden alterar los resultados.
- Solo acepta recortes de rostro alineados según el protocolo; rostros no alineados, ocluidos o de baja calidad pueden producir fallos (respuestas sin entero).
- Los datos de entrenamiento están declarados como no divulgados, lo que impide evaluar sesgos demográficos (edad, género, etnia) del ajuste.
- Riesgo de alucinación inherente al VLM base: puede generar un número plausible sin fundamento visual.
- La fidelidad se midió en CUDA sobre rostros dibujados; el comportamiento en otros dispositivos o versiones de librería puede diferir.
- Licencia Apache-2.0 permite uso comercial, pero el uso de estimación de edad sobre personas puede estar sujeto a normativa de protección de datos (RGPD) y a requisitos de consentimiento.
- No se documentan idiomas soportados ni longitud de contexto en esta interfaz.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-8B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (2025): https://arxiv.org/abs/2511.21631
