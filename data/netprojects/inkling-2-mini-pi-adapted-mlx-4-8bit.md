# netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit

## Resumen

Inkling-2-Mini-pi-adapted-MLX-4-8bit es una conversión a MLX, para Apple Silicon, del modelo multimodal Inkling-2-Mini de Thinking Machines con el adaptador LoRA de Harness Hub ya fusionado en los pesos. El adaptador se entrenó con refuerzo (AsyncGRPO de TRL) para operar el agente de programación pi con esfuerzo de razonamiento alto, y este repositorio lo entrega listo para ejecutar en un Mac sin carga de adaptadores.

La arquitectura es un transformer de mezcla de expertos (MoE) con codificador de visión y un borrador de decodificación especulativa DSpark (`mtp.safetensors`). El adaptador solo afecta a las proyecciones de atención (q, k, v, o) del modelo de lenguaje, que se mantienen en bf16, por lo que la fusión es exacta; los expertos enrutados conservan el formato original publicado por Thinking Machines (NVFP4 en capas 0–19, MXFP8 en capas 20–23, en formatos nativos de MLX).

Es relevante porque permite ejecutar localmente un agente de código multimodal con llamadas a herramientas sobre hardware de consumo de Apple, y porque el adaptador reduce el coste de interacción: según Harness Hub, aproximadamente un 40 % menos de tokens de salida y un tercio menos de llamadas a herramientas en las tareas que ambos modelos resuelven. El tamaño de pesos es de 19,5 GB más 0,64 GB para el borrador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con codificador de visión y borrador de decodificación especulativa DSpark |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4/8-bit (atención en bf16; expertos enrutados NVFP4 en capas 0–19 y MXFP8 en capas 20–23) |
| Idiomas soportados | No disponible (el conjunto de verificación incluye inglés, griego y alemán) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo multimodal de mezcla de expertos con capacidad de visión (pipeline `image-text-to-text`) al que se ha añadido un borrador DSpark de decodificación especulativa en un archivo aparte (`mtp.safetensors`). El adaptador de Harness Hub se entrenó con aprendizaje por refuerzo mediante AsyncGRPO de TRL para dirigir el agente de programación pi con esfuerzo de razonamiento alto, y solo modifica las proyecciones de atención del modelo de lenguaje. Al permanecer estas en bf16, la fusión se realizó como W + 2·B·A redondeada una sola vez a bf16, y los expertos enrutados se conservaron exactamente como los publicó Thinking Machines en formatos nativos de MLX.

La conversión y la fusión se verificaron de forma independiente en NumPy en precisión float64: las 96 proyecciones coinciden hasta el redondeo a bf16 y el resto de tensores y archivos son idénticos byte a byte a la versión estándar 4/8-bit. No hay información disponible sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable; el adaptador está entrenado para esfuerzo alto y no para `none`.
- Programación agéntica: ejecución de tareas de código en terminal y resolución de tareas de tipo SWE-bench con el agente pi.
- Llamadas a herramientas: el servidor devuelve `tool_calls` en formato OpenAI.
- Razonamiento en varios pasos y operación como agente con múltiples llamadas a herramientas.
- Visión: entrada de imagen y texto (pipeline `image-text-to-text`).
- Decodificación especulativa mediante borrador DSpark con tamaño de bloque 4, más eficaz en edición y reescritura de código.
- Multilingüe: se ha verificado proximidad de distribución en inglés, griego y alemán; no hay lista oficial de idiomas soportados.
- Compatibilidad con MLX-VLM (servidor compatible con OpenAI) y LM Studio.

## Casos de uso

- Agente de programación local en macOS: conectar pi al servidor `mlx_vlm.server` mediante la API `openai-completions` permite resolver tareas de edición y depuración en la propia máquina, aprovechando la ventana de contexto completa y el menor número de llamadas a herramientas del adaptador.
- Automatización de tareas en terminal: el modelo está entrenado sobre sesiones de shell y llamadas a herramientas, por lo que puede ejecutar y encadenar comandos para tareas de administración de sistemas, con Terminal-Bench 2.1 como referencia de capacidades.
- Revisión y reescritura de código en pipelines locales: la decodificación especulativa DSpark es más rápida en ediciones y reescrituras, así que encaja en pre-commit hooks o scripts de refactorización por lotes que deban correr sin conexión.
- Asistentes sobre documentación con imágenes: al tener codificador de visión y entrada `image-text-to-text`, puede responder preguntas sobre capturas de pantalla, diagramas o documentación técnica escaneada.
- Prototipado de agentes de IA con llamadas a herramientas: el soporte de `tool_calls` en formato OpenAI permite integrar el modelo en frameworks de agentes existentes sin adaptadores personalizados, apuntando el cliente a `http://localhost:8000/v1`.
- Investigación con modelos multilingües: la verificación del build incluye textos en inglés, griego y alemán, lo que resulta útil para probar robustez de agentes en idiomas distintos del inglés en entornos con máquina Apple de 64 GB o más.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub con el modelo bf16 y el adaptador servido por vLLM (pi 1.7.0, razonamiento alto, comparación pareada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2 % | 56,9 % | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2 % | 70,8 % | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7 % | 70,6 % | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38 % |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40 % |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33 % |

Harness Hub advierte de que los intervalos son amplios con estos volúmenes de tareas y que las ganancias de eficiencia son la parte más consistente de los resultados.

Proximidad de los builds alternativos a este build 4/8-bit, medida con KL sobre los 64 tokens más probados, en 12 textos (código, sesiones de shell, llamadas a herramientas y prosa en inglés, griego y alemán) de 256 tokens forzados por el profesorado:

| Build | Tamaño | Mac recomendado | Siguiente token igual al build 4/8-bit | KL frente a 4/8-bit |
|---|---|---|---|---|
| MLX-4-8bit (este build) | 19,5 GB + 0,64 GB | 64 GB o más | referencia | – |
| LayerFit-MLX-4bit | 16,5 GB + 0,64 GB | 32 GB o más | 99,2 % | 0,0013 |
| LayerFit-MLX-3bit | 14,1 GB + 0,64 GB | 32 GB | 98,5 % | 0,0055 |
| LayerFit-MLX-2.5bit | 10,8 GB + 0,64 GB | 24 GB | 97,4 % | 0,0200 |
| LayerFit-MLX-2bit | 9,5 GB + 0,64 GB | 24 GB | 97,0 % | 0,0298 |

## Requisitos de hardware

- Memoria unificada estimada: el repo ocupa 20,2 GB y el build se describe como 19,5 GB de pesos más 0,64 GB de borrador; el autor indica un Mac de 64 GB o más para este build.
- Alternativas más ligeras para menos memoria: LayerFit 4bit (16,5 GB, 32 GB o más), 3bit (14,1 GB, 32 GB), 2.5bit (10,8 GB, 24 GB) y 2bit (9,5 GB, 24 GB).
- Hardware: Apple Silicon exclusivamente, por el formato MLX; no hay datos publicados de VRAM para GPU NVIDIA.
- Prueba realizada: MacBook Pro M5 Max con 128 GB, 30 de noviembre de 2026, con inkling2-mlx v0.2.8.
- Despliegue: MLX-VLM 0.8.1 o superior desde PyPI (`mlx_vlm.server`), kernel opcionales `inkling2-mlx` v0.2.9 o superior, y compatibilidad declarada con LM Studio.
- Decodificación especulativa: añadir `--draft-model <repositorio> --draft-kind dflash --draft-block-size 4` al servidor.
- Latencia y throughput: no disponible (solo hay indicación cualitativa de que `inkling2-mlx` decodifica más rápido que MLX-VLM estándar).

## Comparativa con modelos similares

No hay información disponible sobre modelos comparables de la misma categoría en la información proporcionada. Dentro de la misma familia, la comparativa útil es la de builds:

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted-MLX-4-8bit | no disponible | no disponible | referencia (fusión exacta) | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit | no disponible | no disponible | 99,2 % de coincidencia en siguiente token; KL 0,0013 | Apache 2.0 | Hugging Face, MLX |
| Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit | no disponible | no disponible | 98,5 %; KL 0,0055 | Apache 2.0 | Hugging Face, MLX |
| Inkling 2 Mini (base) | no disponible | no disponible | Terminal-Bench 2.1 avg@3 44,2 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- El adaptador está entrenado y evaluado únicamente con la API `openai-completions`; el autor advierte de no usar la API Responses.
- El adaptador está entrenado para esfuerzo de razonamiento `high`; no se entrenó para `none`, por lo que debe mantenerse el valor por defecto.
- Los intervalos de confianza de los benchmarks son amplios (por ejemplo, ±14,5 en SWE-bench Pro) dado el número reducido de tareas; las ganancias principales y más fiables son las de eficiencia.
- Es un build exclusivo para Apple Silicon; no es ejecutable en GPU NVIDIA ni en vLLM.
- No hay información publicada sobre sesgos, riesgo de alucinación, lista de idiomas soportados ni longitud de contexto, por lo que no pueden acotarse en producción.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base subyacente no está confirmada en la información disponible y conviene verificarla antes de desplegar.
- Requiere 64 GB de memoria unificada para este build concreto; los builds LayerFit rebajan el requisito a 24–32 GB a costa de mayor divergencia (KL hasta 0,0298 en 2bit).
- Parte de la verificación (llamada a herramientas y codificación) se describe en la model card de forma parcialmente truncada; no se dispone del detalle completo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Modelo base y adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de kernels MLX: https://github.com/internet-projects/inkling2-mlx
- Agente pi: https://github.com/earendil-works/pi
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Build LayerFit 4bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build LayerFit 3bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build LayerFit 2.5bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build LayerFit 2bit: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
