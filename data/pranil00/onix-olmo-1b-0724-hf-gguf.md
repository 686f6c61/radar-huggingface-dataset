# pranil00/ONIX-OLMo-1B-0724-hf-GGUF

## Resumen

ONIX-OLMo-1B-0724-hf-GGUF es una cuantización en formato GGUF del modelo base allenai/OLMo-1B-0724-hf, publicada por el usuario pranil00 bajo el paraguas de la denominada "ONIX Community". Se trata, por tanto, de una conversión de pesos y no de un modelo entrenado desde cero: el trabajo original corresponde a Allen Institute for AI (Ai2) dentro de la familia OLMo, un proyecto de modelos de lenguaje totalmente abiertos (pesos, datos de entrenamiento y código).

El modelo base OLMo-1B-0724-hf es un transformer decoder-only de aproximadamente 1.280 millones de parámetros (1,279.787.008 según los safetensors de referencia), con una ventana de contexto de 2048 tokens en su versión de julio de 2024. Esta publicación concreta ofrece los pesos en cuantización Q5_K_M, con un tamaño de fichero de unos 0,85 GB, lo que permite ejecutarlo en hardware muy modesto, incluidos equipos de consumo y Apple Silicon.

La relevancia de esta ficha es acotada pero clara: sirve como punto de entrada práctico para experimentar con un modelo OLMo de primera generación en local mediante llama.cpp u Ollama, sin necesidad de infraestructura GPU dedicada. No obstante, conviene subrayar que el repositorio no incluye datos de evaluación propios ni información adicional sobre el proceso de cuantización más allá de la verificación de conversión de tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base OLMo de Ai2) |
| Parametros totales | 1.279.787.008 (~1,28 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (versión 0724 del modelo base) |
| Tipos de cuantizacion | Q5_K_M (única incluida en este repo) |
| Idiomas soportados | No disponible (el modelo base está entrenado mayoritariamente en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantización Q5_K_M, ~0,85 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del OLMo-1B en su checkpoint de julio de 2024: un transformer decoder-only con atención causal estándar, sin mezcla de expertos ni mecanismos híbridos. El modelo base fue entrenado por Ai2 sobre el dataset Dolma, un corpus abierto de aproximadamente 3 billones de tokens (para la familia completa; el 1B se entrena con una porción de ese corpus), con un pipeline documentado de tokenización, filtrado y deduplicación. La versión 0724 incorpora ajustes respecto a checkpoints anteriores de OLMo, incluido un mayor número de tokens de entrenamiento y mejoras en la estabilidad.

Esta publicación no aporta información sobre el proceso de cuantización más allá de indicar que se realizó con llama.cpp sobre Apple Silicon Metal y que se verificó la conversión de tensores. No hay datos sobre calibración, dataset de calibración para la cuantización ni comparación de perplejidad entre el modelo original y el cuantizado. Tampoco se documenta si el modelo base pasó por fases de RLHF o DPO; en el caso de OLMo-1B-0724-hf, el checkpoint publicado es un modelo base (no instruct), por lo que no cabe esperar alineamiento conversacional.

## Capacidades

- Generación de texto autoregresiva en modo completion (modelo base, no ajustado para instrucciones).
- Razonamiento y conocimiento factual limitados por el tamaño (1,28 B de parámetros) y por el entrenamiento mayoritariamente en inglés.
- Generación de código y matemáticas básicas, sin garantías de calidad frente a modelos especializados.
- No dispone de soporte nativo de tool calling ni function calling.
- No incorpora modo de razonamiento extendido ni etiquetas think.
- Capacidades multilingües no documentadas; se espera un rendimiento muy bajo fuera del inglés.
- Sin capacidades de visión, audio ni multimodalidad.
- Ejecutable en CPU y en GPU de gama baja gracias a la cuantización Q5_K_M.

## Casos de uso

- Experimentación local y prototipado: permite probar el pipeline completo de OLMo en un portátil mediante Ollama (`ollama run pranil00/ONIX-OLMo-1B-0724-hf-GGUF`) sin GPU dedicada, gracias a los ~0,85 GB del fichero GGUF.
- Evaluación de cuantizaciones: útil para comparar la calidad de Q5_K_M frente al modelo original en tareas de perplejidad o generación libre, siempre que se documente el protocolo.
- Generación de texto de relleno y completado en entornos con recursos muy limitados, como completar plantillas o generar borradores cortos en inglés.
- Educación e investigación sobre modelos abiertos: sirve para ilustrar el ciclo completo de un modelo OLMo (pesos, tokenizador, cuantización) en cursos y talleres.
- Pruebas de integración de llama.cpp: validar pipelines de inferencia, scripts de carga y formatos GGUF antes de escalar a modelos mayores.
- Filtrado o etiquetado ligero en lote sobre CPU: clasificación rudimentaria o generación de resúmenes muy cortos donde el coste por token importa más que la calidad.
- Base para fine-tuning experimental: al ser Apache 2.0 y un modelo pequeño, puede servir de punto de partida para ajustes ligeros en tareas concretas (con las limitaciones propias de su tamaño).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de perplejidad, MMLU, HumanEval ni comparaciones con el modelo original sin cuantizar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con Q5_K_M, incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona también en CPU.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, GTX 1650, RTX 3050, RTX 4060 y superiores; también en Apple Silicon (M1 en adelante) mediante Metal.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). No se documenta soporte de vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. En CPU moderna se puede esperar un throughput bajo (decenas de tokens por segundo como máximo), sin cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ONIX-OLMo-1B-0724-hf-GGUF (esta ficha) | 1,28 B | 2048 | Apache 2.0 | GGUF Q5_K_M | Cuantización comunitaria del OLMo-1B |
| allenai/OLMo-1B-0724-hf | 1,28 B | 2048 | Apache 2.0 | Safetensors | Modelo base original, sin cuantizar |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | Safetensors, GGUF | Entrenado con 3 T tokens, orientado a chat |
| Qwen2.5-1.5B | 1,5 B | 32768 | Apache 2.0 | Safetensors, GGUF | Contexto mucho mayor y mejor multilingüe |

La comparación con TinyLlama y Qwen2.5-1.5B es orientativa: no se dispone de benchmarks en esta ficha para establecer diferencias cuantitativas de rendimiento. En términos de contexto, Qwen2.5-1.5B ofrece una ventana notablemente superior (32k frente a 2k).

## Limitaciones y advertencias

- Es un modelo base, no un modelo instruct: no está alineado para seguir instrucciones ni para conversación multi-turno; puede producir continuaciones incoherentes si se usa como chatbot.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, especialmente por su tamaño reducido.
- Ventana de contexto de solo 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Entrenamiento mayoritariamente en inglés; el rendimiento en castellano y otros idiomas no está documentado y previsiblemente será bajo.
- Sesgos heredados del corpus Dolma y del entrenamiento del modelo base; no se han documentado mitigaciones específicas en esta publicación.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la calidad de la conversión ni sobre la equivalencia con el modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa de la calidad del GGUF.
- No se documenta el dataset de calibración de la cuantización ni métricas de degradación respecto al modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-OLMo-1B-0724-hf-GGUF
- Modelo base: https://huggingface.co/allenai/OLMo-1B-0724-hf
- Proyecto OLMo (Ai2): https://allenai.org/olmo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
