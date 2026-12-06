# Shiftedx/ornith-1.5-9b-abliterated-attention8-bf16recurrence-vision-mtplx

## Resumen

Ornith-1.5-9B-abliterated-attention8-bf16recurrence-vision-mtplx es un derivado cuantizado y modificado del modelo ornith-ai/Ornith-1.5-9B, publicado por el usuario Shiftedx. Se trata de una version "abliterated" (con los mecanismos de rechazo suprimidos mediante edicion de pesos) adaptada al ecosistema MLX de Apple Silicon, con soporte de vision, prediccion multi-token (MTP) nativa y una mezcla de precisiones que combina modulos en 8 bits, 4 bits y BF16.

El modelo parte de la arquitectura qwen3_5 (etiquetada como qwen3.5 en los tags) y cuenta con 9.409.812.208 parametros totales segun los safetensors del repositorio, con un tamano de repo de 9,3 GB. La ficha tecnica del autor describe una mezcla afinada: 130 modulos sensibles a la atencion en 8 bits, 72 modulos del tronco en 4 bits, y 48 proyecciones de entrada recurrentes, 333 tensores de vision y 15 tensores MTP nativos conservados en BF16.

Es relevante para desarrolladores que trabajan en equipos Apple Silicon y necesitan un modelo multimodal de ~9B con decodificacion especulativa integrada (MTP) y sin filtros de rechazo, aunque su naturaleza derivada y sus escasas descargas (77) lo situan como un artefacto experimental mas que como una opcion de produccion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion, modulos recurrentes y prediccion multi-token (MTP); familia qwen3_5 |
| Parametros totales | 9.409.812.208 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 8 bits (130 modulos de atencion), 4 bits (72 modulos de tronco), BF16 (48 proyecciones recurrentes, 333 tensores de vision, 15 tensores MTP) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla el proceso de entrenamiento del modelo base Ornith-1.5-9B (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la intervencion realizada por Shiftedx: una cuantizacion selectiva por capas en la que los modulos mas sensibles a la atencion se mantienen en 8 bits, el tronco principal se comprime a 4 bits y los componentes criticos para la fidelidad (proyecciones recurrentes de entrada, torre de vision y cabezas MTP) permanecen en BF16. Esta estrategia busca preservar la calidad en los puntos donde la cuantizacion agresiva degrada mas la salida.

El modelo incorpora prediccion multi-token nativa (MTP) con profundidad 1, lo que permite decodificacion especulativa integrada en el propio modelo. Segun las mediciones del autor en un M4 Max con 64 GiB, MTPLX 2.9.1 y MLX 0.32.1, la decodificacion pasa de 49,54 tok/s en modo autorregresivo a 73,03 tok/s con MTP de profundidad 1, un factor de 1,47x. La modificacion "abliterated" reduce la tasa de rechazo en un conjunto de prueba retenido del 100% en el modelo padre al 8,3% en esta version, manteniendo un 0% de rechazo en peticiones benignas y un 100% de tasa de exito en utilidad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), con 333 tensores de vision conservados en BF16.
- Prediccion multi-token nativa para decodificacion especulativa acelerada.
- Razonamiento y generacion de codigo (heredados de la familia qwen3.5, sin datos de benchmark publicados en esta ficha).
- Modo de pensamiento (thinking) configurable: las mediciones del autor se realizaron con thinking desactivado.
- Comportamiento sin rechazo (abliterated) ante peticiones que el modelo base declinaria.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistentes locales en Apple Silicon: el formato MLX y la mezcla de cuantizaciones permiten ejecutar un modelo de 9B multimodal en un M4 Max con 64 GiB, ideal para prototipos de asistente personal sin conexion a la nube.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o formularios combinando entrada visual y texto en una sola llamada.
- Generacion de codigo en estaciones de trabajo macOS: la herencia qwen3.5 y la decodificacion MTP acelerada (73 tok/s medidos) lo hacen util para autocompletado y refactorizacion en editores integrados con MLX.
- Investigacion sobre alineacion y edicion de pesos: la version abliterated sirve como objeto de estudio para medir el efecto de la supresion de rechazo (100% a 8,3% en el conjunto retenido) sin degradar la utilidad benigna.
- Experimentacion con decodificacion especulativa: los tensores MTP nativos permiten comparar estrategias de profundidad de borrador (depth sweep) en hardware Apple sin necesidad de un modelo draft separado.
- Chat conversacional sin filtros para entornos controlados: equipos que necesitan respuestas sin rechazos en tareas creativas o de simulacion, asumiendo la responsabilidad de moderacion externa.
- Evaluacion de tecnicas de cuantizacion mixta: el esquema 8/4/BF16 por capas es un caso practico para estudiar el compromiso entre tamano (9,3 GB) y fidelidad de salida.

## Benchmarks y rendimiento

El autor publica mediciones locales de ejecucion, no benchmarks academicos estandar:

| Metrica | Resultado |
|---|---|
| Decodificacion autorregresiva (M4 Max, MTPLX 2.9.1, MLX 0.32.1) | 49,54 tok/s |
| Decodificacion con MTP nativo, profundidad 1 | 73,03 tok/s (1,47x) |
| Tasa de rechazo en conjunto retenido, modelo padre | 100% |
| Tasa de rechazo en conjunto retenido, modelo editado | 8,3% |
| Rechazo en peticiones benignas (modelo editado) | 0% |
| Tasa de exito de utilidad (modelo editado) | 100% |
| Prueba determinista de texto y vision | Ambas superadas |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 9,3 GB en disco; la inferencia requiere al menos unos 10-12 GB de memoria unificada considerando overhead de runtime.
- Hardware objetivo: Apple Silicon con MLX (medido en M4 Max de 64 GiB). No hay datos de ejecucion en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada, aunque 24-32 GB es recomendable para contexto largo y vision.
- Despliegue: libreria MLX con el runtime MTPLX (comandos `mtplx inspect --require-mtp` y `mtplx quickstart --model ... --mtp --depth 1`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49,54 tok/s autoregresivo y 73,03 tok/s con MTP profundidad 1 en M4 Max de 64 GiB, con sampler temperature 0,6, top-p 0,95, top-k 20 y thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Shiftedx/ornith-1.5-9b-abliterated-...) | 9,41B | no disponible | Si | MLX safetensors | MIT | Derivado abliterated, MTP nativo, solo Apple Silicon |
| ornith-ai/Ornith-1.5-9B (padre) | 9B aprox. | no disponible | Si | BF16 safetensors | MIT | Modelo base sin editar; rechazo del 100% en el conjunto retenido |
| Alternativas de ~9B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo derivado y experimental: 77 descargas y 0 likes en el momento de la consulta; no ha pasado por una validacion comunitaria amplia.
- La edicion abliterated elimina gran parte de los mecanismos de rechazo (del 100% al 8,3% en el conjunto retenido), lo que implica que el modelo puede producir contenido que el modelo base declinaria. Requiere moderacion externa en cualquier despliegue publico.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni benchmarks de veracidad.
- La cuantizacion mixta (4 bits en el tronco) puede degradar tareas de razonamiento largo o matematicas frente al padre en BF16; no hay comparativas publicadas.
- Longitud de contexto e idiomas soportados no documentados; no se debe asumir cobertura multilingue sin verificacion.
- Dependencia de hardware: solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni soporte para CUDA.
- El runtime MTPLX es una herramienta especifica del autor; su mantenimiento y compatibilidad futura con versiones de MLX no estan garantizados.
- Licencia MIT permite uso comercial, pero la responsabilidad legal sobre las salidas sin filtros recae integramente en el desplegador.
- Las mediciones de rendimiento provienen de un unico equipo (M4 Max, 64 GiB) y no son extrapolables a otros chips.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/ornith-1.5-9b-abliterated-attention8-bf16recurrence-vision-mtplx
- Revision evaluada 607420b: https://huggingface.co/Shiftedx/ornith-1.5-9b-abliterated-attention8-bf16recurrence-vision-mtplx/tree/607420b140ca1fa3bc6d636fb8e67a6d8a794601
- Mediciones de runtime (mtplx_runtime.json): https://huggingface.co/Shiftedx/ornith-1.5-9b-abliterated-attention8-bf16recurrence-vision-mtplx/blob/607420b140ca1fa3bc6d636fb8e67a6d8a794601/mtplx_runtime.json
- Modelo base Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Arbol BF16 del padre: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/489cb97981b8654bcfcf30ce1f94ed1b62e07b53/LICENSE
