# ovi-distill/gemma3-local-model-copies

## Resumen

`ovi-distill/gemma3-local-model-copies` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje (destilación densa OVI frente a GKD y otras líneas base). No se trata de un modelo nuevo entrenado para uso general, sino de una colección de carpetas con los pesos que los experimentos utilizaron como estudiantes o profesores. El autor los publica para permitir la reevaluación de los experimentos y advierte explícitamente de que no están ajustados para ningún uso práctico.

El repositorio contiene copias de modelos de la familia Gemma 3 en distintas variantes de tamaño (1B, 4B y 12B), algunas reempaquetadas a partir de los pesos de un modelo multimodal reducidos a texto y con una plantilla de chat fija, y otras que son fine-tunes supervisados (SFT) producidos dentro del propio proyecto con distintas tasas de aprendizaje y épocas. También incluye carpetas terminadas en `-smoke`, que son pruebas cortas de pipeline sin valor como modelos finales.

Por su naturaleza, la ficha debe leerse como documentación de un artefacto de investigación y no como la de un modelo listo para producción: el repositorio pesa 68,7 GB, no tiene descargas ni likes, y la model card no ofrece especificaciones de entrenamiento, benchmarks ni datos de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 3 (según los modelos base referenciados); detalles concretos no disponibles en la información proporcionada |
| Parametros totales | Variantes de 1B, 4B y 12B (según los nombres de carpeta); no se detalla el número exacto por variante |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Los modelos del repositorio son transformadores decoder-only de la familia Gemma 3, en tamaños de 1B, 4B y 12B. El proyecto reempaqueta algunos modelos upstream: en concreto, extrae los pesos solo de texto de un modelo multimodal y fija una plantilla de chat, según indica la model card. Además, incluye fine-tunes supervisados propios sobre la variante de 1B con distintas tasas de aprendizaje (1e-4, 1e-5, 3e-5) y números de épocas (3 y 6), lo que sugiere un barrido de hiperparámetros para los experimentos de destilación.

El eje del proyecto es la destilación on-policy: se compara un método denso denominado OVI contra GKD (Generalized Knowledge Distillation) y otras líneas base. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Las carpetas `-smoke` corresponden a pruebas cortas del pipeline y no a modelos entrenados de forma completa. La procedencia exacta de cada carpeta se remite al archivo `DECISIONS.md` del proyecto, que no se incluye en la información disponible.

## Capacidades

- Generación de texto y conversación: las variantes `-it-text` y `-chat` derivan de modelos Gemma 3 con plantilla de chat, por lo que pueden mantener diálogos multi-turno.
- Razonamiento y conocimiento general: heredado de los modelos base Gemma 3, aunque sin evaluación publicada en este repositorio.
- Fine-tuning supervisado: las carpetas `-sft` son el resultado de ajuste supervisado dentro del proyecto, útiles como referencia para reproducir experimentos.
- Destilación: el repositorio está pensado como material para reevaluar experimentos de destilación on-policy (OVI frente a GKD).
- Tool calling y function calling: no documentado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no documentadas.
- Modo thinking, visión o audio: no documentados; los pesos publicados son solo de texto.

## Casos de uso

- Reproducción de experimentos de destilación: usar las carpetas `-sft` y `-chat` como estudiantes o profesores para replicar las comparaciones entre OVI y GKD descritas en el proyecto.
- Auditoría de metodología: comparar los distintos barridos de tasa de aprendizaje y épocas (`lr1e-4-e3`, `lr1e-5-e3`, `lr3e-5-e3`, `lr3e-5-e6`) para estudiar la sensibilidad del SFT a estos hiperparámetros.
- Investigación sobre destilación on-policy: emplear los pesos como punto de partida en estudios académicos que analicen la transferencia de conocimiento entre modelos de distintos tamaños (1B, 4B, 12B).
- Validación de pipelines: las carpetas `-smoke` permiten probar infraestructura de entrenamiento e inferencia con modelos pequeños antes de lanzar ejecuciones completas.
- Estudio de reempaquetado de modelos multimodales a texto: las variantes `-text` sirven para analizar el efecto de eliminar las torres de visión y fijar una plantilla de chat concreta.
- Docencia y formación: como ejemplo práctico de artefacto de investigación reproducible en cursos sobre ajuste fino y destilación, siempre con la advertencia de que no están optimizados para uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa, un modelo de 1B en fp16 requiere aproximadamente 2 GB de pesos, uno de 4B unos 8 GB y uno de 12B unos 24 GB, a lo que hay que sumar la memoria del contexto y del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamaño, las variantes de 1B y 4B podrían ejecutarse en GPUs de consumo con suficiente VRAM; la de 12B requeriría GPUs de datacenter o consumer de gama alta con cuantización.
- Cabe en GPU de consumo: probable para 1B y 4B en fp16; para 12B haría falta cuantización o GPUs con 24 GB o más.
- Opciones de despliegue: al estar en formato transformers/safetensors, es compatible con vLLM, TGI y transformers; llama.cpp u Ollama requerirían conversión a GGUF, no documentada en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ovi-distill/gemma3-local-model-copies | 1B, 4B, 12B (copias) | No disponible | Gemma | Hugging Face, 0 descargas |
| Gemma 3 (upstream, Google) | 1B, 4B, 12B, 27B | No disponible en esta ficha | Gemma | Hugging Face, ampliamente utilizado |
| Otros artefactos de destilación (GKD, MiniLLM) | Variable | Variable | Variable | Repositorios de investigación |

La comparación directa con alternativas no es posible con rigor: este repositorio no publica métricas y su propósito es la reproducibilidad de experimentos, no la competición en benchmarks. Frente a los modelos Gemma 3 originales, la diferencia principal es que aquí se incluyen fine-tunes propios y copias reempaquetadas, sin garantías de calidad.

## Limitaciones y advertencias

- El autor indica explícitamente que los artefactos no están ajustados para ningún uso; no deben desplegarse en producción.
- Las carpetas `-smoke` son pruebas cortas de pipeline y no modelos entrenados completos.
- No hay datos publicados de benchmarks, evaluación de sesgos ni tasas de alucinación.
- La licencia Gemma impone los Gemma Terms of Use y la Gemma Prohibited Use Policy; el uso comercial está sujeto a dichos términos y no se detalla aquí su compatibilidad.
- El repositorio pesa 68,7 GB, lo que implica costes de almacenamiento y descarga considerables.
- No se documentan idiomas soportados, longitud de contexto ni procesos de alineación (RLHF/DPO).
- La procedencia exacta de cada carpeta se remite a `DECISIONS.md`, no incluido en la información disponible; sin él, la trazabilidad de los pesos es limitada.
- Algunas variantes son pesos solo de texto extraídos de un modelo multimodal, por lo que han perdido las capacidades de visión del original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/gemma3-local-model-copies
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
