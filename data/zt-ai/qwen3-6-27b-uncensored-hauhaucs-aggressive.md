# zt-ai/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive

## Resumen

Qwen3.6-27B-Uncensored-HauhauCS-Aggressive es una version "abliterada" (sin mecanismos de rechazo) del modelo multimodal Qwen/Qwen3.6-27B, desarrollada por el usuario HauhauCS y redistribuida en el espacio zt-ai como cuantizaciones GGUF. El modelo conserva las capacidades del original (razonamiento, codigo, tool calling, vision y comprension de video) mientras elimina las negativas del modelo base, segun el autor con una tasa de 0/465 rechazos en su benchmark interno.

Se trata de un transformer denso de 27.000 millones de parametros con una arquitectura hibrida que combina 48 capas de atencion lineal Gated DeltaNet con 16 capas de atencion completa "gated". Su ventana nativa de 262.000 tokens, extensible a cerca de 1 millon mediante YaRN, le permite manejar contextos muy largos, caracteristica especialmente relevante para agentes y pipelines de codigo.

La relevancia actual radica en varios factores: es multimodal nativo (texto, imagen y video con el proyector mmproj), se distribuye con cuantizaciones optimizadas mediante importance matrix (imatrix) y perfiles K_P propios, y usa una licencia Apache 2.0 que facilita su uso comercial. El aviso principal es que el modelo proviene de una manipulacion de pesos (abliteration) sin evaluacion independiente publicada y no se han divulgado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (Gated DeltaNet con atencion lineal y Gated Attention completa) |
| Parametros totales | 26.896M (27B denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K nativos; extensible a ~1M con YaRN |
| Tipos de cuantizacion | GGUF: Q8_K_P, Q8_0, Q6_K_P, Q6_K, Q5_K_P, Q5_K_M, Q4_K_P, Q4_K_M, IQ4_XS, Q3_K_P, Q3_K_M, IQ3_M, IQ3_XS, Q2_K_P, IQ2_M; proyector mmproj f16 |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix) y proyector mmproj GGUF |

Detalles de arquitectura segun la model card: 64 capas con el layout `16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, 48 capas de atencion lineal y 16 de atencion completa; Gated DeltaNet con 48 cabezas V y 16 cabezas QK de dimension 128; Gated Attention con 24 cabezas Q y 4 KV de dimension 256 (rope dim 64); dimension oculta de 5120, FFN de 17408 y vocabulario de 248320 tokens.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-27B, un transformer denso de 27B con diseno hibrido: la mayoria de sus capas usan Gated DeltaNet (mecanismo de atencion lineal con estados compresivos) y solo una de cada cuatro usa atencion completa con compuerta. Esta combinacion permite mantener eficiencia computacional a contexts muy largos, lo que explica la ventana de 262K tokens nativa y la extension practica hasta ~1M con YaRN. El modelo es multimodal de forma nativa (texto, imagen y video) y se acompaña de un proyector mmproj en formato f16 de 928 MB.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO en el modelo original. La intervencion realizada por HauhauCS es exclusivamente de cuantizacion y de eliminacion de rechazos (abliteration); el autor declara que no hay cambios en datasets ni en capacidades respecto al modelo base. Las cuantizaciones se generaron con importance matrix para preservar la calidad tras la abliteracion, y los perfiles K_P ("Perfect") son esquemas de cuantizacion personalizados que, segun el autor, ganan 1-2 niveles de calidad a costa de un 5-15% mas de tamano respecto a la cuantizacion base. No se ha publicado informacion sobre la metodologia exacta de abliteracion.

## Capacidades

- Generacion de texto, razonamiento y matemáticas con modo de pensamiento; la card menciona la etiqueta think para el modo thinking.
- Generacion de codigo, con soporte para agentes, tool calling y function calling.
- Razonamiento multi-paso para flujos agenticos.
- Capacidades multimodales nativas: comprension de imagen y video (pipeline image-text-to-text, con archivo mmproj adjunto).
- Contexto largo de 262K tokens nativos, extensible con YaRN.
- Multilingue, con enfasis documentado en ingles y chino.
- Variante "aggressive" disenada para responder directamente a prompts sensibles sin preambulo, segun la card.

## Casos de uso

- Agentes de programacion en entornos de desarrollo: el modelo combina tool calling, contexto de 262K tokens y codigo de calidad competitiva, lo que permite mantener el estado de repositorios grandes dentro de la ventana de contexto y encadenar ediciones multi-archivo.
- Atencion al cliente automatizada: con 262K tokens puede sostener conversaciones multi-turno con historial extenso y documentos de conocimiento largos (manuales, politicas) sin truncamiento agresivo.
- Analisis documental con imagenes: al ser multimodal nativo admite OCR, extraccion de datos de facturas, capturas o diagramas tacticales en un solo pipeline, usando el proyector mmproj en runtimes GGUF.
- Investigacion con contenido sensible: la variante Aggressive elimina rechazos en prompts que el base bloquearia, util en casos como red-team, analisis de seguridad o investigacion en datos de abuso con protocolos de evaluacion.
- Copiloto de escritura tecnica en registro libre: para guiones, documentacion de seguridad o contenido que suele chocar con filtros de politica, el modelo mantiene la utilidad sin interrupciones, con la advertencia de que las salidas no estan moderadas.
- Procesamiento de video para descripcion o anotacion: la entrada de video nativa y el contexto largo permiten resumir clips extensos o generar transcripciones descriptivas.
- Despliegue en hardware local con llama.cpp/LM Studio: los multiples niveles de cuantizacion (desde IQ2_M de 10 GB hasta Q8_K_P de 32 GB) permiten ajustar el modelo a distintos presupuestos de VRAM/GPU en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una tasa interna de 0/465 rechazos en el benchmark de refusal propio de HauhauCS, sin resultados de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos en GGUF + overhead): IQ2_M ≈ 10 GB; Q2_K_P ≈ 12 GB; IQ3_XS ≈ 12 GB; IQ3_M ≈ 13 GB; Q3_K_P ≈ 14 GB; IQ4_XS ≈ 15 GB; Q4_K_P ≈ 18 GB; Q5_K_P ≈ 21 GB; Q6_K_P ≈ 23 GB; Q8_K_P ≈ 32 GB. Añadir ~928 MB para el proyector mmproj y memoria adicional para la KV cache (crece con longitud de contexto).
- GPU recomendadas: RTX 3090/4090 (24 GB) pueden ejecutar hasta Q4_K_P o Q5_K_P; A100 40/80 GB, H100 y L40S soportan Q6/Q8 en deploy completo.
- Cabe en GPU consumer: si; RTX 4090/3090 con cuantizaciones IQ4_XS o Q4_K_P y contexto moderado; tarjetas de 12-16 GB (RTX 4070, 4060 Ti 16 GB) solo con IQ2/IQ3 y reduccion de contexto.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y cualquier runtime compatible con GGUF; los perfiles K_P son compatibles sin compilaciones especiales segun el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Qwen3.6-27B-Uncensored-HauhauCS-Aggressive (este) | 27B denso | 262K (hasta ~1M con YaRN) | Si (texto, imagen, video) | Apache 2.0 | Solo refusal 0/465 propio |
| Qwen3.6-27B-Uncensored-HauhauCS-Balanced | 27B denso | 262K | Si | Apache 2.0 | Refusal 0/465; recomendado por el autor como default |
| Qwen/Qwen3.6-27B (base) | 27B denso | 262K | Si | Apache 2.0 (segun metadatos) | No disponible en la informacion |
| Otras variantes uncensored de modelos equivalentes | No disponible | No disponible | No disponible | No disponible | No disponible |

La eleccion entre Aggressive y Balanced es la comparativa mas directa: misma arquitectura y tasa de rechazo, diferencia en el estilo de respuesta en prompts sensibles (Aggressive omite el preambulo y Balanced razona en voz alta antes de responder). El autor recomienda Balanced por defecto.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo no incorpora cambios de entrenamiento respecto al base, pero al eliminar los rechazos el modelo respondera con seguridad tambien en dominios donde podria carecer de base factica; la supervision humana es imprescindible.
- Sesgos conocidos: no se documentan evaluaciones de sesgo en la card; la abliteracion puede eliminar frenos que contienen parcialmente sesgos y contenido dañino.
- Uso responsable: el autor recomienda la variante Balanced por defecto; Aggressive esta pensado para usuarios que buscan respuestas directas en prompts sensibles, con implicaciones legales y de seguridad que el despliegue debe gestionar.
- Licencia: los metadatos declaran Apache 2.0, pero la card de Hugging Face no incluye un texto de licencia verificado en el repo; conviene revisar la licencia del modelo base Qwen/Qwen3.6-27B antes de uso comercial.
- Limitaciones de idioma: la documentacion solo declara ingles, chino y multilingue; no hay evaluaciones de calidad en castellano ni de cobertura de contextos de 1M con YaRN.
- Limitaciones de contexto: la extension a ~1M via YaRN puede degradar la coherencia; no se publican resultados del rendimiento a longitudes extremas.
- Calidad de cuantizaciones: los K_P son perfiles propietarios de HauhauCS; los cuantizados bajos (IQ2/IQ3) degradan la calidad, y LM Studio puede mostrar "?" en la columna de cuantizacion (problema de visualizacion, segun el autor).
- Repo de 169.8 GB: descargar todo el repo es costoso; conviene bajarse solo el fichero GGUF deseado y el mmproj.
- Sin evaluacion independiente: la tasa 0/465 es una metrica autodeclarada sin replicacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zt-ai/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Variante Balanced: https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Balanced
- Repositorio original del autor (Aggressive): https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive
- Ficheros GGUF de ejemplo (en repo del autor): https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive/resolve/main/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-Q4_K_P.gguf
- Proyector multimodal mmproj: https://huggingface.co/HauhauCS/Qwen3.6-27B-Uncensored-HauhauCS-Aggressive/resolve/main/mmproj-Qwen3.6-27B-Uncensored-HauhauCS-Aggressive-f16.gguf
- Discord del autor: https://discord.gg/SZ5vacTXYf
