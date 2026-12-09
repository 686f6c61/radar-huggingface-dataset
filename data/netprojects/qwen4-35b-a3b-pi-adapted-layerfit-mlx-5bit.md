# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit es una cuantizacion en 5 bits para Apple Silicon (formato MLX) de un modelo Qwen4 de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos. El autor de la publicacion es el usuario netprojects, que parte del adaptador Pi de Harness Hub (harness-hub/Qwen4-35B-A3B-pi-adapted) fusionado sobre los pesos actualizados de Qwen4-35B-A3B de Qwen. El resultado se distribuye como pesos MLX safetensors de 39,5 GB, con licencia Apache 2.0.

El modelo resuelve el problema de ejecutar un MoE grande con capacidades multimodales (pipeline image-text-to-text) en hardware Apple Silicon, mediante una asignacion de precision por capas denominada LayerFit: se conservan en BF16 la torre de vision y la cabeza MTP actualizada, mientras el resto se cuantiza a 4/5 bits. Incluye ademas un runner local con tabla n-gram de 4 bits mapeada en memoria.

Es relevante ahora porque demuestra el flujo de adaptacion de un modelo base Qwen4 con un adaptador de terceros, fusion en BF16 de las 40 proyecciones de atencion y cuantizacion posterior para MLX. No obstante, el propio autor indica que solo se han realizado pruebas de humo (texto, vision sintetica y una llamada a herramienta estructurada) y que no hay benchmarks ni afirmaciones de mejora del adaptador Pi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos), con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits MLX (LayerFit: vision y cabeza MTP en BF16, resto cuantizado; tabla n-gram de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 39,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la denominacion 35B-A3B. Incorpora una torre de vision (pipeline image-text-to-text) y una cabeza MTP (multi-token prediction) actualizada. Sobre ese base se fusiono el adaptador Pi de Harness Hub en BF16 en las 40 proyecciones de atencion, y posteriormente se aplico la cuantizacion LayerFit para MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ni en el modelo base ni en el adaptador. La innovacion tecnica destacable de esta publicacion es la asignacion selectiva de precision por capas (LayerFit), que mantiene en BF16 los componentes sensibles (vision y MTP) y cuantiza el resto, junto con un runner local que desactiva la decodificacion especulativa y usa una tabla n-gram de 4 bits mapeada en memoria. El autor indica que la inferencia MTP y el cliente Pi no fueron probados.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), con torre de vision conservada en BF16.
- Llamada a herramientas estructurada: el autor verifico una tool call con continuacion de resultado.
- Razonamiento multi-paso mediante la cabeza MTP del modelo base (no probada en esta build segun el autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac con Apple Silicon: el formato MLX y el runner incluido permiten ejecutar un MoE multimodal en equipos de sobremesa Apple, adecuado para experimentacion sin GPU dedicada.
- Asistentes multimodales de escritorio: la torre de vision en BF16 permite describir imagenes y responder preguntas sobre capturas o documentos en flujos conversacionales.
- Automatizacion con tool calling: la verificacion de una llamada a herramienta estructurada con continuacion permite integrar el modelo en pipelines que consultan APIs o ejecutan acciones.
- Evaluacion de adaptadores y tecnicas de cuantizacion: sirve como referencia para estudiar el impacto de la fusion de adaptadores y de LayerFit sobre un Qwen4 MoE.
- Investigacion sobre decodificacion multi-token: al conservar la cabeza MTP en BF16, es util para experimentar con prediccion multi-token, aunque el autor advierte que no la probo.
- Generacion asistida de codigo y texto tecnico en local: el modelo base Qwen4 esta orientado a tareas de lenguaje y codigo, y esta build permite probarlo en un entorno de escritorio con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que solo se realizaron pruebas de humo (texto, vision sintetica y una tool call) y que no hay benchmarks ni afirmaciones de mejora del adaptador Pi.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan 39,5 GB, por lo que se recomienda al menos 48 GB de memoria unificada para cargar el modelo completo con margen para el contexto y la tabla n-gram.
- Hardware objetivo: Apple Silicon (formato MLX); no es compatible de forma nativa con CUDA.
- Cabe en consumer: si, en equipos Apple con 48 GB o mas de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta); en configuraciones de 32 GB no es viable con estos pesos.
- Despliegue: libreria MLX con el runner run_qwen4.py y las dependencias oMLX 0.8.5 indicadas por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit | 35B totales / 3B activos (56,8B segun safetensors) | no disponible | MLX safetensors 5 bits | Apache 2.0 | Build para Apple Silicon con adaptador Pi fusionado |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B / 3B activos | no disponible | no disponible | no disponible | Modelo base del que deriva esta cuantizacion |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | no disponible | Modelo original de Qwen con pesos MTP actualizados |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se han ejecutado pruebas de humo; no hay benchmarks que respalden calidad o rendimiento.
- La inferencia MTP y el cliente Pi no fueron probados por el autor.
- El runner desactiva la decodificacion especulativa, por lo que no se aprovecha esa optimizacion.
- La cuantizacion a 5 bits puede degradar la precision respecto al modelo en BF16; no se cuantifica esa perdida.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion especifica.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base y del adaptador de terceros antes de uso comercial.
- Formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin conversion.
- Modelo de fecha futura (diciembre de 2026) con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted/tree/fc5d7b652f820183ebbefd03e344e5bfc17a3d53
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
