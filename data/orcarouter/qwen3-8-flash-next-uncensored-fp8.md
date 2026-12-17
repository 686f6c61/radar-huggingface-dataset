# orcarouter/Qwen3.8-Flash-Next-Uncensored-FP8

## Resumen

Qwen3.8-Flash-Next-Uncensored-FP8 es una versión cuantizada en FP8 por bloques del modelo Qwen3.8-Flash-Next, publicada por el usuario orcarouter en Hugging Face. Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) con aproximadamente 180.000 millones de parámetros totales, derivado del modelo base Qwen/Qwen3.8-Flash-Next, y que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo y moderación, de ahí la etiqueta "uncensored".

El modelo está orientado a tareas de red teaming, generación de contenido sin restricciones de seguridad, razonamiento multimodal (image-text-to-text) y llamada a funciones. Su relevancia actual radica en que ofrece una alternativa sin censura sobre una arquitectura MoE de última generación con capacidades de visión y razonamiento, cuantizada en FP8 para reducir los requisitos de memoria respecto a los pesos originales en BF16.

La ficha se basa exclusivamente en la información disponible en el Hub de Hugging Face y en los resultados de búsqueda web proporcionados; los datos no disponibles se indican explícitamente como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capacidades de visión y lenguaje; etiquetado como `qwen4_exp` |
| Parametros totales | 179.999.981.459 (~180.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con cuantización por bloques (block-FP8) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (acceso restringido / gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo sigue una arquitectura Mixture-of-Experts (MoE) con soporte multimodal de imagen y texto (pipeline `image-text-to-text`). Los tags del repositorio incluyen `moe`, `vision-language`, `mtp` (multi-token prediction), `reasoning` y `function-calling`, lo que sugiere que el modelo base incorpora predicción multi-token y capacidades de razonamiento y llamada a funciones. El modelo deriva de Qwen/Qwen3.8-Flash-Next y ha sido cuantizado a FP8 por bloques para reducir el tamaño del repositorio a 185,6 GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El proceso de "abliteration" aplicado por el autor elimina los mecanismos de rechazo del modelo base, lo que modifica su comportamiento en materia de seguridad respecto al original. No se detallan innovaciones técnicas adicionales más allá de las inferidas de los tags.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Procesamiento multimodal de imagen y texto (image-text-to-text).
- Llamada a funciones (function calling / tool calling).
- Razonamiento multi-paso y modo de razonamiento (tag `reasoning`).
- Predicción multi-token (MTP) según los tags del repositorio.
- Comportamiento sin censura (abliterated), orientado a red teaming y pruebas de seguridad.
- Compatibilidad con endpoints OpenAI (tag `endpoints_compatible`).
- Capacidades de agente y razonamiento multi-paso inferidas de los tags, sin detalle adicional disponible.

## Casos de uso

- Red teaming y pruebas de seguridad de IA: el modelo, al estar abliterated, permite generar respuestas que el modelo base rechazaría, lo que lo hace adecuado para evaluar la robustez de sistemas de moderación y filtros de contenido en entornos controlados.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con capacidades de tool calling para integrarse con sistemas de gestión de tickets y bases de conocimiento, aunque la longitud de contexto no está documentada.
- Generación de código en producción: el soporte de function calling y razonamiento permite integrarlo en pipelines de CI/CD para generación y revisión de código, con la salvedad de que no se han publicado benchmarks de código.
- Análisis de imágenes y documentos: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinando visión y razonamiento.
- Investigación en alineación y seguridad: al comparar su comportamiento con el modelo base sin abliterar, los investigadores pueden estudiar el efecto de los mecanismos de rechazo en el rendimiento y la utilidad.
- Despliegue como gateway de inferencia: el tag `endpoints_compatible` y su naturaleza FP8 lo hacen apto para servirse detrás de gateways compatibles con OpenAI, como el propio OrcaRouter del autor, con enrutamiento y failover.
- Generación de contenido creativo sin restricciones de moderación en contextos editoriales o de ficción, siempre que se cumplan los términos de la licencia qwen-community-1.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 185,6 GB en FP8, por lo que se requiere un nodo multi-GPU o GPU con al menos ~200 GB de VRAM para cargar los pesos completos en FP8; no se dispone de estimaciones para cuantizaciones adicionales (GGUF, AWQ, etc.).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del modelo, se infiere la necesidad de GPUs de centro de datos (A100/H100 de 80 GB en configuración multi-GPU), aunque esto no está confirmado por el autor.
- Cabe en GPU de consumo: no disponible; el tamaño de 185,6 GB en FP8 excede la VRAM de cualquier GPU de consumo individual (RTX 4090 con 24 GB), por lo que no cabe sin cuantización adicional no documentada.
- Opciones de despliegue: el tag `vllm` sugiere compatibilidad con vLLM; también se indica compatibilidad con `transformers` y `endpoints_compatible`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para construir una comparativa con modelos de la misma categoría. El modelo base Qwen/Qwen3.8-Flash-Next sería el comparable más directo (mismo tamaño y arquitectura, sin abliteration y presumiblemente en BF16), pero no se han proporcionado sus especificaciones detalladas ni benchmarks. No disponible.

## Limitaciones y advertencias

- El modelo ha sido "abliterated", lo que elimina los mecanismos de rechazo y aumenta el riesgo de generar contenido dañino, sesgado o inseguro; debe usarse en entornos controlados y con supervisión.
- Riesgo de alucinación no evaluado; no hay benchmarks publicados que permitan estimar la fiabilidad.
- Idiomas soportados limitados a inglés y chino; no se garantiza un rendimiento adecuado en castellano.
- Licencia qwen-community-1.0 con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face y revisar las restricciones de uso comercial antes de desplegarlo en producción.
- El tamaño de 185,6 GB en FP8 implica requisitos de infraestructura elevados y costes de inferencia significativos.
- No se documentan la longitud de contexto ni el número de parámetros activos, lo que dificulta dimensionar el despliegue.
- La cuantización FP8 por bloques puede introducir degradaciones de precisión respecto al modelo base en BF16, aunque no se han publicado mediciones.
- El autor es un usuario individual (orcarouter) y no se dispone de garantías de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- OrcaRouter (web): https://www.orcarouter.ai/
- OrcaRouter (documentación): https://docs.orcarouter.ai/introduction
