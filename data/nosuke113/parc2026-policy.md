# nosuke113/parc2026-policy

## Resumen

parc2026-policy es un adaptador LoRA de bajo rango (rank 16, alpha 32) sobre el modelo de visión-lenguaje-acción pi0.5, desarrollado por Physical Intelligence. El modelo base combina un backbone PaliGemma-2B con un "Action Expert" de aproximadamente 300 millones de parámetros, y está diseñado para el control robótico de extremo a extremo a partir de instrucciones en lenguaje natural e imágenes de cámara. El autor del repositorio, nosuke113, lo ha afinado sobre una versión deduplicada del conjunto de datos LIBERO-plus, orientado a tareas de manipulación con perturbaciones visuales y de posición.

La relevancia de esta ficha radica en que se trata de un artefacto de investigación con evaluación cerrada y trazable: 900 rollouts sobre 180 tareas totalmente retenidas, con partición a nivel de trayectoria para evitar fuga de datos. El adaptador modifica únicamente el Action Expert y las capas de proyección, manteniendo congelado el backbone PaliGemma-2B, lo que reduce el coste de entrenamiento y permite reutilizar el checkpoint base de LeRobot.

El repositorio ocupa 1094 GB, un tamaño desproporcionado para un adaptador LoRA que sugiere la inclusión de checkpoints intermedios, curvas de pérdida, vídeos de evaluación y posiblemente los pesos completos del modelo base. No se dispone de información sobre idiomas soportados ni sobre el número de parámetros efectivos del adaptador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) con backbone PaliGemma-2B y Action Expert de ~300M; flow-matching para generación de acciones |
| Parámetros totales | ~2.3B (PaliGemma-2B + Action Expert 300M); el adaptador LoRA añade un subconjunto no especificado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (entrenamiento e inferencia en bfloat16 mixto) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5: un backbone de visión-lenguaje PaliGemma-2B que procesa imágenes de cámara e instrucciones textuales, acoplado a un Action Expert de aproximadamente 300 millones de parámetros que genera trayectorias de acción mediante flow-matching. El adaptador LoRA (rank 16, alpha 32) se aplica exclusivamente al Action Expert y a las capas de proyección, dejando intacto el backbone. La inferencia emplea control de horizonte recursivo (RTC) con un tamaño de chunk de acción de 5.

El entrenamiento se realizó sobre nosuke113/libero-plus-deduplicated, una versión deduplicada de lerobot/libero_plus con 8.395 episodios y 1.681 trayectorias. La partición train/val se hizo a nivel de trayectoria mediante hash SHA-1 sobre la secuencia completa de acciones, agrupando episodios con trayectorias físicas idénticas y asignándolos íntegramente a train o val (1.376 trayectorias / 6.873 episodios en train; 154 trayectorias / 767 episodios en val; solapamiento cero). Se entrenaron 35.000 pasos con AdamW (lr=1e-4, batch_size=8, scheduler coseno), partiendo del checkpoint lerobot/pi05_libero_base en el commit a217bfd. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de extremo a extremo a partir de instrucciones en lenguaje natural e imágenes de cámara.
- Generación de acciones de 6 grados de libertad mediante flow-matching con chunk de acción de 5 y control de horizonte recursivo.
- Robustez parcial frente a perturbaciones de punto de vista (órbita de cámara, zoom, inclinación de mirada).
- Robustez parcial frente a corrupciones de imagen (ruido gaussiano, desenfoque de movimiento, niebla, distorsión de cristal).
- Robustez parcial frente a desplazamientos de posición inicial de objetos de varios centímetros.
- Compatibilidad directa con la librería lerobot mediante `make_policy`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni multimodalidad más allá de visión y acción.

## Casos de uso

- Investigación en manipulación robótica con perturbaciones controladas: el modelo sirve como referencia para medir la degradación de éxito bajo ejes de vista, ruido y posición, gracias a los 900 rollouts publicados con intervalos de confianza de Wilson al 95%.
- Evaluación de técnicas de aumento de datos: la partición a nivel de trayectoria permite comprobar si un pipeline de data augmentation mejora la generalización a demostraciones físicas no vistas, en lugar de memorizar texturas o iluminación.
- Benchmarking de adaptadores LoRA en VLA: al modificar solo el Action Expert y las proyecciones, es un punto de partida para comparar ranks, alphas y estrategias de congelación sobre el mismo backbone PaliGemma-2B.
- Prototipado de políticas de manipulación en simulación LIBERO-plus: integrable con lerobot para reproducir las 180 tareas retenidas y comparar contra el checkpoint base pi05_libero_base.
- Estudio de estabilidad de control: la métrica de jerk de acción (0,0221 de media por paso en 6-DoF) permite analizar la suavidad de las trayectorias generadas y su relación con la tasa de colisión (32% global).
- Docencia y divulgación en robótica basada en aprendizaje: el repositorio incluye vídeos comparativos de las condiciones base, vista, ruido y posición, útiles para ilustrar el impacto de la distribución de entrenamiento.
- Análisis de fallos en entornos con objetos desplazados: con una tasa de éxito del 26% en la categoría "Moved" y un 52,67% de colisión, es un caso de estudio para diagnosticar por qué el modelo falla al generalizar a posiciones no vistas.

## Benchmarks y rendimiento

Evaluación sobre 180 tareas totalmente retenidas, n=5 semillas, 900 rollouts, control en bucle cerrado con máximo 600 pasos por episodio, precisión mixta bfloat16 en NVIDIA L4, RTC con chunk de acción 5, checkpoint a 35.000 pasos.

| Métrica | Valor | Nota |
|---|---|---|
| Episodios totales | 900 | 180 tareas x 5 semillas |
| Tasa de éxito global | 46,00% (414/900) | IC 95% Wilson: [42,7%, 49,3%] |
| Tasa de colisión | 32,00% (288/900) | Desplazamiento de 1 mm / colisión de eslabón |
| Pasos medios | 362,9 | Máximo 600 pasos |
| Jerk de acción | 0,0221 | Delta 6-DoF medio paso a paso |

| Categoría | N | Tasa de éxito | Tasa de colisión | Pasos medios |
|---|---|---|---|---|
| Base | 150 | 78,67% (118/150) | 15,33% | 247,9 |
| View | 300 | 55,00% (165/300) | 32,67% | 286,6 |
| Noise | 300 | 30,67% (92/300) | 29,33% | 441,0 |
| Moved | 150 | 26,00% (39/150) | 52,67% | 474,2 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el backbone PaliGemma-2B en bfloat16 requiere del orden de 4-5 GB solo para pesos, más overhead de activaciones y del Action Expert.
- GPU empleada en la evaluación: NVIDIA L4 con precisión mixta bfloat16.
- GPU recomendadas: no disponible en la documentación; por tamaño del backbone, cabría en GPUs de consumo con 12-16 GB de VRAM, aunque no se confirma.
- Opciones de despliegue: librería lerobot mediante `make_policy(repo_id=...)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan pasos medios por episodio (362,9) y máximo de 600 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parc2026-policy (este) | ~2,3B (LoRA sobre pi0.5) | no disponible | 46,00% éxito global en LIBERO-plus (900 rollouts) | gemma | Hugging Face, lerobot |
| lerobot/pi05_libero_base | ~2,3B | no disponible | no disponible en esta ficha | no disponible | Hugging Face, lerobot |
| pi0.5 (Physical Intelligence) | ~2,3B | no disponible | no disponible en esta ficha | no disponible | Referencia en physicalintelligence.company |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación numérica de rendimiento no está disponible.

## Limitaciones y advertencias

- Tasa de éxito global moderada (46,00%) con intervalo de confianza amplio [42,7%, 49,3%]; no es adecuado para producción sin validación adicional.
- Degradación severa bajo perturbaciones: 30,67% en ruido y 26,00% en objetos desplazados, frente a 78,67% en condiciones base.
- Tasa de colisión elevada en la categoría "Moved" (52,67%), lo que implica riesgo físico en entornos reales.
- Entrenado exclusivamente sobre LIBERO-plus en simulación; no hay evidencia de transferencia a robots físicos.
- Partición de validación a nivel de trayectoria, pero el conjunto de evaluación es sintético y puede no reflejar la distribución del mundo real.
- Licencia Gemma: sujeta a los Gemma Terms of Use, con posibles restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue.
- Tamaño del repositorio de 1094 GB, lo que dificulta su descarga y almacenamiento; no se especifica qué componentes adicionales contiene.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- No se documentan mecanismos de mitigación de alucinación en el espacio de acciones; el riesgo se manifiesta como fallos de manipulación y colisiones.
- El adaptador modifica solo el Action Expert y las proyecciones, por lo que las limitaciones del backbone PaliGemma-2B subyacente se heredan sin cambios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nosuke113/parc2026-policy
- Repositorio del adaptador referenciado en la model card: https://huggingface.co/nosuke113/pi0.5-libero-plus-lora
- Modelo base: https://huggingface.co/lerobot/pi05_libero_base
- Commit del modelo base: https://huggingface.co/lerobot/pi05_libero_base/commit/a217bfd3b14673cf2ce597e69997ab21866438dd
- Dataset de entrenamiento deduplicado: https://huggingface.co/datasets/nosuke113/libero-plus-deduplicated
- Dataset original LIBERO-plus: https://huggingface.co/datasets/lerobot/libero_plus
- Dataset de evaluación: https://huggingface.co/datasets/nosuke113/libero-plus-evaluation
- Página de investigación de pi0.5: https://www.physicalintelligence.company/research/pi05
- Librería lerobot: https://github.com/huggingface/lerobot
- Vídeo de robustez: https://huggingface.co/nosuke113/pi0.5-libero-plus-lora/resolve/main/videos/grid_0.mp4
