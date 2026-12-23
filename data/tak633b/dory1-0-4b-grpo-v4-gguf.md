# tak633b/dory1.0-4b-grpo-v4-gguf

## Resumen

Dory 1.0-4B GRPO v4 es un ajuste fino en formato GGUF del modelo `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16`, publicado por el usuario tak633b en Hugging Face. Se trata de una variante de 4.000 millones de parametros orientada a tareas de agente en japones, entrenada mediante aprendizaje por refuerzo con verificacion de ejecucion (RLVR) y GRPO sobre el modelo base de NVIDIA, que emplea una arquitectura de transformer en bucle (looped transformer / nGPT).

El modelo se distribuye en dos cuantizaciones Q4_K_M de 2,43 GB cada una (`v4.1` y `v4`) junto con un peso de compuerta `dory_gate.bin` para control dinamico del numero de iteraciones (Adaptive-k). Su propuesta principal es ofrecer capacidades de agente local en un portatil de 8 a 16 GB de memoria, con soporte de modo de razonamiento conmutable mediante etiquetas think y una velocidad declarada de 70,2 tokens por segundo en Apple Silicon con Metal.

Es relevante porque el autor reporta resultados de 55/61 (90,2 %) en su propio banco de pruebas de agente de cuatro pilares, igualando en esa metrica a modelos de 35B, aunque estos resultados proceden de evaluaciones propias del autor y no de benchmarks estandarizados independientes. El repositorio no registra descargas ni likes en el momento de la consulta y el tamano del repo figura como 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (nGPT) derivado de NVIDIA Nemotron Labs Dory 1.0-4B |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de arranque usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos BF16 en el modelo base |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | NVIDIA Open Model License (`other`) |
| Formato de pesos | GGUF (`dory1.0-4b-v4.1-Q4_K_M.gguf`, `dory1.0-4b-v4-Q4_K_M.gguf`) y `dory_gate.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer en bucle de 4B parametros de la familia NVIDIA Nemotron Labs Dory 1.0, una arquitectura nGPT en la que el bloque se aplica de forma iterativa. Sobre ese base, el autor aplica un proceso de ajuste con aprendizaje por refuerzo verificado mediante ejecucion (RLVR) y GRPO: la version `v4` se entreno con 120 pasos de GRPO sobre 261 problemas de programacion con verificacion de ejecucion, y la version `v4.1` anade 78 problemas de correccion de errores con doble verificacion (la version con bug falla siempre y la corregida pasa siempre), 94 problemas de matematicas con razonamiento conciso y datos de repeticion de `v4`.

El repositorio incorpora ademas un mecanismo de control dinamico de iteraciones (Adaptive-k) mediante el peso `dory_gate.bin`, que decide cuantas vueltas del bloque aplicar segun la semantica de la entrada; se activa con las variables de entorno `DORY_GATE_PATH` y `DORY_GATE_THRESHOLD` en una version especifica de `llama-server` (llama.cpp-dory). El autor tambien menciona ajustes especificos para evitar la mezcla de caracteres han chinos no japoneses mediante filtrado de datos y penalizacion en la recompensa de GRPO.

## Capacidades

- Generacion de texto en japones e ingles con control de modo de razonamiento: `enable_thinking` activa o desactiva las etiquetas think, permitiendo respuestas rapidas sin razonamiento o cadenas de pensamiento en tareas dificiles.
- Programacion y correccion de errores: el autor reporta 19/25 en un conjunto de evaluacion de codigo totalmente apartado del entrenamiento y una mejora en correccion de errores de 0/5 a 3/5 tras el ajuste `v4.1`.
- Uso de memoria externa: capacidad declarada de citar de forma fiel contenido inyectado en `[MEMORY_CONTEXT]` (24/24 en la evaluacion del autor), sin inventar terminos internos ni caracteres poco comunes.
- Compresion de contexto estilo Drexpactor: genera decisiones `KEEP / EXCERPT / DROP` en JSON estricto a partir de registros de herramientas.
- Integracion de memoria de sesion estilo PHOTON Sleep: extrae y conserva datos como direcciones IP, puertos, rutas, responsables y plazos en etiquetas `<sleep_memory>`.
- Salida de esquemas JSON estrictos en japones para flujos de negocio.
- Capacidad de agente multi-paso orientada a tareas locales de oficina.
- Soporte de decodificacion especulativa por n-gramas (`--spec-type ngram-simple --spec-draft-n-max 16`) en `llama-server`.
- No se documentan capacidades de vision, audio ni tool calling generico en la informacion proporcionada.

## Casos de uso

- Agente local de oficina en portatil: con 2,43 GB en Q4_K_M cabe en equipos de 8 a 16 GB de RAM y permite ejecutar tareas de agente sin conexion, lo que resulta adecuado para entornos con requisitos de privacidad.
- Extraccion estructurada de datos de registros de herramientas: el modelo puede recibir volcados de logs y devolver decisiones `KEEP / EXCERPT / DROP` en JSON estricto, util en pipelines de observabilidad o depuracion.
- Asistencia de programacion en japones: correccion de errores y generacion de fragmentos de codigo con salida en japones e ingles, apropiada para equipos de desarrollo nipones que trabajan con documentacion en su idioma.
- Gestion de memoria de sesiones largas: el modelo puede consolidar informacion operativa (IP, rutas, responsables, plazos) en etiquetas de memoria para agentes conversacionales de atencion interna.
- Rellenado de formularios y esquemas de negocio en japones: genera JSON estricto conforme a esquemas predefinidos, adecuado para integraciones con sistemas internos.
- Atencion al cliente en japones con contexto externo: combinando la inyeccion de `[MEMORY_CONTEXT]` con la ventana de contexto configurada (4096 tokens en el ejemplo de arranque), el modelo responde con terminologia corporativa sin inventar datos.
- Prototipado rapido en Apple Silicon: con 70,2 tok/s en Metal, sirve para iterar sobre prompts y flujos de agente en un Mac antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en su banco de pruebas propio de agente de cuatro pilares (61 puntos):

| Modelo | Tamano | Total (/61) | Codigo (/25) | Layer 0 (/24) | Drexpactor (/4) | PHOTON Sleep (/8) | Velocidad (Metal) | Mezcla CJK |
|---|---|---|---|---|---|---|---|---|
| Dory 1.0-4B v4.1 (este modelo) | 2,43 GB | 55 (90,2 %) | 19 | 24 | 4 | 8 | 70,2 t/s | 0 |
| Dory 1.0-4B v4 | 2,43 GB | 55 (90,2 %) | 19 | 24 | 4 | 8 | 68,1 t/s | 0 |
| Qwen3.6-35B-A3B (MLX 5-bit) | 22,0 GB | 55 (90,2 %) | — | — | — | — | — | 0 |
| Gemma 4 26B-A4B (MLX 4-bit) | 15,0 GB | 52 (85,2 %) | — | — | — | — | — | 0 |
| Dory 1.0-4B v3-Hybrid | 2,43 GB | 49 (80,3 %) | 19 | 22 | 0 | 8 | — | 0 |
| Qwen3.5-9B (MLX 4-bit) | 5,5 GB | 48 (78,7 %) | — | — | — | — | — | 0 |

Resultados declarados por el autor en el banco de 30 preguntas dificiles (`hard_bench_30`):

| Modelo | Entorno | Total (/30) | Codigo (/10) | Matematicas (/6) | Correccion de errores (/5) | Actualizacion de contradicciones (/5) | Esquema japones (/4) |
|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | Nube | 27 (90,0 %) | 8 | 6 | 5 | 5 | 3 |
| gpt-6-luna | Nube | 26 (86,7 %) | 8 | 6 | 4 | 5 | 3 |
| Gemma 4 26B-A4B | Local, 15,0 GB | 24 (80,0 %) | 6 | 5 | 5 | 5 | 3 |
| Qwen3.6-35B-A3B | Local, 22,0 GB | 21 (70,0 %) | 5 | 3 | 5 | 5 | 3 |
| Qwen3.5-9B | Local, 5,5 GB | 17 (56,7 %) | 3 | 4 | 3 | 5 | 2 |
| Dory 1.0-4B v4.1 (Think=ON) | Local, 2,43 GB | 16 (53,3 %) | 2 | 2 | 3 | 5 | 4 |
| Dory 1.0-4B v4.1 (Think=OFF) | Local, 2,43 GB | 15 (50,0 %) | 2 | 2 | 2 | 5 | 4 |
| Dory 1.0-4B v4 (Think=ON) | Local, 2,43 GB | 15 (50,0 %) | 5 | 1 | 1 | 4 | 4 |

Advertencia: todos estos datos proceden de evaluaciones disenadas por el propio autor del modelo; no se han publicado resultados en benchmarks estandarizados e independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 2,43 GB para los pesos Q4_K_M, mas el espacio de la ventana de contexto y de la cache KV; el autor indica que funciona comodamente en portatiles con 8 a 16 GB de memoria.
- GPU recomendadas: Apple Silicon con Metal (rendimiento declarado de 70,2 tok/s), GPUs NVIDIA con CUDA y GPUs con soporte Vulkan; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatible con GPU de consumo: si, al tratarse de una cuantizacion Q4_K_M de 4B (2,43 GB), cabe en cualquier GPU con 4 GB o mas de VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: `llama-server` de la variante llama.cpp-dory (con soporte Metal, CUDA, Vulkan y CPU AVX2), con decodificacion especulativa por n-gramas; el autor publica un paquete de arranque en tak633b/dory-runner Releases para macOS y Windows. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 70,2 tok/s en Apple Silicon con Metal para la version `v4.1` y 68,1 tok/s para `v4`; no se proporcionan cifras para CUDA, Vulkan ni CPU.
- Control Adaptive-k opcional: requiere fijar `DORY_GATE_PATH` y `DORY_GATE_THRESHOLD` (el ejemplo usa 0,65) en `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 1.0-4B v4.1 (este modelo) | 4B | No disponible | 55/61 en banco propio (90,2 %) | NVIDIA Open Model License | GGUF en Hugging Face |
| Dory 1.0-4B BF16 (base) | 4B | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16) |
| Qwen3.6-35B-A3B | 35B (MoE) | No disponible | 55/61 en el banco del autor | No disponible | MLX 5-bit, 22,0 GB |
| Gemma 4 26B-A4B | 26B (MoE) | No disponible | 52/61 en el banco del autor | No disponible | MLX 4-bit, 15,0 GB |
| Qwen3.5-9B | 9B | No disponible | 48/61 en el banco del autor | No disponible | MLX 4-bit, 5,5 GB |

La comparativa se limita a los datos del propio autor; no se dispone de evaluaciones comunes con estos modelos en benchmarks estandarizados.

## Limitaciones y advertencias

- Alucinacion y conocimiento general limitado: el autor advierte explicitamente de que, con 4B parametros, la memorizacion de conocimiento general amplio es limitada, y recomienda inyectar informacion corporativa o especificaciones recientes mediante `[MEMORY_CONTEXT]`.
- Sesgos de idioma: el ajuste esta orientado al japones y al ingles; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Resultados de benchmarks autoinformados: las cifras de 55/61 y `hard_bench_30` provienen de evaluaciones disenadas por el autor, sin verificacion independiente ni comparacion en benchmarks publicos.
- Contexto: la longitud de contexto no se declara en la model card; el ejemplo de servidor usa 4096 tokens, por lo que ventanas mayores no estan garantizadas.
- Licencia: NVIDIA Open Model License, con condiciones adicionales respecto a licencias permisivas habituales; es necesario revisar los terminos antes de uso comercial.
- Dependencia de un fork de llama.cpp: el control Adaptive-k (`dory_gate.bin`) y la decodificacion especulativa por n-gramas requieren `llama-server` de la variante llama.cpp-dory; en otros runtimes como vLLM u Ollama no se garantiza su funcionamiento.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, y tamano de repo de 0,0 GB, lo que sugiere un proyecto muy reciente o poco validado por la comunidad.
- Riesgo de mezcla de caracteres han chinos: aunque el autor reporta 0 mezclas en sus evaluaciones, es una propiedad del ajuste que conviene verificar en produccion con datos propios.
- No se documentan capacidades multimodales ni tool calling generico, por lo que no debe asumirse su soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/dory1.0-4b-grpo-v4-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Paquete de arranque (releases): https://github.com/tak633b/dory-runner/releases/latest
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
