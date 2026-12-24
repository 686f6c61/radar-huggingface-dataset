# turkishai/Qwen3.5-27B

## Resumen

Qwen3.5-27B es un modelo fundacional multimodal de tipo causal con codificador de vision, desarrollado por el equipo Qwen (Alibaba). El repositorio `turkishai/Qwen3.5-27B` es un espejo comunitario del modelo original `Qwen/Qwen3.5-27B`: los pesos no se han modificado y solo se han anadido la atribucion y la documentacion de licencia. Esta ficha describe por tanto el modelo original.

El modelo combina una arquitectura hibrida basada en Gated DeltaNet con atencion dispersa Mixture-of-Experts, lo que le permite procesar tanto texto como imagenes con una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000 tokens. Cuenta con 27.781.427.952 parametros (unos 27,8 B) y fue entrenado con un enfoque de fusion temprana de tokens multimodales, reinforcement learning a escala de millones de agentes y cobertura de 201 idiomas y dialectos.

Es relevante ahora porque supone la convergencia de las lineas de modelos de texto (Qwen3) y de vision-lenguaje (Qwen3-VL) en una sola arquitectura, con mejoras declaradas en razonamiento, codigo, agentes y comprension visual. La version de la comunidad conserva la licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet (atencion lineal) + atencion dispersa MoE; 64 capas con disposicion 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.781.427.952 (≈27,8 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativa; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 55,6 GB; compatible con Transformers, vLLM, SGLang y KTransformers) |

Datos adicionales de configuracion: dimension oculta de 5120, token embedding de 248.320 (con padding), dimension intermedia del FFN de 17.408 y salida del LM de 248.320. Gated DeltaNet usa 48 cabezas lineales para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 24 cabezas para Q y 4 para KV con dimension de cabeza 256 y dimension de Rotary Position Embedding de 64. MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

Qwen3.5-27B es un transformer causal de 64 capas que intercala dos mecanismos de atencion en un patron repetido 16 veces: tres bloques consecutivos de Gated DeltaNet seguidos de un bloque de Gated Attention, cada uno emparejado con su red feed-forward. Gated DeltaNet es un mecanismo de atencion lineal que sustituye parte de la atencion cuadratica por estado recurrente, mientras que los bloques de Gated Attention aportan atencion completa. El modelo incorpora ademas un codificador de vision y se entreno con fusion temprana de tokens multimodales, lo que permite paridad intergeneracional con Qwen3 y supera a Qwen3-VL en benchmarks de razonamiento, codigo, agentes y comprension visual.

El entrenamiento consta de dos fases, pre-entrenamiento y post-entrenamiento, con reinforcement learning escalado a entornos de millones de agentes y distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento reporta una eficiencia multimodal cercana al 100 % respecto al entrenamiento solo de texto y usa marcos de RL asincronos con soporte de andamiajes de agentes a gran escala. El modelo incluye MTP (multi-token prediction) entrenado con multi-steps, que habilita decodificacion especulativa para reducir la latencia de inferencia. No se detalla en la informacion disponible el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en 201 idiomas y dialectos.
- Generacion de codigo y resolucion de problemas de programacion.
- Matematicas y razonamiento de varios pasos.
- Comprension visual: entrada de imagen y texto (pipeline `image-text-to-text`), con codificador de vision integrado.
- Soporte de tool calling y function calling mediante etiquetas de razonamiento y modo conversacional, segun se deduce de la arquitectura de agentes y del tag `conversational`.
- Capacidades de agente: entrenamiento de RL a escala de millones de agentes y ejecucion multi-paso en entornos orquestados.
- Contexto muy largo: 262.144 tokens nativos y hasta 1.010.000 tokens extendidos.
- Decodificacion especulativa mediante MTP (multi-token prediction).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener el historial completo de una interaccion extensa o procesar documentos de referencia largos sin truncar.
- Generacion de codigo en produccion: admite tool calling y se integra en vLLM o SGLang para atender solicitudes de completado y refactorizacion de codigo dentro de pipelines de CI/CD con baja latencia.
- Analisis de documentos e imagenes: al recibir imagen y texto, puede extraer informacion de capturas, diagramas o documentos escaneados combinados con instrucciones en lenguaje natural, util en automatizacion de facturas y formularios.
- Agentes autonomos multi-paso: el entrenamiento de RL con entornos de agentes y la ventana extendida de hasta 1.010.000 tokens le permiten mantener el estado de tareas largas con muchas llamadas a herramientas.
- Razonamiento y matematicas asistidas: para tutoria, resolucion de problemas y verificación de calculos en aplicaciones educativas o de analisis tecnico, aprovechando el modo de razonamiento y MTP.
- Despliegue multilingue global: con 201 idiomas y dialectos soportados, es adecuado para servicios de traduccion, moderacion de contenido o busqueda semantica en mercados internacionales.
- Resumen y QA sobre corpus extensos: la extension a 1.010.000 tokens permite consultar libros completos, bases de codigo o registros historicos sin chunking agresivo.
- Vision para inspeccion industrial: el pipeline image-text-to-text admite descripcion y clasificacion de imagenes en tareas de control de calidad o monitorizacion.

## Benchmarks y rendimiento

Los datos publicados en la model card incluyen la categoria de conocimiento (MMLU-Pro) y comparan con GPT-5-mini (2025-08-07), GPT-OSS-120B, Qwen3-235B-A22B, Qwen3.5-122B-A10B y Qwen3.5-35B-A3B:

| Modelo | MMLU-Pro |
|---|---|
| GPT-5-mini 2025-08-07 | 83,7 |
| GPT-OSS-120B | 80,8 |
| Qwen3-235B-A22B | 84,4 |
| Qwen3.5-122B-A10B | 86,7 |
| Qwen3.5-27B | 86,1 |
| Qwen3.5-35B-A3B | 85,3 |

La model card enlaza una imagen con resultados adicionales de benchmarks que no aparece transcrita en la informacion disponible; no se han publicado en el texto extraido resultados de HumanEval, GSM8K u otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, los pesos en safetensors ocupan 55,6 GB (fp16/bf16) y las cuantizaciones reducen esa cifra, pero no se detallan en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano (27,8 B) y la ventana de contexto, se recomienda hardware profesional de alta VRAM, aunque no se especifica un modelo concreto.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y KTransformers, segun la model card. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la arquitectura Gated DeltaNet + MoE y el MTP se presentan como mecanismos para reducir latencia y coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B | ≈27,8 B | 262.144 / 1.010.000 | 86,1 | Apache 2.0 | Hugging Face (original y espejo) |
| Qwen3.5-122B-A10B | no disponible (MoE) | no disponible | 86,7 | Apache 2.0 (segun familia) | Hugging Face |
| Qwen3.5-35B-A3B | no disponible (MoE) | no disponible | 85,3 | Apache 2.0 (segun familia) | Hugging Face |
| Qwen3-235B-A22B | 235 B / 22 B activos | no disponible | 84,4 | no disponible | Hugging Face |
| GPT-OSS-120B | 120 B | no disponible | 80,8 | no disponible | no disponible |
| GPT-5-mini 2025-08-07 | no disponible | no disponible | 83,7 | propietaria | API |

Qwen3.5-27B supera en MMLU-Pro a GPT-5-mini y GPT-OSS-120B y queda ligeramente por debajo de Qwen3.5-122B-A10B (86,7 frente a 86,1) con una fraccion de los parametros. Los datos de contexto y parametros activos de los modelos comparados no estaban disponibles en la informacion extraida.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al cubrir 201 idiomas, cabe esperar disparidad de calidad entre idiomas de alto y bajo recurso.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de este tamano; no se reportan tasas concretas de alucinacion.
- Limitaciones de contexto o idioma: la ventana nativa es de 262.144 tokens y la extension a 1.010.000 tokens requiere configuracion adicional; el rendimiento en idiomas minoritarios no esta cuantificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y conservacion del aviso de licencia; el espejo `turkishai/Qwen3.5-27B` anade documentacion de licencia y atribucion, y debe citarse al autor original (Qwen).
- Caveats para produccion: el repositorio es un espejo comunitario con 0 descargas y 0 likes, creado y actualizado el 24 de diciembre de 2026; para produccion se recomienda usar el repositorio oficial `Qwen/Qwen3.5-27B`. La model card indica una version nueva (`Qwen/Qwen3.6-27B`), por lo que conviene evaluar si el modelo ha quedado superado. No se detallan tipos de cuantizacion ni requisitos de hardware verificados.
- Las etiquetas think se mencionan en la arquitectura de razonamiento, pero su comportamiento exacto en despliegue no se documenta en la informacion disponible.

## Enlaces

- Repositorio espejo: https://huggingface.co/turkishai/Qwen3.5-27B
- Repositorio original: https://huggingface.co/Qwen/Qwen3.5-27B
- Arbol de la version original: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Licencia: https://huggingface.co/Qwen/Qwen3.5-27B/blob/main/LICENSE
- Texto de la licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Version nueva referenciada: https://huggingface.co/Qwen/Qwen3.6-27B
