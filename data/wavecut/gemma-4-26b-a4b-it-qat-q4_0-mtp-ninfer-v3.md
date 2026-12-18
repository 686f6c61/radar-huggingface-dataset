# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Artefacto GGUF de inferencia para el modelo multimodal Gemma 4 26B-A4B-it de Google, empaquetado por el usuario WaveCut para su fork del motor NInfer (NInfer-all). El paquete combina en un único fichero los pesos del modelo base cuantizados con QAT en Q4_0, el asistente de predicción multi-token (MTP) empleado para decodificación especulativa y la torre de visión, de modo que el motor puede ejecutar texto, imagen y vídeo sin ficheros auxiliares.

La arquitectura subyacente es un transformer Mixture-of-Experts con 26 000 millones de parámetros totales y 4 000 millones activos por token (denominación 26B-A4B), con 30 bloques (25 de atención de ventana deslizante y 5 de atención completa) y 128 expertos enrutados por bloque. El interés práctico del artefacto es que permite servir un modelo multimodal de este tamaño en una GPU de consumo (la familia se desarrolló y midió sobre una RTX 3090) sin recuantizar las matrices originales de Google, manteniendo los bloques ggml byte a byte.

Es importante señalar que este repositorio no es un modelo propio ni una versión oficial: es un artefacto de formato específico que solo carga con NInfer-all (fork de iamwavecut), no con NInfer upstream ni con llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 30 bloques: 25 de atención de ventana deslizante y 5 de atención completa; 128 expertos enrutados por bloque |
| Parametros totales | 26B (26 000 millones) |
| Parametros activos | 4B (4 000 millones) |
| Longitud de contexto | no disponible (la model card no indica la ventana; sí menciona atención de ventana deslizante y atención completa) |
| Tipos de cuantizacion | Q4_0 (bloques del modelo y expertos), Q6_K (tabla de tokens y cabeza atada), FP32 (norms, router, escalas de router y de expertos, escalares de capa), BF16 (matrices de la torre de visión, proyección de parches y tabla de posiciones) |
| Idiomas soportados | no disponible (la metadata indica "no disponibles") |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (formato `gguf_*` específico de NInfer-all v3) |
| Tamano del repositorio | 46,4 GB |
| Libreria de inferencia | ninfer (NInfer-all, fork de iamwavecut) |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it-qat-q4_0-gguf y google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant |
| Descargas / likes | 9 047 descargas, 6 likes |
| Fechas | creado 2026-10-11, actualizado 2026-12-17 |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 26B-A4B-it de Google, un transformer con mezcla de expertos: 30 bloques, de los cuales 25 usan atención de ventana deslizante y 5 atención completa, con 128 expertos enrutados por bloque. Cada bloque tiene su propia atención Q/K/V y su MLP denso (filas gate y up), además de los expertos enrutados en disposición expert-major ([gate; up] de 2 × 704 filas y down de 2 816 filas). El entrenamiento del modelo base es con cuantización consciente (QAT), de modo que los pesos ya están entrenados para operar en Q4_0; el artefacto de WaveCut conserva esos bloques ggml sin recuantizar y los multiplica en su sitio.

El paquete añade dos componentes auxiliares. El asistente MTP es el asistente QAT de Google en Q4_0 (cuatro bloques de anchura 1024 que leen la caché KV del propio modelo y usan su tabla Q4_0 como cabeza), empleado por el motor con `--spec mtp` para decodificación especulativa. La torre de visión es el `gemma-4-26B-it-mmproj.gguf` de la release (proyector `gemma4v` de llama.cpp): 27 bloques de anchura 1152 con matrices BF16, norms FP32, proyección de parches y tabla de posiciones en BF16, y vectores de estandarización más proyección a la anchura del modelo de texto. El tokenizador, la plantilla de chat, la configuración de generación y los procesadores de imagen y vídeo provienen de `google/gemma-4-26B-A4B-it` en la revisión `4d7ae498`.

Una actualización del 27 de noviembre de 2026 incorpora al tokenizador la corrección de glitch-tokens de Google: en una prueba de repetir 30 cadenas afectadas (greedy, sin modo pensamiento) este fichero reproduce 25 frente a 17 de la versión anterior, con pesos idénticos byte a byte. La revisión previa es `f458ffb9`.

## Capacidades

- Generación de texto multimodal: entrada de imagen y vídeo junto a texto mediante la torre de visión integrada (`--vision`).
- Razonamiento en canal propio cuando la petición activa el modo pensamiento (etiquetas think).
- Decodificación especulativa mediante el asistente MTP (`--spec mtp`), con cuatro bloques que leen la caché KV del modelo.
- Salida estructurada (structured output).
- Llamadas a herramientas: las llamadas en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Concurrencia de una a ocho peticiones simultáneas con reutilización de prefijo de prompt, incluidas las imágenes.
- Codificación de texto con el tokenizador corregido frente a glitch-tokens.
- Capacidades multilingües: no disponible (la metadata no declara idiomas).

## Casos de uso

- Asistente multimodal en estación de trabajo con RTX 3090: el artefacto está dimensionado para ejecutarse en una GPU de consumo de 24 GB gracias a los 4B parámetros activos y a la cuantización Q4_0, permitiendo consultas sobre imágenes y vídeo sin infraestructura de servidor.
- Atención al cliente con imágenes adjuntas: el motor procesa una a ocho peticiones concurrentes con reutilización de prefijo de prompt, lo que resulta adecuado para conversaciones multi-turno donde el usuario adjunta capturas o fotos.
- Automatización con tool calling: las llamadas en el marcado de Gemma se traducen a tool calls de OpenAI, de modo que el modelo puede integrarse en pipelines que invocan APIs externas sin adaptadores adicionales.
- Extracción estructurada de información: la salida estructurada permite generar JSON u otros esquemas a partir de documentos con imagen (facturas, formularios escaneados) de forma directamente consumible por sistemas posteriores.
- Análisis de vídeo en local: la torre de visión codifica vídeo además de imagen, útil para resúmenes o búsqueda de eventos en clips cortos en entornos con requisitos de privacidad.
- Aceleración de inferencia interactiva: la decodificación especulativa con el asistente MTP reduce la latencia percibida en generaciones largas, relevante en aplicaciones de chat o agentes de varios pasos.
- Evaluación de modelos MoE multimodales en investigación: al conservar los bloques QAT originales sin recuantizar, sirve como referencia reproducible para comparar el efecto de la decodificación especulativa y de la cuantización sobre el modelo de Google.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta una medida cualitativa de la corrección del tokenizador: al pedir la repetición exacta de 30 cadenas afectadas por glitch-tokens (greedy, sin modo pensamiento), este fichero reproduce 25 frente a 17 de la revisión anterior.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 46,4 GB en disco, pero el modelo se desarrolló y midió en una RTX 3090 (24 GB), lo que indica que el peso activo por token y la cuantización Q4_0 permiten inferencia en ese rango de memoria.
- GPU recomendadas: RTX 3090 (familia desarrollada y medida sobre ella según la model card); builds para RTX 40 y RTX 50 compilan pero están sin medir.
- GPU de consumo: sí, la RTX 3090 es el objetivo declarado; no hay datos para otras consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds de NInfer upstream rechazan este fichero porque la familia Gemma 4 y los formatos `gguf_*` solo existen en esa línea; la torre de visión requiere el commit `877fe16e` o posterior. No es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la decodificación especulativa con el asistente MTP está pensada para reducir latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / motor |
|---|---|---|---|---|
| WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3 (este) | 26B totales, 4B activos (MoE) | no disponible | apache-2.0 | Solo NInfer-all v3 |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B totales, 4B activos (MoE) | no disponible | apache-2.0 (Gemma 4) | GGUF oficial de Google; sin asistente MTP ni torre de visión empaquetados |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant | asistente MTP (4 bloques de anchura 1024) | no aplica | apache-2.0 (Gemma 4) | Componente auxiliar de Google |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B totales, 4B activos (MoE) | no disponible | apache-2.0 (Gemma 4) | GGUF alternativo de Unsloth; incluye `mtp-gemma-4-26B-A4B-it.gguf` |
| google/gemma-4-26B-A4B-it | 26B totales, 4B activos (MoE) | no disponible | apache-2.0 (Gemma 4) | Pesos originales en precisión completa |

Rendimiento comparado: no disponible (no hay benchmarks publicados en la información proporcionada).

## Limitaciones y advertencias

- Compatibilidad muy restringida: el fichero solo carga en NInfer-all; las builds de NInfer upstream lo rechazan y no hay soporte en llama.cpp, vLLM, TGI ni Ollama. La torre de visión exige el commit `877fe16e` o posterior.
- Las builds para RTX 40 y RTX 50 compilan pero no están medidas; solo la RTX 3090 tiene validación declarada.
- Licencia: aunque la metadata declara apache-2.0, el enlace apunta a la licencia de Gemma 4 de Google; conviene revisar los términos de uso comercial de Gemma antes de desplegar en producción.
- Idiomas soportados no declarados en la metadata; no se puede asumir cobertura multilingüe sin verificación.
- Longitud de contexto no documentada en la model card; planificar despliegues con ventanas largas requiere consultar la documentación del modelo base.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que permitan estimar la fiabilidad del modelo en tareas de razonamiento o generación factual.
- El tokenizador corregido reproduce 25 de 30 cadenas con glitch-tokens en la prueba del autor; las 5 restantes siguen sin reproducirse.
- La cuantización Q4_0 está pensada para el entrenamiento QAT del modelo base; usos fuera de ese régimen (por ejemplo, fine-tuning sobre estos pesos) no están contemplados.
- El repositorio depende de un fork mantenido por un único autor que solicita financiación para costes de GPU; el mantenimiento a largo plazo no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base QAT GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente QAT sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF alternativo de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de la torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
