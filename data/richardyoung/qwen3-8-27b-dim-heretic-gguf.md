# richardyoung/Qwen3.8-27B-DiM-heretic-GGUF

## Resumen

Qwen3.8-27B-DiM-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen3.8-27B-DiM-heretic, una variante "abliterated" (también etiquetada como "heretic") de un modelo de la familia Qwen 3 con aproximadamente 26.900 millones de parámetros. El autor, richardyoung, publica esta versión orientada a inferencia local mediante llama.cpp y Ollama, incorporando además cuantización con imatrix. El modelo está pensado para investigación sobre alineación y comportamiento sin censura, no como un modelo de propósito general para producción.

La relevancia de esta ficha es doble: por un lado documenta un caso de "abliteration" sobre un modelo de ~27B, una práctica de investigación que elimina o atenúa los mecanismos de rechazo aprendidos durante el alineamiento; por otro, ofrece una distribución práctica en GGUF para ejecutar el modelo en hardware de consumo. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

Los datos disponibles sobre arquitectura interna, contexto nativo y composición del dataset de entrenamiento son escasos en la información proporcionada; buena parte de las especificaciones se marcan como no disponibles. El modelo declara únicamente el idioma inglés y un pipeline de text-generation, con compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no disponibles) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); repo de 86,5 GB |
| Modelo base | richardyoung/Qwen3.8-27B-DiM-heretic |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de la familia Qwen 3, con ~26,9B parámetros totales según los datos de safetensors del modelo base. La información proporcionada no detalla el número de capas, dimensionalidad, mecanismos de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa; estos datos se consideran no disponibles.

El aspecto definitorio del modelo es su naturaleza "abliterated"/"heretic": se trata de una modificación post-entrenamiento que busca eliminar o reducir la dirección de rechazo aprendida durante el alineamiento (típicamente RLHF o DPO), de forma análoga a técnicas de abliteration documentadas en la comunidad. La información disponible no especifica el volumen de tokens, la composición del dataset ni el método exacto de modificación. La cuantización GGUF se ha realizado con imatrix, una técnica que calibra los factores de cuantización con datos de activación para preservar mejor la calidad en bits bajos.

## Capacidades

- Generación de texto conversacional en inglés.
- Comportamiento sin censura o con rechazo atenuado (abliterated/uncensored), orientado a investigación.
- Compatibilidad con llama.cpp y Ollama, lo que permite ejecución local.
- Compatibilidad declarada con endpoints (endpoints_compatible).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio, modo thinking ni razonamiento multi-paso específicas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparándolo con el modelo base alineado.
- Evaluación de robustez de filtros: sirve para probar sistemas de moderación y clasificadores de contenido frente a un modelo con rechazo atenuado.
- Inferencia local en hardware de consumo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU de数据中心, útil para prototipado offline.
- Experimentos de cuantización: la versión con imatrix permite comparar la degradación de calidad entre niveles de cuantización sobre un modelo de ~27B.
- Generación de texto creativo sin restricciones en entornos controlados de investigación.
- Docencia y divulgación: ilustra de forma práctica el fenómeno de la abliteration y sus límites.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para ~26,9B parámetros, en cuantización Q4 se requieren aproximadamente 15-17 GB; en Q5 en torno a 18-20 GB; en Q8 alrededor de 28-30 GB. Los valores exactos dependen de la variante GGUF concreta, no disponible en la información.
- GPU recomendadas: A100 40/80 GB o H100 para FP16/BF16 completo; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones Q4/Q5; GPUs con 16 GB pueden ejecutar variantes Q4 con offload parcial.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con Q4-Q5; en GPUs de 16 GB con Q4 y offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; no se confirma soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-DiM-heretic-GGUF | ~26,9B | No disponible | Apache 2.0 | GGUF | Abliterated, gated, solo inglés |
| Modelo base Qwen3.8-27B-DiM-heretic | ~26,9B | No disponible | Apache 2.0 | Safetensors | Sin cuantizar, alineamiento modificado |
| Qwen 3 de ~27B (referencia de familia) | ~27B | No disponible en esta ficha | Apache 2.0 | Safetensors/GGUF | Alineado, multilingüe |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: puede generar contenido dañino, ofensivo o inseguro; no debe desplegarse en aplicaciones de cara al público sin filtros adicionales.
- Riesgo elevado de alucinación y de respuestas no verificadas, agravado por la modificación del alineamiento.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no documentada; no se debe asumir una ventana larga sin verificación empírica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la redistribución automatizada.
- La licencia Apache 2.0 se declara sobre el artefacto, pero el uso comercial de un modelo abliterated conlleva riesgos legales y reputacionales según la jurisdicción.
- La información sobre el método exacto de abliteration y su impacto en capacidades (código, matemáticas, razonamiento) no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic
