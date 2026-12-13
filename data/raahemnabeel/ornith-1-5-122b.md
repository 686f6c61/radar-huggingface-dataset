# raahemnabeel/ornith-1.5-122b

## Resumen

Ornith-1.5-122B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por ornith-ai, con 122.000 millones de parametros totales y 10.000 millones activos por token. Empaquetado por raahemnabeel para su despliegue sobre hardware Tenstorrent (p300x2 o p150x4), el checkpoint se sirve mediante vLLM con una API compatible con OpenAI. La arquitectura sigue el diseno Qwen3.5-122B-A10B: 48 capas que combinan atencion lineal Gated DeltaNet con atencion completa con compuertas, 256 expertos con top-8 mas un experto compartido, y un codificador de vision integrado.

El modelo esta pensado para uso agentico: agentes de codificacion en terminal, trabajo sobre bases de codigo extensas, tool calling y razonamiento sobre texto e imagenes. Incorpora un modo de razonamiento (thinking) activado por defecto, con separacion del texto de razonamiento respecto al contenido final, y soporta una ventana de contexto de 262.144 tokens con hasta 32 peticiones concurrentes.

Este repositorio concreto no contiene pesos nuevos: es un paquete de despliegue para Tenstorrent que descarga el checkpoint original de ornith-ai/Ornith-1.5-122B y lo sirve con perfiles de servicio predefinidos (interactivo, burst, contexto largo y solo texto). Su relevancia radica en que demuestra la ejecucion de un MoE de 122B con vision sobre aceleradores Tenstorrent, una alternativa no-GPU al despliegue habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet lineal + atencion completa con compuertas), arquitectura Qwen3.5-122B-A10B, con codificador de vision |
| Parametros totales | 122.000 millones (122B) |
| Parametros activos | 10.000 millones (10B) por token; 256 expertos, top-8 mas experto compartido |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible (los pesos de expertos se convierten a menor precision al cargar en el servidor; no se especifica el formato) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (repo de 12,1 GB; pesos descargados desde ornith-ai/Ornith-1.5-122B en el commit 7681ef608624e7532d8164128bcffdbdbaf1b1af) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 48 capas que alterna atencion lineal Gated DeltaNet con atencion completa con compuertas, siguiendo el diseno Qwen3.5-122B-A10B. Cada token activa 8 de los 256 expertos mas un experto compartido, lo que resulta en 10B parametros activos sobre un total de 122B. Incluye un codificador de vision que permite entrada de imagenes (hasta 4 por peticion, redimensionadas a un maximo de 4 MP).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; la model card remite a la ficha original de ornith-ai/Ornith-1.5-122B para los detalles de entrenamiento y evaluacion. Como innovaciones tecnicas destacables en el plano de servicio, el paquete incorpora cache de prefijos (reanudacion desde el ultimo limite de 2.048 tokens compartido, con 32 puntos de reanudacion y 1,4 GiB de KV pool por die), prefill por trozos de 4.096 tokens en el perfil longctx y prefill agrupado de hasta cuatro prompts de 512 tokens en el perfil burst.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto, con el texto de razonamiento separado del contenido final.
- Entrada multimodal de texto e imagenes (hasta 4 imagenes por peticion, maximo 4 MP); no acepta video.
- Tool calling / function calling mediante parser qwen3_xml, con respuesta en tool_calls y finish_reason: tool_calls.
- Uso agentico y razonamiento multi-paso orientado a agentes de codificacion en terminal y trabajo sobre bases de codigo grandes.
- Contexto largo de 262.144 tokens, adecuado para documentos extensos y codebases completas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- API compatible con OpenAI (chat completions, completions, /v1/models) en el puerto 20000.
- Cache de prefijos para reutilizacion de prompts largos repetidos.

## Casos de uso

- Agentes de codificacion en terminal: el modelo puede operar sobre bases de codigo extensas gracias a su contexto de 262.144 tokens y a su soporte de tool calling, ejecutando tareas multi-paso con razonamiento previo.
- Atencion al cliente automatizada: la ventana de contexto larga y el modo thinking permiten gestionar conversaciones multi-turno con historial extenso y respuestas razonadas.
- Analisis de documentos e imagenes combinados: con hasta 4 imagenes por peticion y 4 MP de resolucion, puede procesar capturas, diagramas o documentos escaneados junto a texto.
- Asistentes interactivos en produccion: el perfil p300x2 por defecto admite 32 peticiones concurrentes con thinking activado, adecuado para front-ends de chat.
- Procesamiento por lotes de prompts cortos: el perfil burst reduce el tiempo hasta el primer token de 6,3 s a unos 3,8 s en rafagas de 32 peticiones de hasta 512 tokens.
- Analisis de codebases y documentos largos: el perfil longctx reparte el prefill en trozos de 4.096 tokens compartidos, evitando que una peticion corta quede bloqueada detras de una de 100k tokens.
- Despliegue sobre hardware no-GPU: organizaciones con aceleradores Tenstorrent p300x2 o p150x4 pueden servir un MoE de 122B con API OpenAI sin depender de GPUs NVIDIA.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion de precision obtenida a traves de la API de chat (p300x2, thinking off, una muestra por pregunta, semilla 42, temperatura 0,6 / top_p 0,95 / top_k 20, lm-evaluation-harness), pero el contenido de la tabla esta truncado en la informacion disponible ("| Eval | t"). No se pueden presentar los resultados numericos. Ademas, la propia ficha indica que la model card de Ornith no reporta estas evaluaciones y que sus benchmarks propios (codificacion agentica, tool use y razonamiento, thinking on) no se ejecutaron en este empaquetado.

Datos de rendimiento de servicio disponibles:
- Rafaga de 32 peticiones de hasta 512 tokens: primer token en aproximadamente 3,8 s con el perfil burst, frente a 6,3 s en el perfil por defecto.
- Cache de prefijos: 32 puntos de reanudacion, 1,4 GiB de KV pool por die.
- Perfil solo texto: 1,8 M tokens de KV agrupados frente a 1,45 M con el codificador de vision cargado.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 (dos placas p300) o p150x4 (cuatro placas p150). No se documenta despliegue en GPU.
- VRAM estimada: no disponible; el modelo se ejecuta sobre aceleradores Tenstorrent, no sobre GPU.
- GPU recomendadas: no aplica segun la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con plugin de Tenstorrent, mediante tt serve o tt-model serve; requiere Docker y la CLI de Tenstorrent (uv tool install tenstorrent).
- Perfiles de servicio: p300x2 (por defecto), p300x2-burst, p300x2-longctx, p300x2-text y sus equivalentes p150x4; todos con max_num_seqs 32 y max_model_len 262.144.
- Arranque: la primera ejecucion compila kernels para el dispositivo y tarda varios minutos.
- Latencia y throughput: solo se documenta el tiempo hasta el primer token en rafagas (3,8 s frente a 6,3 s); no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware de referencia |
|---|---|---|---|---|---|
| Ornith-1.5-122B (este paquete) | 122B | 10B | 262.144 | MIT | Tenstorrent p300x2 / p150x4 |
| Qwen3.5-122B-A10B | 122B | 10B | No disponible | No disponible | No disponible |
| Ornith-1.5-122B (original de ornith-ai) | 122B | 10B | 262.144 | MIT | No especificado |

La model card menciona explicitamente el paquete Qwen3.5-122B-A10B sobre el mismo codigo de servicio, caja y ajustes como referencia comparativa, pero los resultados de esa comparacion no estan disponibles en la informacion proporcionada. No se dispone de datos de rendimiento comparado con otras alternativas.

## Limitaciones y advertencias

- Los pesos de los expertos se convierten a menor precision al cargarlos en el servidor, lo que puede afectar a la precision respecto al checkpoint original.
- Con thinking activado por defecto, si el presupuesto de max_tokens se agota dentro del razonamiento, el campo content llega vacio; es necesario asignar miles de tokens.
- El modo thinking debe desactivarse por peticion con chat_template_kwargs: enable_thinking false.
- El muestreo se ejecuta en el dispositivo y top_k esta limitado a 32.
- No se acepta entrada de video; las imagenes se limitan a 4 por peticion y 4 MP.
- Los perfiles -text rechazan peticiones con imagenes.
- En el perfil burst, el primer token de una peticion puede depender de que otras peticiones hayan llegado con ella.
- En el perfil longctx, los usuarios que ya estan decodificando se pausan mientras se ejecutan los trozos de prefill.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica; la ficha original debe consultarse para estos aspectos.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright correspondiente.
- El repositorio no contiene los pesos: requiere descargar el checkpoint de ornith-ai/Ornith-1.5-122B y disponer de hardware Tenstorrent compatible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/raahemnabeel/ornith-1.5-122b
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
