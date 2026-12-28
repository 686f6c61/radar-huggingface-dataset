# turkishai/Cakir-1B-A150M-Instruct

## Resumen

Çakır 1B A150M Instruct (CakirByteLM-Instruct) es un modelo de lenguaje híbrido para turco desarrollado por DevHunterAI, publicado en el espacio turkishai de Hugging Face. Se trata de la variante ajustada a instrucciones del modelo base Cakir-1B-A150M-Base, un modelo híbrido de arquitectura Byte Latent Transformer + Mamba2/GQA + MoE disperso con bucle latente de tipo Ponder, que opera sin tokenizador: procesa bytes UTF-8 en bruto y genera bytes UTF-8 en bruto.

Con unos 1,13 mil millones de parámetros totales y aproximadamente 153 millones de parámetros activos por token (MoE disperso, top-1 de 16 expertos), el modelo está entrenado sobre unos 3 mil millones de tokens de texto turco y ajustado con aproximadamente 59.000 diálogos nativos turcos. Su relevancia radica en la arquitectura que demuestra: un modelo byte-level sin tokenizer, con atención híbrida SSM/transformer y capacidades de razonamiento latente, aplicado a un idioma morfológicamente rico y con caracteres propios del turco (ı, İ, ğ, ş, ç, ö, ü) donde los tokenizadores convencionales suelen fragmentar mal las palabras.

El autor lo posiciona explícitamente como un artefacto de investigación y no como un chatbot de producción. El valor está en la arquitectura y en la metodología de entrenamiento (mezcla de replay, filtrado conservador de datos SFT nativos), no en una calidad conversacional competitiva con modelos de su clase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Byte Latent Transformer + Mamba2/GQA + MoE disperso + bucle latente de tipo Ponder |
| Parametros totales | ~1,13B |
| Parametros activos | ~153M por token (MoE disperso, top-1 de 16 expertos) |
| Longitud de contexto | 3072 bytes (512 patches × 6 bytes) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | No disponible (tamaño de repo 4,5 GB) |

## Arquitectura y entrenamiento

El modelo combina varias familias en un diseño poco convencional: un Byte Latent Transformer que agrupa bytes en patches de 6 bytes (512 patches de contexto máximo), capas con atención de tipo Mamba2 y Grouped Query Attention (GQA), una capa MoE dispersa con 16 expertos y enrutamiento top-1, y un bucle latente inspirado en Ponder que permite pasos de cómputo adicionales sin emitir tokens. No hay tokenizador: la entrada y la salida son bytes UTF-8 sin procesar, lo que elimina el sesgo de tokenización sobre morfología turca y reduce el vocabulario necesario.

El preentrenamiento base consumió aproximadamente 3 mil millones de tokens (unos 12 GB) del conjunto hasankursun/turkish-corpus-100b. La fase SFT v2 se diseñó de forma conservadora tras un primer intento (SFT v1) con datos traducidos automáticamente que borró conocimiento del modelo base. El conjunto SFT final incluía 4.440 diálogos filtrados de serhatkagans/turkish-chat-sft-v3 y 54.561 diálogos filtrados de MarulAI/Marul-SFT-TR (se excluyeron trazas de razonamiento, diálogos de uso de herramientas y respuestas de más de ~1500 bytes), más unos 940 diálogos sintéticos de identidad y conversación cotidiana y unos 940 de memoria episódica con variantes de distractor y ejemplos negativos para evitar confabulación. La técnica clave fue la mezcla de replay: el 40 % de cada lote de entrenamiento provenía del corpus de preentrenamiento original, lo que preservó el conocimiento base. No se especifica si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto en turco con interfaz byte-level, sin tokenizador.
- Conversación multi-turno breve con ventana de 3072 bytes.
- Transformaciones de texto sensibles a los caracteres turcos (mayúsculas a minúsculas con distinción entre i/İ e ı/I, preservación de ğ, ş, ç, ö, ü).
- Recuerdo episódico dentro de la conversación de hechos aportados por el usuario (nombre, ciudad, trabajo, mascota, equipo, comida), incluyendo respuestas negativas del tipo "no me lo has dicho" para reducir confabulación.
- Identidad definida como Çakır, desarrollado por DevHunterAI.
- Razonamiento latente mediante bucle tipo Ponder (pasos computacionales adicionales sin emitir tokens).
- Razonamiento de dominio golpeo con trazas filtradas en la información disponible.
- No se documenta soporte de tool calling, function calling, agentes o capacidades multimodales en la información disponible.

## Casos de uso

- Normalización de texto turco en pipelines de búsqueda o indexación: el modelo corregir mayúsculas a minúsculas respetando reglas turcas (IĞDIR → ığdır, İZMİR → izmir) gracias a su interfaz byte-level, que evita errores típicos de tokenizadores con la i turca.
- Asistente conversacional de bajo coste en turco para dominios muy acotados: con 153M de parámetros activos y ventana de 3072 bytes, puede atender preguntas factuales cortas o saludos sin GPU de gama alta, siempre aceptando su calidad inconsistente.
- Experimentación académica con modelos byte-level y state-space: es un punto de partida reproducible para estudiar las ventajas de Byte Latent Transformer + Mamba2 frente a transformers con tokenizer en idiomas aglutinantes como el turco.
- Benchmarking de metodologías de SFT conservadoras: la receta con replay mixing del 40 % y filtrado selectivo de datos sirve como referencia para proyectos que quieren ajustar modelos pequeños sin olvido catastrófico.
- Investigación sobre memoria en conversación: los datos sintéticos de memoria episódica permiten estudiar cómo los modelos pequeños gestionan el recuerdo de hechos aportados por el usuario y cómo responden con "no lo sé" en lugar de inventar.
- Prototipado de correctores ortográficos turcos ligeros: el modelo puede integrarse en tuberías de preprocesado de texto en un servidor de CPU o GPU consumer para transformaciones de caja y manejo de caracteres especiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: con ~1,13B de parámetros totales en pesos de 16 bits se requieren aproximadamente 2,5-3 GB de VRAM; en 8 bits, unos 1,5 GB; en 4 bits, alrededor de 1 GB. Los pesos se distribuyen en un repositorio de 4,5 GB, lo que podría sugerir artefactos adicionales incluidos (no confirmado).
- Dado que solo se activan ~153M de parámetros por token, el cómputo por token es menor que el de un modelo denso de 1B, pero el almacenamiento sigue requiriendo los ~1,13B completos.
- Cabe holgadamente en GPUs de consumo: cualquier GPU con 6 GB o más (RTX 3060, 4060, 3080, 4090) es suficiente; también en CPU con RAM de 8 GB o más usando cuantización.
- Opciones de despliegue: no se documenta en la información disponible. La arquitectura híbrida Mamba2 + MoE + byte-level no es compatible con todos los motores estándar (vLLM, llama.cpp, Ollama, TGI); el autor no indica un runner de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Çakır 1B A150M Instruct | ~1,13B (153M activos) | 3072 bytes | MIT | Hugging Face | Byte-level, sin tokenizer, turco |
| No disponible | - | - | - | - | No se conocen alternativas equivalentes en la información proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada (ni por arquitectura byte-level + Mamba2 + MoE en turco, ni por tamaño y tarea). Se recomienda consultar la colección Cakir v1.0 del autor y modelos turcos de tamaño similar para una comparación real.

## Limitaciones y advertencias

- El propio autor lo describe como artefacto de investigación, no como chatbot de producción; la calidad conversacional es "real pero limitada e inconsistente".
- Entrenado únicamente en turco: no se espera buen rendimiento en otros idiomas.
- Ventana de contexto de solo 3072 bytes (512 patches × 6 bytes), muy corta para tareas que requieran contexto extenso.
- Solo ~3B tokens de preentrenamiento: el conocimiento factual es limitado y la tasa de alucinación probablemente alta fuera de dominios vistos.
- Riesgo de confabulación mitigado parcialmente con ejemplos negativos en SFT, pero no eliminado.
- El primer intento de SFT con datos traducidos automáticamente provocó olvido catastrófico; la versión actual puede presentar residuos de ese comportamiento.
- No se documenta soporte de tool calling, agentes, ni multimodalidad, y las trazas de razonamiento se excluyeron del entrenamiento.
- Licencia MIT: permite uso comercial y modificación, pero no exime de responsabilidad por los sesgos del corpus de entrenamiento ni por errores factuales.
- Al ser un modelo byte-level sin tokenizador, la integración con herramientas estándar (motores de inferencia, librerías de cuantización) puede requerir soporte específico no documentado.
- Modelo replicado/redistribuido por turkishai: los pesos se conservan del original de DevHunterAI; las citas y atribuciones deben referirse al repositorio original.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/turkishai/Cakir-1B-A150M-Instruct
- Modelo base: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Base
- Repositorio original de pesos: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Instruct
- Revisión específica de pesos originales: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Instruct/tree/b0f7a2b90355df5656f31cb365aee74e4a9b49cc
- Dataset de preentrenamiento: https://huggingface.co/datasets/hasankursun/turkish-corpus-100b
- Dataset SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
- Dataset SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Dataset complementario (tesauro turco): https://huggingface.co/datasets/agmmnn/turkish-thesaurus-synonyms-antonyms
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/cakir-1b-a150m-instruct.html
- Blog del autor: https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Catálogo de modelos Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit
