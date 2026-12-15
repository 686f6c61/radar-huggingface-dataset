# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Artefacto GGUF de terceros que empaqueta el modelo Google Gemma 4 26B-A4B-it (variante instruida, cuantización QAT Q4_0) junto con su asistente de predicción multi-token (MTP) y su torre de visión, todo preparado para el motor de inferencia NInfer v3 en su bifurcación `iamwavecut/ninfer-all`. El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26 mil millones de parámetros totales y aproximadamente 4 mil millones activos por token, entrenado con cuantización consciente (QAT) para preservar calidad en Q4_0.

El valor del artefacto es de ingeniería: mantiene los bloques ggml del release oficial byte a byte (sin recuantizar), añade decodificación especulativa mediante el asistente MTP (`--spec mtp`) y codificación de imagen y vídeo con la torre de visión (`--vision`), además de reutilización de prefijo de prompt, salida estructurada y llamadas a herramientas en formato OpenAI. El autor lo desarrolló y midió sobre una RTX 3090, lo que lo hace relevante para despliegues multimodales en GPU de consumo con 24 GB de VRAM.

La limitación principal es de portabilidad: solo funciona en NInfer-all (no en NInfer upstream ni en llama.cpp estándar), y la licencia declarada en el repositorio es Apache-2.0 aunque el enlace de licencia apunta a los términos propios de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: 30 bloques (25 de ventana deslizante y 5 de atención completa), 128 expertos enrutados por bloque, torre de visión de 27 bloques de anchura 1152 (proyector `gemma4v`) y asistente MTP de 4 bloques de anchura 1024 |
| Parametros totales | 26B (según la denominación `26B-A4B`) |
| Parametros activos | 4B (según la denominación `A4B`) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_0 en matrices del modelo y expertos; Q6_K en tabla de tokens y cabeza atada; FP32 en normas, router, escalas; BF16/FP32 en la torre de visión |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 declarada en el repositorio (enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (componentes `gemma-4-26B_q4_0-it.gguf`, `mtp` y `vision`); biblioteca `ninfer` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30 bloques con atención híbrida: 25 capas de ventana deslizante y 5 de atención completa. Cada bloque contiene 128 expertos enrutados cuantizados en Q4_0 con disposición expert-major (matrices gate/up de 2 × 704 filas y down de 2.816 filas). Las normas, el router, las escalas de router y de expertos y los escalares de capa se mantienen en FP32. La tabla de tokens y la cabeza atada usan Q6_K.

El entrenamiento del modelo base es el de Google Gemma 4 26B-A4B-it con cuantización consciente (QAT) dirigida a Q4_0; el artefacto no recuantiza: conserva los bloques ggml del release oficial byte a byte. Sobre ese modelo se añaden dos componentes: el asistente MTP de Google (QAT, en Q4_0, cuatro bloques de anchura 1024 que leen la caché KV del modelo y usan su tabla de tokens Q4_0 como cabeza) para decodificación especulativa, y la torre de visión del release (`gemma-4-26B-it-mmproj.gguf`, formato `clip` de llama.cpp, proyector `gemma4v`, 27 bloques de anchura 1152 con matrices BF16 y normas FP32). El tokenizador, la plantilla de chat, la configuración de generación y el procesador de imagen y vídeo provienen de `google/gemma-4-26B-A4B-it` en la revisión `4d7ae498`. Una actualización del 27 de noviembre de 2026 incorpora la remediación de tokens defectuosos de Google en el tokenizador: en una prueba de repetir 30 cadenas exactas (greedy, sin modo pensamiento), esta versión repite 25 frente a 17 de la anterior, con pesos idénticos.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento opcional en un canal propio cuando la petición lo activa.
- Comprensión de imagen y vídeo junto a texto (pipeline `image-text-to-text`) mediante la torre de visión.
- Decodificación especulativa con asistente MTP (`--spec mtp`), que acelera la generación usando la caché KV del modelo.
- Llamadas a herramientas y function calling: las llamadas en el marcado de Gemma se devuelven como tool calls en formato OpenAI.
- Salida estructurada.
- Servicio concurrente de una a ocho peticiones con reutilización de prefijo de prompt, incluidas las imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo con RTX 3090: el artefacto está medido para esa GPU y ejecuta texto, imagen y vídeo en un solo proceso con NInfer-all, lo que permite prototipar aplicaciones de visión por computador sin infraestructura en la nube.
- Atención al cliente con imágenes: el modelo acepta capturas o fotos adjuntas en conversaciones multi-turno y reutiliza el prefijo del prompt (incluidas las imágenes) entre peticiones concurrentes, reduciendo el coste de reprocesar el historial.
- Automatización de agentes con herramientas: el soporte de tool calls en formato OpenAI y la salida estructurada permiten integrar el modelo en orquestadores de agentes que encadenan pasos y llaman a APIs externas.
- Análisis de vídeo para vigilancia o control de calidad: la torre de visión codifica fotogramas de vídeo junto al texto, adecuado para resúmenes de clips o detección de eventos descritos en lenguaje natural.
- Generación de código asistida con razonamiento: el modo de pensamiento en canal separado y la ventana de contexto del modelo base (no especificada) permiten tareas de programación con trazas de razonamiento separadas de la respuesta final.
- Servicio de inferencia local con concurrencia moderada: entre una y ocho peticiones simultáneas con reutilización de prefijo encajan en un servidor de un solo usuario o un equipo pequeño sobre una GPU de 24 GB.
- Evaluación de cuantización QAT: investigadores que comparan la calidad de Q4_0 con QAT frente a cuantizaciones posteriores pueden usar este artefacto como referencia al conservar los bloques originales sin recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una medida interna del tokenizador: al pedir repetir 30 cadenas con tokens defectuosos (greedy, sin modo pensamiento), esta revisión reproduce 25 exactamente frente a 17 de la revisión anterior `f458ffb9`.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,4 GB, pero el artefacto está diseñado y medido para una RTX 3090 (24 GB); la cifra exacta de VRAM en inferencia no está disponible en la información proporcionada.
- GPU recomendadas: RTX 3090 (familia desarrollada y medida en ella). Los builds para RTX 40 y RTX 50 compilan la familia pero no están medidos según el autor.
- GPU de consumo: sí, específicamente RTX 3090; no hay datos para otras consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el fichero y la familia Gemma 4 con formatos `gguf_*` solo existe en esa bifurcación (torre de visión desde el commit `877fe16e`). No es compatible con llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Latencia y throughput: no disponibles; el autor menciona decodificación especulativa con MTP y concurrencia de una a ocho peticiones, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor / formato | Notas |
|---|---|---|---|---|---|
| WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3 | 26B totales, 4B activos (MoE) | No disponible | Apache-2.0 declarada (enlace a licencia Gemma 4) | NInfer-all, GGUF | Incluye MTP y torre de visión; medido en RTX 3090 |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B totales, 4B activos (MoE) | No disponible | Licencia Gemma 4 | GGUF oficial | Modelo base QAT sin asistente MTP ni torre empaquetada en este artefacto |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant | Asistente MTP | No aplica | Licencia Gemma 4 | Pesos sin cuantizar | Componente MTP que este artefacto integra en Q4_0 |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B totales, 4B activos (MoE) | No disponible | Licencia Gemma 4 | GGUF (llama.cpp) | Fuente de los bloques MTP; compatible con llama.cpp, a diferencia de este artefacto |

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el fichero no carga en NInfer upstream ni en llama.cpp estándar; los formatos `gguf_*` de la familia Gemma 4 solo existen en la bifurcación de `iamwavecut`.
- Licencia ambigua: el repositorio declara Apache-2.0, pero el `license_link` apunta a los términos de licencia de Gemma 4 de Google; conviene verificar las condiciones reales antes de uso comercial.
- Soporte de hardware limitado: solo la RTX 3090 está medida; los builds para RTX 40 y RTX 50 compilan sin mediciones publicadas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni benchmarks; el modelo es un Gemma 4 cuantizado en Q4_0, con la pérdida de precisión asociada.
- Idiomas soportados: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible; no se puede planificar el uso de ventanas largas sin consultar la documentación del modelo base.
- Mantenimiento: el artefacto depende de un proyecto personal financiado con donaciones (el autor busca patrocinadores para los alquileres de GPU), lo que supone un riesgo de continuidad.
- La remediación de tokens defectuosos solo alcanza 25 de 30 cadenas en la prueba del autor; persisten casos de repetición imperfecta.
- La torre de visión requiere un commit mínimo (`877fe16e`) de NInfer-all; versiones anteriores no la soportan.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base QAT GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente MTP sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Modelo base (tokenizador y procesador): https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF de Unsloth con bloques MTP: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (bifurcación del autor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de la torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor (patrocinio): https://selit.ski/#contact
