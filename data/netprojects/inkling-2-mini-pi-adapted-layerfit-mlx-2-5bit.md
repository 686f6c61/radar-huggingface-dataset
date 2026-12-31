# netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit

## Resumen

Inkling 2 Mini pi-adapted LayerFit MLX 2.5bit es una cuantización de precisión mixta (2,5 bits nominales) en formato MLX del adaptador LoRA `harness-hub/Inkling-2-Mini-pi-adapted`, que a su vez se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El adaptador fue entrenado por Harness Hub con aprendizaje por refuerzo (AsyncGRPO de la librería TRL) para operar el agente de programación pi con esfuerzo de razonamiento alto, y reduce el consumo de tokens de salida y el número de llamadas a herramientas en tareas agénticas de código.

El repositorio publica por netprojects el adaptador ya fusionado en los pesos, convertido a MLX e incluye el codificador de visión de Inkling y el borrador de decodificación especulativa DSpark (`mtp.safetensors`), de modo que el modelo se ejecuta en un Mac sin cargar adaptadores adicionales. Es un modelo de arquitectura MoE con salidas de texto e imagen (pipeline `image-text-to-text`), pensado para Apple Silicon y consumidores como MLX-VLM, LM Studio o el propio agente pi mediante API compatible con OpenAI.

Su relevancia práctica radica en el tamaño: 10,8 GB de pesos más 0,64 GB de borrador permiten ejecutar un modelo agéntico multimodal en Mac de 24 GB de memoria unificada, con una fidelidad medida del 97,4 % de siguiente token idéntico y una divergencia KL de 0,0200 frente a la build de referencia de 4/8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer con codificador de visión y borrador de decodificación especulativa DSpark (etiqueta `inkling2_loop`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX mixed-precision LayerFit a 2,5 bits (la etiqueta del repo indica también 4-bit); builds hermanas en 4/8-bit, 4-bit, 3-bit y 2-bit |
| Idiomas soportados | no disponible (la evaluación de fidelidad usa textos en inglés, griego y alemán) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `mtp.safetensors` como borrador DSpark |
| Tamaño del repo | 11,4 GB (10,8 GB de modelo + 0,64 GB de borrador) |
| Modelo base | harness-hub/Inkling-2-Mini-pi-adapted (revisión `14b5b5a`), LoRA sobre thinkingmachines/Inkling-2-Mini |
| Librería | mlx (probado con MLX-VLM 0.8.1 o superior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE identificada en el repositorio con la etiqueta `inkling2_loop`, e incluye un codificador de visión que habilita la entrada de imagen junto con texto. Sobre ese base, Harness Hub entrenó un adaptador LoRA con aprendizaje por refuerzo usando AsyncGRPO de TRL, orientado a controlar el agente de programación pi con esfuerzo de razonamiento alto. El adaptador está fusionado en los pesos en esta build, por lo que no requiere carga de LoRA en tiempo de ejecución.

La cuantización es el elemento técnico diferencial: netprojects aplica su método LayerFit, que mide el impacto de cada parte de cada capa por separado y busca, a tamaño fijo, la receta de precisión mixta que minimiza la divergencia respecto al modelo original. Todos los tensores son idénticos byte a byte a los de la build `Inkling-2-Mini-LayerFit-MLX-2.5bit`, salvo las 96 proyecciones de atención que modifica el adaptador, requantizadas desde los pesos bf16 fusionados exactamente con los bits que LayerFit asignó a cada una. Se incluye además el borrador de decodificación especulativa DSpark (`mtp.safetensors`) para acelerar la generación.

La fidelidad se evalúa de forma forzada por profesor sobre 12 textos (código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán, 256 tokens cada uno) con divergencia KL sobre los 64 tokens más probables de la referencia.

## Capacidades

- Generación de texto y razonamiento de alta exigencia con esfuerzo de razonamiento alto (modo de pensamiento devuelto por separado por el servidor).
- Generación y edición de código en tareas agénticas de programación, incluidas sesiones de terminal y de shell.
- Llamada a funciones y herramientas mediante `tool_calls` en la API compatible con OpenAI.
- Flujos agénticos de varios pasos: el adaptador fue entrenado específicamente para el agente pi, con un 33 % menos de llamadas a herramientas en las tareas evaluadas.
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`, codificador de visión incluido).
- Decodificación especulativa con el borrador DSpark incluido en el repositorio.
- Capacidades multilingües: el conjunto de evaluación de fidelidad incluye inglés, griego y alemán; el listado oficial de idiomas no está disponible.
- Ejecución en Apple Silicon mediante MLX-VLM, LM Studio o el servidor `mlx_vlm.server`.

## Casos de uso

- Agente de programación local en un Mac: el modelo se sirve con `mlx_vlm.server` en el puerto 8000 y pi se conecta mediante `openai-completions`; el adaptador mejora Terminal-Bench 2.1 de 44,2 % a 56,9 % con un 38 % menos de tokens de salida, lo que abarata cada tarea en un equipo de 24 GB.
- Automatización de tareas de terminal: las sesiones de shell y las llamadas a herramientas forman parte del conjunto de entrenamiento y evaluación, por lo que el modelo puede resolver comandos y scripts con menos iteraciones.
- Revisión asistida de código con capturas de pantalla: al disponer de codificador de visión, admite entradas de imagen (diagramas, errores de interfaz, capturas de un IDE) junto a instrucciones de texto.
- Prototipado sin conexión en portátiles Apple Silicon: la build de 10,8 GB cabe en 24 GB de memoria unificada, lo que permite trabajar con un modelo agéntico sin GPU dedicada ni servicios en la nube.
- Integración en pipelines de desarrollo con API compatible con OpenAI: sirve como sustituto local de un proveedor remoto para tareas de generación de código y tool calling en CI, siempre usando la API de chat-completions.
- Experimentación en investigación con cuantización de precisión mixta: las cinco builds publicadas (4/8-bit, 4-bit, 3-bit, 2,5-bit y 2-bit) con sus métricas de KL y coincidencia de siguiente token permiten estudiar el compromiso tamaño-fidelidad de forma controlada.
- Despliegue con decodificación especulativa: el borrador DSpark incluido acelera la inferencia en tareas de generación larga, útil para agentes con muchas llamadas consecutivas.

## Benchmarks y rendimiento

Resultados de Harness Hub medidos con el modelo bf16 y el adaptador servido con vLLM (pi 1.7.0, razonamiento `high`, comparación emparejada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2 % | 56,9 % | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2 % | 70,8 % | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7 % | 70,6 % | +3,9 ± 14,5 |
| Tokens de salida en tareas que ambos resuelven, Terminal-Bench 2.1 | 15,8k | 9,8k | −38 % |
| Tokens de salida en tareas que ambos resuelven, SWE-bench Pro | 39,2k | 23,6k | −40 % |
| Llamadas a herramientas en tareas que ambos resuelven, SWE-bench Pro | 72 | 48 | −33 % |

Harness Hub advierte de que los intervalos son amplios dados los tamaños de muestra y que las ganancias de eficiencia son la parte más consistente. Estas cifras corresponden al adaptador en bf16 con vLLM, no directamente a esta cuantización MLX de 2,5 bits.

Fidelidad de la cuantización LayerFit (12 textos, 256 tokens cada uno, KL sobre el top 64 de la referencia):

| Comparación | Mismo siguiente token | KL |
|---|---|---|
| Build 2,5 bits vs build stock 4/8 bits | 97,2 % | 0,0211 |
| Esta build pi-adapted vs build pi-adapted 4/8 bits | 97,4 % | 0,0200 |

Builds disponibles del mismo adaptador:

| Build | Tamaño | Mac recomendado | Mismo siguiente token | KL |
|---|---|---|---|---|
| MLX-4-8bit | 19,5 GB + 0,64 GB | 64 GB o más | referencia | – |
| LayerFit-MLX-4bit | 16,5 GB + 0,64 GB | 32 GB o más | 99,2 % | 0,0013 |
| LayerFit-MLX-3bit | 14,1 GB + 0,64 GB | 32 GB | 98,5 % | 0,0055 |
| LayerFit-MLX-2.5bit (esta) | 10,8 GB + 0,64 GB | 24 GB | 97,4 % | 0,0200 |
| LayerFit-MLX-2bit | 9,5 GB + 0,64 GB | 24 GB | 97,0 % | 0,0298 |

## Requisitos de hardware

- Memoria unificada: 24 GB o más según la tabla del autor; las builds de 4-bit y 3-bit requieren 32 GB y la de 4/8 bits, 64 GB o más.
- Peso en disco: 11,4 GB de repositorio (10,8 GB de modelo + 0,64 GB de borrador DSpark).
- Plataforma recomendada: Apple Silicon exclusivamente, mediante MLX; no hay builds GGUF, vLLM ni TGI en este repositorio.
- Despliegue: `mlx_vlm.server` de MLX-VLM 0.8.1 o superior (OpenAI-compatible con `tool_calls`), LM Studio, o en Python con `mlx_vlm.load` y `generate`; opcionalmente `inkling2-mlx` v0.2.9, que añade kernels de velocidad de Inkling.
- Latencia y throughput: no disponibles en la información proporcionada; el autor indica únicamente que `inkling2-mlx` decodifica más rápido que MLX-VLM estándar.
- No se dispone de datos para GPU NVIDIA ni para inferencia con llama.cpp u Ollama.

## Comparativa con modelos similares

| Modelo | Formato | Precisión | Tamaño en disco | Memoria recomendada | Licencia | Benchmark disponible |
|---|---|---|---|---|---|---|
| Esta build (pi-adapted LayerFit MLX 2,5bit) | MLX safetensors | 2,5 bits mixtos | 10,8 GB + 0,64 GB | 24 GB | apache-2.0 | 97,4 % de coincidencia de siguiente token; KL 0,0200 |
| pi-adapted LayerFit MLX 4bit | MLX safetensors | 4 bits mixtos | 16,5 GB + 0,64 GB | 32 GB | apache-2.0 | 99,2 %; KL 0,0013 |
| pi-adapted LayerFit MLX 2bit | MLX safetensors | 2 bits mixtos | 9,5 GB + 0,64 GB | 24 GB | apache-2.0 | 97,0 %; KL 0,0298 |
| pi-adapted MLX 4/8bit (referencia) | MLX safetensors | 4/8 bits | 19,5 GB + 0,64 GB | 64 GB | apache-2.0 | referencia exacta del merge |

Otras alternativas de la misma categoría (modelos agénticos de programación en cuantización de 2-4 bits para Apple Silicon) no aparecen en la información disponible. La única serie directamente comparable es la propia familia de builds publicadas por netprojects, recogida en la tabla.

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado para el agente pi con la API `openai-completions`; el autor no lo ha entrenado para esfuerzo de razonamiento `none` y recomienda mantener `high`.
- El alcance del recuento de parámetros figura como no verificado en la ficha de Hugging Face; no deben inferirse tamaño real del modelo ni requisitos de VRAM a partir de ese dato.
- Los resultados de benchmarks provienen del modelo bf16 con el adaptador servido en vLLM, no de esta cuantización MLX de 2,5 bits; la build cuantizada mantiene un 97,4 % de coincidencia de siguiente token, con la degradación asociada.
- Los intervalos de confianza de Terminal-Bench y SWE-bench Pro son amplios según el propio autor, por lo que las diferencias de éxito tienen incertidumbre alta.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad factual o de sesgos en la información disponible.
- Idiomas: no hay listado oficial de idiomas soportados; la evaluación de fidelidad cubre inglés, griego y alemán.
- Longitud de contexto: no disponible; conviene verificarla en la ficha del modelo base antes de usarlo en tareas con ventanas largas.
- Licencia Apache 2.0 en este repositorio; deben revisarse las condiciones de las licencias del modelo base y del adaptador de origen para uso comercial.
- Dependencia exclusiva de Apple Silicon y MLX: otras plataformas (vLLM, TGI, llama.cpp, Ollama) de este repositorio no están soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de referencia LayerFit MLX 2.5bit: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2.5bit
- Build pi-adapted MLX 4-8bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build pi-adapted LayerFit MLX 4bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build pi-adapted LayerFit MLX 3bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build pi-adapted LayerFit MLX 2bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
