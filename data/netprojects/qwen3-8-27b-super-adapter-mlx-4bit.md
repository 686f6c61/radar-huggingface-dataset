# netprojects/Qwen3.8-27B-super-adapter-MLX-4bit

## Resumen

Qwen3.8-27B-super-adapter-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-super-adapter, publicado por netprojects para su ejecucion en Apple Silicon. El modelo base consiste en un LoRA de harness-hub fusionado sobre Qwen/Qwen3.8-27B, que agrupa tres especialistas de reinforcement learning orientados a agentes de programacion: pi, Hermes Agent y OpenCode. La cuantizacion incluye el encoder de vision y la capa MTP de Qwen, por lo que mantiene el pipeline image-text-to-text del modelo original.

El build ocupa 16.3 GB en disco y esta pensado para Macs de 32 GB de memoria unificada, donde deja margen para macOS y prompts largos. Las capas lineales se cuantizan a 4 bits con cuantizacion afina y grupo de tamano 64. Segun las mediciones del autor, conserva el 96.2 % de los siguientes tokens identicos al bf16 de referencia, con una divergencia KL de 0.0194 frente a bf16.

Es relevante porque permite ejecutar localmente un modelo de 27B ajustado para tareas de agentes de codigo (SWE-bench Pro, Terminal-Bench 2.1) en hardware de consumo de Apple, sin GPU dedicada. El autor advierte de que existe un build posterior, LayerFit-MLX-4bit, con un error KL un 39 % inferior, aunque este se mantiene publicado para instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B) con encoder de vision y capa MTP; LoRA fusionado sobre el modelo base |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, afin, grupo de tamano 64 (build MLX); el autor publica tambien builds MLX de 6, 8, 3 y 2.5 bits y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 16.3 GB de tamano de repositorio |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B (revision 3756181) y le aplica el LoRA de harness-hub/Qwen3.8-27B-super-adapter (revision adb00e9). Ese super-adapter fusiona tres especialistas de reinforcement learning, uno por cada harness de agentes: pi y Hermes Agent en el paso 160 y OpenCode en el paso 150, cada uno con peso 1/2, sin entrenamiento adicional tras la fusion. La conversion a MLX se realiza con mlx-vlm e incluye el encoder de vision y la capa MTP (multi-token prediction) de Qwen. Las capas lineales se cuantizan a 4 bits con cuantizacion afin y grupo de 64.

Los gains publicados por harness-hub, medidos en SWE-bench Pro (hard 51) y Terminal-Bench 2.1 bajo cada harness, con el modo de razonamiento activado, son de una media de pass@1 del 55.5 % al 63.5 % frente al modelo base con el mismo esfuerzo de razonamiento, con mejora en cinco de los seis pares harness-benchmark y empate en el sexto. Destacan SWE-bench Pro del 47.1 % al 66.7 % bajo OpenCode y del 45.1 % al 60.8 % bajo Hermes Agent, con entre un 19 % y un 48 % menos de llamadas a herramientas por tarea. Con el razonamiento desactivado la media pasa del 39.5 % al 49.0 %, con un 53 % a 73 % menos de llamadas a herramientas.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable o desactivable mediante la plantilla de chat (por defecto activado).
- Entrada image-text-to-text: el build incluye el encoder de vision del modelo base.
- Capacidades de agente de programacion: edicion de codigo, ejecucion de tareas multi-paso y uso de herramientas bajo los harness pi, Hermes Agent y OpenCode.
- Soporte de tool calling y function calling.
- Decodificacion con MTP (multi-token prediction) incluida en la conversion.
- Razonamiento matematico basico medido en GSM8K (45/50 preguntas en este build, igual que bf16).
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con el servidor compatible con OpenAI de mlx-lm (`mlx_lm.server --model netprojects/Qwen3.8-27B-super-adapter-MLX-4bit --port 8000`) y conectarlo a pi, Hermes Agent u OpenCode para resolver tareas de edicion de codigo sobre repositorios locales.
- Resolucion de incidencias en repositories tipo SWE-bench: el ajuste reduce las llamadas a herramientas entre un 19 % y un 48 % respecto al base con razonamiento activado, lo que abarata el coste de cada tarea y reduce el riesgo de bucles de herramienta.
- Automatizacion de terminal: con Terminal-Bench 2.1 como referencia, el modelo puede encadenar comandos y comprobar resultados en una shell local sin salir del Mac.
- Asistente de codigo con entrada de imagenes: al conservar el encoder de vision, permite pasar capturas de errores, diagramas o interfaces para generar o corregir codigo relacionado.
- Evaluacion comparativa de harness: el mismo peso sirve para los tres harness, lo que permite medir el efecto del harness sin cambiar de modelo.
- Inferencia sin conexion en entornos con restriccion de datos: al ejecutarse integramente en Apple Silicon con 16.3 GB de pesos, se puede usar en portatiles donde no se permite enviar codigo a la nube.
- Prototipado de agentes multi-paso: con el modo de razonamiento desactivable se puede ajustar el coste por tarea (menos pasos, distinta latencia) segun la carga.

## Benchmarks y rendimiento

Datos del super-adapter publicados por harness-hub (aptos al modelo base y sus builds, no medidos especificamente por el autor de esta cuantizacion):

| Metrica | Base thinking | Super-adapter thinking | Base thinking off | Super-adapter thinking off |
|---|---|---|---|---|
| Pass@1 medio (SWE-bench Pro hard 51 + Terminal-Bench 2.1, 6 pares) | 55.5 % | 63.5 % | 39.5 % | 49.0 % |
| SWE-bench Pro, harness OpenCode | 47.1 % | 66.7 % | no disponible | no disponible |
| SWE-bench Pro, harness Hermes Agent | 45.1 % | 60.8 % | no disponible | no disponible |
| Reduccion de llamadas a herramientas por tarea | referencia | 19-48 % | referencia | 53-73 % |

Fidelidad de este build MLX respecto a bf16, segun el autor:

| Build MLX | Tamano | Siguiente token igual que bf16 | KL vs bf16 | GSM8K (50 preguntas) | Memoria pico con prompt de 8K tokens | Memoria de Mac sugerida |
|---|---|---|---|---|---|---|
| 8-bit | 30.0 GB | 99.6 % | 0.0005 | 45/50 | 29.7 GB | 48 GB+ |
| 6-bit (recomendado) | 23.1 GB | 99.5 % | 0.0014 | 45/50 | 23.4 GB | 36 GB+ |
| 4-bit (este build) | 16.3 GB | 96.2 % | 0.0194 | 45/50 | 17.1 GB | 32 GB+ |
| 3-bit | 13.8 GB | 92.2 % | 0.0885 | 46/50 | 14.6 GB | 24 GB+ |
| 2.5-bit | 11.8 GB | 85.2 % | 0.2433 | 41/50 | 13.8 GB | 24 GB+ |
| bf16 (referencia local, no publicada) | 55.6 GB | referencia | referencia | 45/50 | 53.4 GB | 96 GB+ |

## Requisitos de hardware

- Pensado para Apple Silicon con MLX: memoria pico de 17.1 GB con un prompt de 8K tokens; memoria de Mac sugerida de 32 GB o mas.
- En Macs de 16 GB se propone el build de 2.5 bits; en 24 GB, el de 3 bits (o GGUF Q3_K_M de 13.5 GB).
- Despliegue: mlx-lm (servidor compatible con OpenAI, version >= 0.32.2), mlx-vlm, LM Studio (via MLX) y llama.cpp/Ollama/LM Studio (via GGUF, builds Q4_K_M de 16.8 GB etiquetados para 32 GB).
- Latencia y throughput: no disponibles (el autor no publica mediciones de velocidad).
- No se dispone de estimacion de VRAM para GPU no Apple; no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-super-adapter-MLX-4bit | 27B (dato no verificado), 16.3 GB en 4 bits | no disponible | 96.2 % de siguiente token igual a bf16; KL 0.0194; GSM8K 45/50 | Apache 2.0 | Hugging Face (MLX) |
| netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit | mismo tamano aproximado | no disponible | KL un 39 % inferior al 4 bits plano (dato del autor) | Apache 2.0 | Hugging Face (MLX) |
| netprojects/Qwen3.8-27B-super-adapter-MLX-6bit | 27B (dato no verificado), 23.1 GB | no disponible | 99.5 % de siguiente token igual a bf16; KL 0.0014; GSM8K 45/50 | Apache 2.0 | Hugging Face (MLX) |
| Specialists MLX 6-bit (pi, Hermes Agent, OpenCode) | 27B (dato no verificado) | no disponible | Recomendados por harness-hub para un solo harness con razonamiento desactivado | Apache 2.0 | Hugging Face (MLX) |

No se dispone de benchmarks de modelos de referencia de otras familias para esta comparativa en la informacion proporcionada.

## Limitaciones y advertencias

- Build sustituido segun el propio autor: LayerFit-MLX-4bit tiene un error KL un 39 % inferior con tamano similar; este build solo se mantiene para instalaciones existentes.
- Al ser una cuantizacion de 4 bits, la fidelidad al bf16 cae al 96.2 % en decodificacion de siguiente token; si se requiere mayor fidelidad, usar el 6-bit (99.5 %, KL 0.0014).
- Los benchmarks de SWE-bench Pro y Terminal-Bench 2.1 corresponden al super-adapter sin cuantizar y dependen fuertemente del harness; no las reproduce automaticamente este build MLX.
- El modelo esta orientado a harness concretos (pi, Hermes Agent, OpenCode); fuera de ellos no hay garantias de rendimiento.
- En Macs de 16 GB el uso del build de 2.5 bits depende de ajustes manuales de memoria (`sudo sysctl iogpu.wired_limit_mb=12800`) y degrada fuertemente el comportamiento (85.2 % de siguiente token igual a bf16).
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion en agentes que ejecutan comandos: recomendar validacion humana o de tests automaticos antes de aplicar cambios en produccion.
- Licencia Apache 2.0, permisiva para uso comercial; verificar siempre las condiciones de los modelos base (Qwen/Qwen3.8-27B y harness-hub/Qwen3.8-27B-super-adapter) por si tuvieran condiciones adicionales.
- Longitud de contexto: no disponible; los requisitos de memoria se han medido con prompts de 8K tokens.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build posterior LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-LayerFit-MLX-4bit
- Build MLX 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-6bit
- Build MLX 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-8bit
- Build MLX 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-3bit
- Build MLX 2.5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-MLX-2.5bit
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-super-adapter-GGUF
- Specialist pi (MLX 6 bits): https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Specialist Hermes Agent (MLX 6 bits): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Specialist OpenCode (MLX 6 bits): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Repositorio pi: https://github.com/earendil-works/pi
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- Repositorio OpenCode: https://opencode.ai
