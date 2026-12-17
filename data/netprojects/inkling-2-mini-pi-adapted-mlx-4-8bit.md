# netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-pi-adapted-MLX-4-8bit es una conversión a MLX (Apple Silicon) del adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted`, que a su vez deriva del modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador fue entrenado con aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente de programación pi con esfuerzo de razonamiento alto, y en esta build se ha fusionado en los pesos del modelo base y convertido al formato nativo de MLX, incluyendo el codificador de visión y el borrador de decodificación especulativa DSpark (`mtp.safetensors`).

La arquitectura es un transformer MoE (mixture of experts) con etiquetas `inkling2_loop`, orientado a tareas de agente de programación y con capacidad image-text-to-text. El adaptador solo modifica las proyecciones de atención (q, k, v, o) del modelo de lenguaje, que se mantienen en bf16, por lo que la fusión es exacta; los expertos enrutados conservan su formato original (NVFP4 en capas 0-19, MXFP8 en capas 20-23). El tamaño total es de 19,5 GB más 0,64 GB del borrador DSpark.

Es relevante porque permite ejecutar localmente en un Mac con 64 GB o más un agente de programación ajustado con RL, con soporte de tool calling compatible con OpenAI, sin necesidad de cargar adaptadores por separado y con decodificación especulativa opcional para acelerar la generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `inkling2_loop`), con codificador de visión y borrador DSpark de decodificación especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4/8-bit (build de referencia); el repo incluye variantes LayerFit 4-bit, 3-bit, 2.5-bit y 2-bit en repos separados |
| Idiomas soportados | no disponible (la evaluación de fidelidad menciona textos en inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (formato nativo de MLX), con `mtp.safetensors` para el borrador DSpark |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE denominado `inkling2_loop` con capacidad de entrada imagen-texto. El adaptador `harness-hub/Inkling-2-Mini-pi-adapted` se entrenó con aprendizaje por refuerzo usando AsyncGRPO de TRL para conducir el agente de programación pi con esfuerzo de razonamiento `high`. Según la model card, el adaptador solo afecta a las proyecciones de atención (q, k, v, o) del modelo de lenguaje, que permanecen en bf16, lo que permite una fusión exacta (W + 2·B·A, redondeada una vez a bf16). Los expertos enrutados se mantienen tal como los publicó Thinking Machines: NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23, en formatos nativos de MLX.

La build incluye el codificador de visión y el borrador de decodificación especulativa DSpark (`mtp.safetensors`), que permite usar decodificación especulativa con `--draft-kind dflash --draft-block-size 4` en el servidor MLX-VLM. La fidelidad de la cuantización se midió con KL sobre los 64 tokens más probables del modelo de referencia en 12 textos (código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán, 256 tokens cada uno).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) devuelto de forma separada por el servidor.
- Programación y tareas de agente de programación (coding agent), ajustado específicamente para el agente pi.
- Tool calling / function calling con salida en formato OpenAI `tool_calls`.
- Capacidad image-text-to-text (entrada de imágenes y texto) gracias al codificador de visión incluido.
- Decodificación especulativa opcional mediante el borrador DSpark, especialmente eficaz en edición y reescritura de código.
- Soporte multilingüe parcial (la evaluación de fidelidad incluye inglés, griego y alemán; no hay lista oficial de idiomas).
- Compatible con servidor OpenAI-compatible de MLX-VLM y con LM Studio (etiqueta `lm-studio`).

## Casos de uso

- Agente de programación local en Mac: el modelo puede ejecutar tareas de edición de código y sesiones de terminal mediante tool calling, integrándose con el agente pi a través de la API OpenAI chat-completions en `http://localhost:8000/v1`.
- Asistente de código en el IDE con privacidad total: al ejecutarse en Apple Silicon con MLX, el código no sale del equipo; el adaptador reduce un 38-40% los tokens de salida en tareas que resuelve, lo que abarata la latencia en bucles de edición.
- Automatización de tareas de shell y DevOps: el modelo fue evaluado en Terminal-Bench 2.1 y puede generar comandos y secuencias de shell con llamadas a herramientas estructuradas.
- Revisión y reescritura de código con decodificación especulativa: activando el borrador DSpark (`--draft-kind dflash --draft-block-size 4`), la generación de ediciones y reescrituras de código se acelera en Mac.
- Procesamiento de capturas y documentación técnica con imagen: al ser image-text-to-text, puede recibir capturas de pantalla o diagramas junto con texto para tareas de análisis o generación de código asociado.
- Servidor local compatible con OpenAI para prototipos de agentes: el servidor `mlx_vlm.server` expone tool calls y pensamiento separado, lo que permite conectar frameworks de agentes que usen la API chat-completions.
- Evaluación de cuantizaciones en Apple Silicon: el repositorio ofrece variantes LayerFit de 4, 3, 2.5 y 2 bits con métricas de KL y coincidencia del siguiente token, útil para elegir el equilibrio entre tamaño y fidelidad en equipos de 24-32 GB.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub para el adaptador (pi 1.7.0, razonamiento `high`, vLLM, adaptador frente a base, emparejado):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas que ambos resuelven, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas que ambos resuelven, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas que ambos resuelven, SWE-bench Pro | 72 | 48 | −33% |

Harness Hub advierte de que los intervalos son amplios en estos recuentos de tareas y que las ganancias de eficiencia son la parte más consistente. No se han publicado resultados de benchmarks específicos de esta build MLX 4/8-bit en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 19,5 GB de pesos más 0,64 GB del borrador DSpark; la model card indica que esta build está pensada para Mac de 64 GB o más.
- Variantes más pequeñas del mismo modelo: LayerFit 4-bit (16,5 GB, Mac de 32 GB o más), 3-bit (14,1 GB, 32 GB), 2,5-bit (10,8 GB, 24 GB) y 2-bit (9,5 GB, 24 GB).
- GPU recomendadas: Apple Silicon con memoria unificada (probado en MacBook Pro M5 Max de 128 GB). No está pensado para GPU NVIDIA; requiere MLX.
- Cabe en consumer GPU de Apple: sí, en equipos con 24-64 GB de memoria unificada según la variante elegida.
- Opciones de despliegue: MLX-VLM 0.8.1 o superior (`mlx_vlm.server`), `inkling2-mlx` v0.2.9 (MLX-VLM con kernels de velocidad de Inkling), LM Studio (etiqueta `lm-studio`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para esta build MLX.
- Latencia y throughput: no disponible en cifras concretas; la model card indica que `inkling2-mlx` decodifica más rápido que MLX-VLM estándar y que el borrador DSpark acelera ediciones y reescrituras de código.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-MLX-4-8bit (esta build) | no disponible | no disponible | Terminal-Bench 2.1 pass@3 70,8%; SWE-bench Pro 70,6% (cifras del adaptador en bf16 con vLLM) | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini (base) | no disponible | no disponible | Terminal-Bench 2.1 pass@3 56,2%; SWE-bench Pro 66,7% | no disponible en la información | Hugging Face |
| Inkling-2-Mini-pi-adapted (adaptador sin fusionar) | no disponible | no disponible | mismas cifras que el adaptador | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit | no disponible | no disponible | 99,2% de coincidencia del siguiente token respecto a esta build; KL 0,0013 | Apache 2.0 | Hugging Face, MLX |

No se dispone de datos de parámetros ni de contexto para establecer comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El adaptador se entrenó y evaluó con `openai-completions`, no con la Responses API; usar la API incorrecta puede degradar el comportamiento.
- El esfuerzo de razonamiento por defecto debe mantenerse en `high`; el adaptador no se entrenó para `none`.
- Los intervalos de confianza de las mejoras en benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro), por lo que las ganancias de precisión no son concluyentes; las de eficiencia (menos tokens y llamadas) sí son consistentes.
- Riesgo de alucinación en código y comandos de shell: como cualquier modelo de programación, puede generar APIs o flags inexistentes; conviene validar en entornos aislados.
- Sesgos conocidos: no disponible.
- Idiomas: no hay lista oficial de idiomas soportados; la evaluación de fidelidad solo cubre inglés, griego y alemán.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las licencias del modelo base y del adaptador original.
- Requiere hardware Apple Silicon y MLX; no es desplegable en GPU NVIDIA con las herramientas habituales (vLLM, TGI) en esta build.
- El tamaño de 19,5 GB más 0,64 GB exige Mac de 64 GB o más para esta variante; en equipos de 24-32 GB hay que usar las variantes LayerFit con pérdida de fidelidad (KL de hasta 0,0298 en 2-bit).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- inkling2-mlx (MLX-VLM con kernels de Inkling): https://github.com/internet-projects/inkling2-mlx
- Variante LayerFit 4-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Variante LayerFit 3-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Variante LayerFit 2.5-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Variante LayerFit 2-bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
