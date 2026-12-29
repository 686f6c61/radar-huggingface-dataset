# netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX

## Resumen

`netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX` es un modelo borrador (drafter) para decodificacion especulativa sin perdida, empaquetado en formato MLX para Apple Silicon. Lo publica el usuario netprojects (Paris Michalas, NetProjects) a partir de los pesos bf16 del drafter oficial de Tencent, `tencent/Qwen4-35B-A3B-DSpine2-b8`, publicados el 25 de diciembre de 2026. No es un modelo generativo autonomo: se ejecuta junto a un modelo objetivo Qwen4-35B-A3B (por ejemplo, `mlx-community/Qwen4-35B-A3B-4bit`) usando el paquete `dspine2-mlx`.

El problema que resuelve es la latencia de decodificacion autoregresiva en Mac. DSpine2 propone 7 tokens por paso y el modelo objetivo los verifica todos en una sola pasada, de modo que el resultado greedy es identico al de la decodificacion estandar. El autor reporta hasta 2,1x de velocidad en edicion de codigo y ganancias menores en matematicas (1,7x), generacion de codigo (1,5x) y prompts largos (1,4-1,5x), con una media de 1,3x en 20 prompts cortos. Tencent reporta 4,24 tokens aceptados por verificacion de media frente a 3,05 de DFlash2.

Es relevante porque es una de las pocas implementaciones de decodificacion especulativa especificamente optimizadas para el backend MLX, con el codigo ya integrado en el repositorio oficial de Tencent (PR #30 del 26 de diciembre de 2026) y con un servidor compatible con la API de OpenAI para despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (modelo auxiliar de prediccion de tokens) para un modelo objetivo Qwen4-35B-A3B; el model card no detalla la arquitectura interna del drafter |
| Parametros totales | 561.003.636 (segundo los metadatos del Hub para los pesos del drafter) |
| Parametros activos | No disponible (el modelo objetivo Qwen4-35B-A3B es MoE con 3B activos, pero este repositorio solo contiene el drafter) |
| Longitud de contexto | No disponible (limitada por el modelo objetivo; el model card incluye pruebas con prompts de 12K y 26K tokens) |
| Tipos de cuantizacion | Solo MLX: bf16 (pesos sin cambios) y 4-bit aplicado al cargar por `dspine2-mlx` en las proyecciones grandes; flag `--bits 0` o `--draft-bits 0` para mantener bf16 |
| Idiomas soportados | No disponible en los metadatos ni en el model card |
| Licencia | Apache-2.0 (Copyright (C) 2026 Tencent para DSpine2) |
| Formato de pesos | safetensors (`model.safetensors`, 1,1 GB), layout cargable directamente por MLX; tamano total del repo 2,3 GB |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el modelo borrador de la tecnica DSpine2 de Tencent. El funcionamiento descrito es el de decodificacion especulativa: el drafter propone 7 tokens candidatos y el modelo objetivo Qwen4-35B-A3B los verifica en una sola pasada hacia delante, aceptando el prefijo coincidente con su propia distribucion greedy. La version 0.2 del drafter (25 de diciembre de 2026) emplea un diseno mas ligero que la version 0.1 y alcanza, segun Tencent, 4,24 tokens aceptados por verificacion de media. Ademas, soporta un modo de copia directa (`--copy-rows`) que propone directamente texto repetido del prompt, util en tareas de edicion de codigo.

No se proporcionan detalles sobre los datos de entrenamiento del drafter (numero de tokens, composicion, proceso de destilacion o ajuste). En cuanto a fidelidad, el autor reporta que los borradores coinciden con la implementacion de referencia de Tencent en 60 de 62 casos reales; los otros dos difieren unicamente despues del punto en que el modelo objetivo deja de aceptar el borrador. Con el drafter nuevo, la salida greedy fue identica a la decodificacion estandar en 20 de 20 prompts cortos.

## Capacidades

- Decodificacion especulativa sin perdida: acelera la generacion de un modelo Qwen4-35B-A3B con salida greedy identica a la decodificacion estandar.
- Propuesta de 7 tokens por paso con verificacion en una sola pasada del modelo objetivo.
- Modo de copia directa de texto del prompt (`--copy-rows N`) para tareas de edicion de codigo y reescritura.
- Servidor con API compatible con OpenAI (`dspine2-serve`, endpoint `http://127.0.0.1:8811/v1`, nombre de modelo `qwen4-dspine2`).
- Funciona con cualquier build MLX estandar de Qwen/Qwen4-35B-A3B, en bf16 o en cualquier anchura de bits que cargue oMLX 0.8.7.
- No tiene capacidades generativas propias: no es un modelo instruct, no hace tool calling, agentes ni razonamiento de forma autonoma. Esas capacidades dependen del modelo objetivo.

## Casos de uso

- Edicion de codigo asistida en local: con `--copy-rows 7`, el drafter propone directamente fragmentos repetidos del prompt; el autor mide 279 tok/s frente a 135 tok/s en una edicion de 8 ficheros (2,1x) sobre un MacBook Pro M5 Max.
- Generacion de codigo en un IDE o CLI sobre Mac: 209 tok/s frente a 136 tok/s (1,5x) en tareas de escritura de codigo, adecuado para completado interactivo y generacion de funciones.
- Razonamiento matematico local: 227 tok/s frente a 136 tok/s (1,7x) en prompts de matematicas, util para pipelines de resolucion de problemas por lotes en estaciones de trabajo Apple Silicon.
- Procesamiento de prompts largos: 169 tok/s con prompts de 26K tokens y 165 tok/s con 12K, lo que facilita resumen y analisis de documentos extensos sin salir del Mac.
- Servicio local compatible con OpenAI: `dspine2-serve` expone `qwen4-dspine2` en un endpoint OpenAI, integrable en aplicaciones existentes o en herramientas de agentes como backend local.
- Evaluacion y benchmarking de tecnicas de decodificacion especulativa: el flag `--baseline` permite comparar directamente la salida y el throughput con decodificacion plana en el mismo prompt.
- Despliegue de alto rendimiento en portatiles Apple Silicon sin GPU dedicada: al combinarse con un build cuantizado a 4 bits del modelo objetivo, todo el stack cabe en un Mac de 128 GB y alcanza velocidades superiores a 270 tok/s en tareas de codigo.

## Benchmarks y rendimiento

Mediciones del autor en un MacBook Pro M5 Max (128 GB), con el build LayerFit 4-bit de Qwen4, drafter en 4 bits, thinking desactivado, oMLX 0.8.7 sin kernels compilados opcionales y mlx 0.32.5. Una sola peticion, decodificacion greedy:

| Tarea (1 peticion, greedy) | Qwen4 plano | Con DSpine2 | Aceleracion |
|---|---|---|---|
| Edicion de codigo (8 ficheros, con copia de prompt) | 135 tok/s | 279 tok/s | 2,1x |
| Matematicas | 136 tok/s | 227 tok/s | 1,7x |
| Escritura de codigo | 136 tok/s | 209 tok/s | 1,5x |
| Respuesta a prompt de 26K tokens | 113 tok/s | 169 tok/s | 1,5x |
| Respuesta a prompt de 12K tokens | 115 tok/s | 165 tok/s | 1,4x |
| Media de 20 prompts cortos | 136 tok/s | 173 tok/s | 1,3x |

Nota: estas cifras se midieron con el primer drafter (version 0.1); el drafter nuevo fue aproximadamente un 10% mas rapido en una ejecucion consecutiva sobre los 20 prompts cortos. En chat abierto y reescrituras cortas el rendimiento queda ligeramente por debajo de la decodificacion plana (129 y 109 tok/s). No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; el drafter no se evalua con esas metricas porque no genera respuestas propias.

## Requisitos de hardware

- Requiere un Mac con Apple Silicon y macOS 15 o superior; Python 3.11, 3.12 o 3.13.
- Memoria: el drafter ocupa 1,1 GB en bf16; a 4 bits la huella es sensiblemente menor. El consumo total depende del modelo objetivo Qwen4-35B-A3B, normalmente en 4 bits para caber en equipos de 32-128 GB.
- Las mediciones del autor se hicieron en un MacBook Pro M5 Max (128 GB); no se publican resultados en chips M1-M4 ni en configuraciones de 16 o 32 GB.
- Opciones de despliegue: paquete `dspine2-mlx` (v0.2.1 o superior), con `dspine2-serve` (API OpenAI) y `dspine2-generate` (CLI con modo `--baseline`); soporte MLX tambien en el repositorio oficial Tencent/DSpine (`dspine_mlx/README.md`).
- Requiere oMLX 0.8.7 y mlx 0.32.5 en las mediciones del autor.
- Latencia y throughput segun la tabla de benchmarks anterior (109-279 tok/s segun tarea).
- No es compatible con vLLM, llama.cpp, TGI ni Ollama: el formato y la libreria son exclusivamente MLX.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano pesos | Licencia | Aceleracion reportada |
|---|---|---|---|---|
| DSpine2 drafter v0.2 (`netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX`, este) | Drafter especulativo MLX para Qwen4-35B-A3B | 561M parametros (1,1 GB bf16) | Apache-2.0 | Hasta 2,1x; 4,24 tokens aceptados por verificacion (Tencent) |
| DFlash2 | Tecnica de drafter previa para Qwen4-35B-A3B | No disponible | No disponible | 3,05 tokens aceptados por verificacion; el autor indica que sus motores son mas rapidos en prompts cortos de chat |
| DSpine para Qwen3.8-27B (`netprojects/Qwen3.8-27B-DSpine-b16-MLX`) | Drafter especulativo MLX para Qwen3.8-27B | No disponible | Apache-2.0 | No disponible |
| DSpine2 drafter v0.1 (revision `v0.1` de este mismo repo) | Drafter especulativo MLX para Qwen4-35B-A3B | No disponible | Apache-2.0 | Ganancias de la tabla de benchmarks (1,3x-2,1x); el drafter v0.2 es aproximadamente un 10% mas rapido |

No hay datos publicados sobre competidores directos del mismo tamano en ecosistema MLX mas alla de DFlash2 y del propio DSpine para Qwen3.8-27B.

## Limitaciones y advertencias

- No es un modelo generativo: necesita un modelo objetivo Qwen4-35B-A3B; por si solo no produce respuestas.
- El resultado es identico solo en modo greedy; con muestreo (temperatura > 0) las garantias de fidelidad exacta no aplican segun la informacion disponible.
- En chat abierto y reescrituras cortas el rendimiento es ligeramente inferior a la decodificacion plana (129 y 109 tok/s); DFlash2 es mas rapido en prompts cortos de chat segun el autor.
- Incompatible con drafter v0.1 salvo que se instale la version correspondiente de `dspine2-mlx` y se descargue la revision `v0.1` del repositorio.
- Disponible unicamente para Apple Silicon con MLX; no funciona en CUDA, ROCm ni CPU x86 con los paquetes convencionales.
- Los datos de idiomas no estan disponibles; el rendimiento multilingue depende del modelo objetivo.
- Sesgos y riesgo de alucinacion: no hay datos especificos del drafter; hereda los del modelo objetivo Qwen4-35B-A3B y, al ser sin perdida en modo greedy, no los amplifica.
- Licencia Apache-2.0 permite uso comercial; el autor indica que no esta afiliado a Tencent ni a Alibaba/Qwen. Consultar `LICENSE` y `NOTICE` del repositorio.
- Las cifras de rendimiento proceden de un unico equipo (M5 Max, 128 GB) y un unico conjunto de 20 prompts cortos; no son extrapolables a otros chips o tamanos de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-DSpine2-b8-MLX
- Modelo base (drafter oficial Tencent): https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build MLX 4 bits del objetivo: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Build LayerFit 4 bits usado en las mediciones: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Paquete `dspine2-mlx`: https://github.com/internet-projects/dspine2-mlx
- Repositorio oficial Tencent/DSpine: https://github.com/Tencent/DSpine
- Guia MLX de Tencent: https://github.com/Tencent/DSpine/blob/main/dspine_mlx/README.md
- PR #30 de Tencent/DSpine (DSpine2 para Qwen4-35B-A3B en MLX): https://github.com/Tencent/DSpine/pull/30
- PR #3 de Tencent/DSpine: https://github.com/Tencent/DSpine/pull/3
- PR #21 de Tencent/DSpine: https://github.com/Tencent/DSpine/pull/21
- DSpine para Qwen3.8-27B en MLX (codigo): https://github.com/internet-projects/dspine-hybrid-mlx
- DSpine para Qwen3.8-27B en MLX (pesos): https://huggingface.co/netprojects/Qwen3.8-27B-DSpine-b16-MLX
- NetProjects: https://netprojects.com
