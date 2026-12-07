# nokkela-ai/gemma-4-12B-it-qat-w4a16-ct

## Resumen

Gemma 4 12B Unified es un modelo multimodal de Google DeepMind, distribuido en este repositorio como una cuantización QAT (Quantization-Aware Training) en formato compressed-tensors con esquema w4a16, publicada por el usuario independiente nokkela-ai como copia del checkpoint oficial `google/gemma-4-12B-it-qat-w4a16-ct`. El modelo base sin cuantizar es `google/gemma-4-12B-it-qat-q4_0-unquantized`, un checkpoint instruction-tuned de la familia Gemma 4 con 11,95B de parámetros según la model card y 12.966.363.184 parámetros reales en los safetensors.

El modelo resuelve el problema de desplegar un modelo multimodal de gama media con calidad cercana a bfloat16 pero con requisitos de memoria muy reducidos, gracias al entrenamiento consciente de cuantización. Procesa entradas de texto, imagen, vídeo y audio (el audio está soportado nativamente en los modelos E2B, E4B y 12B) y genera salida de texto, con una ventana de contexto de 256K tokens en los modelos de tamaño medio.

Es relevante ahora porque combina tres tendencias: cuantización QAT lista para producción con vLLM, soporte nativo de function calling y flujos agénticos, y una licencia Apache 2.0 que elimina las restricciones de uso comercial típicas de otras familias abiertas. La arquitectura es un transformer denso con atención híbrida (sliding window local intercalada con atención global) y 48 capas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + global), p-RoPE en capas globales |
| Parámetros totales | 12.966.363.184 (12,97B); 11,95B según model card |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens (modelos de tamaño medio) |
| Tipos de cuantización | w4a16 en compressed-tensors (pesos 4 bits, activaciones 16 bits); Q4_0 en GGUF y checkpoints sin cuantizar disponibles en la familia |
| Idiomas soportados | Más de 140 idiomas según la model card; no se detalla la lista |
| Licencia | Apache 2.0 (con license_link a la licencia específica de Gemma 4) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo emplea un transformer denso de 48 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens en el 12B) con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. El resultado es un modelo con la huella de memoria de uno ligero pero con capacidad de razonamiento sobre contextos extensos.

El checkpoint es el resultado de un pipeline de Quantization-Aware Training: los pesos se entrenaron teniendo en cuenta la cuantización a 4 bits, de modo que la pérdida de calidad respecto a bfloat16 es mínima. La variante w4a16 serializa esos pesos en compressed-tensors para inferencia optimizada con vLLM. La model card menciona variantes adicionales de la familia (GGUF Q4_0, mobile wNa8o8, y checkpoints QAT sin cuantizar) y advierte que, al usar decodificación especulativa con un modelo asistente, este debe ser también un checkpoint QAT con la misma precisión. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento con modos de pensamiento configurables (etiquetas think) y codificación.
- Comprensión multimodal: texto, imagen con soporte de relación de aspecto y resolución variable, vídeo y audio nativo (audio en E2B, E4B y 12B).
- Soporte nativo de function calling para flujos agénticos.
- Capacidades de agente y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` en el prompt, para conversaciones más estructuradas y controlables.
- Salida únicamente de texto (entrada any-to-any, salida text).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el hilo de la conversación y el historial de tickets sin truncar.
- Generación de código en producción: soporta function calling y puede integrarse en pipelines de CI/CD para revisión de cambios, generación de tests o explicación de diffs, con la ventaja de un footprint de memoria reducido por la cuantización w4a16.
- Agentes autónomos multi-paso: el soporte nativo de function calling y el modo de razonamiento configurable permiten construir agentes que planifican, invocan herramientas y verifican resultados.
- Análisis de documentos con imágenes: al aceptar imagen con resolución variable, puede procesar capturas, diagramas o formularios escaneados junto con texto para extracción de información estructurada.
- Transcripción y comprensión de audio: el soporte nativo de audio en el 12B permite resumir reuniones o extraer acciones a partir de grabaciones, combinándolo con salida de texto.
- Asistente de investigación multilingüe: con más de 140 idiomas, sirve para resumir y comparar fuentes en distintos idiomas dentro de una misma ventana de contexto.
- Despliegue en estación de trabajo con GPU de consumo: la cuantización w4a16 reduce los requisitos de VRAM, lo que permite ejecutar el modelo en equipos de gama alta sin servidores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantización w4a16 (pesos de 4 bits) el modelo ronda los 7-8 GB solo en pesos; hay que sumar la caché KV, que con 256K de contexto puede ser muy elevada. El tamaño del repo es de 10,3 GB.
- GPU recomendadas: A100 o H100 para contextos largos y producción; RTX 4090 (24 GB) para despliegue en estación de trabajo con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB de VRAM (RTX 4080/4090, RTX 3090) si se limita la longitud de contexto.
- Opciones de despliegue: vLLM es la vía nativa para el formato compressed-tensors w4a16; también hay variantes GGUF Q4_0 de la familia para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma 4 12B Unified (este) | 12,97B | 256K | Texto, imagen, vídeo, audio | Apache 2.0 | safetensors w4a16 |
| Gemma 4 31B Dense | 30,7B | 256K | Texto, imagen, vídeo | Apache 2.0 | safetensors, GGUF |
| Gemma 4 26B A4B (MoE) | 26B totales, 4B activos | 256K | Texto, imagen, vídeo | Apache 2.0 | safetensors, GGUF |
| Gemma 4 E4B | 4,5B efectivos (8B con embeddings) | 128K | Texto, imagen, vídeo, audio | Apache 2.0 | safetensors, GGUF, mobile |

Los datos de rendimiento comparativo entre estas variantes no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a los modelos generativos; conviene validar salidas en dominios críticos.
- Sesgos conocidos: no se detallan en la información disponible, pero al entrenarse con datos web es esperable sesgo de género, cultural y lingüístico.
- La ventana de 256K es amplia, pero el coste de memoria de la caché KV crece con el contexto y puede limitar el despliegue en GPU de consumo.
- El soporte de audio es nativo solo en E2B, E4B y 12B; no en el 31B.
- La licencia es Apache 2.0, pero la model card enlaza a la licencia específica de Gemma 4; conviene revisar ese documento antes de uso comercial.
- La decodificación especulativa con modelo asistente exige que el asistente sea también QAT de la misma precisión; mezclar precisiones rompe la compatibilidad.
- Este repositorio es una copia independiente de nokkela-ai con solo 57 descargas y 0 likes; para producción conviene usar el checkpoint oficial de Google.
- No se dispone de información sobre idiomas concretos soportados ni sobre evaluación de sesgos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/nokkela-ai/gemma-4-12B-it-qat-w4a16-ct
- Checkpoint oficial de referencia: https://huggingface.co/google/gemma-4-12B-it-qat-w4a16-ct
- Colección QAT Q4_0 de Gemma 4: https://huggingface.co/collections/google/gemma-4-qat-q4-0
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de QAT en Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/quantization-aware-training-gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
