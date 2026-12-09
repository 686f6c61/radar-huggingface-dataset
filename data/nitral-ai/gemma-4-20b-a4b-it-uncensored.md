# Nitral-AI/Gemma-4-20B-A4B-it-Uncensored

## Resumen

Gemma-4-20B-A4B-it-Uncensored es un modelo multimodal de tipo mixtura de expertos (MoE) publicado por Nitral-AI, derivado del checkpoint Gemma 4 26B A4B IT en su variante Heretic sin censura de llmfan46. El modelo parte de la arquitectura Gemma 4 de Google y aplica una poda calibrada de expertos mediante la implementación REAP de Unsloth: elimina 32 de los 128 expertos enrutados de cada una de las 30 capas del backbone de lenguaje, conservando 96 expertos por capa y manteniendo el enrutamiento top-8 por token.

El resultado es un checkpoint de 20.093.735.566 parámetros totales (incluyendo el codificador de visión), frente a los 25,81B del modelo original, lo que supone una reducción de 5,71B de parámetros de expertos y de 11,42 GB de almacenamiento en BF16 (un 22,1% menos). El modelo conserva el codificador de visión y los pesos de proyección, por lo que mantiene la capacidad image-text-to-text del modelo base.

La relevancia de esta ficha radica en que documenta una técnica de compresión de MoE aplicada a un modelo multimodal sin censura, con licencia Apache 2.0 y compatibilidad con endpoints. No obstante, el autor no ha publicado evaluaciones comparativas de calidad, rechazo, contexto largo ni visión, por lo que las cifras de rendimiento deben considerarse pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Gemma 4), con codificador de vision; 30 capas de lenguaje, 96 expertos enrutados por capa, top-8 por token |
| Parametros totales | 20.093.735.566 (20,09B), incluyendo vision |
| Parametros activos | ~3,82B por token generado (estimacion tensor-based: 8 expertos seleccionados + pesos densos + proyeccion de salida atada; vision excluida) |
| Longitud de contexto | 262.144 tokens en configuracion; longitud practica segun runtime y memoria |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se listan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16, 1 archivo, 40,19 GB decimales) |

## Arquitectura y entrenamiento

El modelo es un transformer de mixtura de expertos con backbone de lenguaje de 30 capas y 96 expertos enrutados por capa, de los cuales se activan 8 por token. Incluye codificador de visión y pesos de proyección, lo que lo habilita para tareas image-text-to-text. La innovación principal no está en la arquitectura base, heredada de Gemma 4, sino en el proceso de poda: se aplicó la implementación REAP de Unsloth para eliminar 32 expertos por capa, con calibración sobre 512 muestras del dataset Open PerfectBlend y un límite de secuencia de 2.048 tokens, usando la plantilla de chat de la release y enrutamiento top-10 durante la calibración. El checkpoint final restaura el enrutamiento top-8.

El modelo base es llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic, una variante Heretic (sin censura) del Gemma 4 26B A4B IT de Google. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de preentrenamiento ni si hubo RLHF o DPO en esta release; la model card solo describe propiedades del checkpoint, tamaños de archivo medidos y el procedimiento de calibración. La poda de expertos puede alterar el comportamiento generativo respecto al enrutamiento top-k original.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de visión incluido.
- Razonamiento multi-turno con ventana de contexto configurada de 262.144 tokens.
- Modo sin censura (uncensored/heretic): el modelo base fue ajustado para reducir rechazos.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Carga mediante transformers y pesos safetensors.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, audio ni modo thinking explícito.

## Casos de uso

- Asistente conversacional multimodal: el modelo puede recibir imágenes junto con texto y mantener diálogos multi-turno, aprovechando el codificador de visión y la ventana de contexto configurada de 262.144 tokens para conversaciones largas con historial extenso.
- Análisis de documentos con imágenes: extracción y descripción de contenido en capturas, diagramas o páginas escaneadas, combinando entrada visual y generación de texto en un único pipeline image-text-to-text.
- Generación de descripciones y alt-text: producción de texto alternativo para imágenes en catálogos o CMS, usando la entrada multimodal y la licencia Apache 2.0 para integración comercial.
- Investigación sobre poda de MoE: el checkpoint sirve como caso de estudio reproducible de REAP sobre un modelo multimodal, comparando comportamiento frente al base de 26B con 128 expertos.
- Despliegue en entornos con memoria limitada: con 20,09B totales y ~3,82B activos por token, el modelo reduce requisitos de almacenamiento (40,19 GB en BF16) frente a los 51,61 GB del original, lo que facilita su alojamiento en infraestructura con menos VRAM.
- Prototipado de aplicaciones sin restricciones de contenido: para casos donde se requiere menor tasa de rechazos (contenido creativo, role-play, redacción sin filtros), aunque con las advertencias de seguridad correspondientes.
- Evaluación comparativa de calidad tras poda: uso en pipelines de benchmarking para medir la degradación de precisión en contexto largo y visión respecto al modelo de 26B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la calidad comparativa, el comportamiento de rechazo, la precisión en contexto largo, la precisión de visión y el throughput de esta release están pendientes.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 40,19 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 48 GB para contexto moderado y bastante más para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o múltiples GPU de 24-48 GB para BF16. Para cuantización a 8 bits o 4 bits (no publicada en el repo) se reduciría el requisito, pero no hay archivos GGUF disponibles.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB); requeriría cuantización agresiva no publicada o reparto entre varias GPU.
- Opciones de despliegue: transformers (soporte declarado); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles; el autor los marca como pendientes.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos por token | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-20B-A4B-it-Uncensored | 20,09B | ~3,82B | 262.144 | Apache 2.0 | Poda REAP, 96 expertos/capa, vision incluida |
| Gemma 4 26B A4B IT Heretic (base) | 25,81B | ~4B (top-8 sobre 128 expertos) | 262.144 (segun base) | No disponible en la informacion | 128 expertos/capa, 51,61 GB BF16 |
| Gemma 4 26B A4B IT (Google, upstream) | 25,81B (segun tabla) | No disponible | No disponible | No disponible en la informacion | Modelo original con censura |

Los datos de parámetros y contexto del modelo base Heretic provienen de la tabla comparativa de la model card; el resto de campos no disponibles no se han podido verificar.

## Limitaciones y advertencias

- La poda de expertos puede alterar el comportamiento generativo respecto al enrutamiento top-k original; no hay evaluaciones publicadas que cuantifiquen la degradación.
- Modelo sin censura (heretic/uncensored): puede producir contenido no filtrado; requiere moderación externa en producción.
- Solo soporta inglés según la model card.
- La longitud de contexto práctica depende del runtime y de la memoria disponible, aunque la configuración declare 262.144 tokens.
- No se han publicado benchmarks de calidad, rechazo, visión ni throughput.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un checkpoint de terceros (llmfan46) y de Gemma 4 de Google; conviene revisar los términos de los modelos base.
- Riesgo de alucinación no cuantificado en la información disponible.
- No hay archivos cuantizados publicados, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nitral-AI/Gemma-4-20B-A4B-it-Uncensored
- Checkpoint base (Heretic): https://huggingface.co/llmfan46/gemma-4-26B-A4B-it-ultra-uncensored-heretic
- Model card upstream de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/open-perfectblend
