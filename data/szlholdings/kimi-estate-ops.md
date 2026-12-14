# SZLHOLDINGS/kimi-estate-ops

## Resumen

kimi-estate-ops es un modelo de generación de texto y visión publicado por SZLHOLDINGS como activo interno de su infraestructura de IA gobernada ("estate"). Según la model card, se trata de un modelo de 16B parámetros con arquitectura deepseek2, distribuido en formato GGUF con cuantización Q4_K_M y una ventana de contexto declarada de 131.000 tokens. Su propósito declarado no es la investigación abierta sino operar como motor conversacional dentro de un entorno controlado (una máquina Blackwell accesible solo por tailnet mediante Ollama), con doctrina de procedencia y prompts de sistema propios del estate.

El repositorio tiene un interés limitado como modelo de propósito general: no se documentan datos de entrenamiento, composición del dataset, idiomas soportados ni resultados de benchmarks. La model card se centra en la trazabilidad del artefacto (hashes sha256, restauración desde almacenes locales tras la desaparición del repositorio original) y en la verificación de que el GGUF de texto más un proyector de visión separado se ensamblan en un VLM funcional mediante un Modelfile con doble `FROM`.

Es relevante ahora principalmente como ejemplo de práctica de preservación y gobernanza de artefactos: el autor documenta la recuperación del blob desde el store de Ollama del dispositivo y de la caja Blackwell, incluye un Modelfile reproducible y adjunta recibos de verificación. Para un desarrollador externo, el valor práctico es acotado: el modelo solo es utilizable vía Ollama con el ensamblaje de visión, y carece de evaluación pública comparable a la de modelos abiertos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek2 (transformer, según model card) |
| Parametros totales | 15.960.110.208 (aprox. 16B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.000 tokens (131k, según model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (texto) + capa proyectora de visión GGUF separada |
| Proyector de vision | clip, 447,55M parametros, embedding 1152, dimensiones 2048, 618.098.624 bytes |
| Tamano del repositorio | 11,2 GB |
| Libreria | gguf (Ollama) |
| Descargas / likes | 463 / 0 |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como "deepseek2" y describe un modelo de texto de aproximadamente 16B parámetros cuantizado a Q4_K_M en GGUF. No se aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla la innovación técnica interna del transformer más allá de la etiqueta de arquitectura.

La particularidad técnica documentada es el ensamblaje multimodal: el modelo de texto se combina con una capa proyectora de visión (clip, 447,55M parámetros, embedding de 1152 y dimensión 2048) mediante un Modelfile con dos directivas `FROM`, una para el GGUF de texto y otra para el blob del proyector. Según el autor, `ollama create` produce un artefacto con capacidades `completion` y `vision`, verificado de extremo a extremo con un prompt de imagen a través de la API del tailnet. El repositorio incluye un Modelfile para reproducción con parámetros, plantilla y prompt de sistema de doctrina del estate.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Comprensión de imágenes cuando se ensambla con el proyector de visión mediante el Modelfile de doble `FROM`.
- Capacidad declarada de `completion` y `vision` tras `ollama create`.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información (no se listan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible en la información.

## Casos de uso

- Operaciones internas del estate SZL: el modelo está diseñado para ejecutarse en la caja Blackwell del estate a través del rail Ollama restringido a tailnet; su caso de uso primario es servir consultas conversacionales internas con contexto largo de hasta 131k tokens.
- Asistencia con documentos extensos: la ventana de 131k tokens permite introducir contratos, expedientes o informes completos en una sola pasada para resumen y extracción, siempre que se despliegue en hardware con memoria suficiente para Q4_K_M.
- Inspección de imágenes en flujos operativos: con el proyector de visión ensamblado, puede responder preguntas sobre capturas, planos o fotografías dentro de un pipeline de revisión documental.
- Despliegue local air-gapped: al distribuirse como GGUF y ejecutarse con Ollama, encaja en entornos sin salida a Internet donde no se permite llamar a APIs externas.
- Reproducción y auditoría de artefactos: el Modelfile incluido y los hashes sha256 permiten reconstruir el modelo de forma verificable, útil en equipos que necesitan cadena de custodia del binario.
- Prototipado rápido en Ollama: `ollama pull hf.co/SZLHOLDINGS/kimi-estate-ops` permite probar el modelo en local para validar si el ensamblaje texto+visión cubre una necesidad concreta antes de invertir en infraestructura.
- Base para experimentos de gobernanza de IA: el patrón de recibos de verificación y doctrina de sistema puede reutilizarse como plantilla en proyectos que exigen procedencia medible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 11,2 GB y el GGUF está en Q4_K_M, por lo que se necesita al menos ese espacio más overhead de contexto; con 131k tokens de ventana la caché KV eleva sustancialmente el consumo y no se dispone de cifra oficial.
- GPU recomendadas: el autor menciona una "caja Blackwell" como plataforma de producción; no se especifica modelo exacto.
- Cabe en GPU de consumo: probablemente en GPUs con 16-24 GB para contexto corto en Q4_K_M, aunque no está confirmado por el autor.
- Opciones de despliegue: Ollama (documentado, con `ollama pull` y `ollama create`); vLLM, llama.cpp, TGI u otros no están documentados para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos ni datos de rendimiento que permitan establecer una comparativa rigurosa con alternativas de 16B o con VLMs de tamaño similar.

## Limitaciones y advertencias

- Ausencia total de evaluación pública: no hay benchmarks, por lo que no puede validarse su calidad frente a modelos abiertos comparables.
- Idiomas no declarados: no se especifica qué lenguas cubre, lo que impide asumir un rendimiento correcto en castellano.
- Origen del artefacto: la model card indica que el repositorio original desapareció (404) y que esta copia se restauró desde almacenes locales de Ollama; conviene verificar los hashes antes de confiar en el binario.
- Dependencia del ensamblaje: la funcionalidad de visión requiere combinar el GGUF de texto con el blob del proyector mediante un Modelfile específico; usarlo solo como texto pierde la capacidad multimodal.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; al no haber evaluación, el riesgo es indeterminado.
- Licencia apache-2.0: permite uso comercial, pero el autor lo describe como activo gobernado del estate SZL, sin que se detallen restricciones adicionales de uso.
- Soporte y mantenimiento: no hay evidencia de mantenimiento continuo ni de comunidad (0 likes, 463 descargas), lo que limita la resolución de incidencias en producción.
- Contexto de 131k: requiere hardware con memoria suficiente; no se documenta el impacto en latencia ni la degradación de calidad a contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/kimi-estate-ops
- Recibos de verificación citados (rutas internas del autor, no enlaces públicos verificables): mesh/2026-12-12/ouroboros/lap136y-blackwell-production/ (commit f94fa8bb), mesh/2026-12-12/ouroboros/lap136y-fullproduction/ (commit d1bde239), mesh/2026-12-13/ouroboros/lap136y-vision-assembly/
- Dataset de wave-logs mencionado: no disponible como enlace público
