# Nu0p/Qwen4-35B-A3B-Abliterated-Cyber

## Resumen

Qwen4-35B-A3B-Abliterated-Cyber es un ajuste fino (fine-tune) publicado por el usuario Nu0p sobre el modelo Nu0p/Qwen4-35B-A3B-Abliterated, que a su vez deriva de la familia Qwen4 en su variante MoE de 35B. El modelo está orientado a tareas de ciberseguridad: análisis de seguridad, gestión de CVE, mapeo a MITRE ATT&CK y uso de herramientas (tool-use). Se distribuye con licencia Apache 2.0 y acceso restringido (gated) en Hugging Face.

La nomenclatura "Abliterated" indica que el modelo ha sido sometido a una técnica de abliteration, un proceso de modificación de pesos que elimina la dirección de rechazo en el espacio de activaciones para reducir las negativas del modelo ante ciertas peticiones. La variante "Cyber" añade un ajuste específico para dominios de seguridad ofensiva y defensiva. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y texto.

El dato de parámetros reales en safetensors es de 55.518.065.792 (aproximadamente 55,5 mil millones), superior a los 35B que sugiere el nombre, lo que es coherente con un modelo MoE donde el nombre refleja parámetros activos o una convención comercial y el total real es mayor. El repositorio ocupa 113,7 GB. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag qwen4_moe) |
| Parametros totales | 55.518.065.792 (~55,5B, segun safetensors) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos (MoE) etiquetada como qwen4_moe, dentro de la familia Qwen4. El nombre "35B-A3B" sigue la convención de indicar tamaño total y parámetros activos por token, aunque el recuento real de safetensors (55,5B) no coincide con esa cifra, por lo que la interpretación del nombre no está confirmada. El pipeline image-text-to-text implica que el modelo acepta entradas multimodales de imagen y texto.

El entrenamiento se realizó en dos etapas según la cadena de modelos base: primero un ajuste "Abliterated" que aplica abliteration sobre el modelo Qwen4 original, y después un ajuste "Cyber" orientado a ciberseguridad. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco hay datos sobre innovaciones técnicas de decodificación o atención. La etiqueta "honesty-protected" sugiere algún mecanismo de preservación de honestidad durante la abliteration, pero no se detalla su funcionamiento.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Análisis de ciberseguridad: evaluación de vulnerabilidades y gestión de CVE.
- Mapeo de amenazas a MITRE ATT&CK.
- Uso de herramientas (tool-use / function calling) según los tags.
- Capacidades de agente y razonamiento multi-paso (implícitas en tool-use).
- Ajuste orientado a honestidad ("honesty-protected") tras la abliteration.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- Triaje de vulnerabilidades: el modelo puede analizar descripciones de CVE y clasificar severidad, vector de ataque y explotabilidad, aprovechando su ajuste específico en gestión de CVE.
- Mapeo a MITRE ATT&CK: dado un informe de incidente o una descripción de TTP, el modelo puede sugerir las técnicas ATT&CK correspondientes para enriquecer detección y respuesta.
- Asistencia en análisis de malware: con entrada de texto e imagen (por ejemplo, capturas de paneles o diagramas), el modelo puede apoyar la interpretación de comportamiento y la documentación de hallazgos.
- Automatización de pipelines de threat intelligence: mediante tool-use, el modelo puede integrarse en flujos que consultan APIs de CVE, bases de datos de amenazas o sistemas de ticketing.
- Generación de reglas de detección: el modelo puede redactar borradores de reglas Sigma, YARA o consultas SIEM a partir de descripciones de comportamiento, sujeto a revisión humana.
- Soporte a equipos de respuesta a incidentes: conversaciones multi-turno para documentar líneas de tiempo, hipótesis y acciones de contención, siempre con supervisión.
- Análisis de capturas y diagramas de red: gracias a la entrada de imagen, puede interpretar topologías o paneles para contextualizar un análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 111 GB solo para pesos (55,5B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 55-60 GB; en 4 bits: en torno a 28-32 GB, estimaciones teóricas no verificadas para este modelo.
- GPU recomendadas para precisión completa: múltiples A100 80GB o H100 80GB (al menos 2-4 unidades).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en precisión completa ni en 8 bits; en 4 bits podría requerir más de 24 GB o descarga parcial a CPU, sin confirmar.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no confirmados por falta de pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-Cyber (este) | ~55,5B totales | no disponible | Apache 2.0 | Gated | Ciberseguridad, multimodal |
| Qwen4-35B-A3B-Abliterated (base) | ~55,5B totales (misma base) | no disponible | Apache 2.0 | Gated | General, abliterated |
| Qwen4-35B-A3B (original de la familia) | 35B nominales | no disponible | no disponible | no disponible | General |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La abliteration elimina la dirección de rechazo y puede aumentar la probabilidad de respuestas dañinas o inseguras; el ajuste en ciberseguridad agrava el riesgo de uso ofensivo.
- Riesgo de alucinación en la identificación de CVE, técnicas ATT&CK y vectores de ataque; requiere verificación contra fuentes primarias.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- No hay información sobre idiomas soportados ni longitud de contexto, lo que limita la planificación en producción.
- El recuento real de parámetros (55,5B) no coincide con el nombre (35B), lo que puede afectar a estimaciones de memoria y coste.
- No se han publicado benchmarks, por lo que el rendimiento real es desconocido.
- Uso comercial permitido por Apache 2.0, pero el despliegue en dominios de seguridad debe acompañarse de controles de uso y auditoría.
- La etiqueta "honesty-protected" no está documentada; no debe asumirse como garantía de fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated-Cyber
- Modelo base: https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Perfil del autor: https://huggingface.co/Nu0p
