# pi4e/Qwen4-35B-A3B-abliterated-IK-GGUF

## Resumen

`pi4e/Qwen4-35B-A3B-abliterated-IK-GGUF` es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario `pi4e` en Hugging Face. El nombre indica que se trata de una variante "abliterated" (es decir, con las direcciones de rechazo parcialmente eliminadas mediante edición de pesos) del modelo Qwen4-35B-A3B, presumiblemente un modelo de arquitectura Mixture of Experts (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según el sufijo A3B. El sufijo "IK" sugiere una cuantización realizada con herramientas de la familia ik_llama.cpp.

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia Apache 2.0, sin descripción, sin especificaciones, sin datos de entrenamiento ni resultados de evaluación. El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado el 10 de diciembre de 2026. No se dispone de información verificable sobre el modelo base original, los detalles de la ablación aplicada ni las recetas de cuantización empleadas.

Por tanto, esta ficha se limita a documentar lo que es objetivamente constatable a partir de los metadatos del repositorio y a señalar explícitamente los numerosos datos no disponibles. Cualquier uso en producción debería ir precedido de una validación independiente del comportamiento del modelo, dado que la variante abliterated altera el comportamiento de rechazo y la model card no documenta el proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B del nombre); no confirmada en la model card |
| Parametros totales | 35B (inferido del nombre); no confirmado en la model card |
| Parametros activos | ~3B (inferido del sufijo A3B); no confirmado |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay información en la model card sobre la arquitectura interna, el proceso de entrenamiento, la composición del dataset, el número de tokens vistos ni las técnicas de alineación empleadas (RLHF, DPO u otras). El nombre del repositorio sugiere una arquitectura Mixture of Experts con 35B parámetros totales y aproximadamente 3B activos, pero este dato no está confirmado por el autor.

El término "abliterated" hace referencia a una técnica de edición de pesos que proyecta fuera del espacio de activaciones la dirección asociada al rechazo de peticiones, de forma que el modelo deja de negarse a responder a ciertos tipos de prompts. El autor no documenta qué método concreto se ha aplicado, sobre qué checkpoint se ha realizado la ablación ni qué evaluación se ha llevado a cabo para medir el impacto en capacidades y seguridad. El sufijo "IK" apunta a una cuantización realizada con ik_llama.cpp, pero tampoco se especifican los niveles de cuantización disponibles.

## Capacidades

- Generación de texto: capacidad esperada por tratarse de un modelo de lenguaje, aunque no documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.
- Comportamiento abliterated: por construcción, se espera una reducción de los rechazos ante peticiones que el modelo base rechazaría, sin que el autor documente el alcance ni las consecuencias.

## Casos de uso

Dada la ausencia de documentación, los casos de uso solo pueden plantearse como hipótesis que requieren validación previa:

- Inferencia local en hardware de consumo: el formato GGUF y el tamaño activo reducido (~3B) permiten, en teoría, ejecutar el modelo en GPUs consumer con suficiente VRAM, aunque no se dispone de cifras concretas de consumo.
- Experimentación en investigación sobre alineación y abliteration: el repositorio puede servir para estudiar cómo afecta la eliminación de la dirección de rechazo al comportamiento del modelo, comparándolo con el checkpoint original.
- Prototipado rápido de aplicaciones de texto: gracias a la cuantización GGUF y a la licencia Apache 2.0, se puede integrar en prototipos sin restricciones comerciales, siempre que se valide su calidad.
- Despliegue en entornos con recursos limitados: si se confirma el tamaño activo de ~3B, el modelo podría ofrecer un throughput alto en servidores modestos, aunque no hay mediciones publicadas.
- Evaluación comparativa de cuantizaciones: al ser un GGUF de un modelo MoE, puede usarse para medir la degradación de calidad según el nivel de cuantización.
- Filtrado y generación de contenido sin restricciones de rechazo: el comportamiento abliterated puede ser útil en tareas donde el modelo base rechaza peticiones legítimas, pero exige revisión humana y salvaguardas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Como referencia orientativa, un modelo de 35B parámetros en GGUF requiere del orden de 20-40 GB de VRAM según el nivel de cuantización, pero esta cifra no está confirmada para este repositorio.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable en el caso de cuantizaciones agresivas y si se confirma el tamaño activo reducido, pero no verificado.
- Opciones de despliegue: llama.cpp e ik_llama.cpp (por el sufijo IK); compatibilidad con Ollama, vLLM o TGI no confirmada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se dispone de información suficiente sobre el modelo base Qwen4-35B-A3B ni sobre variantes abliterated comparables para establecer una comparación rigurosa.

## Limitaciones y advertencias

- La model card está vacía: no hay documentación sobre arquitectura, entrenamiento, evaluación ni uso previsto.
- El proceso de abliteration elimina parcialmente los mecanismos de rechazo, lo que puede facilitar la generación de contenido dañino, sesgado o inseguro; no se documenta ninguna salvaguarda.
- Riesgo elevado de alucinación no cuantificado: no hay benchmarks que permitan estimar la fiabilidad factual.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide planificar su uso en aplicaciones multilingües o de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni asume responsabilidad sobre el comportamiento del modelo.
- El repositorio tiene cero descargas y cero likes, sin evidencia de validación por parte de la comunidad.
- Se recomienda encarecidamente validar el modelo de forma independiente antes de cualquier despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pi4e/Qwen4-35B-A3B-abliterated-IK-GGUF
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
