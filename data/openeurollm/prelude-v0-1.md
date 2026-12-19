# openeurollm/prelude-v0.1

## Resumen

OpenEuroLLM Prelude v0.1 (`openeurollm/prelude-v0.1`) es un modelo de lenguaje multilingue de 9.093.567.488 parametros (~9B) desarrollado por el proyecto OpenEuroLLM. Se trata de un ajuste fino supervisado (SFT) sobre el modelo base `openeurollm/prelude-anneal300b-256k-rope20m-cont`, orientado a dar soporte a 35 idiomas de publicacion de OpenEuroLLM (34 idiomas europeos no ingleses mas ingles) con una ventana de contexto nativa de 262.144 tokens.

El modelo emplea la arquitectura `Qwen3ForCausalLM` con `rope_theta = 20.000.000` y un vocabulario de 262.145 entradas (262.144 piezas SentencePiece mas un slot de padding). Incorpora dos modos de razonamiento conmutables mediante etiquetas think y no-think, lo que permite alternar entre respuestas directas y cadenas de razonamiento extendidas.

Su relevancia radica en que cubre de forma nativa el conjunto de lenguas europeas de menor representacion en los grandes modelos comerciales, manteniendo un tamano de 9B parametros que resulta desplegable en hardware de consumo con cuantizacion, y se publica bajo licencia Apache 2.0 con los datasets de entrenamiento y scripts de reproduccion disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (`rope_theta = 20.000.000`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 35 (34 idiomas europeos no ingleses + ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 262.145 (262.144 SentencePiece + pad) |
| Modelo base | openeurollm/prelude-anneal300b-256k-rope20m-cont |
| Tamano del repo | 18,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 (`Qwen3ForCausalLM`) con 9B parametros densos y una ventana de contexto nativa de 262.144 tokens. El vocabulario SentencePiece de 262.144 piezas mas un slot de padding se corresponde con `model_vocab_size = 262.145`. El parametro `rope_theta` fijado en 20.000.000 permite la extension de contexto a 256k sin reentrenamiento adicional.

El entrenamiento se estructuro en dos fases. La fase 1 (trunk SFT) ejecuto 5.572 pasos a 65k de contexto sobre 23,07B tokens almacenados: un 94,80% (21,87B tokens, 8.089.478 filas) proviene del corpus SFT materializado `OpenEuroLLM/prelude-v0.1-phase-1`, y un 5,20% (1,20B tokens, 378.875 filas) corresponde a replay de prosa europea extraida de `HuggingFaceFW/finepdfs` en los 34 idiomas no ingleses (unos 35M tokens por idioma, pares de continuacion de documento de 2.000 a 16.000 tokens) para preservar la fluidez nativa en prosa europea durante el SFT mayoritariamente en ingles orientado a razonamiento. La fase 2 consistio en tres cooldowns especialistas independientes combinados mediante merge lineal con pesos 0,55 / 0,25 / 0,20: `S2-2s-Safe` (545 pasos a 32k), `S2-4 Short-Think` (532 pasos a 32k) y `S2-LC-Specialist` (242 pasos a 65k). Los scripts de materializacion, merge y configuracion estan publicados en el repositorio `OpenEuroLLM/post-training-hub`.

## Capacidades

- Generacion de texto multilingue en 35 idiomas europeos, con especial enfasis en los 34 idiomas no ingleses de menor representacion.
- Razonamiento con dos modos conmutables: modo think (cadena de razonamiento extendida) y modo no-think (respuesta directa), controlados mediante etiquetas think.
- Ventana de contexto nativa de 262.144 tokens, adecuada para documentos largos, analisis de corpus extensos y conversaciones multi-turno prolongadas.
- Capacidad conversacional (modelo ajustado mediante SFT sobre datos de conversacion).
- Razonamiento de multiples pasos, segun los tags del modelo y la descripcion de la fase de entrenamiento.
- No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en Europa: el modelo gestiona conversaciones multi-turno en cualquiera de los 35 idiomas soportados con una ventana de 262.144 tokens, lo que permite mantener historiales extensos y documentacion de referencia dentro del mismo contexto sin truncamiento.
- Procesamiento de documentos legales o administrativos en lenguas europeas minoritarias: la ventana de 256k tokens permite ingerir contratos, expedientes o normativa completos y generar resumenes o extracciones en el idioma original del documento.
- Generacion y edicion de contenido editorial en idiomas europeos de recursos limitados: el replay de prosa europea de FinePDFs durante el SFT preserva la fluidez nativa, lo que resulta util para redaccion en catalan, gallego, estonio, esloveno u otros idiomas con poca cobertura en modelos comerciales.
- Analisis de corpus academicos o cientificos largos: la combinacion de contexto de 262.144 tokens y modo think permite resumir, comparar o responder preguntas sobre articulos completos o libros tecnicos.
- Asistentes de razonamiento con control de coste computacional: el modo no-think permite respuestas rapidas y directas para consultas simples, mientras que el modo think se reserva para tareas que requieren razonamiento de multiples pasos, optimizando latencia y tokens generados.
- Traduccion y adaptacion cultural entre idiomas europeos: el modelo cubre 35 idiomas de forma nativa, lo que lo hace adecuado para pipelines de traduccion automatica o localizacion en entornos donde no se desea depender de APIs propietarias.
- Despliegue on-premise en organizaciones publicas europeas: al publicarse bajo Apache 2.0 con pesos safetensors y tamano de 9B, puede ejecutarse en infraestructura propia con cuantizacion, cumpliendo requisitos de soberania de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (9B parametros), en precision bf16 el modelo requiere aproximadamente 18 GB de pesos, y en cuantizacion de 4 bits alrededor de 5-6 GB, aunque estos valores no proceden de la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible (no se especifican cuantizaciones soportadas).
- Opciones de despliegue: el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con TGI y con endpoints tipo Hugging Face Inference Endpoints; la libreria es `transformers`. No se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de tamano y enfoque similares, marcando como "no disponible" los datos que no constan.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenEuroLLM Prelude v0.1 | 9,09B | 262.144 | 35 (34 europeos + ingles) | Apache 2.0 | Hugging Face (`openeurollm/prelude-v0.1`) |
| Qwen3 8B | 8B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Llama 3.1 8B | 8B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Gemma 2 9B | 9B (aprox.) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

Los datos de los modelos alternativos no proceden de la informacion proporcionada y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion de alucinacion; como todo modelo de 9B, es esperable cierto riesgo, pero no hay datos que lo cuantifiquen.
- Limitaciones de contexto o idioma: el modelo declara 35 idiomas, pero no se detalla la calidad relativa por idioma ni el reparto de tokens de entrenamiento por lengua (salvo el replay de 35M tokens por idioma europeo en la fase 1).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el modelo se publica como version v0.1 con 172 descargas y 3 likes en el momento de la consulta, lo que sugiere una adopcion temprana y poca validacion comunitaria. No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas. La cuantizacion soportada no esta documentada, lo que obliga a verificar compatibilidad con frameworks de despliegue antes de llevarlo a produccion.
- El modelo es un SFT sobre un checkpoint base (`prelude-anneal300b-256k-rope20m-cont`); su comportamiento depende de la calidad de ese checkpoint base, que no se describe en detalle en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-v0.1
- Modelo base: https://huggingface.co/openeurollm/prelude-anneal300b-256k-rope20m-cont
- Dataset fase 1: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-1
- Dataset fase 2 S2-2s-Safe: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-2s-safe
- Dataset fase 2 S2-4 Short-Think: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-4-short-think
- Dataset fase 2 S2-LC-Specialist: https://huggingface.co/datasets/OpenEuroLLM/prelude-v0.1-phase-2-S2-LC-specialist
- Dataset FinePDFs: https://huggingface.co/datasets/HuggingFaceFW/finepdfs
- Repositorio post-training-hub: https://github.com/OpenEuroLLM/post-training-hub
- Informe tecnico: https://github.com/OpenEuroLLM/post-training-hub/blob/main/docs/prelude-v0.1-tech-report-handoff.md
- Script de materializacion de datasets: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/release/materialize_prelude_v01_datasets.py
- Script de replay FinePDFs EU-34: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/clean/prepare_finepdfs_eu35_replay.py
- Script de merge: https://github.com/OpenEuroLLM/post-training-hub/blob/main/scripts/stage2/merge_bf16_linear.py
- Configuraciones SFT: https://github.com/OpenEuroLLM/post-training-hub/blob/main/configs/sft-v3/
