# richardyoung/Qwen3.8-27B-DiM-heretic-GGUF

## Resumen

Qwen3.8-27B-DiM-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Qwen3.8-27B-DiM-heretic, un derivado de la familia Qwen3.8 de 27B de parámetros (26.895.998.464 parámetros reales según los safetensors del modelo base) sometido a un proceso de "abliteration" o "heretización": una modificación de los pesos orientada a eliminar los mecanismos de rechazo y alineación de seguridad del modelo original. El autor, richardyoung, publica esta variante lista para su uso con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix.

El modelo resuelve un nicho concreto: investigadores que necesitan un modelo de 27B sin filtros de contenido para estudiar comportamiento, evaluar sesgos o realizar experimentos de interpretabilidad que requieren respuestas sin rechazo. No es un modelo para producción orientada al usuario final, sino una herramienta de investigación. La licencia declarada es Apache 2.0, aunque al derivar de un modelo Qwen subyacente conviene verificar las condiciones de la licencia original.

Es relevante ahora porque la práctica del abliteration se ha extendido como técnica de investigación reproducible, y las cuantizaciones GGUF con imatrix permiten ejecutar un modelo de ~27B en hardware de consumo con pérdida de calidad controlada. El acceso está restringido en Hugging Face: requiere aceptar condiciones antes de descargar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.8; detalles específicos no disponibles) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (variantes concretas no especificadas en la información disponible) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer decoder-only derivado de la familia Qwen3.8. El dato verificable es el recuento de parámetros (26.895.998.464) y que el modelo base es richardyoung/Qwen3.8-27B-DiM-heretic, a su vez un derivado modificado de Qwen3.8-27B.

La innovación técnica central no es arquitectónica sino de modificación de pesos: el proceso de "heretic"/abliteration, que típicamente identifica direcciones en el espacio de activaciones asociadas a comportamientos de rechazo y las proyecta fuera de los pesos. El autor aplica además cuantización GGUF con imatrix (importance matrix), que calibra la cuantización usando estadísticas de activación para preservar mejor la calidad en bits bajos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de diálogo multi-turno.
- Respuestas sin mecanismos de rechazo ante peticiones que el modelo original bloquearía (comportamiento "uncensored"), objetivo declarado de la variante.
- Integración con llama.cpp y Ollama, lo que habilita ejecución local y API compatible con endpoints.
- Razonamiento y generación de código: capacidades heredadas del modelo Qwen3.8 base, aunque no cuantificadas en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre alineación y rechazo: comparar las respuestas de esta variante con las del Qwen3.8-27B original para estudiar qué comportamientos se eliminan con el abliteration y cómo afecta a la coherencia.
- Evaluación de sesgos y seguridad: usar el modelo sin filtros como sujeto de prueba en pipelines de red-teaming para medir qué contenido genera un modelo no alineado.
- Experimentos de interpretabilidad: analizar las direcciones de activación eliminadas y su efecto en tareas concretas, aprovechando que los pesos están disponibles en GGUF para inspección local.
- Generación creativa sin restricciones: escritura de ficción o guiones que abordan temas sensibles y que modelos alineados rechazarían, en un entorno controlado de investigación.
- Benchmarking de cuantización: comparar la calidad de las distintas cuantizaciones imatrix frente al modelo base en safetensors para estudiar la degradación por bits.
- Desarrollo y prueba de herramientas locales: validar integraciones con llama.cpp u Ollama usando un modelo de ~27B que cabe en hardware de consumo, antes de desplegar variantes alineadas.
- Estudio de derivas conversacionales: analizar cómo evoluciona un diálogo largo sin salvaguardas, útil para investigación sobre dinámicas de conversación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: para ~27B parámetros, una cuantización Q4 requiere aproximadamente 15-17 GB, Q5 en torno a 18-20 GB y Q8 cerca de 28-30 GB. Estas cifras son estimaciones por tamaño, no datos publicados para este modelo.
- GPU recomendadas: A100 40GB o H100 para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para Q4/Q5 con contexto moderado; RTX 3090 (24 GB) en el mismo rango.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y, con cuantizaciones bajas (Q3/Q4) y contexto reducido, en GPUs de 16 GB como RTX 4080 o 4060 Ti 16GB.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con endpoints (el repo incluye la etiqueta endpoints_compatible). vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-DiM-heretic-GGUF (este) | ~26,9B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo inglés, acceso restringido |
| Qwen3.8-27B-DiM-heretic (base) | ~26,9B | no disponible | Apache 2.0 | safetensors | Mismo modelo sin cuantizar |
| Qwen3.8-27B original | ~27B | no disponible | según Qwen | safetensors | Modelo alineado de referencia |
| Otras variantes heretic de la familia Qwen | variable | variable | variable | GGUF/safetensors | Alternativas del mismo autor o de la comunidad |

No se dispone de datos de rendimiento comparativo publicados para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de seguridad, por lo que puede generar contenido dañino, ilegal o explícito. No apto para aplicaciones orientadas al usuario final sin capas de moderación externas.
- Riesgo elevado de alucinación y de respuestas incoherentes: el abliteration puede degradar la coherencia y la calidad del razonamiento respecto al modelo original; no hay benchmarks que lo cuantifiquen.
- Solo inglés: no se garantiza calidad en castellano ni en otros idiomas.
- Licencia: se declara Apache 2.0, pero al derivar de un modelo Qwen conviene verificar las condiciones de la licencia del modelo original antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; no es descarga directa.
- Contexto no documentado: se desconoce la ventana máxima efectiva, lo que complica planificar aplicaciones con contexto largo.
- Sin soporte confirmado de tool calling ni de agentes: no asumir estas capacidades sin validación empírica.
- Uso previsto de investigación: el autor lo etiqueta como research; no hay garantías de estabilidad para producción.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.8-27B-DiM-heretic
- Referencia arXiv citada en las etiquetas: arxiv:2611.17846 (no verificada en la información disponible)
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
