# Sai923/Chirayan-Omni-2.4B-8bit

## Resumen

Chirayan-Omni-2.4B-8bit es un modelo multimodal ("omni-modal") publicado por el usuario Sai923 en Hugging Face bajo licencia Apache 2.0. Segun su model card, combina un backbone de lenguaje denso de 1M de tokens de contexto con un encoder denso de vision, audio y texto, y un proyector multimodal, destilado y afinado con datos Apache 2.0 mediante QLoRA y destilacion de conocimiento. Los modelos base declarados son XHToken/Spark-X2.6-1.7B, google/embeddinggemma-2 y XHToken/Spark-X2.6-4B.

El modelo se distribuye en precision de 8 bits (LLM.int8) con pesos en safetensors, con un tamano de repositorio de 3,5 GB. La model card declara soporte para texto, codigo, imagenes, audio y video, asi como comprension de documentos. El propio autor advierte explicitamente que el modelo presenta numerosas alucinaciones y que, desde la perspectiva de un consumidor general, resulta "inutilizable", describiendolo como un proyecto de tiempo libre realizado con asistencia de herramientas de IA agentica.

La relevancia de esta ficha es limitada: el repositorio no registra descargas ni likes, no aporta resultados de benchmarks ni detalles verificables de entrenamiento, y la propia documentacion del autor rebaja las expectativas de uso en produccion. Se documenta como referencia tecnica de un experimento personal de destilacion multimodal, no como un modelo recomendado para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje denso con contexto de 1M de tokens + encoder denso multimodal (vision/audio/texto) + proyector multimodal; detalles internos no disponibles |
| Parametros totales | 2,4B (segun el nombre del modelo; no se detalla el desglose por componente) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1M de tokens (declarado en la model card para el backbone) |
| Tipos de cuantizacion | 8 bits (LLM.int8); no se indica disponibilidad de otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repo de 3,5 GB) |

## Arquitectura y entrenamiento

La model card describe una arquitectura omni-modal compuesta por tres piezas: un backbone de lenguaje denso con ventana de contexto de 1M de tokens, un encoder denso que procesa vision, audio y texto, y un proyector multimodal que conecta ambos. El modelo base principal es XHToken/Spark-X2.6-1.7B, con google/embeddinggemma-2 y XHToken/Spark-X2.6-4B tambien listados como modelos base, lo que sugiere una mezcla de inicializacion y destilacion desde varios modelos.

El entrenamiento declarado combina QLoRA y destilacion de conocimiento con datos bajo licencia Apache 2.0. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se aportan innovaciones tecnicas verificables mas alla de la propia combinacion multimodal y la cuantizacion LLM.int8 aplicada al modelo final. La ausencia de un paper o de documentacion tecnica adicional impide validar los detalles arquitectonicos declarados.

## Capacidades

- Generacion de texto y codigo, segun la model card.
- Procesamiento de imagenes mediante el encoder de vision.
- Procesamiento de audio, con soporte declarado de entrada de audio.
- Procesamiento de video.
- Comprension de documentos (document-understanding).
- Capacidades multimodales combinadas (texto + imagen + audio + video en una misma arquitectura).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Experimentacion academica con destilacion multimodal: el modelo puede servir como caso de estudio de como se combinan QLoRA y destilacion de conocimiento sobre un backbone de 1,7B para anadir modalidades de vision y audio, aunque su calidad real no esta validada.
- Prototipado rapido de interfaces multimodales: gracias a su tamano reducido (2,4B en 8 bits, repo de 3,5 GB) puede cargarse en entornos de desarrollo para probar pipelines de entrada de imagen o audio antes de migrar a modelos mayores.
- Evaluacion de comprension de documentos en entornos de investigacion: la model card declara soporte de document-understanding, por lo que podria emplearse en pruebas exploratorias de extraccion de informacion de PDF o imagenes de documentos.
- Pruebas de contexto largo: el backbone declara 1M de tokens de contexto, lo que permite experimentar con tareas de recuperacion de informacion en secuencias muy largas, siempre que se verifique el comportamiento real del modelo.
- Base para fine-tuning posterior: al estar bajo Apache 2.0 y en safetensors, puede utilizarse como punto de partida para ajustes especificos en tareas de vision o audio en laboratorios con recursos limitados.
- Demostraciones docentes: su licencia permisiva y su tamano manejable lo hacen util para ilustrar conceptos de modelos omni-modales en cursos o talleres, con la advertencia explicita de sus alucinaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en precision de 8 bits para los pesos del modelo, mas memoria adicional para el encoder multimodal, el proyector y las cache de atencion; no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles. Por tamano, el modelo seria ejecutable en GPUs consumer con 8 GB o mas de VRAM.
- Cabe en GPU consumer: previsiblemente si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, aunque no hay validacion publicada.
- Opciones de despliegue: no se indican frameworks soportados (vLLM, llama.cpp, Ollama, TGI); al estar en safetensors y ser multimodal, el despliegue requeriria infraestructura personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chirayan-Omni-2.4B-8bit | 2,4B (declarado) | 1M (declarado) | Texto, imagen, audio, video, documentos | Apache 2.0 | Hugging Face, 0 descargas |
| XHToken/Spark-X2.6-1.7B | 1,7B | No disponible | No disponible | No disponible | Modelo base en Hugging Face |
| XHToken/Spark-X2.6-4B | 4B | No disponible | No disponible | No disponible | Modelo base en Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos base para realizar una comparativa cuantitativa. No se han identificado en la informacion proporcionada otros modelos omni-modales comparables de tamano similar.

## Limitaciones y advertencias

- El propio autor declara que el modelo presenta numerosas alucinaciones y que resulta "inutilizable" desde la perspectiva de un consumidor general.
- Se describe como un proyecto personal de tiempo libre, sin validacion ni pruebas publicadas.
- No hay resultados de benchmarks ni evaluaciones de calidad.
- No se especifican los idiomas soportados, por lo que el comportamiento multilingue es desconocido.
- El contexto de 1M de tokens es una declaracion de la model card sin verificacion independiente.
- No se documentan sesgos conocidos, pero la ausencia de informacion sobre el dataset de entrenamiento impide evaluarlos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la calidad no verificada y las advertencias del autor desaconsejan su uso en produccion.
- El repositorio no registra descargas ni likes, lo que indica ausencia de adopcion o validacion por parte de la comunidad.
- No se indican frameworks de despliegue compatibles, lo que anade friccion a la integracion.

## Enlaces

- Hugging Face: https://huggingface.co/Sai923/Chirayan-Omni-2.4B-8bit
- Modelo base XHToken/Spark-X2.6-1.7B: https://huggingface.co/XHToken/Spark-X2.6-1.7B
- Modelo base XHToken/Spark-X2.6-4B: https://huggingface.co/XHToken/Spark-X2.6-4B
- Modelo base google/embeddinggemma-2: https://huggingface.co/google/embeddinggemma-2
