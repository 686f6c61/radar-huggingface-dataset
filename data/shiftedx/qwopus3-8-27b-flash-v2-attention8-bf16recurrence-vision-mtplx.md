# Shiftedx/qwopus3.8-27b-flash-v2-attention8-bf16recurrence-vision-mtplx

## Resumen

Qwopus3.8-27B-Flash-V2 · attention8-bf16recurrence es una cuantización experimental del modelo Jackrong/Qwopus3.8-27B-Flash-V2, publicada por el usuario Shiftedx. Se distribuye en formato MLX (Apple Silicon) con una mezcla de precisiones: 234 módulos sensibles en 8 bits con grupo de 64, 168 módulos en 4 bits con grupo de 32 y 96 proyecciones de entrada recurrentes conservadas en BF16. El resultado ocupa 22,186 GiB y mantiene en BF16 tanto la torre de visión (333 tensores) como una cabeza MTP nativa de 15 tensores.

El modelo base pertenece a la familia Qwen3.5 (tag `qwen3_5`) y es multimodal de tipo image-text-to-text, con 27.356.728.560 parámetros totales según los safetensors del repositorio. La aportación de esta ficha no es un modelo nuevo, sino un perfil de cuantización orientado a preservar calidad en módulos críticos y a habilitar decodificación especulativa mediante la cabeza MTP (multi-token prediction) nativa.

Es relevante ahora porque demuestra una vía práctica para ejecutar un modelo de ~27B con visión en hardware de consumo Apple (M4 Max de 64 GiB), alcanzando 47,91 tok/s con profundidad MTP 3 frente a 17,97 tok/s en modo autorregresivo. No obstante, el propio autor califica el resultado como experimental y reconoce que la paridad completa con el padre BF16 y el contexto máximo aún no están validados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (backend `qwen3_next`), con proyecciones recurrentes y cabeza MTP; multimodal con torre de visión |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (probado con éxito a 4.096 y 16.384 tokens de entrada; máximo sin calificar) |
| Tipos de cuantizacion | Mixta afín: 234 módulos a 8 bits/grupo 64, 168 módulos a 4 bits/grupo 32, 96 proyecciones recurrentes de entrada en BF16; visión y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 22,186 GiB; repositorio de 23,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Qwen3.5 con atención y componentes recurrentes, según se deduce del backend `qwen3_next` empleado en la inferencia y de la presencia de 96 proyecciones recurrentes de entrada. Incorpora una torre de visión que lo habilita para tareas image-text-to-text y una cabeza MTP nativa de 15 tensores que permite decodificación especulativa multi-token. Esta ficha es una cuantización del padre, no un reentrenamiento: no se aportan datos sobre el corpus de entrenamiento original, número de tokens, composición del dataset ni si hubo RLHF o DPO.

La innovación técnica de esta release es la estrategia de cuantización selectiva: se mantienen en 8 bits los 234 módulos considerados sensibles, se comprimen a 4 bits los 168 módulos menos críticos y se conservan en BF16 las proyecciones recurrentes, la visión y la cabeza MTP. El objetivo es minimizar la degradación de calidad manteniendo un tamaño manejable en memoria unificada. El autor documenta pruebas locales con MTPLX 2.11.2, MLX 0.32.2 y MLX-LM 0.31.3, y advierte que el padre BF16 intacto también falló en un prompt controlado de MLX-LM, lo que sugiere que parte de los fallos observados podrían heredarse del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo thinking configurable (`enable_thinking`) y niveles de esfuerzo (`reasoning_effort`, incluyendo `xhigh`).
- Generación de código, con soporte para razonamiento extendido en tareas de programación.
- Comprensión de imágenes y respuestas image-text-to-text (4/4 respuestas correctas en la prueba local de visión).
- Tool calling y function calling nativos (6/6 en tareas de herramientas nativas).
- Tareas de agente y razonamiento multi-paso (1/2 en la prueba local de agente).
- Decodificación especulativa mediante cabeza MTP nativa, con profundidades 1 a 3.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con `enable_thinking=true` y `reasoning_effort="xhigh"` el modelo aborda tareas de programación con razonamiento extendido; encaja en flujos de desarrollo en Mac Studio o MacBook Pro con 64 GiB de memoria unificada.
- Análisis de capturas y diagramas: la torre de visión en BF16 permite enviar imágenes junto a preguntas técnicas, por ejemplo para interpretar diagramas de arquitectura o errores en pantalla.
- Automatización de agentes con herramientas: el soporte nativo de tool calling (6/6 en pruebas) lo hace apto para orquestar llamadas a APIs en pipelines internos.
- Prototipado de inferencia especulativa: sirve como banco de pruebas para medir ganancias de MTP (17,97 tok/s en AR frente a 47,91 tok/s a profundidad 3) antes de invertir en infraestructura mayor.
- Procesamiento de documentos largos: las pruebas a 16.384 tokens de entrada confirman que puede manejar contextos medios para resumen o extracción, aunque el máximo no está calificado.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran medir el impacto de la cuantización mixta 8/4 bits frente al padre BF16 en tareas controladas.
- Chat conversacional con contexto visual en entornos sin GPU dedicada: al ejecutarse en MLX, evita depender de CUDA y facilita despliegues en estaciones de trabajo Apple.

## Benchmarks y rendimiento

El autor publica pruebas locales, no benchmarks estándar de la comunidad:

| Prueba local | Resultado |
|---|---|
| Calidad estricta, thinking off | 2/10 |
| Coding, razonamiento xhigh, temperatura 0,3 | 0/4 (tres fallos de indentación, un fallo de aserción) |
| Tool calls nativos / tareas de agente | 6/6 · 1/2 |
| Visión, respuesta correcta / formato estricto | 4/4 · 1/4 |
| Sondas de contexto de longitud exacta, thinking off | 2/2 a 4.096 y 16.384 tokens de entrada |

Rendimiento en M4 Max (64 GiB): 17,97 tok/s de mediana en modo autorregresivo y 47,91 tok/s con MTP a profundidad 3. Las profundidades 1 a 3 coincidieron con el texto autorregresivo en nueve respuestas deterministas (tres prompts por tres repeticiones).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 22,186 GiB de pesos, más overhead de contexto y activaciones; se recomienda un mínimo de 32 GiB de memoria unificada y 64 GiB para trabajar con comodidad.
- GPU recomendadas: Apple Silicon con memoria unificada amplia (M4 Max de 64 GiB es el hardware validado por el autor). No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada suficiente; no está pensado para GPUs NVIDIA de consumo.
- Opciones de despliegue: MTPLX 2.11.2 (`mtplx serve`, `mtplx inspect`), MLX 0.32.2 y MLX-LM 0.31.3. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,97 tok/s en autorregresivo y 47,91 tok/s con MTP profundidad 3 en M4 Max de 64 GiB (medianas end-to-end).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Esta ficha (Qwopus3.8-27B-Flash-V2 attention8-bf16recurrence) | 27,36B | no disponible | MLX safetensors mixto 8/4 bits + BF16 | Apache 2.0 | Cuantización experimental con visión y MTP nativa; 75 descargas |
| Jackrong/Qwopus3.8-27B-Flash-V2 (padre) | 27,36B | no disponible | BF16 | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |
| Qwen3.5 (familia base) | no disponible | no disponible | no disponible | no disponible | Familia de origen según tag `qwen3_5`; datos no confirmados en la información |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental por el propio autor; no se garantiza paridad completa con el padre BF16.
- Calidad estricta baja en pruebas locales: 2/10 con thinking desactivado y 0/4 en coding con razonamiento xhigh (tres fallos de indentación y uno de aserción).
- El formato estricto de salida en visión falla con frecuencia (1/4), aunque el contenido sea correcto (4/4).
- Tareas de agente limitadas en las pruebas (1/2); no apto para producción crítica sin validación adicional.
- El contexto máximo no está calificado; solo se validaron 4.096 y 16.384 tokens de entrada.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo de terceros conviene revisar también las condiciones del modelo base.
- Dependencia de un stack específico (MLX/MTPLX) y de hardware Apple Silicon; no hay soporte documentado para CUDA ni para motores de inferencia convencionales.
- Repositorio con muy poca tracción (75 descargas, 0 likes), lo que reduce la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Shiftedx/qwopus3.8-27b-flash-v2-attention8-bf16recurrence-vision-mtplx
- Pesos en la revisión `c970d20`: https://huggingface.co/Shiftedx/qwopus3.8-27b-flash-v2-attention8-bf16recurrence-vision-mtplx/tree/c970d20cbc2e3fcb4195e87a3f1e614be434ff21
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2
- Fuente BF16 del publicador: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash-V2/tree/13f92e09a46fa364f8de1edb85684d57bda01126
