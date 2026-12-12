# nin1996/Huihui-gemma-4-12B-it-abliterated

## Resumen

Huihui-gemma-4-12B-it-abliterated es una variante "abliterated" (sin rechazos) del modelo multimodal google/gemma-4-12B-it, publicada por el usuario nin1996 en Hugging Face y derivada del trabajo original de huihui-ai. El proceso de abliteracion elimina la direccion de rechazo en el espacio de activaciones del modelo, de modo que este deja de negarse a responder ante peticiones que el modelo base filtraria. La model card indica que se han ablacionado tanto el modo thinking como el modo no-thinking, y que solo se han modificado las capas 23 a 28.

El modelo conserva la arquitectura y el peso del Gemma 4 12B instruct original: 11.959.730.224 parametros (aproximadamente 12B), pipeline any-to-any (entrada y salida multimodales, etiquetado como image-text-to-text) y pesos en safetensors de aproximadamente 24 GB en fp16. Al ser un derivado directo, hereda las capacidades del Gemma 4 12B it: generacion de texto, razonamiento, codigo y comprension de imagenes.

Su relevancia es doble: por un lado, permite investigar el comportamiento de un modelo sin capa de rechazo manteniendo el resto de capacidades intactas; por otro, sirve como caso de estudio de las tecnicas de abliteracion aplicadas a modelos multimodales de ultima generacion. La licencia declarada es Apache 2.0, aunque la model card enlaza a la licencia especifica de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, tag `gemma4_unified`); detalles internos no disponibles |
| Parametros totales | 11.959.730.224 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo incluye safetensors en precision original (aproximadamente 24 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune derivado de google/gemma-4-12B-it mediante abliteracion, una tecnica que identifica la direccion de activacion asociada a los rechazos y la resta de los pesos, sin reentrenamiento supervisado adicional. Segun la model card, la intervencion se limita a las capas 23 a 28 y afecta tanto al modo thinking como al modo no-thinking. La implementacion se basa en el proyecto remove-refusals-with-transformers, que el autor describe como una prueba de concepto "cruda" que no utiliza TransformerLens.

No se dispone de informacion sobre el dataset de entrenamiento original de Gemma 4 12B it, el numero de tokens, la composicion de datos ni las fases de RLHF o DPO aplicadas por Google. Tampoco se detalla la innovacion arquitectonica concreta del modelo base mas alla de su caracter multimodal any-to-any. La model card advierte que los pesos de la primera version publicada de google/gemma-4-12B-it tenian problemas y que este derivado fue re-ablacionado y resubido.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y no-thinking (ambos modos ablacionados).
- Procesamiento multimodal any-to-any: entrada de imagen y texto, salida de texto (pipeline image-text-to-text).
- Generacion de codigo y matematicas, heredadas del modelo base instruct.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: ausencia de rechazos por abliteracion, orientada a investigacion sobre alineacion y filtros de seguridad.

## Casos de uso

- Investigacion sobre alineacion y seguridad: comparar las respuestas del modelo ablacionado con las de google/gemma-4-12B-it para medir el efecto de eliminar la direccion de rechazo en capas 23 a 28, en entornos controlados de laboratorio.
- Analisis de robustez de filtros: evaluar como cambia la tasa de rechazos y la calidad de respuesta en un modelo multimodal de 12B tras la abliteracion, como base para disenar mejores mecanismos de seguridad.
- Pruebas de red teaming: generar respuestas sin filtro para identificar categorias de contenido sensible que un despliegue real deberia bloquear, con revision manual obligatoria.
- Experimentos de interpretabilidad: estudiar el efecto de la ablacion selectiva de capas en un transformer multimodal, comparando activaciones y salidas con el modelo base.
- Evaluacion de pipelines multimodales: probar integraciones image-text-to-text con transformers en entornos de investigacion, verificando que la abliteracion no degrada la comprension de imagenes.
- Docencia y demostraciones: ilustrar en cursos o talleres que es la abliteracion y que riesgos introduce, siempre en entornos aislados y con advertencias explicitas.
- Despliegue local con Ollama: el autor publica la variante huihui_ai/gemma-4-abliterated:12b para pruebas rapidas en maquina local, util para experimentacion sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 32 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 12-14 GB; en 4 bits, aproximadamente 7-9 GB (estimaciones a partir del numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para fp16 sin cuantizar; RTX 4090 (24 GB) para fp16 ajustado o cuantizacion de 8 bits; RTX 3090 y GPUs con 16-24 GB para cuantizacion de 4-8 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y similares con cuantizacion; en fp16 completo requiere 24 GB o mas solo para pesos.
- Opciones de despliegue: transformers (libreria declarada), Ollama (variante oficial del autor), y potencialmente vLLM o llama.cpp si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| nin1996/Huihui-gemma-4-12B-it-abliterated | 11,96B | no disponible | si (any-to-any) | apache-2.0 | Abliterado en capas 23-28; sin benchmarks publicados |
| google/gemma-4-12B-it | 11,96B | no disponible | si (any-to-any) | licencia Gemma 4 | Modelo base con filtros de seguridad intactos |
| huihui_ai/gemma-4-abliterated:12b | 11,96B | no disponible | si | apache-2.0 | Variante Ollama del mismo trabajo de huihui-ai |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Filtrado de seguridad significativamente reducido: puede generar contenido sensible, controvertido o inapropiado; el autor recomienda revision manual y uso solo en investigacion o entornos controlados.
- No apto para todas las audiencias ni para aplicaciones publicas o que requieran alta seguridad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- La abliteracion puede degradar capacidades del modelo base; no hay benchmarks que confirmen que el rendimiento se mantiene intacto.
- Ambiguedad de licencia: se declara apache-2.0 pero se enlaza la licencia de Gemma 4 de Google; verificar los terminos reales antes de uso comercial.
- Idiomas soportados y longitud de contexto no documentados.
- La model card advierte de que los pesos originales de Gemma 4 12B it tenian problemas; asegurarse de descargar la version re-ablacionada.
- El autor declina responsabilidad sobre las consecuencias de su uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nin1996/Huihui-gemma-4-12B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Variante Ollama: https://ollama.com/huihui_ai/gemma-4-abliterated:12b
- Releases de Ollama: https://github.com/ollama/ollama/releases/
- Ko-fi del autor original: https://ko-fi.com/huihuiai
