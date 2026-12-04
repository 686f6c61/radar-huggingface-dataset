# netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit

## Resumen

Qwen3.8-27B-pi-adapted-MLX-4bit es una cuantizacion a 4 bits en formato MLX del adaptador LoRA `harness-hub/Qwen3.8-27B-pi-adapted`, que a su vez es un ajuste fino del modelo base `Qwen/Qwen3.8-27B` de Alibaba Qwen. El adaptador original fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO con TRL) para convertir el modelo en el motor del agente de programacion pi, especializado en tareas de ingenieria de software y uso de terminal. Esta build concreta la publica el usuario netprojects y la convierte al formato MLX para ejecucion nativa en Apple Silicon, incluyendo el codificador de vision y la capa MTP (multi-token prediction) de Qwen.

Con 27.781 millones de parametros y un peso de 16,3 GB en disco, esta cuantizacion esta pensada para Macs de 32 GB de memoria unificada. Segun la propia model card, conserva el 95,6 % de los siguientes tokens respecto a bf16 con una divergencia KL de 0,0201, lo que la situa como un compromiso razonable entre tamano y fidelidad para equipos de consumo. El modelo tiene pipeline `image-text-to-text`, por lo que acepta entradas de imagen y texto, y esta licenciado bajo Apache 2.0.

Su relevancia actual radica en que permite ejecutar localmente, sin GPU dedicada ni servicios en la nube, un agente de codigo con capacidades declaradas de 55,8 % en Terminal-Bench 2.1 y 62,7 % en SWE-bench Pro (hard 51), segun los resultados publicados por el autor del adaptador. Es, por tanto, una pieza orientada a desarrolladores que quieren un agente de terminal y edicion de codigo sobre hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun tag `qwen3_5`) con capa MTP y codificador de vision; pesos cuantizados en MLX |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits afino (affine), grupo de 64; la familia incluye 2,5, 3, 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 16,3 GB |
| Libreria | mlx (compatible con mlx-lm y mlx-vlm) |
| Modelo base | harness-hub/Qwen3.8-27B-pi-adapted (revision e786f84) sobre Qwen/Qwen3.8-27B (revision 3756181) |
| Pipeline | image-text-to-text |
| Fecha de creacion | 2026-11-18 |
| Ultima actualizacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso de 27,78 mil millones de parametros. Sobre el se aplico un adaptador LoRA entrenado por harness-hub con aprendizaje por refuerzo, concretamente AsyncGRPO implementado en TRL, con el objetivo de optimizar el comportamiento del modelo como backend del agente de codigo pi en tareas de ingenieria de software y terminal. El adaptador se fusiono con el modelo base y despues se convirtio a MLX con mlx-vlm, preservando el codificador de vision y la capa MTP de Qwen. La cuantizacion aplicada en esta build es afino de 4 bits con grupo de 64 sobre las capas lineales.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del RL con AsyncGRPO. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal mas alla de la mencion a la capa MTP. Lo que si se documenta es el efecto de la cuantizacion: frente a bf16, esta build de 4 bits mantiene el 95,6 % de los siguientes tokens con una KL de 0,0201, mientras que la de 6 bits sube al 99,0 % con KL 0,0015 y la de 8 bits al 99,1 % con KL 0,0004.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Generacion y edicion de codigo, con enfasis en tareas de ingenieria de software y resolucion de bugs.
- Uso de terminal y ejecucion de comandos como parte de un bucle de agente.
- Tool calling y function calling, con soporte del formato Chat Completions de OpenAI a traves del servidor de mlx-lm.
- Razonamiento multi-paso y comportamiento agentico orientado al agente pi.
- Entrada de imagenes y texto (pipeline `image-text-to-text`), con el codificador de vision incluido en la conversion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: el adaptador fue entrenado y evaluado con thinking desactivado, por lo que se recomienda mantenerlo apagado mediante `enable_thinking: false` en la plantilla de chat.

## Casos de uso

- Agente de terminal local en macOS: servir el modelo con `mlx_lm.server` y conectarlo al agente pi para tareas como localizar y corregir tests fallidos, con la ventaja de que toda la ejecucion ocurre en el Mac sin enviar codigo a la nube.
- Reparacion de bugs en repositorios reales: el adaptador fue entrenado sobre tareas de tipo SWE-bench, por lo que encaja en flujos donde el modelo debe leer el repositorio, proponer un parche y verificar que los tests pasan.
- Asistente de codigo en el editor: integrable via API compatible con OpenAI en LM Studio o mlx-lm, permite autocompletado y refactorizacion con contexto del proyecto.
- Automatizacion de tareas de mantenimiento: dado su soporte de tool calling, puede encadenar comandos de shell, lecturas de ficheros y ediciones para tareas repetitivas como actualizar dependencias o migrar configuraciones.
- Analisis de capturas y diagramas: al aceptar entrada de imagen, puede interpretar capturas de pantalla de errores o diagramas de arquitectura y traducirlos en acciones de codigo.
- Prototipado de agentes en local para investigacion: permite experimentar con bucles de agente y evaluar prompts sin coste de API, usando las distintas cuantizaciones (3 bits y 2,5 bits) en Macs de 24 GB o 16 GB.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: la build de 4 bits cabe en 32 GB y ofrece un equilibrio entre calidad y consumo de memoria para uso continuado.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden al adaptador original evaluado bajo el agente pi con thinking desactivado, comparando el modelo ajustado frente al base:

| Benchmark | Modelo base | Con adaptador pi | Mejora |
|---|---|---|---|
| Terminal-Bench 2.1 | 39,5 % | 55,8 % | +16,3 puntos |
| SWE-bench Pro (hard 51) | 29,4 % | 62,7 % | +33,3 puntos |
| Llamadas a herramientas por tarea | referencia | 55-64 % menos | reduccion significativa |

Fidelidad de las cuantizaciones respecto a bf16 (datos de la model card):

| Build | Tamano | Siguiente token igual que bf16 | KL vs bf16 |
|---|---|---|---|
| 8 bits | 30,0 GB | 99,1 % | 0,0004 |
| 6 bits | 23,1 GB | 99,0 % | 0,0015 |
| 4 bits (esta build) | 16,3 GB | 95,6 % | 0,0201 |
| 3 bits | 13,8 GB | 91,4 % | 0,0884 |
| 2,5 bits | 11,8 GB | 85,5 % | 0,2363 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion de 4 bits en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,3 GB de pesos; con overhead de macOS y prompt largo, se recomienda un Mac de 32 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en Macs de 32 GB o superiores. Para Macs de 24 GB existe la build de 3 bits (13,8 GB) y para 16 GB la de 2,5 bits (11,8 GB), esta ultima con calidad reducida.
- Opciones de despliegue: `mlx_lm.server` (API compatible con OpenAI), mlx-vlm para entrada de imagenes, LM Studio con backend MLX y el agente pi como cliente. Existe tambien una familia GGUF para llama.cpp, Ollama y LM Studio en formato clasico.
- Ajuste de memoria: en Macs de 16 GB la model card sugiere `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria cableada de la GPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-MLX-4bit (esta build) | 27,78 mil millones | no disponible | MLX safetensors 4 bits | Apache 2.0 | Agente de codigo y terminal en Apple Silicon |
| Qwen3.8-27B-pi-adapted-MLX-6bit | 27,78 mil millones | no disponible | MLX safetensors 6 bits | Apache 2.0 | Misma tarea, mayor fidelidad (99,0 % siguiente token) y 23,1 GB |
| Qwen3.8-27B-pi-adapted-GGUF (Q4_K_M) | 27,78 mil millones | no disponible | GGUF 4 bits | Apache 2.0 | Misma tarea en llama.cpp, Ollama y LM Studio (16,8 GB) |
| Qwen/Qwen3.8-27B (base) | 27,78 mil millones | no disponible | safetensors bf16 | Apache 2.0 | Modelo general sin ajuste para agente |

La comparativa con modelos de otros fabricantes (por ejemplo, variantes de codigo de la misma escala) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking desactivado; activar el modo thinking puede degradar el comportamiento respecto al que reportan los benchmarks.
- La cuantizacion de 4 bits pierde aproximadamente un 4,4 % de coincidencia en el siguiente token frente a bf16 y presenta una KL de 0,0201, superior a las builds de 6 y 8 bits; en tareas de codigo largas esto puede traducirse en errores sutiles.
- El modelo esta pensado para el agente pi y la API Chat Completions; usar la API Responses u otro harness puede alterar el rendimiento observado.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la documentacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede inventar APIs o ficheros inexistentes; se recomienda validar los parches con tests.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador pueden tener condiciones adicionales que conviene revisar en sus respectivas model cards.
- Esta build queda marcada como "superseded" por el propio autor en favor de `Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit`, que asigna bits por capa; se mantiene online solo por compatibilidad con configuraciones existentes.
- Requiere hardware Apple Silicon; no es ejecutable en GPU NVIDIA ni en CPU x86 sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-4bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendada de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-3bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-adapter
- Familia GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-GGUF
- Build sucesora LayerFit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Perfil del autor de las cuantizaciones: https://huggingface.co/netprojects
