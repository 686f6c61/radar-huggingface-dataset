# poisonxa/PXA-Supporter-Models

## Resumen

PXA-Supporter-Models es un repositorio de modelos publicado por el usuario poisonxa en Hugging Face bajo una licencia propia denominada "pxa-supporter". El repositorio contiene pesos en formato safetensors y GGUF, con un total declarado de 39.785.287.456 parámetros (aproximadamente 39,8 mil millones), lo que lo sitúa en la categoría de modelos de gran tamano cercanos a la frontera de los 40B. El pipeline no está declarado en la información disponible, aunque las etiquetas incluyen "conversational", lo que sugiere un uso orientado a diálogo.

El repositorio tiene un tamano de 1015,5 GB, coherente con la presencia de múltiples cuantizaciones GGUF además de los pesos originales en safetensors. Las etiquetas "imatrix" indican que las cuantizaciones GGUF se han generado con matrices de importancia, una técnica habitual para preservar calidad en cuantizaciones agresivas. El acceso es restringido: requiere aceptar condiciones en Hugging Face antes de descargar.

La relevancia de este modelo es limitada por la escasez de documentación pública: no se declaran idiomas, no hay pipeline asignado y no se han publicado resultados de benchmarks en la información disponible. Cualquier evaluación rigurosa requiere solicitar acceso y consultar la model card completa una vez aceptadas las condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 39.785.287.456 (~39,8B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con imatrix (según etiquetas); safetensors en precisión original no especificada |
| Idiomas soportados | no disponible |
| Licencia | pxa-supporter (licencia propia, "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El recuento de parámetros (39,8B) y el formato de pesos son los únicos datos estructurales confirmados. No se especifica si se trata de un transformer denso, un modelo MoE, una arquitectura híbrida o cualquier otra variante, ni se detalla el número de capas, dimensiones ocultas o mecanismo de atención.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, fases de ajuste (SFT, RLHF, DPO) o innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta "imatrix" sugiere que el autor ha generado cuantizaciones GGUF con matrices de importancia calculadas sobre un corpus de calibración, pero no se detalla dicho corpus. Cualquier afirmación sobre el proceso de entrenamiento sería especulativa y no se incluye aquí.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" indica un uso previsto para diálogo multi-turno, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere que el modelo puede desplegarse en infraestructura de inferencia compatible con la API de Hugging Face Endpoints.
- Cuantización GGUF con imatrix: permite ejecución en llama.cpp y entornos derivados (Ollama, LM Studio) con cuantizaciones optimizadas.
- Capacidades de razonamiento, código, matemáticas, visión, tool calling o agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas soportados.

## Casos de uso

- Despliegue conversacional autoalojado: con 39,8B parámetros y cuantizaciones GGUF, el modelo puede ejecutarse en servidores con GPU de 48-80 GB de VRAM para asistentes de chat internos, siempre que se acepten las condiciones de la licencia pxa-supporter.
- Integración en pipelines compatibles con endpoints: la etiqueta "endpoints_compatible" permite desplegarlo mediante la infraestructura de Hugging Face o réplicas compatibles, útil para prototipos de asistentes conversacionales.
- Evaluación comparativa interna: al ser un modelo de ~40B con cuantizaciones imatrix, puede servir como candidato en pruebas A/B frente a otros modelos de tamano similar, midiendo calidad conversacional con conjuntos de evaluación propios.
- Inferencia en hardware de consumo de gama alta: las cuantizaciones GGUF permiten, en teoría, ejecución parcial o total en GPUs como RTX 4090 (24 GB) con cuantizaciones de 4 bits o inferiores, aunque no se dispone de datos de rendimiento para confirmarlo.
- Investigación sobre cuantización: la presencia de GGUF con imatrix lo convierte en un objeto de estudio para analizar el impacto de distintas cuantizaciones en la calidad de salida de un modelo de ~40B.
- Base para ajuste fino: los pesos safetensors permiten, si la licencia lo autoriza, realizar fine-tuning supervisado o LoRA sobre dominios específicos; la licencia pxa-supporter debe revisarse antes de cualquier uso derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 80 GB solo para pesos (39,8B × 2 bytes), más overhead de KV cache; requiere GPU de 80 GB (A100, H100) o múltiples GPUs.
- Cuantización de 8 bits: ~40 GB de VRAM para pesos; viable en A100 80 GB con margen o en dos GPUs de 24 GB.
- Cuantización de 4 bits: ~20-22 GB de VRAM para pesos; podría caber en una RTX 4090 (24 GB) con contexto limitado, aunque no hay confirmación de rendimiento.
- GPUs recomendadas: A100 80 GB, H100 80 GB para precisión completa; RTX 4090, RTX 3090 o A6000 para cuantizaciones de 4-8 bits.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) para GGUF; vLLM o TGI para safetensors si la arquitectura es compatible, aunque no se confirma soporte.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de arquitectura que permitan una comparación rigurosa con alternativas de tamano similar (por ejemplo, modelos densos de ~40B). Cualquier comparación sería especulativa.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated; es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia pxa-supporter: se trata de una licencia propia no estándar; es imprescindible revisar sus términos antes de cualquier uso comercial o redistribución.
- Documentación insuficiente: no se declaran idiomas, contexto, arquitectura ni pipeline, lo que dificulta evaluar su idoneidad para producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad, sesgos o robustez.
- Riesgo de alucinación: no cuantificado; al no haber evaluación publicada, debe asumirse el riesgo habitual de los modelos generativos.
- Tamano del repositorio (1015,5 GB): requiere espacio de almacenamiento considerable y ancho de banda para descargar todas las variantes.
- Sesgos conocidos: no disponible; no se documentan sesgos ni medidas de mitigación.
- Fecha de creación futura en los metadatos (2026-09-27): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/poisonxa/PXA-Supporter-Models
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
