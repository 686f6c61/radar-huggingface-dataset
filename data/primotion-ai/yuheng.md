# primotion-ai/Yuheng

## Resumen

Yuheng es un modelo vision-language de estimación de progreso para robótica desarrollado por Primotion Team (primotion-ai). Dada una instrucción de tarea, un puñado de keyframes de referencia de una única demostración exitosa con valores de progreso asignados por el usuario y una imagen de consulta, el modelo predice en qué punto de la tarea se encuentra el robot, devolviendo un valor escalar de progreso en la escala definida por el usuario en el rango [0, 1].

El modelo se publica en dos variantes: Yuheng-4B, construido sobre Qwen3-VL-4B-Instruct con ajuste completo del LM y de la cabeza de progreso (visión congelada), y Yuheng-27B, construido sobre Qwen3.8-27B con LoRA fusionado en el backbone más una cabeza de progreso. La propuesta central es el aprendizaje en contexto (in-context learning) de una sola demostración: el usuario define su propia escala de progreso asignando valores a milestones, y el modelo alinea semánticamente el estado de la escena con esa escala, lo que permite comparar intentos que avanzan a distinta velocidad, se pausan o fallan a mitad de camino, y transferir la misma escala entre distintos efectores (pinzas, manos diestras, manos humanas).

Es relevante porque aborda un problema práctico de la robótica de manipulación: medir el progreso de una tarea sin entrenamiento específico por tarea ni por embodiment, usando un VLM que generaliza one-shot a tareas no vistas. El repositorio ocupa 122,1 GB y contiene pesos en safetensors en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) con cabeza de progreso; base Qwen3-VL-4B-Instruct (Yuheng-4B) y Qwen3.8-27B (Yuheng-27B) |
| Parametros totales | 4B (Yuheng-4B) y 27B (Yuheng-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; la inferencia soporta float16, bfloat16 y float32 en la variante 27B) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32); Yuheng-4B en un unico fichero, Yuheng-27B en 22 shards con index.json |

## Arquitectura y entrenamiento

Yuheng se construye sobre dos backbones VLM de la familia Qwen. La variante 4B parte de Qwen3-VL-4B-Instruct y aplica un ajuste completo del modelo de lenguaje más la cabeza de progreso, manteniendo congelado el codificador de visión; los pesos resultantes ocupan 8,27 GiB en FP16. La variante 27B parte de Qwen3.8-27B, con LoRA fusionado en el backbone y una cabeza de progreso añadida; sus pesos en FP16 ocupan 48,59 GiB. El modelo no es un paquete estándar `AutoModel.from_pretrained`: usa un layout propio de modelo de progreso en contexto, y la inferencia debe hacerse con el paquete oficial del repositorio de GitHub, que incluye tokenizers, procesadores de imagen, plantillas de chat y configuraciones.

La innovación técnica central es el modelado de progreso en contexto con alineación semántica. El modelo recibe 2-11 imágenes de referencia con valores de progreso no decrecientes en [0, 1] definidos por el usuario, junto con la instrucción de la tarea, y predice el progreso de cada imagen de consulta en esa misma escala. Al comparar estados semánticos en lugar de tiempo transcurrido, permite alinear intentos con velocidades distintas, pausas o fallos parciales, y compartir una única escala de progreso entre pinzas, manos diestras y manos humanas. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Estimación de progreso de tareas robóticas a partir de una imagen de consulta y una instrucción en lenguaje natural.
- Generalización one-shot a tareas no vistas a partir de una única demostración de referencia.
- Escalas de progreso definidas por el usuario: valores de milestone personalizables en [0, 1].
- Alineación semántica de progreso: compara intentos con velocidades distintas, pausas o fallos parciales por estado semántico, no por tiempo.
- Transferencia entre embodiments: una misma escala de progreso para pinzas, manos diestras y manos humanas.
- Procesamiento de múltiples imágenes de referencia (2-11) y de lotes de imágenes de consulta (`batch_size` configurable).
- Comprensión visión-lenguaje heredada del backbone Qwen3-VL / Qwen3.8.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking ni audio en la información disponible.

## Casos de uso

- Evaluación automática de políticas robóticas: durante el despliegue de una política de manipulación, Yuheng puntúa cada frame con el progreso de la tarea usando una demostración de referencia, lo que permite detectar estancamientos o fallos sin etiquetado manual y comparar políticas por progreso semántico en lugar de por duración.
- Detección temprana de fallos en manipulación: si el progreso predicho se estanca por debajo de un umbral durante N frames, el sistema puede abortar la ejecución o lanzar una recuperación; la alineación semántica evita falsos negativos cuando el intento avanza más despacio.
- Recompensas densas para aprendizaje por refuerzo: el valor de progreso en [0, 1] sirve como reward shaping para entrenar políticas, con la ventaja de que la escala se define una vez con keyframes y se reutiliza en todo el entrenamiento.
- Control de calidad en demostraciones de teleoperación: filtrar o puntuar episodios recogidos por operadores humanos comparando cada intento con una demostración de referencia, identificando episodios que fallan a mitad de tarea.
- Transferencia entre embodiments en fábricas o laboratorios: compartir una única escala de progreso entre una pinza paralela, una mano diestra y una mano humana permite monitorizar la misma tarea en celdas con hardware heterogéneo sin reentrenar.
- Supervisión de tareas de ensamblaje o cocina en robótica de servicio: con una instrucción textual y unos pocos keyframes, el modelo informa del porcentaje completado de una tarea doméstica, útil para interfaces de usuario o para decidir cuándo pedir intervención humana.
- Análisis offline de logs de robot: procesar por lotes imágenes de consulta de grabaciones para reconstruir curvas de progreso por episodio y comparar intentos exitosos y fallidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Yuheng-4B con pesos FP16 (8,27 GiB) requiere aproximadamente 10-12 GB de VRAM sumando activaciones y procesadores de imagen; Yuheng-27B con pesos FP16 (48,59 GiB) requiere del orden de 55-60 GB de VRAM. No se publican cifras oficiales de memoria por configuración más allá de las referencias del repositorio de GitHub.
- GPU recomendadas: para 27B, A100 80 GB, H100 80 GB o H200; para 4B, A100 40 GB, L40S o RTX 4090 24 GB.
- Cabe en GPU consumer: Yuheng-4B sí cabe en RTX 4090 24 GB con FP16; Yuheng-27B no cabe en GPU consumer de 24 GB en FP16.
- Opciones de despliegue: el modelo no es un paquete `AutoModel.from_pretrained` estándar; la inferencia se realiza con el paquete oficial `yuheng` del repositorio de GitHub (Python 3.10+, CUDA, PyTorch 2.8.0 y torchvision 0.23.0). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuheng-4B | 4B | no disponible | Estimacion de progreso robotico one-shot | no disponible | Hugging Face (primotion-ai/Yuheng) |
| Yuheng-27B | 27B | no disponible | Estimacion de progreso robotico one-shot | no disponible | Hugging Face (primotion-ai/Yuheng) |
| Qwen3-VL-4B-Instruct | 4B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | 27B | no disponible | VLM generalista | Apache-2.0 | Hugging Face |

Los backbones Qwen3-VL-4B-Instruct y Qwen3.8-27B son modelos generalistas de visión-lenguaje, mientras que Yuheng añade una cabeza de progreso y un protocolo de inferencia en contexto específico para robótica. No se dispone de datos de benchmarks que permitan comparar el rendimiento de Yuheng frente a otros modelos de estimación de progreso.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; los backbones Qwen son Apache-2.0, pero la licencia de los pesos de Yuheng no está declarada.
- Solo inglés: el campo `language` declara únicamente `en`, por lo que las instrucciones de tarea en otros idiomas pueden degradar el rendimiento.
- Riesgo de alucinación: como VLM, puede asignar valores de progreso inconsistentes ante escenas ambiguas, oclusiones o cambios de iluminación; no se documentan tasas de error.
- Dependencia de la calidad de la demostración de referencia: la generalización one-shot depende de que los keyframes y sus valores de progreso sean representativos y no decrecientes en [0, 1].
- Requiere 2-11 imágenes de referencia: no funciona sin demostración; el coste de inferencia crece con el número de referencias y de consultas.
- Layout de pesos no estándar: no se puede cargar con `AutoModel.from_pretrained`; obliga a usar el paquete oficial `yuheng` y versiones concretas de PyTorch (2.8.0) y torchvision (0.23.0).
- Pesos en FP32: el repositorio ocupa 122,1 GB, lo que encarece el almacenamiento y la descarga; no se publican versiones cuantizadas.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con instrucciones largas o muchas imágenes de referencia.
- Sin benchmarks publicados: no hay evidencia cuantitativa de precisión en estimación de progreso frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/primotion-ai/Yuheng
- Pagina del proyecto: https://primotion-ai.github.io/yuheng.github.io/
- Paper (arXiv): https://arxiv.org/abs/2611.38542
- Codigo de inferencia (GitHub): https://github.com/primotion-ai/Yuheng
- Demo playground: https://primotion-ai.github.io/yuheng.github.io/playground.html
- Licencia de assets del backbone: https://github.com/primotion-ai/Yuheng/blob/main/yuheng/assets/LICENSE
