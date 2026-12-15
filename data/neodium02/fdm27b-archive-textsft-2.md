# neodium02/fdm27b-archive-textsft-2

## Resumen

`neodium02/fdm27b-archive-textsft-2` es un modelo de lenguaje publicado por el usuario neodium02 en Hugging Face, con acceso restringido (gated) y licencia de tipo "other". El identificador sugiere un modelo de aproximadamente 27.000 millones de parámetros ("27b") sometido a un ajuste supervisado (SFT) sobre un corpus de textos de archivo, aunque la model card no está disponible en la información proporcionada y no se puede confirmar ni la arquitectura ni el proceso de entrenamiento.

El repositorio ocupa 107,6 GB en formato safetensors, un tamaño coherente con pesos en precisión completa o semi-precisa de un modelo de ese orden de magnitud, pero no hay datos públicos sobre contexto, cuantizaciones, idiomas ni rendimiento. La relevancia de esta ficha es limitada: se trata de un modelo sin descargas ni likes en el momento de la consulta, con acceso condicionado y sin documentación técnica verificable, por lo que cualquier evaluación en producción exigiría primero solicitar acceso y revisar la model card real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 27.000 millones (inferido del identificador "27b"; no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | other (condiciones no especificadas en la informacion disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. El nombre del repositorio ("fdm27b-archive-textsft-2") apunta a un ajuste supervisado (SFT) sobre textos de archivo, pero se desconoce el modelo base, el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO y cualquier innovación técnica asociada.

Tampoco hay datos sobre el proceso de cuantización, la tokenización, la ventana de contexto efectiva ni las técnicas de atención empleadas. Toda afirmación sobre estas cuestiones sería especulativa y no debe asumirse en un entorno de producción sin consultar la documentación oficial una vez concedido el acceso.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de lenguaje de este tamaño, aunque no verificada en la información disponible.
- Razonamiento, código y matemáticas: no disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; no se listan idiomas en los metadatos.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponible.

## Casos de uso

- Evaluación interna de modelos candidatos: el modelo puede servir como punto de partida para pruebas controladas en un entorno de investigación, siempre que se obtenga acceso y se documenten sus capacidades reales antes de integrarlo en un pipeline.
- Experimentación con ajuste supervisado sobre dominios de archivo: si el identificador refleja realmente un SFT sobre textos de archivo, podría emplearse como base para estudiar el efecto del SFT en tareas de recuperación y resumen documental, comparándolo con el modelo original.
- Generación de texto en entornos aislados: al no haber documentación pública, solo resultaría adecuado en entornos de laboratorio con revisión humana de las salidas.
- Investigación sobre licencias y acceso restringido: el caso de uso realista hoy es estudiar cómo se gestionan modelos gated con licencia "other" en flujos de aprobación corporativos.
- Benchmarking comparativo de modelos de ~27B: podría incorporarse a una batería de pruebas si se consigue acceso, para contrastar su comportamiento con modelos abiertos de tamaño similar.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni aplicaciones con requisitos de cumplimiento, dado que no hay datos verificables de contexto, idiomas, sesgos ni licencia comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~27B en fp16 requeriría del orden de 54 GB solo para pesos, más memoria para KV cache y activaciones; en cuantización de 8 bits rondaría los 27-30 GB y en 4 bits los 14-16 GB, pero estos cálculos son estimaciones genéricas y no están confirmados para este modelo.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar despliegues en A100 80GB, H100 80GB o configuraciones multi-GPU; en consumer GPU solo con cuantización agresiva, sin datos verificados.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el repositorio solo publica safetensors, por lo que no hay GGUF listo para usar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: no se han proporcionado datos de rendimiento ni especificaciones verificables que permitan comparar este modelo con alternativas de la misma categoría (por ejemplo, modelos abiertos de ~27B). Cualquier comparación sería especulativa.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede bloquear flujos automatizados de CI/CD.
- Licencia "other": las condiciones de uso comercial no están detalladas en la información disponible; debe revisarse el texto completo de la licencia antes de cualquier uso productivo.
- Ausencia de model card y de idiomas declarados: no se puede garantizar el comportamiento multilingüe ni el soporte de español.
- Sin benchmarks publicados: no hay evidencia de calidad en razonamiento, código, matemáticas ni seguimiento de instrucciones.
- Riesgo de alucinación desconocido: al no haber evaluación publicada, no se puede acotar.
- Sesgos desconocidos: no hay información sobre la composición del dataset de entrenamiento.
- Contexto desconocido: no se puede planificar su uso en tareas de contexto largo.
- Repositorio de 107,6 GB: requiere almacenamiento considerable y ancho de banda elevado para su descarga.
- Sin descargas ni likes en el momento de la consulta: no existe validación comunitaria que respalde su calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neodium02/fdm27b-archive-textsft-2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
