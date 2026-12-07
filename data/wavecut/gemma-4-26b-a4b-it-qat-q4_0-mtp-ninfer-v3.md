# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3

## Resumen

Gemma 4 26B-A4B it QAT Q4_0 con asistente MTP y visión, empaquetado como artefacto NInfer v3, es una distribución del modelo Gemma 4 26B-A4B de Google en su variante entrenada con quantización consciente (QAT) y ajustada para instrucciones. El modelo original es un transformer con mezcla de expertos (MoE) de 26 mil millones de parámetros totales y 4 mil millones activos por token, con capacidades multimodales de imagen y vídeo. Esta ficha describe el artefacto publicado por WaveCut, que no re-cuantiza los pesos: conserva los bloques ggml de la release original byte a byte y añade el asistente de predicción multi-token (MTP) para decodificación especulativa y la torre de visión.

El artefacto está pensado para el motor de inferencia NInfer, en su rama `ninfer-all` (variante `master`), y no es compatible con compilaciones estándar de NInfer ni con llama.cpp. Empaqueta en un único fichero `.ninfer` de 14,75 GiB el modelo de texto cuantizado en Q4_0, el asistente MTP también en Q4_0 y la torre de visión procedente de `gemma-4-26B-it-mmproj.gguf`. Su relevancia actual reside en que permite ejecutar un MoE multimodal de 26B con decodificación especulativa en una única GPU de consumo, concretamente una RTX 3090, según las mediciones del autor.

La licencia declarada es Apache 2.0, con enlace a la licencia específica de Gemma 4 de Google, lo que conviene verificar antes de un uso comercial. El repositorio acumula 7947 descargas y 4 likes en el momento de la consulta, con fecha de creación en octubre de 2026 y última actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 30 bloques (25 de ventana deslizante, 5 de atención completa), más torre de visión y asistente MTP |
| Parametros totales | 26B (modelo base Gemma 4 26B-A4B) |
| Parametros activos | 4B por token (aproximado, según nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (1.061 parámetros, 199 objetos), Q6_K (tabla de tokens y cabeza atada), BF16 (111 objetos, torre de visión), FP32 (580 objetos, normas, router y escalas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con license_link a la licencia Gemma 4 de Google) |
| Formato de pesos | `.ninfer` (contenedor propio del motor NInfer), basado en bloques ggml Q4_0/Q6_K/BF16/FP32; no es GGUF estándar pese a la etiqueta |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 30 bloques, de los cuales 25 usan atención de ventana deslizante y 5 atención completa. Cada bloque contiene 128 expertos enrutados, almacenados en Q4_0 con disposición expert-major: las matrices gate y up ocupan 2 × 704 filas y la matriz down 2.816 filas. La tabla de tokens y la cabeza atada están en Q6_K, mientras que las normas, el router, las escalas de router y de expertos y los escalares de capa se guardan en FP32. El modelo base fue entrenado por Google con quantización consciente (QAT), de modo que los pesos Q4_0 son los objetivos de entrenamiento y no una cuantización posterior.

El artefacto incorpora dos componentes adicionales. El asistente MTP es el asistente QAT de Google en Q4_0, con cuatro bloques de anchura 1024 que leen la caché KV del propio modelo y usan su tabla de tokens Q4_0 como cabeza; permite decodificación especulativa mediante la opción `--spec mtp`. La torre de visión procede de `gemma-4-26B-it-mmproj.gguf` (proyector `gemma4v` de llama.cpp): 27 bloques de anchura 1152 con matrices BF16, normas FP32, proyección de parches y tabla de posiciones en BF16, y vectores de estandarización más proyección a la anchura del modelo de texto. El tokenizador incorpora la remediación de tokens glitch que Google aplicó a los tokenizadores de Gemma 4 E2B, E4B y 12B, eliminando 298 merges BPE de 260 tokens cuyos embeddings colapsaron. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en un canal propio cuando la petición activa el modo thinking (etiquetas think).
- Procesamiento de imágenes y vídeo junto a texto, mediante la torre de visión integrada.
- Llamadas a herramientas en el marcado propio de Gemma, devueltas como tool calls en formato OpenAI.
- Salida estructurada (structured output).
- Decodificación especulativa con el asistente MTP para acelerar la generación.
- Hasta ocho peticiones concurrentes con reutilización de prefijo de prompt, incluidas las imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo: con una RTX 3090 y el motor NInfer, el artefacto permite conversar sobre imágenes y vídeo junto a texto sin salir de una única GPU de consumo, gracias a los 14,75 GiB del fichero y a la torre de visión incluida.
- Automatización de soporte con imágenes: el modelo puede recibir capturas de pantalla o fotos de producto y responder en conversaciones multi-turno, con reutilización de prefijo para no reprocesar las imágenes en cada turno.
- Extracción de datos estructurados: la salida estructurada y el tool calling en formato OpenAI permiten integrar el modelo en pipelines que necesitan JSON validado o invocaciones a funciones externas, por ejemplo para clasificar tickets o rellenar formularios.
- Agentes de varios pasos: el modo thinking en canal separado y el soporte de tool calls facilitan bucles de razonamiento con llamadas a herramientas, adecuados para tareas de investigación o automatización de escritorio.
- Análisis de vídeo para prototipado: la codificación de vídeo de la torre de visión permite resumir o etiquetar clips cortos en entornos de desarrollo, sin depender de servicios en la nube.
- Generación asistida de código en local: aunque no se detallan benchmarks de código, el modelo de instrucciones con decodificación especulativa MTP puede servir en entornos de desarrollo con requisitos de privacidad, ejecutándose íntegramente en local.
- Evaluación de modelos MoE multimodales: investigadores pueden usar el artefacto para medir el efecto de la decodificación especulativa MTP y de la cuantización QAT en latencia y calidad sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero `.ninfer` ocupa 14,75 GiB; se necesita al menos esa cantidad más la caché KV y los buffers de trabajo, por lo que encaja en GPUs de 24 GB.
- GPU recomendadas: RTX 3090 (familia desarrollada y medida por el autor); las compilaciones para RTX 40 y RTX 50 existen pero no están medidas según la model card.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 de 24 GB.
- Opciones de despliegue: exclusivamente el motor NInfer, rama `ninfer-all` (`master`), con las opciones `--spec mtp` para decodificación especulativa y `--vision` para imagen y vídeo. Las compilaciones estándar de NInfer rechazan el fichero; no es compatible con llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; la model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Multimodal | Licencia | Motor |
|---|---|---|---|---|---|---|
| Este artefacto (Gemma 4 26B-A4B QAT Q4_0, NInfer v3) | 26B | 4B | no disponible | Sí (imagen y vídeo) | Apache 2.0 | NInfer-all |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf | 26B | 4B | no disponible | Sí | Apache 2.0 | llama.cpp y afines |
| google/gemma-4-26B-A4B-it (sin cuantizar) | 26B | 4B | no disponible | Sí | Apache 2.0 | Transformers y otros |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B | 4B | no disponible | Sí | Apache 2.0 | llama.cpp |

La diferencia principal frente a las alternativas es el empaquetado: este artefacto añade el asistente MTP y la torre de visión en un único fichero y exige el motor NInfer-all, mientras que las otras distribuciones apuntan a llama.cpp o a Transformers.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all; las compilaciones estándar de NInfer rechazan el fichero y no hay soporte para llama.cpp, vLLM, TGI ni Ollama.
- Las compilaciones para RTX 40 y RTX 50 no están medidas por el autor; solo la RTX 3090 tiene mediciones.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan tasas concretas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de producción.
- Longitud de contexto: no disponible; verificar en la configuración del modelo base antes de diseñar flujos con prompts largos.
- Licencia: aunque se declara Apache 2.0, el enlace apunta a la licencia específica de Gemma 4 de Google; revisar sus términos para uso comercial.
- El tokenizador incluye una remediación de tokens glitch; en la prueba del autor con 30 cadenas afectadas repite 25 exactamente, frente a 17 de la revisión anterior, por lo que persisten fallos en algunas secuencias.
- La conversión depende de revisiones concretas de los repositorios de origen; reproducibilidad ligada a los hashes indicados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-v3
- Modelo base QAT GGUF: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente QAT: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- Modelo base sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it
- GGUF de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de la torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Documentación de conversión Gemma 4: https://github.com/iamwavecut/ninfer-all/blob/master/docs/gemma4.md#converting
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
