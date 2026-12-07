# v3gax/Qwen3-Coder-Next-Uncensored-CYBER-Q6-GGUF

## Resumen

Qwen3-Coder-Next-Uncensored-CYBER-Q6-GGUF es una cuantización Q6_K en formato GGUF del modelo Qwen3-Coder-Next, publicado por el usuario v3gax. Se trata de una variante "abliterated" (con las capas de rechazo suavizadas o eliminadas) del modelo base de Qwen, recalibrada mediante una imatrix específica para dominios de ciberseguridad y red-team. El modelo está pensado exclusivamente para investigación de seguridad autorizada y pruebas de penetración.

El modelo base Qwen3-Coder-Next emplea una arquitectura qwen3next de tipo Mixture-of-Experts con 79.674.391.296 parámetros totales (aproximadamente 80B) y unos 3B parámetros activos por token, lo que lo sitúa en la categoría de modelos MoE eficientes en cómputo de inferencia. La cuantización Q6_K mantiene todos los expertos en Q6_K con la capa de salida en Q8_0, generando un archivo de aproximadamente 61 GiB.

La relevancia de esta ficha radica en que combina un modelo de código de gran escala con un ajuste orientado a tareas ofensivas y una licencia Apache-2.0 heredada del modelo base. No obstante, el número de descargas y likes es cero en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3next (Mixture-of-Experts, transformer) |
| Parametros totales | 79.674.391.296 (~80B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens (según el ejemplo de ejecución con `-c 131072`; no confirmado como máximo oficial) |
| Tipos de cuantizacion | Q6_K (expertos) + Q8_0 (capa de salida); imatrix de ciberseguridad |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura qwen3next, una variante Mixture-of-Experts del transformer de Qwen con aproximadamente 80B parámetros totales y unos 3B activos por token. La model card indica explícitamente que esta variante no incluye tabla de n-gram, un detalle relevante para el comportamiento de decodificación especulativa en algunas implementaciones MoE.

El proceso de creación documentado por el autor consiste en: (1) partir del modelo Qwen3-Coder-Next, (2) aplicar una técnica de "abliteration" para reducir los mecanismos de rechazo, y (3) recalibrar la cuantización Q6_K mediante una imatrix específica de ciberseguridad. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO en esta variante concreta. La innovación técnica destacable es la calibración con imatrix orientada a dominio, que busca preservar la precisión en tokens y patrones típicos de textos de seguridad.

## Capacidades

- Generación de texto y código con foco en tareas de programación y scripting.
- Razonamiento multi-paso orientado a análisis técnico y de seguridad.
- Capacidades de ciberseguridad y red-team: generación de payloads, análisis de vulnerabilidades, explicación de técnicas de explotación (según la intención declarada del autor).
- Comportamiento "abliterated": menor tendencia a rechazar solicitudes por políticas de contenido.
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación de seguridad autorizada: el modelo puede asistir en la redacción de informes de pentesting y en la explicación de vectores de ataque dentro de un entorno controlado, aprovechando su calibración imatrix específica de ciberseguridad.
- Análisis de código malicioso: dado su origen en un modelo de código, puede emplearse para revisar y comentar muestras de código sospechoso en laboratorios aislados.
- Formación y concienciación en seguridad: generación de escenarios de simulación y material didáctico sobre técnicas de ataque y defensa, con la salvedad de que el modelo no filtra contenido por políticas.
- Automatización de tareas de red-team en entornos de laboratorio: generación de scripts de reconocimiento y explotación contra infraestructuras propias o con autorización explícita.
- Asistencia a equipos SOC: apoyo en la interpretación de alertas y en la redacción de reglas de detección, aunque requiere validación humana por riesgo de alucinación.
- Desarrollo de herramientas de seguridad: generación de código auxiliar para pipelines de análisis estático o dinámico, integrable vía llama.cpp en flujos locales.
- Despliegue local air-gapped: al ser GGUF y ejecutable con llama.cpp, puede correr en máquinas sin conexión, lo que encaja con requisitos de confidencialidad en investigación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q6_K ocupa aproximadamente 61 GiB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM+VRAM combinadas) para cargarlo completo.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para carga completa en VRAM.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB (RTX 4090) ni de 48 GB; requeriría offloading parcial a RAM del sistema, con la consiguiente penalización de velocidad.
- Opciones de despliegue: llama.cpp (`llama-server` o `llama-cli`), y por extensión frontends compatibles como Ollama o LM Studio si aceptan el GGUF. vLLM y TGI no soportan GGUF de forma nativa para esta arquitectura.
- Parámetros de ejecución sugeridos por el autor: `llama-server -m <archivo>.gguf -c 131072 -fa on -ngl 99` (flash attention activada y todas las capas en GPU).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Coder-Next-Uncensored-CYBER-Q6-GGUF (este) | ~80B totales, ~3B activos | 131.072 (según ejemplo) | GGUF Q6_K | Apache-2.0 | Variante abliterated con imatrix de ciberseguridad |
| Qwen/Qwen3-Coder-Next (base) | ~80B totales, ~3B activos | no disponible | safetensors | Apache-2.0 | Modelo original sin abliteration ni cuantización |
| Otras cuantizaciones GGUF del mismo base | ~80B totales, ~3B activos | no disponible | GGUF (Q4, Q5, Q8, etc.) | Apache-2.0 | Sin calibración imatrix de ciberseguridad |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de mecanismos de rechazo implica que puede generar contenido dañino, ilegal o peligroso sin filtros. Su uso debe restringirse a investigación autorizada.
- Riesgo elevado de alucinación en afirmaciones técnicas de seguridad; requiere verificación humana.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto máxima no confirmada oficialmente; los 131.072 tokens provienen del ejemplo de ejecución del autor.
- Licencia Apache-2.0 permite uso comercial, pero el uso en ciberseguridad ofensiva puede contravenir legislación local (por ejemplo, en España, el Código Penal y la normativa de ciberseguridad). La responsabilidad legal recae en el usuario.
- Sin validación comunitaria (0 descargas, 0 likes): no hay evidencia de calidad ni de integridad del archivo más allá de la model card.
- El tamaño de 61 GiB limita el despliegue en hardware de consumo y complica el ajuste fino posterior.
- La imatrix de ciberseguridad puede degradar el rendimiento en dominios generales respecto a una cuantización estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v3gax/Qwen3-Coder-Next-Uncensored-CYBER-Q6-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- llama.cpp (repositorio oficial): https://github.com/ggerganov/llama.cpp
