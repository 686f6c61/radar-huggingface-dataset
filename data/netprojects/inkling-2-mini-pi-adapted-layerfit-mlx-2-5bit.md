# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit es una cuantización de precisión mixta (2,5 bits de media) del modelo Inkling 2 Mini de Thinking Machines, con el adaptador LoRA de Harness Hub para el agente de programación pi ya fusionado en los pesos. El adaptador se entrenó con aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente pi con esfuerzo de razonamiento alto, y según sus autores resuelve más tareas de programación agéntica consumiendo alrededor de un 40 % menos de tokens de salida y un tercio menos de llamadas a herramientas.

El repositorio lo publica netprojects y está convertido al formato MLX para Apple Silicon, con el codificador de visión de Inkling y el borrador de decodificación especulativa DSpark (`mtp.safetensors`) incluidos. La build LayerFit de 2,5 bits ocupa 10,8 GB más 0,64 GB de borrador, lo que permite ejecutarla en Macs de 24 GB de memoria unificada. La arquitectura es MoE (mixture of experts) con capacidad de entrada imagen-texto y pipeline `image-text-to-text`, bajo licencia Apache 2.0.

Su relevancia radica en que demuestra que un modelo agéntico de programación puede comprimirse agresivamente manteniendo el 97,4 % de coincidencia en el siguiente token respecto a la build de referencia de 4/8 bits, con una divergencia KL de 0,0200, lo que lo hace viable en hardware de consumo Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con codificador de visión; formato MLX (`inkling2_loop`) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta LayerFit de 2,5 bits (media); el repo incluye builds alternativas de 2, 3, 4 y 4/8 bits |
| Idiomas soportados | no disponible (la evaluación de fidelidad incluyó textos en inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), más `mtp.safetensors` para el borrador especulativo |
| Tamano del repo | 11,4 GB (10,8 GB de pesos + 0,64 GB de borrador) |
| Libreria | mlx (MLX-VLM 0.8.1 o superior) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines, un modelo MoE con capacidad de visión. Sobre él, Harness Hub entrenó un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO de TRL, dirigido a operar el agente pi con esfuerzo de razonamiento `high`. Este repositorio fusiona ese adaptador en los pesos y convierte el resultado a MLX, incluyendo el codificador de visión y el borrador de decodificación especulativa DSpark.

La cuantización aplica la técnica LayerFit de NetProjects: se mide cada parte de cada capa por separado y se busca la receta de precisión mixta que minimiza la divergencia respecto al modelo original a un tamaño fijo, asignando más bits donde más importan. Todos los tensores son idénticos byte a byte a la build LayerFit base, salvo las 96 proyecciones de atención modificadas por el adaptador, que se recuantizaron desde los pesos bf16 fusionados exactamente con los bits que LayerFit eligió para ellas. La decodificación especulativa se apoya en el borrador DSpark incluido.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (las etiquetas think se devuelven por separado en el servidor compatible con OpenAI).
- Programación y tareas de agente de código: el adaptador está especializado en el agente pi.
- Soporte de tool calling / function calling con el formato `tool_calls` de OpenAI en MLX-VLM.
- Razonamiento multi-paso y uso de herramientas en sesiones de terminal y edición de código.
- Capacidad de visión: pipeline imagen-texto (`mlx-vlm`), con codificador de visión incluido.
- Multilingüe parcial: la evaluación de fidelidad incluyó inglés, griego y alemán; el conjunto completo de idiomas no está documentado.
- Decodificación especulativa mediante el borrador DSpark (`mtp.safetensors`).

## Casos de uso

- Agente de programación local en Mac: ejecutar pi contra el servidor MLX-VLM en `localhost:8000` para tareas de edición de código y sesiones de terminal, aprovechando que el adaptador fue entrenado para ese agente y reduce un 38-40 % los tokens de salida.
- Automatización de tareas de terminal: Terminal-Bench 2.1 mide precisamente este escenario; la build pi-adapted alcanza 56,9 % avg@3 frente al 44,2 % del modelo base, lo que la hace adecuada para agentes que operan shells.
- Resolución de issues en repositorios (SWE-bench Pro): con 70,6 % en un intento y 2 horas de presupuesto, es viable para pipelines de resolución automática de bugs en integración continua.
- Asistente de código con visión: al incluir codificador de visión, puede analizar capturas de pantalla de interfaces, diagramas o errores visuales junto con el código.
- Servidor local compatible con OpenAI: `mlx_vlm.server` expone una API de chat completions con tool calls, integrable en herramientas que hablen ese protocolo.
- Despliegue en portátiles Apple de 24 GB: la build de 2,5 bits (10,8 GB + 0,64 GB) permite inferencia local sin GPU dedicada, útil para desarrollo offline o entornos con requisitos de privacidad.
- Evaluación de cuantizaciones: sirve como referencia para medir el impacto de la compresión LayerFit frente a las builds de 3, 4 y 4/8 bits del mismo adaptador.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub para el adaptador (modelo bf16 con adaptador servido por vLLM, pi 1.7.0, razonamiento `high`, comparación emparejada adaptador frente a base):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2 % | 56,9 % | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2 % | 70,8 % | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7 % | 70,6 % | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38 % |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40 % |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33 % |

Fidelidad de la cuantización (medida sobre 12 textos de código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán; 256 tokens cada uno; KL sobre los 64 tokens más probables de la referencia):

| Comparación | Mismo siguiente token | KL |
|---|---|---|
| Esta build (2,5 bits) frente a la build pi-adapted 4/8 bits | 97,4 % | 0,0200 |
| Inkling-2-Mini-LayerFit-MLX-2.5bit frente a la build stock 4/8 bits | 97,2 % | 0,0211 |

Harness Hub advierte de que los intervalos de confianza son amplios con esos números de tareas y que las ganancias de eficiencia son la parte más consistente.

## Requisitos de hardware

- Memoria unificada estimada: 10,8 GB de pesos + 0,64 GB de borrador; el autor indica Mac de 24 GB como mínimo para esta build.
- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA.
- Builds alternativas según memoria: 2 bits (9,5 GB) en 24 GB; 3 bits (14,1 GB) en 32 GB; 4 bits (16,5 GB) en 32 GB o más; 4/8 bits (19,5 GB) en 64 GB o más.
- Despliegue: MLX-VLM 0.8.1 o superior (`mlx_vlm.server`), con opción de `inkling2-mlx` (kernels de velocidad de Inkling, probado con v0.2.9) para decodificación más rápida; también etiquetado para LM Studio.
- Latencia y throughput: no disponible (el autor solo indica que `inkling2-mlx` decodifica más rápido, sin cifras).

## Comparativa con modelos similares

| Build del mismo adaptador | Tamano | Mac recomendado | Mismo siguiente token vs 4/8 bits | KL vs 4/8 bits |
|---|---|---|---|---|
| MLX-4-8bit (referencia) | 19,5 GB + 0,64 GB | 64 GB o más | referencia (fusión exacta) | – |
| LayerFit-MLX-4bit | 16,5 GB + 0,64 GB | 32 GB o más | 99,2 % | 0,0013 |
| LayerFit-MLX-3bit | 14,1 GB + 0,64 GB | 32 GB | 98,5 % | 0,0055 |
| LayerFit-MLX-2.5bit (esta) | 10,8 GB + 0,64 GB | 24 GB | 97,4 % | 0,0200 |
| LayerFit-MLX-2bit | 9,5 GB + 0,64 GB | 24 GB | 97,0 % | 0,0298 |

Frente al modelo base sin adaptador (Inkling 2 Mini), la comparación de rendimiento está en la sección de benchmarks: el adaptador mejora Terminal-Bench 2.1 y SWE-bench Pro y reduce tokens y llamadas a herramientas. No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con la API `openai-completions`, no con la Responses API; usar la API incorrecta puede degradar el comportamiento.
- El esfuerzo de razonamiento debe mantenerse en `high` por defecto: el adaptador no se entrenó para `none`.
- La cuantización de 2,5 bits introduce una divergencia KL de 0,0200 frente a la referencia; para tareas sensibles a la precisión conviene usar las builds de 3 o 4 bits.
- Los intervalos de confianza de los benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro), por lo que las diferencias en precisión deben interpretarse con cautela.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo a partir de él.
- Riesgo de alucinación y sesgos: no hay información específica publicada para este adaptador; aplican los del modelo base Inkling 2 Mini.
- Idiomas: el conjunto completo de idiomas soportados no está documentado; la evaluación de fidelidad solo cubrió inglés, griego y alemán.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del adaptador de Harness Hub.
- La build está orientada exclusivamente a Apple Silicon (MLX); no es directamente ejecutable en CUDA sin reconversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build LayerFit base: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build 4/8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Agente pi: https://github.com/earendil-works/pi
- Kernels MLX de Inkling: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
