# TernaryNet/T-Inkling2-Mini-GGUF

## Resumen

T-Inkling2-Mini-GGUF es una cuantizacion ternaria en formato GGUF del modelo Inkling 2 Mini, desarrollado por Thinking Machines Lab y distribuido por TernaryNet. El objetivo es reducir el peso del checkpoint original en NVFP4 (aproximadamente 20 GB) hasta 7,78 GB mediante pesos ternarios y de cinco niveles en los expertos enrutados de una arquitectura MoE, manteniendo el resto de componentes en Q5_0. El repositorio ocupa 8,9 GB e incluye tambien el proyector de vision en bf16.

El modelo base tiene 26.072.434.176 parametros totales segun los metadatos del Hub y una longitud de contexto nativa de 1.048.576 tokens. La cuantizacion no es compatible con llama.cpp estandar: requiere el fork de TernaryNet (rama `inkling`, release inkling-v1.2-c653d2e), que anade los tipos de peso T3_1 y P5_1 y kernels fusionados. Es relevante para desarrolladores que necesitan ejecutar un MoE de gran contexto en hardware con memoria limitada, incluyendo GPU de consumo y Apple Silicon via Metal.

La ficha se basa en la informacion publicada en la model card y en los metadatos del Hub; no hay datos de benchmarks ni de idiomas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con pesos ternarios en expertos enrutados; transformer con atencion y proyector de vision |
| Parametros totales | 26.072.434.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa); en la practica se configura con `-c` en el servidor |
| Tipos de cuantizacion | Expertos enrutados: T3_1 (ternario {-1, 0, 1}, 1,75 bits por peso) en aproximadamente la mitad; P5_1 (cinco niveles {-2..2}, 2,50 bits por peso) en la otra mitad. Atencion, cabecera de salida y embeddings: Q5_0 (5,5 bits). Normas, router, loop y pesos de posicion relativa: sin cuantizar. Proyector de vision: bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`T-Inkling2-Mini.gguf`, 7,78 GB); proyector `mmproj-T-Inkling2-Mini-BF16.gguf` (0,64 GB); draft head `inkling2mini_dspark_q8_0.gguf` (452.934.304 bytes) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un MoE de 26.072 millones de parametros con una ventana de contexto de 1.048.576 tokens. La cuantizacion de TernaryNet almacena los expertos enrutados en dos formatos empaquetados exactos: T3_1, con codigos ternarios {-1, 0, 1} y una escala fp16 cada 128 pesos (1,75 bits por peso), y P5_1, con codigos de cinco niveles {-2..2} y una escala fp16 cada 128 pesos (2,50 bits por peso). La atencion, la cabecera de salida y los embeddings se mantienen en Q5_0 (5,5 bits por peso), mientras que las normas, el router y los pesos de loop y de posicion relativa conservan el formato original.

El modelo incorpora un mecanismo de "loop" (varias pasadas del bloque final), un campo de esfuerzo de razonamiento (`reasoning_effort`) con niveles none, minimal, low, medium, high (por defecto), xhigh y max, y una cabecera de borrador DSpark para decodificacion especulativa. La model card menciona LoopCD, una tecnica opcional que contrasta la pasada final del loop con la primera y reduce el razonamiento entre un 10 % y un 25 %, a costa de un 9-14 % de decodificacion mas lenta y un 12,5 % mas de cache de atencion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento de multiples pasos, con esfuerzo de razonamiento configurable mediante `reasoning_effort`.
- Modo de razonamiento extenso: el autor recomienda reservar al menos 64.000 tokens de salida en tareas de razonamiento dificiles.
- Tool calling / function calling con formato compatible con OpenAI; la release v1.2 corrige un fallo de HTTP 500 con `tool_choice` en modo `auto`.
- Soporte de agentes y cadenas de herramientas a traves de la API OpenAI-compatible de `llama-server`, sin necesidad de indicar plantilla de chat.
- Vision: el proyector bf16 `mmproj-T-Inkling2-Mini-BF16.gguf` habilita peticiones con partes `image_url` al estilo de OpenAI; tambien funciona con `llama-mtmd-cli` usando `--mmproj` y `--jinja`.
- Decodificacion especulativa con la cabecera DSpark (`--spec-type draft-dspark`), con 3 o 4 tokens borrador por paso.
- Ventana de contexto larga de hasta 1.048.576 tokens, configurable en `llama-server` mediante `-c`.
- Capacidades multilingues: no disponible (no se especifican idiomas soportados).

## Casos de uso

- Asistencia conversacional multi-turno de gran contexto: con hasta 1.048.576 tokens de ventana, el modelo puede mantener conversationes largas con documentos extensos en el historial y usar `reasoning_effort=none` o `low` para reducir latencia.
- Agentes de codigo con tool calling: el servidor expone `/v1/chat/completions` con llamadas a herramientas compatibles con OpenAI, lo que permite integrarlo en pipelines de CI/CD o en entornos de desarrollo como backend de agentes.
- Analisis de documentos e imagenes: combinando el modelo con `mmproj-T-Inkling2-Mini-BF16.gguf` se pueden enviar imagenes junto a texto, util para extraccion de informacion de capturas, diagramas o documentos escaneados.
- Razonamiento profundo por lotes: con `reasoning_effort` en `high` o superior y 64.000 tokens de salida, es adecuado para tareas de planificacion, analisis matematico o sintesis de informes donde prima la calidad sobre la latencia.
- Despliegue en una sola GPU de consumo o workstation: el peso comprimido de 7,78 GB permite ejecutar el modelo en GPUs con 8-16 GB de VRAM con `-ngl 99` y `-fa on`, usando CUDA o Metal.
- Servidor OpenAI-compatible autoalojado: `llama-server` atiende en `http://127.0.0.1:8080/v1/chat/completions` y puede sustituir a una API externa en entornos con requisitos de privacidad.
- Generacion acelerada con decodificacion especulativa: en entornos donde la latencia importa, la cabecera DSpark permitida borrar 3 o 4 tokens por paso y verificar en el modelo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento mencionados en la model card son mediciones internas del fork: LoopCD reduce el razonamiento entre un 10 % y un 25 % y hace la decodificacion un 9-14 % mas lenta, con un 12,5 % mas de cache de atencion. Tambien se indica que una ranura de 262.144 tokens ocupa 23,2 GB en una RTX PRO 6000, pesos incluidos.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos ocupa 7,78 GB; con cuantizacion ternaria y Q5_0, la inferencia completa necesita al menos ~9-10 GB de VRAM para el modelo y cache de atencion de contexto corto. Una ranura de 262.144 tokens requiere 23,2 GB en una RTX PRO 6000 (pesos incluidos, segun la model card).
- GPU recomendadas: RTX PRO 6000 (medicion oficial para contexto de 262.144 tokens), GPUs NVIDIA con soporte CUDA para compilar con `-DGGML_CUDA=ON`; Apple Silicon con Metal (`-DGGML_METAL=ON`).
- GPU de consumo: con 7,78 GB de pesos es viable en GPUs de 12 GB o superior; no se dispone de cifras especificas para modelos concretos como RTX 4090.
- Opciones de despliegue: exclusivamente `llama-server` del fork `github.com/TernaryNet/llama.cpp` (rama `inkling`, release inkling-v1.2-c653d2e). El llama.cpp estandar no puede cargar los tipos T3_1 y P5_1. No hay binarios precompilados; es necesario compilar desde fuente. `llama-mtmd-cli` funciona para vision con `--mmproj` y `--jinja`.
- Cache y slots: es obligatorio pasar `-c`; `-c` es el total entre todos los slots y `-np 1` es lo recomendado para un solo usuario.
- Muestreo recomendado por el autor: temperatura 1,0, top-p 1,0, top-k desactivado, min-p 0. Los valores por defecto de `llama-server` (temperatura 0,8, top-k 40, top-p 0,95, min-p 0,05) difieren.
- Latencia y throughput: no disponible (solo se menciona que LoopCD ralentiza la decodificacion un 9-14 % y que DSpark borra 3 o 4 tokens por paso; el corte de aceptacion por defecto es 0,3 en CUDA y 0,6 en Metal mediante `LLAMA_DSPARK_CONF_MIN=0.6`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-GGUF | 26.072.434.176 (MoE) | 1.048.576 | GGUF ternario (T3_1/P5_1 + Q5_0) | Apache 2.0 | requiere fork de TernaryNet, compilacion desde fuente |
| Inkling 2 Mini (original, NVFP4) | no disponible en la informacion | no disponible | NVFP4 (~20 GB) | no disponible | checkpoint original de Thinking Machines Lab |
| mmproj-Inkling-2-Mini-BF16.gguf (ggml-org) | proyector de vision | n/a | GGUF bf16 | no disponible | disponible en el Hub; identico tensor a tensor al incluido aqui |
| Otros GGUF de llama.cpp estandar | no disponible | no disponible | GGUF | no disponible | compatibles con llama.cpp upstream; no pueden cargar T3_1/P5_1 |

## Limitaciones y advertencias

- No es compatible con llama.cpp estandar: los tipos T3_1 y P5_1 no forman parte de upstream. Es obligatorio compilar el fork de TernaryNet y usar las releases recientes (v1.1 y v1.2) para evitar fallos conocidos.
- La release inkling-v1.1-93375f4 corrige un problema de muestreo con varios slots y backend sampling (`-bs`) que podia producir repeticiones; en versiones anteriores hay que actualizar o definir `LLAMA_SCHED_SLOTS=0`.
- La release inkling-v1.2-c653d2e corrige un error HTTP 500 con `tool_choice=auto` cuando el modelo nombra una herramienta no ofrecida; en versiones anteriores hay que ofrecer las mismas herramientas en cada turno.
- El razonamiento puede ser muy extenso en tareas dificiles: conviene reservar al menos 64.000 tokens de salida.
- La configuracion por defecto de `llama-server` no coincide con la de los benchmarks; hay que pasar explicitamente las cuatro banderas de muestreo.
- Es obligatorio especificar `-c`: el modelo tiene 1.048.576 tokens de contexto y el servidor dimensiona la cache segun ese valor; sin el parametro puede consumir memoria excesiva.
- El modo `reasoning_effort=none` acorta el razonamiento pero no lo elimina.
- LoopCD es opcional: reduce el razonamiento entre un 10 % y un 25 %, ralentiza la decodificacion un 9-14 % y consume un 12,5 % mas de cache de atencion.
- DSpark requiere ajustar el umbral de aceptacion segun el backend (0,3 en CUDA, 0,6 en Metal).
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla restricciones adicionales del modelo base; conviene revisar la licencia de `thinkingmachines/Inkling-2-Mini`.
- El repositorio incluye un aviso de que la actualizacion del 24 de diciembre de 2026 anadio el proyector de vision; versiones anteriores del archivo no lo incluyen.
- No hay binarios precompilados y el repo solo ofrece el codigo fuente del fork.

## Enlaces

- Hugging Face: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fork de llama.cpp: https://github.com/TernaryNet/llama.cpp (rama `inkling`)
- Release inkling-v1.2-c653d2e: https://github.com/TernaryNet/llama.cpp/releases/tag/inkling-v1.2-c653d2e
- Documentacion del fork: https://github.com/TernaryNet/llama.cpp/blob/inkling/docs/inkling2.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
