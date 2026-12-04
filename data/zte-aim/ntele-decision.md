# ZTE-AIM/NTele-Decision

## Resumen

NTele-Decision es un modelo de 27.356 millones de parametros desarrollado por ZTE-AIM, derivado de la familia Qwen, especializado en la toma de decisiones estructuradas sobre texto. A diferencia de un modelo generativo convencional, su proposito es puntuar candidatos: dado un estado o contexto y un conjunto de opciones, devuelve puntuaciones o probabilidades para cada alternativa, ademas de emitir juicios binarios si/no y asignar valores en escalas predefinidas.

El checkpoint contiene pesos fusionados en BF16 en formato Hugging Face y se distribuye bajo licencia Apache 2.0. Su innovacion tecnica principal es el uso de atencion bidireccional en 16 de sus 64 capas (las capas de atencion completa en indices 3, 7, ..., 63), mientras que las 48 restantes conservan el calculo causal original de tipo Gated DeltaNet. Esto permite que las capas de atencion completa combinen evidencia anterior y posterior a un pasaje relevante al puntuar candidatos.

El modelo esta pensado exclusivamente para decision scoring y no para generacion abierta de texto; el propio autor remite a NTele-Hybrid-27B-v1 para tareas generativas. Su despliegue requiere un plugin externo cargado en SGLang que activa la atencion bidireccional y que no soporta decodificacion autorregresiva. Es relevante para pipelines de evaluacion automatizada, enrutamiento y clasificacion multietiqueta donde se necesite puntuar opciones con contexto completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido basado en Qwen (Gated DeltaNet + atencion completa), con atencion bidireccional en 16 de 64 capas |
| Parametros totales | 27.356.728.560 (aproximadamente 27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el release oficial son pesos BF16 fusionados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Hugging Face, BF16 fusionado) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen y emplea una arquitectura hibrida: 48 de sus 64 capas usan computo causal con Gated DeltaNet, mientras que las 16 capas de atencion completa (indices 3, 7, ..., 63) aplican atencion bidireccional sobre el prompt completo de entrada. Esta configuracion queda registrada en el fichero `rsi_attention_mode.json`, pero el fichero por si solo no activa el modo bidireccional: es necesario cargar un plugin externo de modelo al arrancar el backend SGLang, sin modificar el codigo fuente instalado de SGLang. El plugin soporta decision scoring sobre el prompt completo y no soporta decodificacion autorregresiva; ademas, deben mantenerse desactivados el prefix caching y el chunked prefill.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card solo indica que el checkpoint publicado son pesos fusionados en BF16 en formato Hugging Face y que el modelo esta orientado a puntuar opciones, emitir juicios si/no y asignar puntuaciones en escalas predefinidas. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del esquema hibrido descrito.

## Capacidades

- Decision scoring estructurado: devuelve puntuaciones o probabilidades para un conjunto de candidatos suministrados junto con la tarea y su contexto.
- Juicios binarios si/no sobre afirmaciones o estados dados.
- Asignacion de puntuaciones en una escala predefinida.
- Preguntas de tipo eleccion (choice) con criterios etiquetados, segun el ejemplo de la API `/v1/systemone`.
- Aprovechamiento de contexto completo mediante atencion bidireccional en 16 capas, lo que permite combinar evidencia anterior y posterior a un pasaje relevante.
- Integracion con backend SGLang mediante plugin externo y endpoint `/v1/decisions`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo esta limitado a decision scoring y no realiza generacion abierta de texto.

## Casos de uso

- Evaluacion automatizada de respuestas: dado un enunciado y varias respuestas candidatas, el modelo puntua cada una y permite ordenarlas o seleccionar la mejor, aprovechando la atencion bidireccional para considerar el contexto completo del enunciado.
- Clasificacion multietiqueta con criterios explicitos: se define un conjunto de etiquetas con sus criterios y el modelo devuelve puntuaciones por etiqueta, util para moderacion de contenido o etiquetado de documentos.
- Enrutamiento de consultas en atencion al cliente: dado un mensaje de usuario y un conjunto de departamentos o intenciones candidatas, el modelo asigna probabilidades que alimentan un sistema de derivacion.
- Verificacion de hechos y juicios si/no: se plantea una afirmacion con su contexto y el modelo emite un juicio binario, adecuado para pipelines de control de calidad de contenido.
- Puntuacion de relevancia en busqueda o RAG: dado un documento y varias respuestas candidatas generadas, el modelo puntua la relevancia o correccion de cada una para reordenar resultados.
- Evaluacion interna de modelos: el propio autor lo emplea con un adaptador de evaluacion interno sobre 43 benchmarks y 140.178 peticiones puntuadas, lo que lo hace util como juez automatizado en suites de evaluacion propias.
- Seleccion de candidatos en sistemas de recomendacion o ranking: a partir de un estado y una lista de opciones, el modelo devuelve puntuaciones comparables que pueden integrarse en un ranking.

## Benchmarks y rendimiento

| Modelo | Public Skill | Raw Index | Evaluacion |
|---|---:|---:|---|
| Qwen 27B base | 50,26 | 62,82 | Evaluacion interna compatible con DI 0.3 |
| NTele-Decision | 68,36 | 76,08 | Evaluacion interna compatible con DI 0.3, 43 benchmarks |

La ejecucion interna uso el backend bidireccional de SGLang y el adaptador de evaluacion interno, con 140.178 peticiones puntuadas. El valor 68,36 es una puntuacion interna de Public Skill, no un resultado oficial de leaderboard ni una puntuacion Full privada. El despliegue `/v1/systemone` expone la interfaz para evaluacion externa, pero el resultado de 68,36 no se ha reproducido a traves de ese frontend en este checkpoint. La metodologia del leaderboard se describe en Decision Index.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos BF16 de aproximadamente 27,36 mil millones de parametros, se requieren del orden de 55 GB solo para los pesos, mas memoria para el contexto y el runtime; el repositorio ocupa 54,7 GB.
- GPU recomendadas: el entorno de referencia del autor usa NVIDIA H800 con SGLang 0.5.21, PyTorch 2.13.0 con CUDA 13.0, Transformers 5.12.1 y FA3.
- Cabe en GPU consumer: no disponible; por el tamano en BF16 no es viable en GPU de consumo sin cuantizacion, y no se documentan opciones de cuantizacion.
- Opciones de despliegue: SGLang con el plugin externo de atencion bidireccional y el frontend System One (`ntele-decide serve`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el plugin no soporta decodificacion autorregresiva, por lo que estos runners no son aplicables segun la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NTele-Decision | 27,36 mil millones | no disponible | Public Skill 68,36; Raw Index 76,08 (evaluacion interna) | Apache 2.0 | Hugging Face (ZTE-AIM/NTele-Decision) |
| Qwen 27B base | no disponible | no disponible | Public Skill 50,26; Raw Index 62,82 (evaluacion interna) | no disponible | no disponible |
| NTele-Hybrid-27B-v1 | 27B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face (ZTE-AIM/NTele-Hybrid-27B-v1) |

La comparativa se limita a los modelos citados en la informacion disponible; no se dispone de datos de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo no esta disenado para generacion abierta de texto; para esa tarea el autor remite a NTele-Hybrid-27B-v1.
- La atencion bidireccional solo se activa mediante un plugin externo cargado al arrancar SGLang; el fichero `rsi_attention_mode.json` por si solo no la habilita.
- El plugin no soporta decodificacion autorregresiva y requiere mantener desactivados el prefix caching y el chunked prefill.
- La puntuacion de 68,36 es un resultado interno de Public Skill, no una cifra oficial de leaderboard, y no se ha reproducido a traves del frontend `/v1/systemone` en este checkpoint.
- En peticiones con mas de 26 opciones, la seleccion de candidatos del frontend puede afectar a las puntuaciones finales; debe verificarse en esos casos.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o de idioma.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones especificas de atribucion mas alla de las de dicha licencia.
- Para produccion, el backend debe mantenerse ligado a localhost; la exposicion remota debe hacerse a traves de una pasarela HTTPS con autenticacion.
- Al reproducir evaluaciones, el autor recomienda registrar la revision del modelo, el commit del frontend, la version del backend y la suite de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZTE-AIM/NTele-Decision
- NTele-Hybrid-27B-v1: https://huggingface.co/ZTE-AIM/NTele-Hybrid-27B-v1
- Repositorio de inferencia NTele-decisions: https://github.com/Jiangxg/NTele-decisions
- Decision Index (metodologia del leaderboard): https://huggingface.co/spaces/multimodalart/jev-decision-index
