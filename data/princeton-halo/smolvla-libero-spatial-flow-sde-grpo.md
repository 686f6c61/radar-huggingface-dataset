# princeton-halo/smolvla-libero-spatial-flow-sde-grpo

## Resumen

SmolVLA-Libero-Spatial-Flow-SDE-GRPO es un checkpoint de política robótica desarrollado por princeton-halo para la White Circle Halo Competition. Parte del modelo base HuggingFaceVLA/smolvla_libero y aplica un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el entorno simulado LIBERO-Spatial, combinado con un esquema de muestreo Flow-SDE. El resultado es una política vision-language-action (VLA) de aproximadamente 557 millones de parámetros que mantiene congelado el backbone vision-language en BF16 mientras entrena el experto de acciones en FP32.

El modelo resuelve el problema de control robótico de manipulación a partir de instrucciones en lenguaje natural e imágenes, en el contexto de las diez tareas de LIBERO-Spatial. Su relevancia es acotada: se trata de un artefacto de competición con escasa validación estadística (una ganancia neta de un episodio en las inicializaciones reservadas), cuatro descargas y sin likes, lo que lo sitúa como material de referencia para experimentación en RL aplicado a políticas VLA más que como modelo listo para producción.

La licencia Apache 2.0 permite uso comercial, pero la model card advierte explícitamente que los resultados cubren un conjunto pequeño de estados simulados en tareas familiares y que la mejora no está establecida de forma fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de SmolVLA, con backbone vision-language congelado y experto de acciones entrenable; muestreo Flow-SDE |
| Parametros totales | 557.624.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; backbone BF16, experto de acciones FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (config.json + model.safetensors) |

## Arquitectura y entrenamiento

El modelo es una política VLA de tipo SmolVLA: un backbone vision-language (tokenizer cargado desde HuggingFaceTB/SmolVLM2-500M-Instruct, revisión 4cde9d208e19519c36917aa170fffc7e381aa0ad) que permanece congelado en BF16, acoplado a un experto de acciones entrenado en FP32. La generación de acciones emplea un esquema Flow-SDE con programación `sqrt_tau`, escala 0.4 y 10 pasos de denoising, ejecutando 8 acciones por decisión sobre un horizonte de 220 pasos y sin feedback.

El ajuste se realizó con GRPO sobre recompensa binaria de éxito de tarea, ventajas relativas al grupo y log-probabilidades a nivel de transición. La ronda seleccionada utilizó 72 rollouts (8 por tarea en el estado inicial 5 de nueve tareas; la tarea del cajón superior se excluyó por un problema de reinicio del simulador). El experto de acciones se entrenó una época con tasa de aprendizaje constante de 5e-7, batch de 8, acumulación de gradiente sobre 32 batches, epsilon de recorte superior 0.28 y KL objetivo 0.15. El código de entrenamiento y evaluación procede de un fork de Halo en la revisión 276d106b420404e586656a0302cd817066ceca4e.

## Capacidades

- Control robótico de manipulación a partir de instrucciones en lenguaje natural e imágenes, en las diez tareas de LIBERO-Spatial.
- Generación de secuencias de acciones (action chunking) con 8 acciones ejecutadas por decisión.
- Muestreo estocástico de acciones mediante Flow-SDE, con semillas de muestreo controlables.
- Aprendizaje por refuerzo con recompensa binaria de éxito de tarea (GRPO).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en RL para políticas VLA: sirve como punto de partida reproducible para estudiar GRPO con recompensas binarias en entornos simulados de manipulación, dado que la model card documenta hiperparámetros, semillas y esquema de evaluación.
- Evaluación comparativa de esquemas de muestreo: permite contrastar Flow-SDE con `sqrt_tau` frente a otros schedulers sobre las mismas inicializaciones y semillas.
- Reproducción de experimentos de competición: el checkpoint y los registros de evaluación emparejados permiten replicar la comparación entre política inicial y ronda 1.
- Estudio de transferencia entre tareas: la evaluación en LIBERO-Object sin RL sobre Object (180/200 frente a 179/200 de la política inicial) permite analizar la generalización cruzada del ajuste.
- Base para ajuste fino en dominios robóticos propios: al mantener el backbone congelado y entrenar solo el experto de acciones, el coste de adaptación es reducido en comparación con un ajuste completo.
- Docencia y prototipado en robótica simulada: integrable mediante el loader de Halo en un checkout con el port de SmolVLA para robótica, útil para demostrar pipelines VLA+RL en entornos controlados.

## Benchmarks y rendimiento

Evaluación emparejada sobre LIBERO-Spatial (20 inicializaciones, 10 semillas de muestreo, un episodio cerrado por configuración):

| Suite | Politica inicial | Este checkpoint | Ganancias / perdidas |
|---|---:|---:|---:|
| LIBERO-Spatial | 132/200 | 141/200 | 21 / 12 |
| LIBERO-Object (sin RL sobre Object) | 179/200 | 180/200 | 9 / 8 |

Selección de checkpoint y confirmación:

| Estados iniciales por tarea | Politica inicial | Ronda 1 |
|---|---:|---:|
| 0 y 1 (selección de checkpoint) | 10/20 (50%) | 14/20 (70%) |
| 2, 3 y 4 (reserva, confirmación) | 22/30 (73,3%) | 23/30 (76,7%) |

La ronda 2 resolvió 13 de 20 episodios de selección y no avanzó a confirmación. En las inicializaciones reservadas el checkpoint seleccionado ganó tres éxitos y perdió dos; la ganancia neta de un episodio no permite establecer una mejora fiable según la propia model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 557,6 millones de parámetros y pesos en BF16/FP32, el repositorio ocupa 1,3 GB, por lo que la inferencia en precisión nativa requiere del orden de 2 a 3 GB de memoria, incluyendo overhead del runtime.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 8 GB de VRAM debería alojar el modelo en precisión nativa.
- GPU de consumo: cabe previsiblemente en RTX 3060, 4060, 4070, 4080 y 4090, así como en A100 y H100 para despliegues por lotes; no hay mediciones publicadas.
- Opciones de despliegue: el autor documenta exclusivamente la carga mediante Halo (`load_smolvla_checkpoint` y `load_smolvla_tokenizer`) desde un directorio local descargado con `snapshot_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuración de evaluación usa 10 pasos de denoising y 8 acciones por decisión, lo que condiciona el coste por paso de control, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| princeton-halo/smolvla-libero-spatial-flow-sde-grpo | 557,6 M | no disponible | 141/200 en LIBERO-Spatial (10 semillas) | Apache 2.0 | Hugging Face, 4 descargas |
| HuggingFaceVLA/smolvla_libero (modelo base) | no disponible en la informacion | no disponible | 132/200 en LIBERO-Spatial (10 semillas) | no disponible en la informacion | Hugging Face |
| Otras políticas VLA para LIBERO | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único contraste documentado es frente a la política inicial de la que deriva.

## Limitaciones y advertencias

- Validación estadística insuficiente: la mejora en las inicializaciones reservadas es de un episodio neto, y la propia model card indica que no permite establecer una mejora fiable.
- Ámbito restringido: los resultados cubren un conjunto pequeño de estados simulados en tareas familiares de LIBERO-Spatial; no hay evidencia de transferencia a robots reales.
- La tarea del cajón superior se excluyó del entrenamiento por un problema de reinicio del simulador, por lo que su comportamiento no está validado.
- La semilla 11 se usó tanto para seleccionar el checkpoint como para la evaluación emparejada, de modo que las diez semillas miden ruido de muestreo y no escenas nuevas.
- Dependencia de un fork específico de Halo (revisión 276d106b420404e586656a0302cd817066ceca4e) y de nombres de parámetros propios; el checkpoint omite el estado del optimizador y no es cargable con un transformers estándar sin el port de robótica.
- El tokenizer se carga por separado desde una revisión fija de SmolVLM2-500M-Instruct, lo que introduce una dependencia externa adicional.
- No se documentan sesgos, comportamiento multilingüe ni robustez ante instrucciones fuera de distribución.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación fuera del simulador desaconseja su despliegue en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/princeton-halo/smolvla-libero-spatial-flow-sde-grpo
- Modelo base: https://huggingface.co/HuggingFaceVLA/smolvla_libero/tree/6721902bc4d61e50a3bfdb11dfb4cb626f05d102
- Tokenizer (SmolVLM2-500M-Instruct): https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Instruct
- Repositorio Halo: https://github.com/whitecircle/halo
- No se han encontrado en la información proporcionada enlaces a papers, blogs o demos adicionales.
