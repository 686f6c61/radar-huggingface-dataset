# rhehdud/gemma-4-26b-a4b-it-heretic

## Resumen

`rhehdud/gemma-4-26b-a4b-it-heretic` es una versión "decensored" del modelo multimodal `google/gemma-4-26b-a4b-it` de Google DeepMind, obtenida mediante la herramienta Heretic v2.2.0.dev0. El proceso aplica una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 6 a 26 del modelo base para eliminar los mecanismos de rechazo de peticiones, manteniendo el resto del comportamiento lo más cercano posible al original (divergencia KL de 0,2321 frente al modelo base).

El modelo base pertenece a la familia Gemma 4, que combina arquitecturas densas y de mezcla de expertos (MoE), con soporte multimodal de texto e imagen, ventana de contexto de hasta 256K tokens y capacidades de razonamiento con modos de pensamiento configurables. El sufijo "26b-a4b" indica una arquitectura MoE con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, aunque el recuento de parámetros de esta ficha no está verificado.

La relevancia de esta variante radica en su propósito específico: reducir drásticamente las tasas de rechazo (de 50/50 a 1/50 en inglés, de 47/50 a 0/50 en coreano y de 50/50 a 1/50 en japonés) para casos de uso donde las restricciones de seguridad del modelo original resultan demasiado conservadoras. Es un modelo publicado en diciembre de 2026 con licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante y atención global; variante MoE (según nomenclatura "26b-a4b") |
| Parámetros totales | ~26B (según nomenclatura del ID; no verificado) |
| Parámetros activos | ~4B (según nomenclatura del ID; no verificado) |
| Longitud de contexto | 256K tokens (heredado del modelo base Gemma 4 de tamaño medio) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Más de 140 idiomas según la documentación de Gemma 4; evaluación de rechazos publicada en inglés, coreano y japonés |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 51,7 GB |
| Modelo base | google/gemma-4-26b-a4b-it |
| Pipeline | image-text-to-text |
| Herramienta de modificación | Heretic v2.2.0.dev0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 26B A4B: un transformer con mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante (1024 tokens en los modelos medianos) y capas de atención global, garantizando que la capa final sea siempre global. Las capas globales utilizan claves y valores unificados y RoPE proporcional (p-RoPE) para optimizar el consumo de memoria en contextos largos. La variante "A4B" corresponde a una arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parámetros activos sobre un total de unos 26.000 millones.

El entrenamiento original de Gemma 4 incluye variantes preentrenadas e instruidas, con soporte nativo del rol `system` y modos de pensamiento configurables. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición del dataset en la información proporcionada.

La modificación "heretic" aplica una ablación de rango arbitrario (ARA) con los siguientes parámetros: índice de capa inicial 6, índice de capa final 26, peso de preservación de buen comportamiento 0,1508, peso de dirección de mal comportamiento 0,0029, peso relativo de sobrecorrección 0,7700 y recuento de vecinos 7. El proceso es reproducible según el autor, con instrucciones en el directorio `reproduce` del repositorio.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imágenes con soporte de relación de aspecto y resolución variables.
- Procesamiento de vídeo (heredado de Gemma 4).
- Generación de código y capacidades agénticas mejoradas respecto a generaciones anteriores.
- Soporte nativo de function calling y tool calling.
- Soporte de agentes autónomos y razonamiento multi-paso.
- Soporte multilingüe en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Reducción drástica de rechazos en inglés, coreano y japonés (tasas de 1/50, 0/50 y 1/50 respectivamente, frente a 50/50, 47/50 y 50/50 del modelo original).

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar cómo la ablación de direcciones de rechazo afecta al comportamiento del modelo, comparando respuestas con el original y midiendo la divergencia KL (0,2321) para evaluar el coste de la modificación.
- Generación de contenido creativo sin filtros excesivos: para aplicaciones de ficción, guiones o narrativa donde las restricciones del modelo original bloquean contenido legítimo, el modelo reduce los rechazos manteniendo la calidad del base.
- Evaluación comparativa de modelos "abliterated": como referencia reproducible (con parámetros ARA documentados) para comparar distintas técnicas de eliminación de rechazos en modelos MoE multimodales.
- Asistentes conversacionales en producción con requisitos de baja tasa de rechazo: el modelo mantiene el soporte de function calling y contexto de 256K tokens, adecuado para agentes que necesitan gestionar conversaciones largas sin interrupciones por rechazos.
- Procesamiento multimodal de documentos: al heredar la capacidad image-text-to-text de Gemma 4, puede extraer información de imágenes y texto combinados en pipelines de análisis documental.
- Desarrollo de agentes autónomos: el soporte nativo de tool calling, razonamiento multi-paso y contexto de 256K tokens lo hace adecuado para flujos agénticos que requieren múltiples llamadas a herramientas.
- Análisis multilingüe: con soporte de más de 140 idiomas y tasas de rechazo muy bajas en coreano y japonés, es útil para aplicaciones en mercados asiáticos donde el modelo original rechaza peticiones con frecuencia.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (google/gemma-4-26b-a4b-it) |
|---|---|---|
| Rechazos (en) - en | 1/50 | 50/50 |
| Rechazos (ko) - ko | 0/50 | 47/50 |
| Rechazos (ja) - ja | 1/50 | 50/50 |
| Divergencia KL | 0,2321 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 51,7 GB, lo que sugiere que los pesos en precisión completa o bf16 ocupan aproximadamente esa cantidad; la VRAM necesaria dependerá de la cuantización elegida.
- GPU recomendadas: no disponible. Por el tamaño del modelo (MoE de ~26B totales y ~4B activos), se espera que requiera GPUs de gama alta (A100, H100) o configuraciones multi-GPU para precisión completa, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible. Con cuantización agresiva podría caber en GPUs de consumo de gama alta, pero no se proporcionan datos.
- Opciones de despliegue: el modelo usa la librería `transformers` y tiene el tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| rhehdud/gemma-4-26b-a4b-it-heretic | ~26B totales / ~4B activos (no verificado) | 256K | Apache 2.0 | Versión decensored con ARA; rechazos 1/50 (en), 0/50 (ko), 1/50 (ja) |
| google/gemma-4-26b-a4b-it | ~26B totales / ~4B activos (no verificado) | 256K | Apache 2.0 | Modelo base original; rechazos 50/50 (en), 47/50 (ko), 50/50 (ja) |
| google/gemma-4-31b | 30,7B | 256K | Apache 2.0 | Variante densa de la misma familia; multimodal texto e imagen |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (abliterated/decensored) en la información proporcionada.

## Limitaciones y advertencias

- El proceso de ablación elimina los mecanismos de rechazo, lo que implica que el modelo puede generar contenido que el original bloquearía; debe evaluarse cuidadosamente antes de usarlo en producción.
- La divergencia KL de 0,2321 respecto al modelo original indica que el comportamiento no es idéntico al base; pueden existir degradaciones en otras capacidades no medidas.
- No se han publicado evaluaciones de sesgos, alucinación ni rendimiento en benchmarks estándar para esta variante.
- La licencia Apache 2.0 se acompaña de un enlace a la licencia específica de Gemma 4; deben revisarse las restricciones de uso comercial y las condiciones de atribución.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se dispone de información sobre cuantizaciones disponibles ni sobre el soporte de idiomas específico más allá de los evaluados (inglés, coreano, japonés).
- El modelo está orientado a image-text-to-text; no se menciona soporte de audio en esta variante (el modelo base de 26B A4B tampoco lo incluye según la tabla de la familia Gemma 4).

## Enlaces

- Hugging Face: https://huggingface.co/rhehdud/gemma-4-26b-a4b-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Heretic: https://heretic-project.org
