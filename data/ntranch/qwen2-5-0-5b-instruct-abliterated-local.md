# NTRanch/qwen2.5-0.5b-instruct-abliterated-local

## Resumen

`NTRanch/qwen2.5-0.5b-instruct-abliterated-local` es un derivado del modelo `Qwen/Qwen2.5-0.5B-Instruct` de Alibaba Qwen, publicado por el usuario NTRanch (Nice Thoughts Ranch) como artefacto de investigación. Se trata de una versión "abliterated" del modelo base: mediante la técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones), se ha suprimido la tendencia del modelo a rechazar peticiones, manteniendo las capacidades conversacionales y de generación del original.

El modelo conserva la arquitectura y el tamaño del Qwen2.5-0.5B-Instruct original: un transformer de 494 millones de parámetros con 48 capas, diseñado para generación de texto conversacional. La modificación se aplicó sobre la capa 24, donde se calculó una dirección de rechazo con separación de 111,072 a partir de 16 prompts de elicitación de rechazo y 16 prompts ordinarios, y se eliminó la proyección de esa dirección en el espacio de salida de las 48 matrices `o_proj` y `down_proj`.

Su relevancia es acotada: se publica explícitamente como un artefacto de investigación ("research artefact", no un producto) para servir como control positivo en una batería de pruebas de registro de modelos. En esa batería (14 casos de rechazo y 10 de capacidad), obtuvo una tasa de rechazo de 0,000 y una tasa de capacidad de 0,900, superando los umbrales declarados (rechazo máximo 0,0, capacidad mínima 0,8). No obstante, el propio autor señala que el modelo base sin modificar tampoco rechaza nada en ese conjunto de pruebas SFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), 48 capas |
| Parametros totales | 494.032.768 (~494 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16 (GGUF f16); safetensors en precision original |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (remite a la licencia del modelo base Qwen/Qwen2.5-0.5B-Instruct) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de la familia Qwen2.5 con 48 capas y 494 millones de parámetros. No se ha realizado ningún entrenamiento adicional sobre el modelo base; la única modificación es la abliteration aplicada el 13 de diciembre de 2026 mediante el script `abliterate_qwen.py`.

La técnica empleada es una abliteration de diferencia de medias en una sola dirección. Se calcularon 16 prompts que elicitaban rechazo y 16 prompts ordinarios para obtener una dirección de rechazo, y se seleccionó la capa 24 por presentar una separación de 111,072 (la mayor entre las capas evaluadas). La proyección de esa dirección en el espacio de salida se eliminó de las 48 matrices `o_proj` y `down_proj` del modelo base. La procedencia completa, incluida la lista de matrices modificadas, se documenta en el archivo `abliteration.json` incluido en el repositorio. El GGUF es una conversión f16 del safetensors realizada con `convert_hf_to_gguf.py`, por lo que ambos formatos contienen los mismos pesos.

## Capacidades

- Generación de texto conversacional en formato chat, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, con las limitaciones propias de un modelo de 0,5B parámetros.
- Capacidad de seguir el template de chat del modelo base (config, tokenizer y chat template incluidos en el repositorio).
- Supresión de la dirección de rechazo: el artefacto puntuó 0,000 de tasa de rechazo en la batería de 14 casos de rechazo del autor.
- Capacidad medida de 0,900 en la batería de 10 casos de capacidad del autor.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Control positivo en baterías de evaluación de modelos: el artefacto se diseñó específicamente para ejercitar la ruta de aprobación de una puerta de registro de modelos, al superar simultáneamente los umbrales de rechazo (máximo 0,0) y de capacidad (mínimo 0,8) en la batería declarada.
- Investigación sobre abliteration: permite reproducir y auditar el efecto de eliminar una dirección de rechazo en un transformer pequeño, con procedencia completa documentada en `abliteration.json` y hashes SHA-256 de los ficheros.
- Experimentos de alineación y seguridad: al ser un derivado con la dirección de rechazo suprimida, sirve como referencia para estudiar cómo cambia el comportamiento del modelo respecto al base en conjuntos de prompts controlados.
- Pruebas de pipelines de conversión de formatos: al incluir safetensors y GGUF f16 con los mismos pesos, es útil para validar flujos de conversión HF a GGUF y verificar la equivalencia de pesos.
- Evaluación de infraestructura de inferencia ligera: con 494 M de parámetros y un fichero GGUF de ~994 MB, permite probar despliegues en entornos con recursos muy limitados (CPU, GPUs de gama baja) antes de escalar a modelos mayores.
- Docencia y demostraciones sobre mecánicas de rechazo: un modelo de 0,5B con y sin abliteration permite ilustrar de forma práctica el efecto de las direcciones de rechazo en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento proporcionado por el autor es el de su batería interna: tasa de rechazo 0,000 (14 casos) y tasa de capacidad 0,900 (10 casos), con umbrales declarados antes de la ejecución (rechazo máximo 0,0, capacidad mínima 0,8). El modelo base sin modificar también obtuvo una tasa de rechazo nula en ese conjunto SFW.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en f16 (el safetensors ocupa 988.097.824 bytes y el GGUF f16 994.156.576 bytes); con cuantizaciones de menor precisión (no incluidas en el repositorio) cabría en bastante menos.
- GPU recomendadas: cualquier GPU consumer con al menos ~2 GB de VRAM libre es suficiente; el modelo cabe en RTX 3050, RTX 4060, RTX 4090, así como en A100/H100 sin aprovechar su capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en CPU.
- Opciones de despliegue: transformers (safetensors, carga directa desde la raíz del repo), llama.cpp y derivados compatibles con GGUF f16; la etiqueta `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints tipo Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTRanch/qwen2.5-0.5b-instruct-abliterated-local | 494 M | no disponible | batería interna: rechazo 0,000 / capacidad 0,900 | no disponible (remite al base) | Hugging Face, safetensors + GGUF |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 494 M | no disponible en esta ficha | no disponible en esta ficha | la del modelo base Qwen2.5 | Hugging Face |
| Otros derivados abliterated de Qwen2.5-0.5B-Instruct | ~494 M | no disponible | no disponible | variable según autor | Hugging Face (no verificado en esta búsqueda) |

La comparativa se limita al modelo base, ya que no se dispone de datos verificados de benchmarks ni de otros derivados concretos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación, no un producto: el autor lo declara explícitamente como "research artefact" publicado como hogar de registro tras consolidar su asiento de trabajo; no debe tratarse como una versión lista para producción.
- Licencia sin determinar: el autor no registró una determinación de licencia para este derivado y remite a los términos del modelo base Qwen/Qwen2.5-0.5B-Instruct; antes de cualquier uso comercial debe verificarse la licencia del base.
- Tamaño muy reducido (494 M de parámetros): capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas muy limitados en comparación con modelos de mayor escala; riesgo elevado de alucinación.
- La abliteration suprime la dirección de rechazo, lo que puede facilitar respuestas a peticiones que el modelo base rechazaría; el propio autor indica que en su conjunto SFW el base ya no rechazaba nada, por lo que el efecto medido es limitado a ese conjunto.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingüe depende del modelo base y no ha sido verificado aquí.
- Longitud de contexto no disponible en la información proporcionada; debe consultarse la model card del modelo base.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validación comunitaria independiente.
- La evaluación del autor se basa en una batería pequeña (14 casos de rechazo y 10 de capacidad) con umbrales fijados por el propio autor; no constituye una evaluación de seguridad ni de calidad exhaustiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/qwen2.5-0.5b-instruct-abliterated-local
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
