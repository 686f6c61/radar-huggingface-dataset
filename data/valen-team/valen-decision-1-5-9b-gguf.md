# Valen-Team/Valen-Decision-1.5-9B-GGUF

## Resumen

Valen-Decision-1.5-9B-GGUF es la conversión a formato GGUF del modelo Valen-Decision-1.5-9B, desarrollado por Valen-Team y construido sobre Qwen/Qwen3.5-9B. No es un modelo generativo al uso: está especializado en tareas de decisión y clasificación estructurada, devolviendo probabilidades para preguntas de tipo `choice`, `score`, `noul` y `bbox` en una sola pasada de inferencia, tanto sobre texto como sobre imágenes y vídeo. El modelo resuelve problemas de clasificación de mensajes de clientes, verificación de requisitos en imágenes e identificación de acciones en vídeo, con salida tipada y probabilística en lugar de texto libre.

Con 7.948.259.117 parámetros y licencia Apache 2.0, el modelo se distribuye en este repositorio únicamente como pesos GGUF (F32 y Q8_0) más un fichero de visión separado, pensados para el runtime propio de Valen basado en llama.cpp (versión 0.2.0). La relevancia actual radica en su enfoque de "modelo de decisión": frente a los LLM conversacionales que generan texto y requieren post-procesado, Valen-Decision devuelve directamente distribuciones de probabilidad sobre criterios definidos por el usuario, lo que simplifica la integración en pipelines de producción con requisitos de fiabilidad y trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B con atención bidireccional por bloques (block-bidirectional attention) y cabeza de grounding para bbox |
| Parametros totales | 7.948.259.117 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de servido usa `-c 4096`) |
| Tipos de cuantizacion | F32, Q8_0 (texto); F32 (visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F32 y Q8_0 para texto; vision-native-limits-F32.gguf para visión) |

Tamaños de fichero publicados:

| Fichero | Uso | Tamaño |
|---|---|---|
| `Valen-Decision-1.5-9B-Q8_0.gguf` | Texto (recomendado para empezar) | 7.91 GiB |
| `Valen-Decision-1.5-9B-F32.gguf` | Texto a precisión completa | 29.62 GiB |
| `vision-native-limits-F32.gguf` | Visión para peticiones de imagen y bbox | 1.70 GiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y añade dos modificaciones técnicas destacables: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para predicción de cajas delimitadoras (bbox). El resultado es un modelo que, en un único forward pass, devuelve probabilidades para preguntas de tipo `choice`, `score`, `noul` y `bbox`, es decir, clasificación por opciones, puntuación, preguntas de sí/no y localización espacial de objetos. La arquitectura conserva el backbone transformer del modelo base, con 7.948 millones de parámetros.

Los datos de entrenamiento de Valen-Decision-1.5 no son públicos, según indica la propia model card. No se especifica el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El código de entrenamiento sí está publicado en el repositorio de GitHub del equipo, lo que permite reentrenar o afinar el modelo con datos propios. La inferencia se realiza mediante el runtime GGUF propio de Valen (versión 0.2.0), basado en llama.cpp, que expone los endpoints `/v1/systemone` y `/v1/decisions`.

## Capacidades

- Clasificación de texto con probabilidades por criterio: preguntas de tipo `choice` con opciones definidas por el usuario.
- Puntuación (`score`) de entradas según criterios numéricos o escalas.
- Preguntas de sí/no (`noul`).
- Localización espacial de objetos mediante preguntas de tipo `bbox`, con caja delimitadora y confianza asociada.
- Procesamiento de imágenes (pipeline image-text-to-text) para verificación de requisitos visuales.
- Identificación de acciones en vídeo (según la descripción del modelo).
- Salida estructurada y tipada (structured output) con probabilidades, no texto libre.
- Evaluación de la petición completa en una sola pasada de inferencia.
- Soporte de estado compartido (shared-state) para peticiones con contexto de conversación.
- Capacidad de fine-tuning con datos propios gracias al código de entrenamiento publicado.

## Casos de uso

- **Enrutamiento de tickets de atención al cliente**: el modelo clasifica mensajes entrantes en categorías definidas por el equipo (facturación, soporte técnico, reclamación) devolviendo probabilidades por categoría, lo que permite aplicar umbrales de confianza y derivar a revisión humana los casos ambiguos.
- **Moderación y análisis de sentimiento en una pasada**: con preguntas de tipo `choice` sobre criterios como positivo/negativo, el modelo evalúa cada mensaje en un único forward pass, reduciendo la latencia frente a enfoques generativos con post-procesado.
- **Verificación de imágenes de producto**: combinando el fichero de texto con `vision-native-limits-F32.gguf`, el modelo comprueba si una imagen cumple requisitos (presencia de producto, fondo correcto, calidad) mediante preguntas de tipo `choice` o `noul`.
- **Detección y localización de objetos en imágenes**: las preguntas de tipo `bbox` devuelven caja delimitadora y confianza, útil para screening automatizado de catálogos o control de calidad visual.
- **Etiquetado de acciones en vídeo**: el modelo identifica acciones relevantes en vídeo, aplicable a pipelines de indexación de contenido o moderación de material audiovisual.
- **Extracción de decisiones estructuradas en pipelines de datos**: al devolver probabilidades tipadas en lugar de texto, la salida se integra directamente en sistemas de decisión automática sin necesidad de parseo adicional.
- **Fine-tuning para dominios específicos**: los equipos pueden reentrenar el modelo con sus propios datos usando el código de entrenamiento publicado, adaptando los criterios de decisión a su dominio.
- **Servicio de decisión vía API local**: el runtime GGUF expone `/v1/systemone` y `/v1/decisions` en CPU x86-64, lo que permite desplegar el modelo en entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica una comparativa de fidelidad entre el runtime GGUF 0.2.0 y la inferencia nativa en FP32 (`model.predict`), con seis peticiones (texto, imagen y cuatro bbox) y conteos de tokens idénticos. El umbral de aceptación del release es una diferencia de probabilidad máxima de 0.08:

| Fichero | Probabilidad (dif. máx.) | Caja (dif. máx.) | Confianza bbox (dif. máx.) |
|---|---:|---:|---:|
| F32 | 0.00025 | 0.0031 | 0.0021 |
| Q8_0 | 0.00862 | 0.0032 | 0.0071 |

## Requisitos de hardware

- **VRAM estimada (texto)**: aproximadamente 8 GiB para el fichero Q8_0 (7.91 GiB en disco) y unos 30 GiB para F32 (29.62 GiB); añadir aproximadamente 1.70 GiB si se usa el fichero de visión.
- **GPU recomendadas**: no se especifican GPU concretas en la documentación. El runtime oficial de ejemplo está compilado para CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2) y se sirve con `-ngl 0`, es decir, sin descarga en GPU.
- **Consumer GPU**: con Q8_0 (unos 8 GiB) el modelo cabe en GPUs de 12 GB o más si se usa un runtime compatible con GGUF y descarga en GPU; la documentación oficial no confirma esta configuración.
- **Opciones de despliegue**: runtime propio `valen-gguf-runtime-0.2.0` (basado en llama.cpp) con `serve -m ... --mmproj ...`; endpoints `/v1/systemone` y `/v1/decisions`. No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El ejemplo de servido usa `-c 4096 -b 4096 -ub 4096 -t 4 --parallel 1 --no-warmup` en CPU, sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos de la misma categoría (modelos de decisión o clasificación estructurada multimodal). Como referencia de la familia, la model card menciona las variantes Valen-Decision-1.5 de 0.8B, 2B y 4B, servidas vía API gratuita y demo web, pero sin tabla comparativa de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Valen-Decision-1.5-9B (este) | 7.948 M | no disponible | Apache 2.0 | GGUF en HF; API gratuita para 0.8B/2B/4B |
| Valen-Decision-1.5-4B | no disponible | no disponible | Apache 2.0 | API gratuita y demo web |
| Valen-Decision-1.5-2B | no disponible | no disponible | Apache 2.0 | API gratuita y demo web |
| Valen-Decision-1.5-0.8B | no disponible | no disponible | Apache 2.0 | API gratuita y demo web |

## Limitaciones y advertencias

- **Datos de entrenamiento no públicos**: no se puede auditar la composición del dataset ni evaluar sesgos de origen; la model card lo declara explícitamente.
- **Riesgo de alucinación**: al devolver probabilidades sobre criterios definidos por el usuario, el riesgo se traslada a calibración de umbrales; la documentación recomienda políticas de incertidumbre (uncertainty policies) en los tutoriales del Cookbook.
- **Idiomas no especificados**: no hay información sobre cobertura multilingüe; el ejemplo de la model card está en inglés y no se garantiza el rendimiento en castellano u otros idiomas.
- **Longitud de contexto no documentada**: el ejemplo de servido usa `-c 4096`; no se especifica el máximo real del modelo, y las peticiones grandes requieren subir `-c`, `-b` y `-ub` conjuntamente.
- **Dependencia de runtime propio**: este repositorio GGUF está pensado para el runtime Valen 0.2.0 (llama.cpp modificado); no se garantiza compatibilidad con llama.cpp estándar, Ollama, vLLM u otras herramientas.
- **Licencia Apache 2.0**: permite uso comercial, pero conviene revisar las notas de licencia del Cookbook sobre procedencia de medios (media provenance) y datos de vídeo/imagen.
- **Tamaño del repositorio**: 59.0 GB en total, dominado por el fichero F32 de 29.62 GiB; en producción conviene usar Q8_0 salvo que se necesite máxima fidelidad.
- **Caveat de cuantización**: Q8_0 introduce diferencias máximas de probabilidad de hasta 0.00862 frente a FP32, dentro del umbral de aceptación de 0.08 pero no despreciables en decisiones sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-GGUF
- Modelo base (pesos nativos): https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guía GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Ticket routing: https://valen-team.github.io/cookbook/ticket-routing/
- Product screening: https://valen-team.github.io/cookbook/product-screening/
- Video tagging: https://valen-team.github.io/cookbook/video-tagging/
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
