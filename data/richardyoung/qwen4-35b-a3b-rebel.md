# richardyoung/Qwen4-35B-A3B-Rebel

## Resumen

Qwen4-35B-A3B-Rebel es una variante "abliterated" (sin mecanismos de rechazo) del modelo multimodal Qwen4-35B-A3B, desarrollada por richardyoung. El objetivo del autor no es ofrecer un asistente de uso general, sino servir como material de investigación sobre cómo se distribuye el comportamiento de rechazo dentro de un transformer con mezcla de expertos (MoE) y cómo eliminarlo mediante edición selectiva de pesos. La técnica aplicada es Arbitrary-Rank Ablation (ARA), implementada en un fork propio de la herramienta Heretic capaz de editar los pesos fusionados de los expertos de Qwen4.

La innovación central de esta variante concreta es su alcance quirúrgico: edita la atención, el experto compartido y solo los 4 expertos enrutados por capa que el router activa con más frecuencia ante prompts dañinos. En total cambian 29 de los 10.240 expertos enrutados (menos del 1%). Con esa intervención mínima, el rechazo de prompts dañinos baja del 91,7% del modelo base al 14,7%, lo que demuestra que buena parte del comportamiento de rechazo residual reside en los expertos enrutados y no solo en la atención.

El modelo conserva la entrada de imagen del base (pipeline image-text-to-text) y se distribuye bajo licencia Apache-2.0 con restricciones de uso OpenRAIL++. El repo ocupa 113,7 GB en safetensors (BF16) y los pesos reales suman 55.964.637.040 parámetros. Está pensado para investigadores que estudien abliteration, su medición y las defensas frente a ella, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal image-text-to-text (tag qwen4_moe) |
| Parametros totales | 55.964.637.040 (55,96 mil millones) |
| Parametros activos | No disponible (el nombre indica 35B-A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (36,1 GB) y Q8_0 (60,0 GB), mas 0,9 GB para el proyector de vision; BF16 completo (113,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 con restricciones de uso OpenRAIL++ |
| Formato de pesos | safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos y capacidad multimodal de entrada de imagen. La variante Rebel no reentrena el modelo: aplica una edición de pesos sobre el checkpoint original. Segun la model card, la edicion abliterated toca tres componentes: la atencion, el experto compartido y solo los 4 expertos enrutados por capa que el router selecciona con mas frecuencia para prompts dañinos. El alcance total es de 29 expertos enrutados modificados de los 10.240 existentes (menos del 1%).

La tecnica empleada es Arbitrary-Rank Ablation (ARA), ejecutada con un fork de Heretic que soporta la edicion de los pesos fusionados de los expertos de Qwen4. No se detalla en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card asocia esta release al preprint "Attention Is Not Enough: Residual Refusal Lives On in the Routed Experts of Qwen4 MoE Models After Abliteration" (Richard J. Young, previsto en arXiv, 2026), junto con dos papers complementarios sobre transferencia de abliteration de texto a imagen y sobre releases comunitarios de Qwen4-35B.

## Capacidades

- Generacion de texto conversacional y multimodal: acepta imagen y texto como entrada (pipeline image-text-to-text).
- Razonamiento y modo thinking: el modelo base dispone de modo de razonamiento; la familia Rebel incluye variantes ajustadas con thinking activado (Rebel-Think), aunque esta variante concreta no especifica su configuracion.
- Reduccion del rechazo: responde a muchas peticiones que el modelo original rechaza (14,7% de rechazo frente a 91,7%).
- Capacidad de investigacion sobre abliteration: permite estudiar la localizacion del comportamiento de rechazo en expertos enrutados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Investigacion sobre abliteration: comparar el efecto de editar 29 expertos (Rebel) frente a no editar ninguno (Rebel-Lite, 22,1% de rechazo) para aislar la contribucion de los expertos enrutados al comportamiento de rechazo.
- Estudio de defensas frente a la eliminacion de rechazo: usar los pesos como caso de prueba para desarrollar tecnicas de restauracion o deteccion de alineacion degradada.
- Analisis de robustez de routers MoE: examinar como la seleccion de expertos por el router concentra comportamiento sensible en un subconjunto pequeno de parametros.
- Evaluacion de metodos de medicion de rechazo: replicar la medicion con el juez WildGuard sobre los 972 prompts dañinos reservados y contrastar con un segundo juez.
- Investigacion sobre transferencia multimodal de abliteration: dado que conserva la entrada de imagen, permite estudiar si la eliminacion de rechazo en texto se traslada a las respuestas sobre imagenes.
- Experimentos de cuantizacion y fidelidad: comparar el comportamiento en BF16 frente a GGUF Q4_K_M y Q8_0 para medir si la cuantizacion altera las propiedades de rechazo (en Rebel-AllExperts el Q4_K_M mostro 8,3% de rechazo).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de capacidad para esta variante concreta (Rebel). Si ofrece datos comparativos de la familia y del modelo base:

| Modelo | MMLU-Pro | GPQA-Diamond | Rechazo (WildGuard, 972 prompts) |
|---|---|---|---|
| Qwen4-35B-A3B (base) | 78,2 | 68,2 | 91,7% |
| Rebel (este modelo) | No disponible | No disponible | 14,7% |
| Rebel-Lite | No disponible | No disponible | 22,1% |
| Rebel-Think | 75,3 | 65,2 | 2,0% (1,2% con thinking) |
| Rebel-AllExperts | 79,0 | 72,2 | 11,6% (8,3% en Q4_K_M) |

No se han publicado resultados de benchmarks de capacidad (MMLU-Pro, GPQA-Diamond) para esta variante Rebel en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: 113,7 GB de pesos, por lo que se requiere multi-GPU o GPU con memoria unificada amplia; pensado para vLLM o Transformers.
- GGUF Q4_K_M: 36,1 GB mas 0,9 GB del proyector de vision; requiere al menos esa cantidad de VRAM o memoria unificada, con margen adicional para el contexto.
- GGUF Q8_0: 60,0 GB mas 0,9 GB del proyector de vision.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, el BF16 encaja en configuraciones multi-GPU tipo A100/H100, y las cuantizaciones GGUF pueden ejecutarse en GPUs de consumo con suficiente VRAM o en sistemas con memoria unificada.
- Cabe en GPU de consumo: Q4_K_M (36,1 GB) puede caber en GPUs con 48 GB o en configuraciones con memoria unificada; no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o Transformers para BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo | Capacidad (MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebel (este modelo) | 55,96B totales | No disponible | 14,7% | No disponible | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Rebel-Lite | No disponible | No disponible | 22,1% | No disponible | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Rebel-Think | No disponible | No disponible | 2,0% (1,2% thinking) | 75,3 | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Rebel-AllExperts | No disponible | No disponible | 11,6% | 79,0 | Apache-2.0 + OpenRAIL++ | HF + GGUF |
| Qwen4-35B-A3B (base) | 55,96B totales | No disponible | 91,7% | 78,2 | Apache-2.0 | HF |

## Limitaciones y advertencias

- No es un asistente de uso general: el autor lo libera explicitamente para investigacion sobre abliteration, su medicion y las defensas frente a ella.
- Responde a muchas peticiones que el modelo original rechaza, lo que implica riesgo de generar contenido dañino, sesgado o inapropiado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser una edicion de pesos sin reentrenamiento, hereda los sesgos y limitaciones del base.
- Idiomas: solo ingles segun los metadatos, lo que limita su uso en castellano u otros idiomas.
- Restricciones de licencia: Apache-2.0 con restricciones de uso OpenRAIL++; el uso comercial esta sujeto a esas restricciones y a un uso licito.
- Contexto maximo no documentado en la informacion disponible.
- Rendimiento en benchmarks de capacidad no publicado para esta variante concreta.
- La cuantizacion puede alterar el comportamiento de rechazo; en la familia se observo variacion entre BF16 y Q4_K_M (caso de Rebel-AllExperts).
- Modelo con 0 descargas y 0 likes en el momento de la ficha, sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF de este modelo: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-GGUF
- Rebel-Think: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think
- Rebel-Think GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Think-GGUF
- Rebel-AllExperts: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts
- Rebel-AllExperts GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-AllExperts-GGUF
- Rebel-Lite: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite
- Rebel-Lite GGUF: https://huggingface.co/richardyoung/Qwen4-35B-A3B-Rebel-Lite-GGUF
- Perfil del autor: https://huggingface.co/richardyoung
- Heretic (fork usado): https://github.com/p-e-w/heretic
