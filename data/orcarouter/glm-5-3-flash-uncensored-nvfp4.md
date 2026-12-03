# orcarouter/GLM-5.3-Flash-Uncensored-NVFP4

## Resumen

GLM-5.3-Flash-Uncensored-NVFP4 es una versión cuantizada a NVFP4 (4 bits de coma flotante con escalado por bloques) y "abliterada" del modelo zai-org/GLM-5.3-Flash, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de lenguaje y visión de arquitectura MoE (Mixture of Experts) con 321.323.031.390 parámetros totales según los safetensors del repositorio, orientado a tareas de image-text-to-text, razonamiento, function calling y conversación. La modificación "uncensored" implica la eliminación o atenuación de los mecanismos de rechazo del modelo base, lo que lo hace relevante para equipos de red teaming y evaluación de seguridad de IA.

El modelo conserva las capacidades multimodales del original (procesamiento conjunto de imagen y texto) y añade soporte para decodificación especulativa mediante MTP (Multi-Token Prediction), según los tags del repositorio. La cuantización NVFP4 reduce el peso del modelo a aproximadamente 205,1 GB de repositorio, lo que permite su despliegue en infraestructura con GPUs Blackwell que soportan FP4 de forma nativa, o mediante vLLM con kernels de compressed-tensors.

Su publicación resulta relevante porque combina tres tendencias actuales: modelos MoE de gran escala con capacidades de visión, cuantización agresiva a 4 bits para reducir costes de inferencia, y variantes "abliterated" para investigación de alineamiento y seguridad. La licencia MIT y el acceso restringido (gated) condicionan su uso comercial y su distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con capacidades de visión; tag `glm5_next` |
| Parámetros totales | 321.323.031.390 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (FP4 con escalado por bloques), compressed-tensors; tag adicional `8-bit` |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors / NVFP4) |
| Pipeline | image-text-to-text |
| Modelo base | zai-org/GLM-5.3-Flash |
| Tamaño del repositorio | 205,1 GB |
| Acceso | Restringido (gated), requiere aceptar condiciones |
| Librería | transformers |
| Descargas / likes | 2.622 / 119 |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del GLM-5.3-Flash de zai-org, que emplea una arquitectura MoE (Mixture of Experts) según los tags `moe` y `glm5_next`. La cuantización NVFP4 (formato de 4 bits con escalas compartidas por bloques, soportado por NVIDIA Blackwell y por la librería compressed-tensors) reduce el peso de los pesos originales, mientras que el tag `8-bit` sugiere que algunas capas o componentes pueden mantener mayor precisión. El repositorio incluye soporte para MTP (Multi-Token Prediction), lo que habilita decodificación especulativa para acelerar la generación.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo base. La modificación "abliterated" y "uncensored" indica que se han alterado los pesos para eliminar direcciones de rechazo, una técnica habitual en la comunidad de investigación de alineamiento, pero no se documenta el método exacto empleado por el autor. Tampoco se detalla la innovación técnica específica de la arquitectura GLM-5.3-Flash más allá de su naturaleza MoE y multimodal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento (tag `reasoning`) y resolución de problemas multi-paso.
- Procesamiento de imagen y texto de forma conjunta (image-text-to-text): descripción de imágenes, respuesta a preguntas visuales y extracción de información de documentos.
- Function calling / tool calling, según el tag `function-calling`, lo que permite integración con APIs y agentes.
- Capacidades de agente y razonamiento multi-paso, adecuadas para pipelines automatizados.
- Modo "uncensored": el modelo no aplica los rechazos habituales del modelo base, lo que permite generar contenido que el original bloquearía.
- Soporte de decodificación especulativa mediante MTP para reducir latencia.
- Multilingüe limitado a inglés y chino (no se declaran otros idiomas).

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo, al estar "abliterated", permite a equipos de seguridad generar prompts adversarios y estudiar respuestas sin los filtros del modelo base, facilitando la identificación de vulnerabilidades en sistemas de moderación.
- Investigación sobre alineamiento: comparar las respuestas del modelo censurado (GLM-5.3-Flash original) con las de esta variante permite analizar qué comportamientos se eliminan con la abliteración y cómo afecta a la coherencia general.
- Asistencia multimodal en atención al cliente: al procesar imagen y texto, puede gestionar consultas con capturas de pantalla, fotos de productos o documentos escaneados, respondiendo en inglés o chino.
- Automatización de flujos con agentes: gracias a function calling y razonamiento multi-paso, puede integrarse en pipelines que requieran llamadas a herramientas externas, como consultas a bases de datos o APIs de reservas.
- Generación de código y explicaciones técnicas: aunque no se declara explícitamente en los tags, el razonamiento y el contexto conversacional permiten su uso en asistentes de programación, con la advertencia de que el contenido generado no pasa por filtros de seguridad.
- Procesamiento de documentos con imágenes: extracción de información de facturas, formularios o capturas, combinando OCR implícito y razonamiento sobre el contenido visual.
- Despliegue en infraestructura Blackwell: la cuantización NVFP4 permite servir el modelo en GPUs de nueva generación con menor huella de memoria que la versión FP16/BF16, reduciendo costes por token en entornos de producción a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 205,1 GB en NVFP4, por lo que se necesita al menos esa cantidad de memoria agregada; con overhead de KV cache y activaciones, se recomienda un mínimo de 240-256 GB de VRAM para contexto moderado.
- GPU recomendadas: GPUs NVIDIA Blackwell (B200, GB200) con soporte nativo de FP4; también GPUs Hopper (H100/H200) si los kernels de compressed-tensors permiten decuantizar a FP8/BF16, aunque con mayor coste de memoria.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU consumer; requiere múltiples GPUs o nodos.
- Opciones de despliegue: vLLM (soporte de compressed-tensors y NVFP4), transformers con librería compressed-tensors; llama.cpp y Ollama no soportan NVFP4 de forma nativa, por lo que no son opciones viables sin conversión previa.
- Latencia y throughput: no disponibles; el soporte de MTP puede reducir la latencia de decodificación, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Cuantización | Acceso |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-NVFP4 (este) | 321,3 B (MoE) | no disponible | MIT | NVFP4 | Gated |
| zai-org/GLM-5.3-Flash (base) | no disponible | no disponible | no disponible | BF16/FP16 (original) | no disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE multimodal de ~300 B) en la documentación proporcionada. La comparación más directa es con el modelo base zai-org/GLM-5.3-Flash, del que esta variante se diferencia por la cuantización NVFP4 y la modificación uncensored.

## Limitaciones y advertencias

- El modelo está "abliterated" y "uncensored": no aplica los filtros de seguridad del original, por lo que puede generar contenido dañino, ofensivo o ilegal. No es apto para aplicaciones de cara al público sin moderación externa.
- Riesgo elevado de alucinación, especialmente en tareas de razonamiento y visión, sin que se hayan publicado evaluaciones que lo cuantifiquen.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Licencia MIT, pero el acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la redistribución y el uso comercial automatizado.
- La cuantización NVFP4 puede degradar la calidad respecto al modelo base en tareas sensibles a la precisión numérica; no se han publicado comparativas de calidad.
- El tamaño (321 B de parámetros, 205 GB en disco) exige infraestructura de múltiples GPUs, lo que limita su uso a organizaciones con recursos significativos.
- No se documenta el proceso de abliteración ni sus efectos sobre la coherencia del modelo; puede haber degradación en tareas que dependían de los mecanismos de rechazo.
- El tag `8-bit` junto a NVFP4 sugiere una mezcla de precisiones que puede complicar el despliegue y la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-NVFP4
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
