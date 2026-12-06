# ryzrAI/Retina_35B

## Resumen

Retina 35B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Virtual Eyes y distribuido en Hugging Face bajo el identificador ryzrAI/Retina_35B. Está especializado en ciberseguridad y diseñado para soportar flujos de trabajo agénticos de largo horizonte, es decir, tareas que requieren múltiples pasos de razonamiento y uso de herramientas a lo largo de muchas interacciones. La arquitectura declarada es Qwen 3.5, con 41 capas y 256 expertos totales de los cuales 8 se activan por token.

El modelo cuenta con 35.505.251.456 parámetros totales (aproximadamente 35,5 mil millones) y unos 3 mil millones de parámetros activos por token, lo que lo sitúa en la categoría A3B. Su contexto nativo alcanza los 262.144 tokens, una ventana considerable para tareas de análisis de documentos extensos, auditoría de código o conversaciones multi-turno prolongadas. Se distribuye únicamente en formato GGUF cuantizado Q4_K_M, orientado a inferencia con llama.cpp y llama-server.

Su relevancia actual radica en la combinación de una ventana de contexto muy amplia, un perfil de activación reducido que abarata la inferencia y una especialización declarada en ciberseguridad, un nicho donde los modelos generalistas suelen carecer de profundidad técnica. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5, mezcla de expertos (MoE) |
| Parametros totales | 35.505.251.456 (aprox. 35,5 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Capas | 41 |
| Expertos | 256 totales, 8 activos por token |
| Tamano del repositorio | 21,7 GB |
| Descargas | 89 |
| Fecha de creacion | 2026-11-24 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos basado en Qwen 3.5, con 41 capas y 256 expertos por capa, de los cuales se activan 8 por token. Este esquema de enrutamiento disperso permite mantener un coste computacional por token cercano al de un modelo de 3 mil millones de parámetros, mientras el modelo conserva una capacidad de representación de 35,5 mil millones. El contexto nativo de 262.144 tokens sugiere el uso de mecanismos de atención eficiente o posicional escalables, aunque la model card no detalla la implementación concreta.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni las técnicas de alineación empleadas. La model card únicamente menciona la especialización en ciberseguridad y el soporte para flujos agénticos de largo horizonte, sin aportar detalles sobre cómo se logró esa especialización. Tampoco se documenta ninguna innovación técnica adicional como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, con soporte de plantilla de chat Jinja y endpoint compatible con la API de chat completions de OpenAI.
- Razonamiento multi-paso y flujos agénticos de largo horizonte, según la especialización declarada por el autor.
- Especialización en ciberseguridad: análisis de amenazas, revisión de configuraciones, interpretación de logs y tareas afines.
- Soporte de contexto muy largo (262.144 tokens), adecuado para documentos extensos y conversaciones prolongadas.
- Posible soporte multimodal (visión) mediante un proyector multimodal externo cargado con `--mmproj`, aunque el proyector no se incluye en el repositorio.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Análisis de incidentes de seguridad: el modelo puede procesar logs extensos y correlacionar eventos a lo largo de una ventana de 262.144 tokens, lo que permite reconstruir cadenas de ataque sin truncar el contexto.
- Revisión de código en busca de vulnerabilidades: con un perfil de activación de 3 mil millones de parámetros, se puede desplegar en servidores modestos para auditar repositorios completos en una sola pasada de contexto.
- Asistente de operaciones SOC: conversaciones multi-turno con analistas donde el modelo mantiene el hilo de investigaciones largas y puede invocarse mediante la API compatible con OpenAI.
- Automatización de respuesta a incidentes: flujos agénticos que encadenan consultas a herramientas (escaneo, consulta de bases de datos de CVEs) aprovechando el soporte de largo horizonte declarado.
- Generación de informes técnicos de seguridad: redacción de resúmenes y recomendaciones a partir de grandes volúmenes de evidencia recopilada en el contexto.
- Despliegue local en entornos air-gapped: al distribuirse en GGUF y ejecutarse con llama.cpp, puede operar sin conexión en infraestructuras aisladas, algo habitual en equipos de seguridad.
- Formación y simulación: generación de escenarios de amenaza y ejercicios de mesa para equipos de respuesta, con contexto suficiente para mantener coherencia a lo largo de sesiones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 21,7 GB, por lo que se necesita al menos esa cantidad de memoria (GPU o RAM) para cargarlo.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para margen holgado con contexto largo. La cuantización Q4_K_M permite caber en GPUs consumer de 24 GB (RTX 3090, RTX 4090) si se reduce el contexto o se usa offloading parcial.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con 24 GB, aunque el contexto completo de 262.144 tokens requerirá memoria KV adicional considerable y probablemente offloading a RAM del sistema.
- Opciones de despliegue: llama.cpp y llama-server (soporte oficial documentado), así como cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles. El perfil A3B (3 mil millones de parámetros activos) sugiere un throughput superior al de un modelo denso de 35 mil millones, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Retina 35B | 35,5 mil millones | ~3 mil millones | 262.144 | no disponible | GGUF |
| Qwen3-30B-A3B | 30,5 mil millones | ~3 mil millones | 262.144 (con extension) | Apache 2.0 | safetensors, GGUF |
| Mixtral 8x7B | 46,7 mil millones | ~12,9 mil millones | 32.768 | Apache 2.0 | safetensors, GGUF |

La comparación con Qwen3-30B-A3B es la más directa por arquitectura y perfil de activación, aunque no se dispone de datos de rendimiento de Retina 35B que permitan una comparación cuantitativa. Frente a Mixtral 8x7B, Retina 35B ofrece un contexto mucho mayor y un coste de activación menor, pero carece de licencia declarada y de benchmarks publicados.

## Limitaciones y advertencias

- No se especifica la licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue en producción.
- No hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación no evaluado: al no publicarse benchmarks, no hay evidencia cuantitativa de fiabilidad.
- La especialización en ciberseguridad no está respaldada por evaluaciones públicas; debe validarse internamente antes de confiar en el modelo para tareas críticas.
- Solo se distribuye una cuantización Q4_K_M, lo que limita el ajuste fino de precisión y rendimiento.
- El soporte de visión requiere un proyector multimodal externo no incluido en el repositorio.
- El contexto completo de 262.144 tokens exige una gestión cuidadosa de la memoria KV; en GPUs consumer puede requerir offloading y degradar la latencia.
- El modelo tiene muy poca tracción (89 descargas, 0 likes) y fue publicado recientemente, por lo que carece de validación comunitaria.
- No se documentan idiomas soportados; el rendimiento en castellano es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/ryzrAI/Retina_35B
