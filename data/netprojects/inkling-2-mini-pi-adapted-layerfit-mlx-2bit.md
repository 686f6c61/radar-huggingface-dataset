# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit es una cuantizacion de 2 bits en formato MLX del modelo Inkling-2-Mini de thinkingmachines, con el adaptador LoRA de Harness Hub para el agente de codigo pi ya fusionado en los pesos. El autor de esta build es netprojects, que aplica su metodo LayerFit de precision mixta para reducir el modelo a unos 9,5 GB (mas 0,64 GB del draft de decodificacion especulativa DSpark) sin perder demasiada fidelidad respecto a la build de referencia de 4/8 bits.

El modelo resuelve el despliegue de un agente de codigo con soporte de tool calling y vision directamente en Apple Silicon, sin necesidad de cargar adaptadores por separado y con un consumo de memoria que cabe en Macs de 24 GB. La relevancia principal es practica: permite ejecutar localmente un agente que, segun las cifras de Harness Hub, obtiene un 56,9% en Terminal-Bench 2.1 (frente al 44,2% del base) generando alrededor de un 38-40% menos de tokens de salida y un 33% menos de llamadas a herramientas.

La arquitectura es de tipo MoE con vision encoder y decodificacion especulativa integrada, pero el numero exacto de parametros, la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con vision encoder y draft de decodificacion especulativa (DSpark, `mtp.safetensors`); etiqueta `inkling2_loop` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (LayerFit, precision mixta); existen builds de 2,5, 3, 4 y 4/8 bits del mismo autor |
| Idiomas soportados | no disponible (la evaluacion de fidelidad cubre textos en ingles, griego y aleman) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `mtp.safetensors` para el draft |
| Tamano del repo | 10,2 GB (9,5 GB de modelo + 0,64 GB de draft) |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted (revision 14b5b5a), adaptador LoRA sobre thinkingmachines/Inkling-2-Mini |
| Libreria | mlx (MLX-VLM 0.8.1 o superior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo MoE de thinkingmachines que integra un vision encoder y un modulo de decodificacion especulativa DSpark (`mtp.safetensors`) para acelerar la generacion. Sobre ese modelo base, Harness Hub entreno un adaptador LoRA mediante aprendizaje por refuerzo (AsyncGRPO de TRL) para conducir el agente de codigo pi con esfuerzo de razonamiento `high`, consiguiendo mejores resultados en tareas agenticas con menos tokens y menos llamadas a herramientas.

Esta build de netprojects fusiona ese adaptador en los pesos y convierte el resultado a MLX. Aplica el metodo LayerFit: mide cada parte de cada capa por separado y busca la receta de cuantizacion que minimiza la divergencia respecto al modelo original a un tamano fijo, asignando mas bits donde importan mas. Todos los tensores son identicos byte a byte a los de la build netprojects/Inkling-2-Mini-LayerFit-MLX-2bit salvo las 96 proyecciones de atencion que modifica el adaptador, recuantizadas desde los pesos bf16 fusionados exactamente con los mismos bits que eligio LayerFit.

La fidelidad se midio con 12 textos (codigo, sesiones de shell, llamadas a herramientas y prosa en ingles, griego y aleman; 256 tokens cada uno), en modo teacher-forced, con KL sobre los 64 tokens de mayor probabilidad del modelo de referencia.

## Capacidades

- Generacion de texto y razonamiento en modo thinking con esfuerzo `high`. No fue entrenado para esfuerzo `none`.
- Codigo y tareas agenticas de programacion, incluido uso de terminal, segun las evaluaciones de Terminal-Bench 2.1 y SWE-bench Pro.
- Tool calling compatible con la API OpenAI `tool_calls` en MLX-VLM 0.8.1 o superior; la respuesta de thinking puede devolverse por separado.
- Soporte de agentes y razonamiento multi-paso: el adaptador fue entrenado especificamente para el agente pi con la API `openai-completions` (no la Responses API).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el vision encoder integrado.
- Decodificacion especulativa con el draft DSpark incluido (`mtp.safetensors`).
- Multilingue parcial: hay textos de evaluacion en ingles, griego y aleman, pero la lista oficial de idiomas no esta disponible.
- No se documentan capacidades de audio ni de salida de imagen.

## Casos de uso

- Agente de programacion local en Mac: arrancar el servidor con `mlx_vlm.server` y apuntar pi a `http://localhost:8000/v1`, con lo que se ejecuta un agente que resuelve tareas de terminal y de repositorio sin salir del equipo.
- Automatización de tareas de shell: el adaptador obtiene un 56,9% en Terminal-Bench 2.1 (base: 44,2%), por lo que es adecuado para agentes que ejecutan comandos, leen salidas y corrigen errores en bucle.
- Mantenimiento y resolucion de incidencias en repositorios: en SWE-bench Pro pasa del 66,7% al 70,6%, con un 40% menos de tokens de salida y un 33% menos de llamadas a herramientas, lo que reduce coste y tiempo por tarea.
- Asistente de codigo con contexto visual: al aceptar texto e imagen, sirve para revisar capturas de pantalla de errores, diagramas o interfaces junto a fragmentos de codigo.
- Pipelines integrados con la API OpenAI: al exponer chat completions compatible con OpenAI, puede conectarse a clientes y orquestadores existentes sin adaptar el cliente.
- Prototipado en equipos sin GPU de servidor: con 9,5 GB de pesos cabe en Macs de 24 GB, lo que permite desarrollo offline y pruebas en local antes de pasar a modelos mayores.
- Distribucion a terceros en productos comerciales: la licencia Apache 2.0 permite redistribuir pesos y uso derivado con las obligaciones de atribucion pertinentes.

## Benchmarks y rendimiento

Resultados de Harness Hub medidos con el modelo bf16 y el adaptador servido por vLLM (pi 1.7.0, razonamiento `high`, comparacion emparejada adaptador frente a base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de la cuantizacion (12 textos, KL sobre el top 64 de la referencia):

| Build | Tamano | Mismo siguiente token que la build 4/8 bits | KL frente a la build 4/8 bits |
|---|---|---|---|
| pi-adapted 4/8 bits (referencia) | 19,5 GB + 0,64 GB | referencia | – |
| pi-adapted LayerFit 4 bits | 16,5 GB + 0,64 GB | 99,2% | 0,0013 |
| pi-adapted LayerFit 3 bits | 14,1 GB + 0,64 GB | 98,5% | 0,0055 |
| pi-adapted LayerFit 2,5 bits | 10,8 GB + 0,64 GB | 97,4% | 0,0200 |
| pi-adapted LayerFit 2 bits (esta build) | 9,5 GB + 0,64 GB | 97,0% | 0,0298 |

LayerFit 2 bits sin adaptador frente a la build stock de 4/8 bits: 96,7% de mismo siguiente token y KL de 0,0289. Harness Hub advierte de que los intervalos de los benchmarks son amplios por el numero reducido de tareas y de que las ganancias de eficiencia son la parte mas consistente.

## Requisitos de hardware

- Memoria: la propia model card indica que esta build encaja en Macs de 24 GB; la de 4/8 bits requiere 64 GB y las de 4 y 3 bits, 32 GB.
- Procesador: Apple Silicon (formato MLX), con aceleracion Metal.
- VRAM en GPU no Apple: no disponible; el despliegue documentado es exclusivamente via MLX y MLX-VLM, mas LM Studio segun las etiquetas del repo.
- Despliegue: `mlx_vlm.server` con API compatible con OpenAI y tool calls, o directamente `mlx_vlm.load` y `generate` en Python; opcionalmente `inkling2-mlx` (v0.2.9 o superior), que anade kernels especificos de Inkling y decodifica mas rapido.
- Latencia y throughput: no disponible; la decodificacion especulativa DSpark esta incluida para reducir el tiempo por token.
- Disco: aproximadamente 10,2 GB para el modelo y el draft.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (pi-adapted LayerFit 2 bits) | no disponible | no disponible | 97,0% de mismo siguiente token que la build 4/8 bits; KL 0,0298 | Apache 2.0 | Hugging Face, MLX |
| netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit | no disponible | no disponible | 97,4% / KL 0,0200 | Apache 2.0 | Hugging Face, MLX |
| netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit | no disponible | no disponible | 99,2% / KL 0,0013 | Apache 2.0 | Hugging Face, MLX |
| netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit | no disponible | no disponible | referencia exacta | Apache 2.0 | Hugging Face, MLX |

La alternativa principal es una version mayor de la misma familia: si el Mac tiene 32 GB, la build de 3 o 4 bits reduce la divergencia de forma apreciable con un incremento de tamano de 4,6 a 7 GB. No se dispone de comparacion con modelos de otras familias.

## Limitaciones y advertencias

- Cuantizacion agresiva de 2 bits: el 3% de los siguientes tokens difiere del modelo de referencia y la KL de 0,0298 es la mas alta de la familia LayerFit presentada; para tareas sensibles conviene considerar 2,5, 3 o 4 bits.
- Los benchmarks publicados corresponden al modelo bf16 con el adaptador en vLLM, no a esta cuantizacion MLX de 2 bits; el rendimiento real en produccion no esta medido aqui.
- El adaptador se entreno para esfuerzo de razonamiento `high`; no esta entrenado para `none` y debe usarse la API `openai-completions`, no la Responses API.
- El recuento de parametros del repo es sin verificar; no debe emplearse para inferir el tamano real del modelo ni los requisitos de memoria.
- Riesgo de alucinacion: no se han publicado tasas especificas; como modelo en formato pensamiento activo y agente con ejecucion de comandos, conviene validar y aislar sus acciones.
- Sesgos conocidos: no disponible; no hay evaluacion de sesgos en la informacion proporcionada.
- Longitud de contexto e idiomas oficiales: no disponibles; no se garantiza comportamiento multilingue fuera de los textos de evaluacion (ingles, griego y aleman).
- Licencia Apache 2.0: permite uso comercial y derivados con obligaciones de atribucion y notificacion de cambios; conservar los avisos de licencia de NetProjects y Harness Hub.
- La build depende de MLX-VLM 0.8.1 o superior y de macOS con Apple Silicon; no es portable directamente a CUDA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Build de referencia 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build LayerFit 2 bits sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Kernels de velocidad para Inkling en MLX: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
