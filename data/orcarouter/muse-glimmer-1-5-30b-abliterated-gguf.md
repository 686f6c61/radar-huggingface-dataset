# orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario orcarouter en Hugging Face. El modelo base, desarrollado por meta-models, es un modelo de tipo image-text-to-text con capacidades de razonamiento y visión, y esta variante "abliterated" elimina las capas de rechazo del modelo original para producir respuestas sin censura. El repositorio incluye cuantizaciones en precisión mixta generadas con imatrix, orientadas al despliegue local mediante llama.cpp.

Con 27.854.794.240 parámetros en los pesos completos (aproximadamente 30B nominales), el modelo se posiciona en la gama alta de modelos locales. La versión cuantizada ocupa 35,8 GB en el repositorio, lo que permite su ejecución en GPUs de consumo de gama alta o en configuraciones multi-GPU. Su relevancia radica en combinar visión, razonamiento y despliegue local sin restricciones de contenido, aunque con las advertencias de seguridad que ello implica.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia declarada es Apache 2.0, y el único idioma soportado según los metadatos es el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo image-text-to-text; arquitectura interna no especificada) |
| Parametros totales | 27.854.794.240 (aproximadamente 30B nominales) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF en precisión mixta con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con capacidades de razonamiento y visión, lo que sugiere una arquitectura transformer con codificador visual integrado, aunque no se confirma en la información disponible. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante publicada por orcarouter es una cuantización GGUF generada con precisión mixta e imatrix, una técnica que ajusta los niveles de cuantización por capa según la importancia de los pesos, reduciendo la pérdida de calidad respecto a cuantizaciones uniformes. La etiqueta "abliterated" indica que se ha aplicado una técnica de ablación para eliminar las direcciones de rechazo del modelo, produciendo una versión sin censura. No se detalla el método exacto de ablación ni el impacto medido en el rendimiento.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso, según las etiquetas del repositorio.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text).
- Capacidades de visión integradas en el modelo base.
- Modo de razonamiento (reasoning) declarado en los metadatos.
- Respuestas sin censura gracias a la ablación de las capas de rechazo.
- Compatible con endpoints de tipo OpenAI (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local multimodal: el modelo puede procesar imágenes junto con texto para tareas de descripción, análisis o preguntas sobre contenido visual, ejecutándose íntegramente en hardware local mediante llama.cpp.
- Investigación sobre seguridad y alineación: la versión abliterated permite estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas con el modelo base para analizar sesgos y mecanismos de censura.
- Generación de contenido creativo sin restricciones: útil en entornos controlados donde se requiere texto sin filtros de contenido, como escritura de ficción o guiones.
- Procesamiento de documentos con imágenes: extracción de información de capturas, diagramas o documentos escaneados en flujos de trabajo locales que priorizan la privacidad.
- Evaluación comparativa de cuantizaciones: el formato GGUF con imatrix permite medir la degradación de calidad frente al modelo original en tareas de razonamiento y visión.
- Despliegue en infraestructura propia: al ser compatible con endpoints OpenAI y llama.cpp, puede integrarse en gateways como OrcaRouter para enrutamiento y balanceo de carga en entornos privados.
- Experimentación con modelos de 30B en local: referencia para desarrolladores que quieren evaluar modelos multimodales de gran tamaño sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio GGUF ocupa 35,8 GB, por lo que la inferencia completa requiere al menos esa cantidad de VRAM o memoria unificada, dependiendo del nivel de cuantización seleccionado.
- Con cuantizaciones de 4 bits, un modelo de ~28B parámetros suele requerir del orden de 16-20 GB de VRAM, aunque no se dispone de cifras exactas para esta variante.
- GPU recomendadas: A100, H100 o configuraciones multi-GPU para el modelo completo; RTX 4090 (24 GB) podría ejecutar cuantizaciones bajas, aunque no se confirma.
- Opciones de despliegue: llama.cpp (formato nativo), y potencialmente servidores compatibles con GGUF; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia contextual es el modelo base meta-models/Muse-Glimmer-1.5-30B, del cual esta variante es una cuantización abliterated en GGUF.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-GGUF | ~27,9B | No disponible | Apache 2.0 | Gated en Hugging Face |
| Muse-Glimmer-1.5-30B (base) | ~27,9B | No disponible | No disponible | No disponible |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La versión abliterated elimina las capas de rechazo, lo que incrementa el riesgo de generar contenido dañino, ofensivo o ilegal; no es adecuada para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad.
- El modelo solo declara soporte para inglés, lo que limita su uso en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base tiene acceso restringido y sus condiciones deben respetarse.
- El repositorio está gated: es necesario aceptar condiciones en Hugging Face para descargarlo.
- No se dispone de información sobre la longitud de contexto, lo que dificulta planificar aplicaciones con conversaciones largas.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo original; no se han publicado métricas de degradación.
- No se especifican los niveles de cuantización disponibles ni sus tamaños exactos.
- El autor del repositorio es un usuario individual (orcarouter), no el desarrollador original del modelo base, por lo que la reproducibilidad de la ablación no está documentada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- OrcaRouter (documentación): https://docs.orcarouter.ai/introduction
