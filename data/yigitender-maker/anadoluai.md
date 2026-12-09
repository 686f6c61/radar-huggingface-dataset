# yigitender-maker/AnadoluAI

## Resumen

AnadoluAI es un modelo de lenguaje publicado en Hugging Face por el usuario yigitender-maker bajo licencia Apache 2.0. Se distribuye en formato GGUF, lo que indica que está pensado para inferencia local mediante herramientas como llama.cpp u Ollama, y lleva la etiqueta "endpoints_compatible" y "conversational", lo que sugiere que está orientado a diálogo. El repositorio tiene un tamaño de 1,8 GB y, según los datos de safetensors, cuenta con 1.720.574.976 parámetros totales (aproximadamente 1,72 mil millones).

La model card publicada es prácticamente vacía: solo contiene la declaración de licencia, sin información sobre arquitectura, datos de entrenamiento, contexto, idiomas ni benchmarks. Esto limita enormemente la evaluación técnica del modelo, y cualquier dato no confirmado debe tratarse como no disponible.

Por su tamaño (1,7B) y su empaquetado en GGUF, el modelo encaja en la categoría de modelos pequeños para despliegue en hardware de consumo, pero la ausencia de documentación impide verificar su calidad, sus capacidades reales o su procedencia (si es un fine-tuning de otro modelo base o un entrenamiento desde cero). Es relevante únicamente como objeto de exploración, no como candidato para producción sin una evaluación empírica propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.720.574.976 (≈1,72B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (el repo se distribuye en GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 1,8 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en la model card ni en los metadatos disponibles. El recuento de parámetros (1,72B) y el formato GGUF son compatibles con un transformer denso de escala pequeña, pero no se confirma ni el tipo de atención, ni la longitud de contexto nativa, ni si emplea técnicas como GQA o decodificación especulativa.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, idiomas), sobre si hubo ajuste supervisado, RLHF o DPO, ni sobre el modelo base del que pudiera derivarse. Toda esta sección debe considerarse no disponible hasta que el autor publique documentación técnica.

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" sugiere uso en diálogo multi-turno, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse a través de infraestructura de inferencia estándar de Hugging Face.
- Inferencia local en GGUF: apto para motores compatibles con este formato.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado local de chatbots: al distribuirse en GGUF y con 1,7B de parámetros, puede cargarse en un portátil con llama.cpp u Ollama para experimentar con interfaces conversacionales sin depender de la nube.
- Pruebas de integración de endpoints: la etiqueta "endpoints_compatible" permite usarlo como modelo de prueba en pipelines que consumen la API de inferencia de Hugging Face antes de migrar a un modelo mayor.
- Evaluación comparativa interna: sirve como referencia de línea base en pruebas A/B de calidad conversacional frente a otros modelos pequeños, siempre que se validen sus respuestas de forma empírica.
- Filtrado y clasificación de texto simple: con 1,7B de parámetros puede emplearse en tareas de etiquetado o resumen de fragmentos cortos en entornos con recursos limitados, previa verificación de su calidad.
- Educación y experimentación: útil en cursos o talleres sobre despliegue de modelos GGUF, cuantización y servidores de inferencia locales.
- Generación de texto asistida en aplicaciones de escritorio: integrable en editores o herramientas ofimáticas que requieran un modelo pequeño y sin conexión, asumiendo la necesidad de revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,72B de parámetros, una cuantización Q4_K_M ocuparía aproximadamente 1,0-1,2 GB de memoria; en FP16 serían unos 3,4 GB. El repo GGUF de 1,8 GB es coherente con una cuantización de 8 bits o similar, aunque el nivel exacto no se especifica.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones bajas; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutarlo con holgura. También es viable en CPU.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas consumer actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; también endpoints de Hugging Face por la etiqueta "endpoints_compatible".
- Latencia y throughput: no disponibles; dependerán del hardware y de la cuantización concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| AnadoluAI | ≈1,72B | no disponible | Apache 2.0 | GGUF | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, ampliamente documentado |
| Llama 3.2-1B-Instruct | 1,24B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Hugging Face, con restricciones de uso |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | safetensors, GGUF | Hugging Face, con model card detallada |

La comparación se basa en el tamaño y la licencia; no hay datos de rendimiento de AnadoluAI que permitan contrastar calidad. Los tres alternativos cuentan con documentación técnica y benchmarks publicados, a diferencia de este modelo.

## Limitaciones y advertencias

- Model card vacía: no hay información sobre arquitectura, entrenamiento, idiomas ni contexto, lo que impide evaluar su idoneidad para cualquier tarea concreta.
- Riesgo de alucinación: sin datos de entrenamiento ni evaluaciones, el riesgo es desconocido y potencialmente alto en modelos pequeños sin ajuste documentado.
- Sesgos: no se han documentado sesgos ni la composición del corpus, por lo que no pueden evaluarse.
- Idiomas: se desconoce si soporta castellano u otros idiomas; no debe asumirse multilingüismo.
- Licencia: Apache 2.0 permite uso comercial, pero al no haber documentación sobre el origen de los datos de entrenamiento, persiste incertidumbre sobre posibles reclamaciones de terceros.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni validación externa.
- Producción: no recomendado sin una evaluación empírica previa de calidad, latencia y seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yigitender-maker/AnadoluAI
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
