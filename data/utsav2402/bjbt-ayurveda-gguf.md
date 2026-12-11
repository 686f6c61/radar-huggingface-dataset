# utsav2402/bjbt-ayurveda-gguf

## Resumen

BJBT Ayurveda GGUF es una cuantización independiente en formato GGUF del modelo bharatgenai/AyurParam, un modelo de lenguaje de aproximadamente 2.860 millones de parámetros orientado al dominio de la medicina ayurvédica. La publicación la firma el usuario utsav2402 y no cuenta con el respaldo de BharatGen, el desarrollador original del modelo base. El repositorio ofrece dos variantes cuantizadas con llama.cpp, Q4_K_M y Q5_K_M, pensadas para ejecución local en hardware de consumo mediante llama.cpp u Ollama.

El interés de esta ficha reside en que empaqueta un modelo de dominio especializado (ayurveda) en un formato ligero y desplegable sin GPU de gama alta, con pesos de 1,70 GiB y 1,94 GiB respectivamente. Al derivar de AyurParam, hereda la orientación conversacional y el enfoque en terminología y conocimiento ayurvédico del modelo original, aunque la model card del cuantizador no aporta detalles sobre arquitectura, datos de entrenamiento ni evaluación.

La información disponible es escasa: el autor solo documenta el proceso de cuantización, los tamaños de archivo y los checksums SHA-256. Cualquier dato sobre contexto, idiomas o rendimiento debe remitirse al modelo base o marcarse como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de bharatgenai/AyurParam; presumiblemente transformer decoder-only) |
| Parametros totales | 2.860.673.024 (2,86 mil millones) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base AyurParam en la documentación proporcionada; el recuento de parámetros (2.860.673.024) y el pipeline conversacional sugieren un transformer decoder-only de tamaño pequeño-medio, pero no se confirma. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo único documentado es el proceso de cuantización: los pesos se convirtieron a GGUF con llama.cpp en dos variantes (Q4_K_M y Q5_K_M), con checksums SHA-256 publicados para verificar la integridad de los archivos. El cuantizador declara explícitamente que se trata de una conversión independiente, no revisada ni avalada por BharatGen.

## Capacidades

- Generación de texto conversacional en el dominio de la medicina ayurvédica, según la orientación del modelo base.
- Respuesta a preguntas sobre terminología, conceptos y prácticas ayurvédicas (inferido de la especialización del modelo base; no verificado en la documentación del cuantizador).
- Ejecución local mediante llama.cpp y formatos compatibles (Ollama, endpoints compatibles según los tags).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de consulta ayurvédica en local: desplegar la variante Q4_K_M (1,70 GiB) en un portátil para responder preguntas sobre doshas, hierbas y rutinas, sin conexión a internet y con coste de inferencia nulo.
- Prototipado de chatbots de bienestar: usar el modelo como base para un asistente conversacional de dominio restringido, aprovechando su tamaño reducido para iterar rápidamente en desarrollo.
- Educación y divulgación: integrar el modelo en una aplicación que explique conceptos ayurvédicos a estudiantes, con la ventaja de que los pesos caben en memoria de GPU de consumo.
- Investigación en modelos de dominio: servir como punto de partida para experimentos de fine-tuning o evaluación sobre conocimiento especializado en medicina tradicional india.
- Despliegue en entornos con recursos limitados: la variante Q5_K_M (1,94 GiB) permite mayor fidelidad de pesos en equipos con 4-6 GB de VRAM o incluso CPU.
- Filtrado y clasificación de textos ayurvédicos: usar el modelo para etiquetar o resumir documentación del dominio en pipelines locales, dado su bajo coste de ejecución.
- Pruebas de pipelines llama.cpp: validar flujos de cuantización, carga de GGUF y compatibilidad con endpoints antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M requiere aproximadamente 2-3 GB de VRAM; Q5_K_M, aproximadamente 2,5-3,5 GB (estimación por tamaño de archivo más overhead de contexto).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bjbt-ayurveda-gguf (Q4_K_M) | 2,86 mil M | no disponible | Apache 2.0 | GGUF en HF |
| bharatgenai/AyurParam (original) | 2,86 mil M | no disponible | no disponible en esta ficha | Pesos originales en HF |
| Modelos generalistas de ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3 mil M | 128K en algunos casos | licencias variables | GGUF y safetensors |

La comparación con modelos generalistas de tamaño similar es solo orientativa: este modelo está especializado en ayurveda y no se dispone de datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluación; no es posible valorar la fiabilidad factual del modelo.
- Riesgo de alucinación elevado en un dominio médico: no debe usarse como fuente de consejo sanitario sin supervisión profesional.
- Contexto e idiomas no declarados; el rendimiento fuera del dominio ayurvédico o en castellano es desconocido.
- Cuantización independiente no avalada por BharatGen; posibles degradaciones de calidad respecto al modelo original, especialmente en Q4_K_M.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base AyurParam antes de desplegar en producción.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso real.

## Enlaces

- Hugging Face: https://huggingface.co/utsav2402/bjbt-ayurveda-gguf
- Modelo base: https://huggingface.co/bharatgenai/AyurParam
