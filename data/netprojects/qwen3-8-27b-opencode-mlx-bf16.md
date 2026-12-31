# netprojects/Qwen3.8-27B-opencode-MLX-bf16

## Resumen

Qwen3.8-27B-opencode-MLX-bf16 es una conversion a MLX en precision bf16 del adaptador LoRA `harness-hub/Qwen3.8-27B-opencode-adapted` fusionado sobre el modelo base `Qwen/Qwen3.8-27B`. El adaptador fue entrenado por harness-hub mediante aprendizaje por refuerzo (AsyncGRPO en TRL) para convertir el modelo en el motor detras del agente de programacion OpenCode, orientado a tareas de ingenieria de software y uso de terminal. La conversion la firma el usuario netprojects y esta pensada exclusivamente para Apple Silicon.

El modelo resuelve el problema de ejecutar un agente de codigo local en Macs: incluye el codificador de vision y la capa MTP de Qwen, mantiene la plantilla de chat y el formato de tool calling originales de Qwen3.8-27B, y expone el modelo a traves de `mlx-lm` (texto) y `mlx-vlm` (imagen y texto). Es relevante porque el adaptador mejora de forma medible tareas de SWE-bench Pro y Terminal-Bench respecto al base, y ademas reduce el numero de tokens generados al operar con el modo de razonamiento desactivado.

Esta build concreta es la de referencia en fidelidad: 55,6 GB de pesos en bf16, pensada para equipos con 128 GB de memoria unificada. El autor recomienda para la mayoria de casos la build de 6 bits (23,1 GB), que conserva el 98,7% de los siguientes tokens respecto a bf16 con una divergencia KL de 0,0014.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con capa MTP y codificador de vision; adaptador LoRA fusionado |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar por el autor) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta build); el autor publica tambien 8-bit, 6-bit, 4-bit, 3-bit, LayerFit 3/4-bit, GGUF IQ2_M/Q3_K_M/Q4_K_M/Q6_K/Q8_0 y adaptador LoRA de 638 MB |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); el autor ofrece tambien GGUF en otro repositorio |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B` (revision `3756181`) y le fusiona el adaptador `harness-hub/Qwen3.8-27B-opencode-adapted` (revision `b4171c0`), convirtiendo despues a MLX con `mlx-vlm`, incluyendo el codificador de vision y la capa MTP (multi-token prediction) de Qwen. En esta build los pesos se mantienen en bf16 sin cuantizar, lo que da un tamano de repositorio de 55,6 GB. El tokenizador y la plantilla de chat son los de harness-hub sin modificar, con el mismo vocabulario y el mismo formato XML de tool calling que Qwen3.8-27B.

El adaptador se entreno con aprendizaje por refuerzo mediante AsyncGRPO en TRL, con el objetivo de optimizar el comportamiento del agente OpenCode en tareas de ingenieria de software y terminal. Segun los resultados publicados por harness-hub, con el modo de razonamiento desactivado el adaptador pasa de 35,3% a 51,0% en SWE-bench Pro (hard 51) y de 46,4% a 52,4% en Terminal-Bench 2.1 respecto al modelo base. Ademas, con razonamiento desactivado iguala al base en su esfuerzo maximo de razonamiento generando aproximadamente una sexta parte de los tokens. El detalle del metodo, los datos y los resultados completos esta en la model card del adaptador original.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con modo de razonamiento (etiquetas think) controlable mediante `enable_thinking`; el adaptador fue entrenado y evaluado con el razonamiento desactivado.
- Capacidad de vision: pipeline `image-text-to-text`, con codificador de vision incluido y soporte de entrada de imagenes mediante `mlx-vlm`.
- Tool calling y function calling en el formato XML de Qwen (`<tool_call><function=...><paramet...`).
- Uso como agente de programacion: resolucion de tareas de reparacion de bugs, ejecucion y depuracion en terminal, y flujos multi-paso dentro de OpenCode.
- Integracion con servidor compatible con la API de OpenAI de `mlx-lm` (`mlx_lm.server`) y con LM Studio en modo MLX.
- Prediccion multi-token (capa MTP de Qwen) incluida en la conversion.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).

## Casos de uso

- Agente de programacion local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a OpenCode mediante un proveedor compatible con OpenAI, de modo que el agente resuelva tareas como localizar y corregir tests que fallan en un repositorio sin salir del equipo.
- Depuracion de errores a partir de capturas de terminal: usando `mlx-vlm`, pasar una captura de pantalla de la terminal y pedir al modelo que identifique el error mostrado, aprovechando el codificador de vision incluido.
- Automatizacion de tareas de terminal: el adaptador fue entrenado especificamente en Terminal-Bench 2.1, por lo que encaja en flujos donde el agente debe ejecutar comandos, interpretar salidas y corregir el rumbo en varios pasos.
- Asistente de refactorizacion en el editor: integrado via LM Studio o el servidor de `mlx-lm`, el modelo atiende peticiones de generacion de codigo y explicacion de fragmentos con la plantilla de chat original de Qwen.
- Evaluacion de adaptadores de RL para agentes: al ser la build bf16 de referencia, sirve para medir la degradacion de las builds cuantizadas (6-bit, 4-bit, 3-bit) frente al original en tareas de codigo.
- Entorno de investigacion sin conexion: al ejecutarse integramente en Apple Silicon con pesos locales, permite experimentar con agentes de codigo en entornos con requisitos de confidencialidad o sin acceso a internet.
- Generacion de codigo asistida por imagen: con `mlx-vlm` se pueden pasar diagramas o capturas de interfaces y pedir implementaciones o correcciones coherentes con lo mostrado.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, medidos bajo OpenCode con el razonamiento desactivado, frente al modelo base:

| Benchmark | Base | Adaptador |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3% | 51,0% |
| Terminal-Bench 2.1 | 46,4% | 52,4% |

Fidelidad de las builds cuantizadas de netprojects respecto a esta build bf16:

| Build | Tamano | Mismo siguiente token que bf16 | KL vs bf16 |
|---|---|---|---|
| MLX 6-bit (recomendada) | 23,1 GB | 98,7% | 0,0014 |
| MLX 8-bit | 30,0 GB | 99,2% | 0,0004 |
| MLX 4-bit | 16,3 GB | 96,7% | 0,0203 |
| MLX 3-bit | 13,8 GB | 93,4% | 0,0812 |
| MLX bf16 (esta build) | 55,6 GB | referencia | referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 55,6 GB de pesos en bf16; el autor la situa en equipos Mac de 128 GB como build de referencia, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB o superior para esta build. No aplica a GPU NVIDIA/AMD: es una conversion MLX exclusiva para Apple Silicon.
- Cabe en GPU de consumo: en Macs de 24 GB caben las builds de 3-bit (13,8 GB, o 13,1 GB en LayerFit) y GGUF Q3_K_M (13,5 GB); en 32 GB, la de 4-bit (16,3 GB) o Q4_K_M (16,8 GB); en 48 GB, la de 6-bit (23,1 GB, recomendada); en 64 GB o mas, la de 8-bit (30,0 GB). La build bf16 requiere 128 GB.
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI, `mlx_lm.server`, version >= 0.32.2), `mlx-vlm` (>= 0.7.11) para imagen y texto, LM Studio en modo MLX y OpenCode como cliente. El autor publica tambien builds GGUF para llama.cpp, Ollama y LM Studio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen3.8-27B-opencode-MLX-bf16 (esta build) | 27B (sin verificar) | no disponible | SWE-bench Pro 51,0%; Terminal-Bench 2.1 52,4% (adaptador, razonamiento off) | apache-2.0 | MLX, Apple Silicon, 55,6 GB |
| netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit | 27B (sin verificar) | no disponible | 98,7% de coincidencia de siguiente token con bf16; KL 0,0014 | apache-2.0 | MLX, 23,1 GB (recomendada por el autor) |
| Qwen/Qwen3.8-27B (modelo base) | 27B (sin verificar) | no disponible | SWE-bench Pro 35,3%; Terminal-Bench 2.1 46,4% | no disponible en la informacion | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted (adaptador original) | LoRA sobre 27B | no disponible | SWE-bench Pro 51,0%; Terminal-Bench 2.1 52,4% | no disponible en la informacion | Hugging Face, formato original |

## Limitaciones y advertencias

- El adaptador se entreno y evaluo con el razonamiento desactivado; el autor recomienda mantenerlo asi (`enable_thinking: false`). Activarlo puede degradar el comportamiento esperado del agente.
- La licencia apache-2.0 corresponde a esta build; no se detalla en la informacion disponible la licencia del modelo base Qwen ni del adaptador original, que conviene verificar antes de uso comercial.
- El recuento de parametros (27B) procede del nombre del modelo y esta marcado como no verificado; no debe usarse para inferir VRAM ni tamano de pesos.
- La cuantizacion a 3 y 4 bits introduce divergencia apreciable (KL 0,0812 y 0,0203 respectivamente); para tareas de agente en produccion el autor recomienda 6-bit o superior.
- Al ser una conversion MLX, solo funciona en Apple Silicon; no es desplegable en GPU NVIDIA con vLLM ni en TGI.
- No se dispone de datos sobre sesgos, idiomas soportados, longitud de contexto ni tasas de alucinacion en la informacion proporcionada.
- El modelo esta orientado a tareas de agente de codigo y terminal; su comportamiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en generacion de codigo y comandos de terminal: al ejecutarse en un agente con acceso al sistema, conviene limitar permisos y revisar las acciones antes de aplicarlas.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-MLX-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Build recomendada 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Adaptador LoRA MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Builds GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-3bit
- LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-LayerFit-MLX-4bit
- Perfil del autor: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
- Esquema de configuracion de OpenCode: https://opencode.ai/config.json
