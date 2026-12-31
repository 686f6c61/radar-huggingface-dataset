# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit es una build cuantizada en MLX de Inkling 2 Mini, un modelo multimodal de tipo mezcla de expertos (MoE) desarrollado por thinkingmachines, sobre el que Harness Hub ha entrenado un adaptador LoRA (denominado "pi-adapted") para operar el agente de programación pi. Este repositorio, publicado por netprojects, integra ese adaptador directamente en los pesos, convierte el modelo a formato MLX y añade tanto el codificador de visión como el borrador de decodificación especulativa DSpark (`mtp.safetensors`), de forma que puede ejecutarse en un Mac sin cargar adaptadores externos.

La pieza diferencial es la cuantización LayerFit en 3 bits: una receta de precisión mixta que asigna bits por tensor para mantenerse cerca del modelo original a un tamaño reducido. La build ocupa 14,1 GB más 0,64 GB del borrador y, según el autor, reproduce el siguiente token de la build de referencia 4/8 bits en el 98,5 % de los casos, con una divergencia KL de 0,0055 sobre 12 textos de prueba (código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán).

Es relevante ahora porque permite ejecutar localmente un agente de programación orientado a tareas (terminal, edición de código, uso de herramientas) en hardware Apple Silicon con 24-32 GB de memoria unificada, manteniendo el modo de razonamiento `high` con el que se entrenó el adaptador y con soporte de llamadas a herramientas en servidores compatibles con OpenAI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (visión + texto) con bucle "inkling2_loop"; decodificación especulativa DSpark (borrador MTP) |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (modelo MoE, pero no se publica el número de expertos activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3-bit con precisión mixta LayerFit; build alternativos en 4/8-bit, 4-bit, 2,5-bit y 2-bit |
| Idiomas soportados | No disponible (el conjunto de evaluación incluye inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, más `mtp.safetensors` para el borrador especulativo |

## Arquitectura y entrenamiento

El modelo subyacente es Inkling 2 Mini de thinkingmachines, un MoE multimodal (entrada imagen-texto, salida texto) con una arquitectura de bucle identificada como `inkling2_loop`, encoder de visión y un módulo de decodificación especulativa DSpark. Sobre el modelo base, Harness Hub entrenó un adaptador LoRA con aprendizaje por refuerzo (AsyncGRPO de TRL) para conducir el agente pi con esfuerzo de razonamiento `high`, optimizando tanto la tasa de éxito en tareas de agentes como la eficiencia (menos tokens de salida y menos llamadas a herramientas).

La build de netprojects fusiona el adaptador en los pesos en bf16 exacto y luego aplica la receta LayerFit: cada tensor de cada capa se mide por separado y se busca la asignación de bits que minimiza la divergencia respecto al original a tamaño fijo. Según la model card, todos los tensores coinciden byte a byte con la build `Inkling-2-Mini-LayerFit-MLX-3bit`, salvo las 96 proyecciones de atención modificadas por el adaptador, que se re-cuantizaron desde el peso fusionado bf16 exacto con los mismos bits elegidos por LayerFit. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto conversacional y multimodal (entrada de imagen y texto).
- Razonamiento en modo `high` (etiquetas think devueltas por separado por el servidor MLX-VLM).
- Llamadas a herramientas (tool calling / function calling) con formato OpenAI `tool_calls`.
- Agentes de programación de múltiples pasos mediante el agente pi (edición de código, sesiones de shell, uso de herramientas).
- Decodificación especulativa con borrador DSpark para acelerar la generación.
- Capacidades multilingües no documentadas; la evaluación de fidelidad de la cuantización incluye inglés, griego y alemán.
- Ejecución nativa en Apple Silicon vía MLX y MLX-VLM, con exposición de servidor compatible con OpenAI.

## Casos de uso

- Agente de programación local en un Mac: el modelo puede dirigir el agente pi contra un servidor MLX-VLM local en `http://localhost:8000/v1`, resolviendo tareas de terminal y edición de código con el modo de razonamiento `high` con el que se entrenó el adaptador.
- Automatización de tareas de shell: con tool calling y razonamiento de múltiples pasos, puede encadenar comandos, interpretar salidas y corregir errores en sesiones interactivas.
- Evaluación de código y revisión asistida: el modelo puede recibir fragmentos de código y contexto textual para señalar problemas y proponer parches, aprovechando la ventana multimodal si se adjuntan capturas o diagramas.
- Prototipado en estaciones de trabajo sin GPU dedicada: al ocupar 14,1 GB más 0,64 GB de borrador, cabe en equipos Apple Silicon de 24-32 GB y permite probar flujos de agentes sin servidores externos.
- Streaming de chat compatible con OpenAI: el servidor `mlx_vlm.server` expone chat completions con `tool_calls`, por lo que puede conectarse a clientes y frameworks que hablan la API de OpenAI.
- Distribución de un agente preconfigurado sin gestión de adaptadores: al llevar el adaptador fusionado, un equipo puede clonar el repositorio y ejecutarlo con MLX-VLM sin pasos adicionales de carga de LoRA.
- Experimento de cuantización extrema: como caso de estudio para comparar fidelidad frente a tamaño entre builds LayerFit de 2 a 4/8 bits con métricas documentadas (KL y coincidencia del siguiente token).

## Benchmarks y rendimiento

Resultados de Harness Hub para el adaptador pi sobre el modelo bf16 servido con vLLM (pi 1.7.0, razonamiento `high`, comparación emparejada adaptador frente a base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2 % | 56,9 % | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2 % | 70,8 % | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7 % | 70,6 % | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos (Terminal-Bench 2.1) | 15,8k | 9,8k | −38 % |
| Tokens de salida en tareas resueltas por ambos (SWE-bench Pro) | 39,2k | 23,6k | −40 % |
| Llamadas a herramientas en tareas resueltas por ambos (SWE-bench Pro) | 72 | 48 | −33 % |

Fidelidad de la cuantización (teacher-forced, 12 textos de 256 tokens, KL sobre los 64 tokens más probables de la referencia):

| Comparación | Mismo siguiente token | KL |
|---|---|---|
| LayerFit MLX 3-bit frente a la build 4/8-bit estándar | 98,4 % | 0,0057 |
| Esta build frente a la build pi-adapted 4/8-bit | 98,5 % | 0,0055 |
| LayerFit MLX 2,5-bit frente a pi-adapted 4/8-bit | 97,4 % | 0,0200 |
| LayerFit MLX 2-bit frente a pi-adapted 4/8-bit | 97,0 % | 0,0298 |

No hay resultados de benchmarks estándar de lenguaje (MMLU, GSM8K, HumanEval) publicados en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: la build ocupa 14,1 GB de pesos más 0,64 GB del borrador DSpark; con caché KV y overhead de MLX-VLM, plausible en equipos de 32 GB (el autor indica 32 GB como plataforma objetivo; la build 2,5-bit y 2-bit inciden en 24 GB).
- Hardware de destino: Apple Silicon (MLX). Las builds de 4/8-bit y 4-bit están pensadas para 64 GB y 32 GB respectivamente.
- Cabe en GPU de consumo: no en GPU NVIDIA con esta build; está orientada exclusivamente a Apple Silicon.
- Opciones de despliegue: MLX-VLM 0.8.1 o superior (`mlx_vlm.server` con API compatible con OpenAI), inkling2-mlx v0.2.9 (MLX-VLM con kernels de velocidad de Inkling), y cliente LM Studio listado en las etiquetas.
- Latencia y throughput: no disponibles cifras concretas; la model card indica que inkling2-mlx decodifica más rápido que MLX-VLM estándar, y la decodificación especulativa DSpark está activada por el borrador incluido.
- Extra: la build 3-bit requiere instalar `mlx-vlm`, `torch` y `torchvision`.

## Comparativa con modelos similares

| Build | Tamaño | Mac objetivo | Mismo siguiente token | KL frente a 4/8-bit |
|---|---|---|---|---|
| pi-adapted MLX 4/8-bit | 19,5 GB + 0,64 GB | 64 GB o más | referencia (fusión exacta) | – |
| pi-adapted LayerFit MLX 4-bit | 16,5 GB + 0,64 GB | 32 GB o más | 99,2 % | 0,0013 |
| pi-adapted LayerFit MLX 3-bit (esta build) | 14,1 GB + 0,64 GB | 32 GB | 98,5 % | 0,0055 |
| pi-adapted LayerFit MLX 2,5-bit | 10,8 GB + 0,64 GB | 24 GB | 97,4 % | 0,0200 |
| pi-adapted LayerFit MLX 2-bit | 9,5 GB + 0,64 GB | 24 GB | 97,0 % | 0,0298 |

Frente a modelos comparables fuera de la familia Inkling, no se dispone de datos en la información proporcionada; los benchmarks publicados comparan esta estirpe únicamente contra Inkling 2 Mini base.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con la API `openai-completions`; la model card advierte de no usar la API Responses.
- El adaptador se entrenó para esfuerzo de razonamiento `high` y no para `none`; mantener el valor por defecto.
- Los intervalos de confianza de los benchmarks de agentes son amplios según Harness Hub (por ejemplo, ±14,5 en SWE-bench Pro), por lo que las ganancias individuales deben interpretarse con cautela; la eficiencia de tokens es la parte más consistente.
- Riesgo de alucinación no evaluado en la información disponible; el modelo está orientado a tareas de código y agentes, no a respuestas factuales abiertas.
- Sesgos conocidos e idiomas soportados no documentados (la model card declara los idiomas como no disponibles).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el adaptador provienen de terceros; conviene revisar las condiciones de los repositorios upstream.
- El recuento de parámetros no está verificado; el tamaño del repo (14,8 GB) no debe usarse como proxy del número de parámetros.
- Requiere MLX-VLM 0.8.1 o superior; versiones anteriores no garantizan soporte de `tool_calls` ni del formato.
- El borrador DSpark añade 0,64 GB y su uso se documenta como mejora de velocidad, sin cifras de latencia publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Adaptador base: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit MLX 3-bit sin adaptador: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-3bit
- Build pi-adapted MLX 4/8-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build pi-adapted LayerFit MLX 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build pi-adapted LayerFit MLX 2,5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build pi-adapted LayerFit MLX 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Agente pi: https://github.com/earendil-works/pi
- Runtime inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
