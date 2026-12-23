# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit es una cuantización en 5 bits del modelo Qwen4-35B-A3B (arquitectura MoE, 35.000 millones de parámetros totales y 3.000 millones activos) a la que se ha fusionado el adaptador OpenCode de Harness Hub. El resultado es un modelo orientado a agentes de programación que funciona como motor de OpenCode en todos sus niveles de esfuerzo de razonamiento (low, high y xhigh). Lo publica NetProjects el 22 de diciembre de 2026 en formato MLX, pensado para Apple Silicon.

La relevancia de esta build es doble: por un lado, integra el adaptador sin necesidad de cargarlo por separado (los pesos ya lo incluyen); por otro, aplica la receta de cuantización LayerFit de NetProjects, que asigna 8 bits a las rutas siempre activas (atención, atención lineal, expertos compartidos, hiperconexiones) y 5 bits a los expertos enrutados, con una tabla n-gram de 12,8 GB en 4 bits mapeable en memoria. Según el autor, la build conserva un 92,5 % de acuerdo top-1 con el modelo BF16 fusionado en texto y código, y un 94,0 % en respuestas de chat.

El modelo incluye entrada de imagen, tool calling y la cabeza MTP. La licencia es Apache 2.0, la misma que Qwen4 y el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención y atención lineal; cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5-bit LayerFit MLX (rutas siempre activas a 8-bit, expertos enrutados a 5-bit, tabla n-gram a 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (41,9 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE de la familia Qwen4 con atención lineal combinada con atención estándar, expertos compartidos y hiperconexiones. La build parte de los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) y fusiona el adaptador OpenCode de Harness Hub (revisión `2061455f`) mediante W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena el adaptador. Después se aplica la cuantización LayerFit, que mantiene en 8 bits las rutas siempre activas y baja a 5 bits los expertos enrutados; la tabla n-gram de 12,8 GB queda en 4 bits y es mapeable en memoria.

No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset de Qwen4 ni del adaptador. Harness Hub reporta, medido sobre el modelo sin cuantizar bajo OpenCode, una reducción del 24-34 % de tokens de salida por intento resuelto en SWE-bench Pro (cambio de precisión de −2,6 / −2,6 / +1,3 puntos en low / high / xhigh) y del 30-45 % en Terminal-Bench 2.1 (−3,0 / −1,4 / +2,4 puntos). Son cifras del autor del adaptador; NetProjects no ha evaluado la build cuantizada.

## Capacidades

- Generación de texto y código, con modo de razonamiento configurable en tres niveles (low, high, xhigh).
- Entrada de imagen (pipeline image-text-to-text).
- Tool calling y function calling estructurado; la build pasó una prueba de llamada estructurada a herramienta y uso del resultado.
- Uso como agente de programación multi-paso bajo OpenCode.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación en OpenCode: el modelo está ajustado específicamente para actuar como motor de OpenCode en los tres niveles de esfuerzo, con reducción de tokens de salida reportada por Harness Hub en SWE-bench Pro y Terminal-Bench 2.1.
- Automatización de tareas de terminal: el adaptador reduce un 30-45 % los tokens de salida en Terminal-Bench 2.1, lo que lo hace adecuado para agentes que ejecutan comandos y leen sus resultados en bucles largos.
- Asistente de código en Mac con Apple Silicon: al estar en formato MLX y usar el runtime Qwen4 de oMLX 0.8.5, se puede servir localmente en un Mac sin GPU dedicada.
- Revisión de código con capturas de pantalla: la entrada de imagen permite pasar diagramas, errores de UI o capturas de terminal junto con el código para diagnóstico.
- Pipelines de tool calling estructurado: la build pasó una prueba de llamada a herramienta estructurada con xgrammar, por lo que es apta para integraciones que requieren salidas JSON conformes a esquema.
- Despliegue en Macs con poca memoria: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar parte de los pesos a SSD para equipos más pequeños.
- Evaluación de cuantizaciones: útil como referencia para comparar la fidelidad de LayerFit 5-bit frente al BF16 fusionado (92,5 % top-1 en texto y código, 94,0 % en chat).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de esta build cuantizada. Los únicos datos disponibles son del adaptador sobre el modelo sin cuantizar (cifras de Harness Hub) y las métricas de fidelidad de la cuantización frente al BF16 fusionado:

| Test set | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código (24 ventanas) | 7.488 | 92,5 % | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 94,0 % | 0,041 |

| Benchmark (modelo sin cuantizar, bajo OpenCode) | Cambio de precisión (low / high / xhigh) | Reducción de tokens de salida |
|---|---|---|
| SWE-bench Pro | −2,6 / −2,6 / +1,3 puntos | 24-34 % |
| Terminal-Bench 2.1 | −3,0 / −1,4 / +2,4 puntos | 30-45 % |

## Requisitos de hardware

- Tamaño de pesos: 41,9 GB en disco (formato MLX safetensors, 5-bit LayerFit).
- Plataforma: Apple Silicon exclusivamente; requiere el runtime Qwen4 de oMLX 0.8.5 instalado vía Homebrew.
- Memoria: no se indica la VRAM/unified memory mínima. Las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten ejecutarlo en Macs más pequeños descargando parte de los pesos a SSD.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el formato MLX está pensado para Apple Silicon.
- Despliegue: oMLX 0.8.5 o el runner offline incluido `run_qwen4.py`, con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (OpenCode adapted LayerFit MLX 5-bit) | 35B totales / 3B activos (no verificado) | no disponible | MLX 5-bit | Apache 2.0 | Adaptador OpenCode fusionado; 41,9 GB |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | MLX 4-bit | Apache 2.0 | Misma receta LayerFit, menos bits |
| Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit | 35B / 3B | no disponible | MLX 2,5-bit | Apache 2.0 | Misma receta LayerFit, cuantización más agresiva |
| Qwen4-35B-A3B-opencode-adapted-GGUF | 35B / 3B | no disponible | GGUF | Apache 2.0 | Para llama.cpp, con archivo de imagen |
| Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | MLX 4-bit | Apache 2.0 | Mismo modelo base con adaptador Hermes |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B / 3B | no disponible | MLX 4-bit | Apache 2.0 | Mismo modelo base con adaptador pi |

## Limitaciones y advertencias

- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La build cuantizada no ha sido evaluada por NetProjects en los benchmarks del adaptador; las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar.
- La cuantización introduce pérdida de fidelidad: 92,5 % de acuerdo top-1 en texto y código y 94,0 % en chat frente al BF16 fusionado, con KL media de 0,027 y 0,041.
- Requiere Apple Silicon y un runtime específico (Qwen4 en oMLX 0.8.5); no es desplegable en GPUs NVIDIA ni en servidores x86 sin conversión.
- No se especifican los idiomas soportados ni la longitud de contexto.
- El modelo está ajustado para OpenCode; su comportamiento fuera de ese entorno de agente no está documentado.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero NetProjects aclara que no está afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode. LayerFit es marca registrada de NetProjects.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build LayerFit MLX 5-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build OpenCode adapted LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Build OpenCode adapted LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Build OpenCode adapted LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build OpenCode adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Build Hermes adapted: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Build pi adapted: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
