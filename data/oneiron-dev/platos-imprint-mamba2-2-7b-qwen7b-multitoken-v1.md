# oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1

## Resumen

Plato's Imprint (v1) es un artefacto de edición de modelos publicado por oneiron-dev (proyecto Plato's Key, Oneiron) que implanta respuestas multi-token procedentes de un Transformer donante con atención de consultas agrupadas (`Qwen/Qwen2.5-7B`) en las proyecciones de salida del mixer de un modelo de espacio de estados puro sin atención (`AntonV/mamba2-2.7b-hf`). La edición se realiza de forma cerrada (closed-form), sin ajuste fino de pesos y sin etiquetas doradas, mediante factorizaciones QR que el cargador reconstruye en tiempo de carga.

El repositorio no distribuye pesos completos: contiene únicamente las actualizaciones (0,1 GB) que se aplican sobre el receptor base, que debe descargarse por separado bajo sus propios términos. El interés técnico reside en que demuestra transferencia de conocimiento entre paradigmas arquitectónicos distintos (atención agrupada frente a SSM puro) y en que incluye un mecanismo de borrado ciego (blind erasure) reversible a partir de las claves de edición.

Los resultados publicados son mediciones de completado de entidades en inglés, no de conversación: precisión de paráfrasis multi-token no vista de 0,895833 frente a una línea base del receptor sin tocar de 0,104167, con preservación de capacidades no relacionadas de 0,95625.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Edición sobre receptor SSM Mamba2 (sin atención); donante Transformer Qwen2.5-7B con GQA |
| Parametros totales | 2,7B en el receptor (Mamba2-2.7B); el donante Qwen2.5-7B no forma parte del artefacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (evaluado en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Factores QR de las actualizaciones (repo de 0,1 GB) más `loader.py`; los pesos base se obtienen aparte |

## Arquitectura y entrenamiento

El receptor es un Mamba2 de 2,7B parámetros en configuración Hugging Face (`AntonV/mamba2-2.7b-hf`), un modelo de espacio de estados puro sin mecanismo de atención. El donante es Qwen2.5-7B, un Transformer decoder-only con atención de consultas agrupadas. La edición actúa sobre las proyecciones de salida del mixer del receptor: se consulta al donante por una respuesta multi-palabra deliberadamente incorrecta, se descarga el donante por completo y se escribe la cadena en el receptor mediante imprinting de pesos en forma cerrada, descompuesto en factores QR que el cargador reconstruye.

No hay ajuste fino de pesos ni etiquetas doradas. El procedimiento incluye comprobaciones de control sobre prompts no relacionados y un borrado ciego (blind erasure) que utiliza las salidas previas a la escritura y las claves de edición, no una copia de los pesos originales. Se documentan rondas selladas previas (r1, r3) y la ronda seleccionada r4, con una sola repetición y sin intervalos inferidos.

## Capacidades

- Completado de entidades multi-token en inglés: el artefacto instala respuestas concretas de varias palabras en el receptor SSM.
- Transferencia entre paradigmas: mueve conocimiento desde un Transformer con atención a un modelo de espacio de estados sin atención.
- Edición sin etiquetas: no requiere dataset supervisado ni ajuste fino.
- Borrado ciego y reversible: el índice de recuperación de pesos alcanza 0,989519 (top-down) y 0,986268 (late-layer).
- Preservación de capacidades no relacionadas: 0,95625 de precisión en controles.
- Especificidad por sujeto: 0,90625 en sujetos vistos y 0,510417 en sujetos no vistos.
- No se documentan tool calling, function calling, modo de razonamiento, visión, audio ni capacidades de agente.

## Casos de uso

- Investigación en interpretabilidad mecanicista: permite estudiar cómo se almacena y recupera una asociación multi-token en las proyecciones del mixer de un SSM, comparando con el mismo experimento en un Transformer con atención.
- Edición de modelos sin reentrenamiento: instalar o corregir respuestas concretas en un receptor Mamba2 de 2,7B sin ajuste fino, útil para experimentos controlados de conocimiento factual.
- Auditoría de borrado de datos: el borrado ciego con índice de recuperación de pesos cercano a 0,99 sirve para evaluar hasta qué punto una edición es reversible, con la advertencia de que no certifica eliminación de datos.
- Estudio de transferencia entre arquitecturas: comparar la fidelidad de la implantación desde un donante con GQA hacia un receptor SSM puro, midiendo la caída de precisión en paráfrasis no vistas.
- Control de fugas entre prompts: la métrica de bleed en continuaciones con prefijo compartido (0,0) permite validar que la edición no contamina contextos relacionados.
- Reproducción de experimentos sellados: las rondas r1, r3 y r4 con resultados en `results_summary.json` permiten replicar el protocolo y verificar la estabilidad de la edición.
- Evaluación de especificidad por sujeto: útil para diseñar pruebas que distingan generalización a sujetos no vistos (0,510417) de memorización de sujetos vistos (0,90625).

## Benchmarks y rendimiento

Mediciones de la ronda seleccionada r4 (una ronda, sin repetición; tasas como fracciones):

| Comprobacion | Valor registrado |
|---|---:|
| Precisión de cadena en paráfrasis multi-token no vista y larga | 0,895833 |
| Precisión de token en paráfrasis multi-token no vista y larga | 0,885417 |
| Precisión canónica multi-token larga | 0,791667 |
| Línea base de paráfrasis del receptor sin tocar | 0,104167 |
| Null de donante desordenado reoptimizado (paráfrasis) | 0,09375 |
| Preservación en tareas no relacionadas | 0,95625 |
| Bleed en continuación con prefijo compartido | 0,0 |
| Especificidad en mismo sujeto visto | 0,90625 |
| Especificidad en mismo sujeto no visto | 0,510417 |
| Índice de borrado ciego top-down | 0,989519 |
| Índice de borrado ciego en capas tardías | 0,986268 |
| Diferencia absoluta máxima de pesos tras recarga desde disco | 0,0 |

Rondas selladas anteriores:

| Ronda | Paráfrasis | Preservación | Índice de borrado top-down |
|---|---:|---:|---:|
| r1 | 0,75 | 0,99375 | 0,970907 |
| r3 | 0,802083 | 0,98125 | 0,989701 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el receptor tiene 2,7B parámetros, por lo que en FP16 rondaría los 5,4 GB de pesos más overhead de activaciones y caché de estado.
- GPU recomendadas: no disponible; por tamaño, el receptor de 2,7B es compatible con GPU de consumo de gama alta, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU de consumo: previsiblemente sí para el receptor de 2,7B en cuantizaciones de 8 y 4 bits, aunque no se documentan formatos de cuantización soportados.
- Opciones de despliegue: no disponible; el repositorio incluye `loader.py` para reconstruir la edición desde los factores QR, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el donante Qwen2.5-7B solo se necesita en el momento de crear la edición; no es necesario en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plato's Imprint Mamba2-2.7B (este) | 2,7B (receptor) | No disponible | Edición closed-form sobre SSM puro | Apache 2.0 | Repo de ediciones (0,1 GB) más base aparte |
| AntonV/mamba2-2.7b-hf | 2,7B | No disponible | Mamba2 puro sin atención | No disponible | Hugging Face |
| Qwen/Qwen2.5-7B | 7B | No disponible | Transformer con GQA | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La especificidad en sujetos no vistos (0,510417) es notablemente inferior a la de sujetos vistos (0,90625) en modelos de espacio de estados puros compactos.
- Las mediciones son pruebas de completado de entidades multi-token en inglés, no un benchmark de chat.
- El donante puede estar equivocado: la edición implanta la respuesta que produce el donante, incluida una respuesta deliberadamente incorrecta en el ejemplo.
- El borrado ciego utiliza salidas previas a la escritura y claves de edición, no una copia de los pesos originales; no certifica eliminación de datos.
- El repositorio no contiene pesos completos: es obligatorio descargar el receptor base y aplicar la edición con el cargador incluido.
- No se documentan idiomas soportados, longitud de contexto, cuantizaciones ni latencias.
- La licencia Apache 2.0 cubre el artefacto de edición; los modelos base se rigen por sus propios términos.
- Los datos de sesiones de agente que respaldan la publicación se licencian por separado (contacto: contact@oneiron.dev).

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/platos-imprint-mamba2-2.7b-qwen7b-multitoken-v1
- Receptor base: https://huggingface.co/AntonV/mamba2-2.7b-hf
- Donante: https://huggingface.co/Qwen/Qwen2.5-7B
- Resultados legibles por máquina: `results_summary.json` (en el repositorio)
- Cargador: `loader.py` (en el repositorio)
- Guía: `COOKBOOK.md` (en el repositorio)
- Cuaderno: `cookbook.ipynb` (en el repositorio)
- Contacto de licencias: contact@oneiron.dev
