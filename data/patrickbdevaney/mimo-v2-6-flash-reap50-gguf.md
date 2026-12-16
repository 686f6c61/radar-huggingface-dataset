# patrickbdevaney/MiMo-V2.6-Flash-REAP50-GGUF

## Resumen

MiMo-V2.6-Flash-REAP50-GGUF es una conversión a formato GGUF de un checkpoint podado de MiMo-V2.6-Flash-RL, el modelo multimodal de Xiaomi con arquitectura Mixture-of-Experts (MoE). El autor, patrickbdevaney, ha aplicado una técnica de poda de expertos (REAP) que reduce de 256 a 128 los expertos enrutados por capa MoE, manteniendo aproximadamente 157.000 millones de parámetros totales en el modelo de lenguaje y unos 15.000 millones activos por token. El resultado se distribuye en archivos GGUF para llama.cpp, con una variante principal MXFP4 de 86,06 GiB y una variante Q2_K mixta de 61,64 GiB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran escala (visión y audio, además de texto) en máquinas con memoria unificada grande o múltiples GPU, algo imposible con el checkpoint original en safetensors. Sin embargo, el propio autor advierte explícitamente de que los archivos nunca se han cargado, servido ni evaluado: no hay mediciones de calidad, velocidad ni perplejidad. Es, por tanto, material experimental para usuarios avanzados de llama.cpp, no un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`mimo2`), 48 capas: capa 0 densa, capas 1-47 MoE; 9 capas de atención completa y 39 de ventana deslizante (ventana 128) |
| Parámetros totales | ~157.356.536.128 (metadatos del Hub) |
| Parámetros activos | ~15.000 millones por token (estimación del autor) |
| Longitud de contexto | 1.048.576 tokens declarados (`mimo2.context_length`); no probado, la calibración no superó 4.095 tokens |
| Tipos de cuantización | MXFP4 (expertos repackados de bloques MXFP4 originales), Q2_K mixto (gate/up en Q2_K, down en MXFP4, atención y embedding en Q8_0, head en Q6_K, 3,36 BPW); mmproj y MTP en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), archivos separados de tronco, `mmproj` y `mtp` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Mixture-of-Experts con 48 capas, donde la primera capa es densa y las 47 restantes son MoE. Tras la poda REAP, cada capa MoE conserva 128 expertos enrutados con top-8 activos por token, activación sigmoide y sin experto compartido. La atención combina 9 capas de atención completa con 39 capas de ventana deslizante de 128 tokens, lo que reduce el coste de la caché KV en contexto largo. El checkpoint original incluye tres capas MTP (multi-token prediction) que se distribuyen como archivos GGUF separados para decodificación especulativa, aunque el autor no ha verificado cómo cargarlas en llama.cpp.

El modelo base es MiMo-V2.6-Flash-RL de Xiaomi, con licencia MIT. La poda REAP elimina la mitad de los expertos enrutados por capa, lo que reduce el tamaño del checkpoint a cambio de un coste de calidad no medido. Los expertos del archivo MXFP4 son un repack directo de los bloques MXFP4 del checkpoint fuente, no una recuantización; en cambio, el archivo Q2_K sí recuantiza los expertos gate/up de 4 a 2 bits sin matriz de importancia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno.
- Procesamiento de imagen a texto (pipeline `image-text-to-text`) mediante el proyector multimodal `mmproj` con codificador de visión de 28 bloques.
- Procesamiento de audio mediante codificador de audio de 24 bloques con RVQ de 20 codebooks.
- Soporte de tool calling y function calling (heredado del modelo base, no verificado en esta conversión).
- Capacidades de agente y razonamiento multi-paso (heredadas, no verificadas).
- Decodificación especulativa mediante las capas MTP incluidas como archivos separados (no verificada su carga en llama.cpp).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Entrada de vídeo: no soportada en la ruta GGUF; requiere el checkpoint safetensors y un runtime que implemente la ruta de vídeo de MiMo.

## Casos de uso

- Asistente multimodal local en estación de trabajo: con 86 GiB de pesos MXFP4 más caché KV, el modelo puede atender conversaciones con imágenes y audio en máquinas con memoria unificada grande (por ejemplo, Apple Silicon de gama alta o DGX Spark), ofreciendo privacidad total al no requerir servicios en la nube.
- Análisis de documentos con imágenes: el codificador de visión permite extraer información de capturas, diagramas o documentos escaneados en un flujo de texto e imagen, útil para automatizar la revisión de informes técnicos.
- Transcripción y comprensión de audio: el codificador de audio con RVQ de 20 codebooks permite procesar grabaciones y responder preguntas sobre su contenido, adecuado para resúmenes de reuniones o análisis de llamadas.
- Investigación en poda de expertos: el repositorio sirve como material de estudio para evaluar el impacto de REAP en modelos MoE de gran escala, comparando el archivo MXFP4 (fiel al original) con el Q2_K (recuantizado).
- Experimentación con decodificación especulativa: los archivos MTP separados permiten investigar la aceleración por predicción multi-token en llama.cpp, aunque el autor no ha verificado su carga.
- Servidor compatible con OpenAI: llama-server puede exponer el modelo con endpoint compatible, integrándolo en aplicaciones existentes que consuman la API de OpenAI, siempre que se acepte que el rendimiento no está medido.
- Evaluación de hardware alternativo: el repositorio incluye recetas de portabilidad para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct e Intel Arc, lo que lo convierte en banco de pruebas para despliegues MoE en hardware diverso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los archivos nunca se han cargado, servido ni evaluado: no hay perplejidad, KL, prueba de aguja en pajar ni velocidad medida. Cualquier cifra de "~5 tok/s" asociada a la publicación es aritmética de ancho de banda de memoria, no una medición.

## Requisitos de hardware

- VRAM estimada para inferencia: ~86 GiB para pesos en MXFP4 antes de caché KV; ~61,64 GiB para Q2_K; añadir ~2,56 GiB (mmproj BF16) o ~1,46 GiB (mmproj Q8_0) si se usa multimodalidad; ~4,17 GiB (MTP BF16) o ~2,22 GiB (MTP Q8_0) si se usa decodificación especulativa.
- GPU recomendadas: H100/H200/B200 para el archivo MXFP4; configuraciones multi-GPU o memoria unificada grande para ambos archivos.
- Cabe en GPU de consumo: no en una sola RTX 4090 (24 GB) ni en RTX 50/40/30 de gama alta individuales; el autor menciona recetas multi-GPU para estas series, no probadas.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con arquitectura `mimo2`; el checkpoint safetensors para otros runtimes; no hay soporte documentado para vLLM, TGI u Ollama en esta conversión.
- Latencia y throughput estimados: no disponibles; no hay mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-REAP50-GGUF (este) | ~157B totales, ~15B activos | 1.048.576 | MIT | GGUF en Hub | Poda REAP a 128 expertos; sin evaluar |
| MiMo-V2.6-Flash-REAP50 (safetensors) | ~157B totales, ~15B activos | 1.048.576 | MIT | Safetensors en Hub | Checkpoint fuente; soporta ruta de vídeo |
| XiaomiMiMo/MiMo-V2.6-Flash-RL | no disponible | no disponible | MIT | Hub | Modelo original sin podar (256 expertos) |

No se dispone de datos de benchmarks para establecer comparaciones de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Estado experimental: los archivos nunca se han cargado, servido ni evaluado; no hay medición de calidad, velocidad ni perplejidad. No se recomienda su uso en producción sin validación propia.
- Coste de calidad desconocido: la poda REAP elimina la mitad de los expertos enrutados y el archivo Q2_K recuantiza gate/up de 4 a 2 bits sin matriz de importancia; el impacto en calidad no se ha medido.
- Contexto declarado de 1.048.576 tokens no probado: la calibración nunca superó 4.095 tokens, por lo que el comportamiento en contexto largo es incierto.
- Sin entrada de vídeo en GGUF: `libmtmd` de llama.cpp no tiene modalidad de vídeo en su núcleo; el helper opcional con ffmpeg no se ha probado con este modelo.
- Carga de MTP no verificada: no se ha comprobado cómo debe cargar llama.cpp los archivos `mtp-*.gguf` para decodificación especulativa.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Riesgo de alucinación: inherente a modelos de lenguaje de gran escala; sin evaluación, no hay datos sobre su magnitud.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo.
- Requisitos de memoria muy elevados: 86 GiB en MXFP4 excluye la mayoría de equipos de consumo individuales.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50-GGUF
- Checkpoint fuente safetensors: https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50
- Modelo original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Recetas de portabilidad y contrato de verificación: https://github.com/patrickbdevaney/xiaomi-2.6-flash-REAP/tree/main/PORTING
- Paper referenciado (arXiv): https://arxiv.org/abs/2510.13999
