# netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos), con el adaptador de Hermes Agent de Harness Hub ya fusionado en los pesos. Lo ha producido NetProjects el 22 de diciembre de 2026 y está pensado específicamente para ejecución en Apple Silicon, sin necesidad de aplicar el adaptador por separado.

El ajuste de Hermes adapta el modelo base para funcionar como motor de Hermes Agent en tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`). Según Harness Hub, el modelo sin cuantizar reduce entre un 24 y un 29 % los tokens de salida por intento resuelto en SWE-bench Pro manteniendo la precisión a menos de 3 puntos del base, y entre un 12 y un 38 % en Terminal-Bench 2.1 con cambios de precisión de −1,0 / −5,0 / −1,5 puntos según el nivel.

La relevancia de esta build radica en que empaqueta en un único repositorio de 62,0 GB las capacidades de texto, visión (image-text-to-text), tool calling y la cabeza MTP del Qwen4 original, con una receta de cuantización por capas (LayerFit) que mantiene en 8 bits las rutas siempre activas y los expertos enrutados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4) con atención, linear attention, shared experts y hyper-connections; runtime MLX con soporte de cabeza MTP |
| Parametros totales | 35.000 millones (35B, según el nombre del modelo; recuento no verificado por el autor del repo) |
| Parametros activos | 3.000 millones (A3B, según el nombre del modelo) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | LayerFit MLX 8-bit (rutas siempre activas a 8 bits, expertos enrutados a 8 bits, tabla n-gram de 23,0 GB a 8 bits con mmap). Existen builds LayerFit MLX en 2,5, 3, 4, 5 y 6 bits, además de GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit), 62,0 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token. La model card menciona explícitamente que la arquitectura combina atención estándar con linear attention, shared experts, hyper-connections y una cabeza de predicción multi-token (MTP). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

Sobre el modelo base se fusionó el adaptador de Hermes Agent de Harness Hub (revisión `0f0d0679`) mediante la operación W + (alpha/r)·B·A en float32 sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados), afectando a las 40 proyecciones de atención que entrena el adaptador. Posteriormente se aplicó LayerFit, la receta de cuantización de NetProjects: más bits donde la sensibilidad medida indica que importan, menos donde no. Las rutas siempre activas (atención, linear attention, shared experts, hyper-connections) y los expertos enrutados permanecen en 8 bits; la tabla n-gram de 23,0 GB se cuantiza a 8 bits y puede mapearse en memoria.

Frente a los pesos fusionados en BF16, la build reporta las siguientes métricas de fidelidad con los mismos token ids en ambos lados:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 | 92,8 % | 0,019 |
| Respuestas de chat (12 prompts) | 451 | 93,3 % | 0,038 |

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo (`low`, `high`, `xhigh`) gracias al ajuste de Hermes.
- Entrada de imágenes (pipeline `image-text-to-text`); el paquete ha pasado una prueba de pregunta sobre imagen.
- Tool calling / function calling estructurado (probado con un tool call estructurado y con el uso del resultado de la herramienta).
- Comportamiento orientado a agentes: integración con Hermes Agent y, mediante otras builds del mismo autor, con OpenCode y pi.
- Cabeza MTP (multi-token prediction) incluida, utilizable para decodificación especulativa en el runtime MLX.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento: los niveles de esfuerzo de razonamiento del adaptador de Hermes actúan como tal.

## Casos de uso

- Agentes de programación autónomos: integrado en Hermes Agent, el modelo ejecuta tareas de resolución de bugs y edición de repositorios con tool calling y uso real de los resultados de las herramientas; el ajuste de Hermes reduce un 24-29 % los tokens de salida por intento resuelto en SWE-bench Pro según Harness Hub.
- Automatización de terminal y tareas de sistema: orientado a Terminal-Bench 2.1, con reducciones de 12-38 % en tokens de salida, adecuado para agentes que encadenan comandos y verifican resultados en multi-step reasoning.
- Asistente de desarrollo en Mac con memoria unificada: el formato MLX y las opciones de offload de oMLX (`qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`) permiten ejecutarlo en Macs con menos RAM cuantizando o descargando expertos a SSD.
- Análisis de documentos con imagen: la entrada image-text-to-text permite preguntas sobre capturas, diagramas o documentos escaneados en flujos conversacionales.
- Atención al cliente con llamadas a herramientas: el soporte de function calling estructurado y conversación permite conectar el modelo a APIs internas para consultas de estado, tickets o reservas.
- Sustitución de build GGUF en pipelines llama.cpp: el autor publica una versión GGUF equivalente con soporte de archivo de imagen, útil si el entorno objetivo no es Apple Silicon.
- Evaluación comparativa de cuantizaciones: las builds de 2,5 a 8 bits y la tabla de fidelidad KL permiten elegir el punto de la curva calidad/memoria para un presupuesto de RAM concreto.

## Benchmarks y rendimiento

Los datos de benchmarks disponibles son los reportados por Harness Hub sobre el modelo sin cuantizar bajo Hermes, no sobre esta build cuantizada (el autor indica explícitamente que no ha evaluado la versión cuantizada):

| Tarea | Métrica | Resultado frente al modelo base |
|---|---|---|
| SWE-bench Pro | Tokens de salida por intento resuelto | 24-29 % menos |
| SWE-bench Pro | Precisión (low / high / xhigh) | +2,6 / +2,6 / −0,7 puntos |
| Terminal-Bench 2.1 | Tokens de salida | 12-38 % menos |
| Terminal-Bench 2.1 | Precisión (low / high / xhigh) | −1,0 / −5,0 / −1,5 puntos |

No se han publicado resultados de benchmarks del modelo cuantizado en la información disponible.

## Requisitos de hardware

- Tamaño en disco de los pesos: 62,0 GB (build 8-bit), más la tabla n-gram de 23,0 GB mapeable en memoria.
- Apple Silicon: requisito de plataforma del formato MLX. No se especifican cifras mínimas de memoria unificada en la model card.
- Para ejecutar el rango completo de capas sin offload, la memoria unificada debe cubrir los 62,0 GB de pesos más el estado de inferencia y los búferes de contexto; no disponible el valor exacto recomendado por NetProjects.
- Macs con menos memoria: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX 0.8.5 permiten descargar la tabla PLE y expertos MoE a SSD.
- Dependencias de runtime: oMLX 0.8.5 (instalación Homebrew `jundot/omlx/omlx`), `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`, y el runner offline `run_qwen4.py` incluido en el repo.
- GPU CUDA: no es un formato compatible; para NVIDIA habría que usar la build GGUF (llama.cpp) publicada por el mismo autor.
- Latencia y throughput: no disponibles.
- Existen builds equivalentes en 2,5, 3, 4, 5 y 6 bits para reducir el footprint de memoria.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit | 35B totales / 3B activos | No disponible | MLX 8-bit | Apache 2.0 | Esta build, 62,0 GB |
| netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B totales / 3B activos | No disponible | MLX 4-bit | Apache 2.0 | Misma receta con cuantización más agresiva; enlace en model card |
| netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF | 35B totales / 3B activos | No disponible | GGUF | Apache 2.0 | Para llama.cpp, incluye archivo de imagen |
| netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit | 35B totales / 3B activos | No disponible | MLX 8-bit | Apache 2.0 | Mismo ajuste LayerFit sin adaptador de Hermes |
| harness-hub/Qwen4-35B-A3B-hermes-adapted | 35B totales / 3B activos | No disponible | BF16 (safetensors) | Apache 2.0 | Base sin cuantizar; el adaptador debe aplicarse por separado |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por el autor del repo y procede del nombre del modelo; no debe usarse para estimar el tamaño de pesos ni la VRAM.
- No hay datos de benchmarks sobre la build cuantizada: los cifras de SWE-bench Pro y Terminal-Bench 2.1 son del modelo sin cuantizar, medidas por Harness Hub.
- Fidelidad imperfecta respecto al BF16 fusionado: 92,8 % de acuerdo top-1 en texto y código (KL 0,019) y 93,3 % en chat (KL 0,038); puede degradar tareas sensibles a tokens exactos.
- Hardware restringido a Apple Silicon por el formato MLX; no se ejecuta en CUDA sin reconvertir o usar la build GGUF.
- El modelo está ajustado para Hermes Agent; otros frameworks de agentes pueden no aprovechar el comportamiento para el que fue entrenado (existen builds específicas para OpenCode y pi).
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; no hay restricciones adicionales indicadas en la model card.
- Idiomas soportados no disponibles en la información proporcionada; no se puede valorar el rendimiento en castellano.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de seguridad ni de sesgos publicadas.
- NetProjects no está afiliado a Alibaba Group, al equipo de Qwen, a Harness Hub ni a Nous Research.
- LayerFit es una marca registrada de NetProjects.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-8bit
- Adaptador / modelo base fusionado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermes Agent (repositorio): https://github.com/NousResearch/hermes-agent
- LayerFit (repositorio): https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build MLX 2,5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-2.5bit
- Build MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-5bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-6bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Build base LayerFit MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Build OpenCode LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build pi LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Build pi GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- NetProjects: https://netprojects.com
