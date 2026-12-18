# prithivMLmods/SmolSwarm-9B-GGUF

## Resumen

SmolSwarm-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo SmolSwarm-9B, desarrollado por el equipo Swarms de Hugging Face y publicado en el repositorio de prithivMLmods. Se trata de un modelo de lenguaje de 9.197.093.888 parametros (~9,2 B) afinado a partir de Qwen/Qwen3.5-9B mediante destilacion propia (self-distillation) para operar en enjambres multiagente en paralelo sin un orquestador central: los agentes publican planes, revisan el trabajo de sus companeros y solo revisan sus respuestas cuando identifican errores concretos.

Conserva la arquitectura hibrida Gated DeltaNet / gated full-attention del modelo base, una ventana de contexto de 262.144 tokens y un codificador de vision, y fue entrenado con SFT de parametros completos sobre FineSwarms-Math (4.119 transcripciones filtradas, 102,4 M de tokens, procedentes de 1.953 problemas de matematicas de competicion). En evaluacion Team@4 alcanza un 76,0 % en AoPS-400 y un 85,2 % en SmallMath-600.

Su relevancia radica en dos factores: demuestra que el razonamiento colaborativo entre agentes puede aprenderse por destilacion en un modelo de ~9 B con licencia Apache 2.0, y esta distribucion GGUF incorpora decodificacion especulativa mediante Multi-Token Prediction (MTP) integrada en los propios pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet / gated full-attention (heredada de Qwen/Qwen3.5-9B), con codificador de vision y cabezas MTP |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (distribucion); el checkpoint base se publica en Safetensors BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y mantiene su arquitectura hibrida, que combina capas Gated DeltaNet (atencion lineal con estado recurrente) con capas de atencion completa con compuerta. Esta combinacion permite sostener una ventana de contexto de 262.144 tokens con un coste de atencion menor que el de un transformer denso clasico. El modelo conserva tambien el codificador de vision del base, de ahi que la pipeline declarada sea image-text-to-text.

El entrenamiento consistio en un SFT de parametros completos con `enable_thinking=False`, 3 epocas y 387 pasos, con tamano de lote global 32, empleando TRL y FSDP2 y un consumo aproximado de 13 horas de GPU B300. El dataset, FineSwarms-Math, contiene 4.119 transcripciones filtradas (102,4 M de tokens) generadas por equipos de cuatro agentes Qwen3.5-9B que se verificaban mutuamente con Python y coordinaban mediante un tablon de mensajes asincrono (`post`, `read`, `wait`) en el framework Legion. El objetivo del entrenamiento es que el modelo aprenda a publicar planes, comprobar las matematicas de sus companeros y revisar respuestas solo ante errores concretos. La distribucion GGUF anade cabezas de Multi-Token Prediction (MTP) repackadas en los pesos para habilitar decodificacion especulativa local.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de turnos multiples.
- Razonamiento matematico de competicion, con verificacion cruzada entre agentes y uso de Python como herramienta de comprobacion.
- Colaboracion multiagente en enjambres paralelos de 4, 8 y 16 agentes sin orquestador central, mediante un tablon de mensajes asincrono.
- Coordinacion por protocolo de mensajes (`post`, `read`, `wait`) dentro del framework Legion.
- Entrada de imagen y texto (pipeline image-text-to-text, codificador de vision heredado del modelo base).
- Decodificacion especulativa integrada mediante cabezas MTP, sin modelo borrador separado.
- Plantilla de chat con preservacion de prefijo (prefix-preserving) para reutilizar la cache KV en ejecuciones largas multi-turno.
- Ajuste fino posterior con SFT y destilacion propia documentado en la model card.

## Casos de uso

- Resolucion colaborativa de problemas matematicos: desplegar cuatro instancias del modelo con el framework Legion para que publiquen planes, se revisen entre si y solo corrijan respuestas ante errores identificados; el modelo esta entrenado especificamente para ese protocolo y reporta 76,0 % en AoPS-400 bajo Team@4.
- Verificacion de derivaciones con Python: los agentes usan Python como herramienta de comprobacion durante el entrenamiento, por lo que el patron de generar codigo, ejecutarlo y contrastar el resultado con el razonamiento es nativo del modelo.
- Enjambres a escala en tareas de razonamiento: la model card indica que las ganancias generalizan a enjambres de 8 y 16 agentes, lo que permite escalar el numero de instancias en lugar de aumentar el tamano del modelo.
- Inferencia local acelerada con MTP: en equipos con GPU de consumo, los ficheros GGUF con cabezas MTP permiten decodificacion especulativa sin cargar un modelo borrador adicional, con cuantizaciones IQ4_NL (5,61 GB) o IQ4_XS (5,4 GB) como opciones recomendadas por el autor.
- Ejecucion en entornos con RAM muy limitada: las variantes IQ2 (3,36-3,84 GB) e IQ3 (4,15-4,61 GB) permiten cargar el modelo en equipos sin GPU dedicada, a costa de perdida de calidad reconocida en la model card.
- Flujos multi-turno de contexto largo: la ventana de 262.144 tokens junto con la plantilla de chat con preservacion de prefijo permite reutilizar la cache KV en sesiones largas de agente, reduciendo el coste de reprocesamiento.
- Analisis de imagenes combinado con texto: al conservar el codificador de vision del base, el modelo admite entradas image-text-to-text, aunque la model card no detalla el rendimiento en tareas de vision.

## Benchmarks y rendimiento

| Benchmark | SmolSwarm-9B (Team@4) | Equipo base Qwen3.5-9B (Team@4) | Ejecucion serial sola (tokens equivalentes) |
|---|---|---|---|
| AoPS-400 | 76,0 % | 67,7 % | 65,0 % |
| SmallMath-600 (no visto) | 85,2 % | 80,5 % | No disponible |

La evaluacion se realizo bajo Team@4, es decir, precision media sin votacion ni seleccion entre agentes. La model card indica que la latencia de camino critico derivada es aproximadamente 2,5 veces menor que la de la ejecucion serial con el mismo presupuesto de tokens, y que las mejoras se generalizan a enjambres de 8 y 16 agentes. No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) para esta distribucion GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin cache KV): 18,4 GB en BF16; 5,4-5,61 GB en IQ4_XS / IQ4_NL; 4,15-4,61 GB en IQ3; 3,36-3,84 GB en IQ2.
- La cache KV crece con el contexto: la ventana maxima de 262.144 tokens exige memoria adicional muy superior a la de los pesos, por lo que en GPU de consumo conviene limitar el contexto efectivo.
- GPU recomendadas: el entrenamiento se realizo en B300 (13 horas de GPU); para inferencia no se especifican GPU concretas en la informacion disponible. Las cuantizaciones de 4 bits (5,4-5,61 GB) caben en GPU de consumo con 8 GB o mas de VRAM; las de 2 y 3 bits caben en GPUs de 4-6 GB o en CPU.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ4, IQ3 e IQ2; BF16 requiere 18,4 GB, fuera del alcance de la mayoria de GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-cli` aparece en los tags), Transformers, vLLM, text-generation-inference, Legion y la extension local `pi-swarm`.
- Latencia y throughput: no se han publicado cifras concretas de tokens por segundo en la informacion disponible; la model card solo indica una aceleracion por decodificacion especulativa MTP y una latencia de camino critico ~2,5 veces menor en el regimen de enjambre frente a la ejecucion serial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolSwarm-9B-GGUF | ~9,2 B | 262.144 | 76,0 % AoPS-400 (Team@4); 85,2 % SmallMath-600 | Apache 2.0 | GGUF en Hugging Face; base en Safetensors |
| Qwen/Qwen3.5-9B (equipo base) | ~9 B | 262.144 | 67,7 % AoPS-400 (Team@4); 80,5 % SmallMath-600 | No disponible en la informacion proporcionada | Checkpoint base |
| Qwen3.5-9B en ejecucion serial (tokens equivalentes) | ~9 B | 262.144 | 65,0 % AoPS-400 | No disponible en la informacion proporcionada | Checkpoint base |

La comparativa se limita a las variantes del propio modelo base documentadas en la model card; no se dispone de datos de otros modelos de ~9 B en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles (`en`); el rendimiento en castellano no esta evaluado ni documentado.
- Las cuantizaciones de 2 y 3 bits (IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q3_K_S) implican perdida de calidad reconocida explicitamente por el autor; Q2_K se describe como "muy baja calidad, solo para restricciones extremas de recursos".
- El entrenamiento se realizo con `enable_thinking=False`; no hay informacion sobre el comportamiento del modelo en modo de razonamiento extendido.
- El protocolo multiagente depende del framework Legion y de su tablon de mensajes (`post`, `read`, `wait`); fuera de ese entorno el modelo puede no exhibir el comportamiento colaborativo para el que fue entrenado.
- El pipeline declarado es image-text-to-text, pero no se publican metricas de evaluacion en tareas de vision.
- Riesgo de alucinacion en matematicas: aunque el modelo esta entrenado para revisar respuestas ante errores concretos, la evaluacion reporta un 76,0 % en AoPS-400, lo que implica un 24 % de respuestas incorrectas en ese conjunto.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas en la informacion disponible.
- El repositorio tiene un tamano de 183,7 GB debido al numero de cuantizaciones publicadas; descargar el repositorio completo no es necesario si solo se requiere una variante.
- La fecha de creacion del repositorio (2026-12-17) y el recuento de descargas (0) indican que la distribucion es muy reciente, con poca validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/SmolSwarm-9B-GGUF
- Modelo base: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
- Modelo original Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
