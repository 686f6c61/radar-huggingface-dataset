# simaai/ACT-SO101-PickPlace

## Resumen

ACT-SO101-PickPlace es una política de robótica basada en la arquitectura ACT (Action Chunking Transformer) entrenada para ejecutar una tarea concreta de pick-and-place: colocar una goma de borrar gris en una cesta blanca con un brazo robótico SO-101. Lo desarrolla simaai y se publica junto con un bundle compilado específicamente para el SiMa.ai Modalix DevKit, lo que lo convierte en un artefacto de despliegue de extremo a extremo más que en un modelo de propósito general.

El modelo no es un LLM ni un modelo multimodal conversacional: es una política de imitación que recibe observaciones visuales (dos cámaras USB) y estado de las articulaciones, y emite 100 acciones sobre 6 articulaciones en BF16. El checkpoint de origen se entrenó hasta el paso 100.000 sobre 769 demostraciones del dataset SO-101 Grey Eraser Pick-and-Place.

Su relevancia es práctica: demuestra el flujo completo de entrenamiento en LeRobot, compilación con Model Compiler 3.0.0.2 y Palette SDK 3.0.0.2, y despliegue en hardware edge de SiMa.ai con latencias medidas de 13,4 ms en p50. Es útil para quienes trabajan en robótica de manipulación de bajo coste y quieren evaluar el pipeline de compilación e inferencia en aceleradores específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | BF16 (única precisión publicada) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint de origen) y bundle compilado para Modalix |
| Salida | 100 acciones x 6 articulaciones |
| Checkpoint de entrenamiento | Paso 100.000 |
| Grafos compilados | 6 |
| Toolchain | Model Compiler 3.0.0.2, Palette SDK 3.0.0.2, LLiMa 0.6.2 |
| Release | sdk-3.0.0.2 |
| Bundle ID | act-so101-grey-eraser-pickplace-100k-bf16-219727d9 |
| Tamano del repo | 0,4 GB |
| Dataset de entrenamiento | Priyakarna/SO101-GreyEraser-PickPlace (769 demostraciones usadas) |

## Arquitectura y entrenamiento

ACT es un transformer de predicción de acciones que trocea la trayectoria en fragmentos (chunks) para reducir el error de acumulación típico de las políticas paso a paso. En este caso, la política genera 100 acciones de 6 articulaciones por inferencia, con precisión BF16 y seis grafos compilados para el Modalix DevKit. El checkpoint de origen es cargable con `ACTPolicy.from_pretrained` de LeRobot, tanto para inferencia en PyTorch como para reentrenamiento o recompilación.

El entrenamiento se realizó sobre 769 demostraciones del dataset SO-101 Grey Eraser Pick-and-Place, que en su versión completa contiene 961 episodios y 272.853 frames. El checkpoint publicado corresponde al paso 100.000. No se documenta en la información disponible si hubo RLHF, DPO ni detalles sobre composición exacta del dataset más allá del número de demostraciones y frames. El estado del optimizador y metadatos de máquina se excluyeron deliberadamente del checkpoint.

## Capacidades

- Control de manipulación robótica: genera secuencias de 100 acciones sobre 6 articulaciones para el brazo SO-101.
- Percepción visual: consume dos cámaras USB con vistas coincidentes con las de entrenamiento.
- Pick-and-place de objeto específico: coloca una goma de borrar gris en una cesta blanca.
- Inferencia compilada en edge: bundle optimizado para el SiMa.ai Modalix DevKit con latencia de milisegundos.
- Reentrenamiento y recompilación: el checkpoint de origen permite fine-tuning adicional con LeRobot.
- Validación de fidelidad: incluye fixture de validación con métricas de similitud coseno y error absoluto normalizado.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni capacidades multilingües.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la tarea de recogida y colocación de objetos pequeños en una cesta, adecuado para demostrar ciclos repetitivos con un brazo SO-101 y dos cámaras fijas.
- Prototipado de pipelines de robótica con LeRobot: sirve como referencia completa de entrenamiento, compilación y despliegue, ya que el repositorio incluye checkpoint, bundle y comandos de validación.
- Evaluación de aceleradores edge SiMa.ai: permite medir latencia real (13,4 ms p50) y fidelidad numérica (cosine similarity 0,999992) en el Modalix DevKit antes de invertir en hardware.
- Docencia y formación en imitation learning: el dataset y el checkpoint permiten reproducir el flujo ACT de principio a fin con un coste de cómputo moderado.
- Investigación en chunking de acciones: útil para comparar la estabilidad de predicciones de 100 pasos frente a políticas paso a paso en tareas de manipulación.
- Base para fine-tuning en tareas similares: al cargarse con `ACTPolicy.from_pretrained`, se puede reentrenar para variantes de objeto o cesta con nuevas demostraciones.
- Validación de calibración de cámaras: el modelo es sensible a cambios de geometría, encuadre e iluminación, por lo que sirve como test de consistencia del montaje físico.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia p50 | 13,4 ms |
| Latencia p95 | 13,5 ms |
| Latencia p99 | 13,5 ms |
| Similitud coseno vs referencia | 0,999992 |
| Error absoluto medio normalizado | 0,0030 |
| Error absoluto máximo normalizado | 0,0147 |
| Planes medidos | 30 (tras 5 warm-ups) |
| Hardware de referencia | SiMa.ai Modalix DevKit, SDK 3.0.0.2 |

No se han publicado resultados de benchmarks de éxito físico de la tarea (tasa de acierto en el mundo real) en la información disponible. Las métricas anteriores corresponden a validación de fidelidad del fixture compilado, no a éxito de la tarea robótica.

## Requisitos de hardware

- Despliegue de referencia: SiMa.ai Modalix DevKit con Palette SDK 3.0.0.2 y LLiMa 0.6.2.
- Software de orquestación: PoLiMa con soporte de SDK 3.0.
- Robot: SO-101 follower con dos cámaras USB que coincidan con las vistas de entrenamiento.
- VRAM estimada para inferencia en PyTorch: no disponible en la información proporcionada.
- GPU recomendadas para el checkpoint de origen: no disponible; el tamaño del repo (0,4 GB) sugiere que cabe en GPUs de consumo, pero no se confirma.
- Opciones de despliegue: `polima deploy` para el bundle compilado; LeRobot para inferencia en PyTorch con `ACTPolicy.from_pretrained`.
- Throughput: no disponible; solo se publica latencia por plan (13,4 ms p50).
- Validación: `polima run --bundle ./bundle --devkit <login> --fixture --repeat 20`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Salida | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| ACT-SO101-PickPlace (este) | ACT | 100 acciones x 6 articulaciones | Apache-2.0 | Modalix DevKit, LeRobot | Bundle compilado con latencia medida |
| Políticas ACT genéricas de LeRobot | ACT | Variable | Apache-2.0 (segun repositorio) | PyTorch, CPU/GPU | Sin compilación específica para edge |
| Políticas de difusión para manipulación | Diffusion Policy | Variable | Variable | PyTorch | Mayor coste de inferencia típicamente |
| Políticas basadas en VLA | Vision-Language-Action | Variable | Variable | GPU | Mayor generalidad, mayor requisito de cómputo |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada; las filas anteriores son categorías generales, no modelos con métricas verificadas.

## Limitaciones y advertencias

- Especificidad extrema: la política está entrenada para un robot, objeto, cesta y vistas de cámara concretos; cambios de geometría, encuadre, iluminación o calibración alteran el comportamiento.
- No generaliza a nuevas tareas: los cambios de texto no enseñan una tarea nueva a ACT en tiempo de ejecución.
- Sin métricas de éxito físico publicadas: la validación del fixture no mueve el robot ni mide éxito de la tarea real.
- Dependencia de hardware: el bundle compilado requiere Modalix DevKit con SDK 3.0.0.2 y LLiMa 0.6.2; no es portable a otras plataformas sin recompilación.
- Sin capacidades de lenguaje: no procesa instrucciones en texto ni mantiene conversación.
- Riesgo de deriva por calibración: pequeñas desviaciones en las cámaras o en el brazo pueden degradar la precisión del pick-and-place.
- Sesgos: no se documentan sesgos específicos, pero el dataset limitado a 769 demostraciones puede sobrerrepresentar condiciones de iluminación y posiciones concretas.
- Licencia Apache-2.0: permite uso comercial, pero el despliegue en producción exige validar el comportamiento físico y la seguridad del robot de forma independiente.
- Sin garantías de seguridad: el despliegue inicia el servidor de inferencia pero no el movimiento del robot; la puesta en marcha física es responsabilidad del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simaai/ACT-SO101-PickPlace
- Dataset de entrenamiento: https://huggingface.co/datasets/Priyakarna/SO101-GreyEraser-PickPlace/tree/bfd7c1831092adfb0f02273e390d86bad193d419
- Guía de instalación de PoLiMa: https://github.com/sima-neat/polima/blob/v0.4.0/docs/install.md
- Guía de configuración de SO-101: https://github.com/sima-neat/polima/blob/v0.4.0/examples/so101/README.md
- Repositorio PoLiMa: https://github.com/sima-neat/polima
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
