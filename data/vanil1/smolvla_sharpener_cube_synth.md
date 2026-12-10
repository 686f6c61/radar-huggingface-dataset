# vanil1/smolvla_sharpener_cube_synth

## Resumen

smolvla_sharpener_cube_synth es una política robótica basada en SmolVLA, el modelo vision-language-action compacto de Hugging Face integrado en la librería LeRobot. Lo desarrolla el usuario vanil1 como un fine-tuning del checkpoint shilpitha-03/smolvla_sharpener_cube, que a su vez se entrenó únicamente con demostraciones reales del robot SO-101 en una tarea de manipulación con cubos y un sacapuntas. El objetivo concreto es corregir un sesgo de correlación espuria: en las demostraciones reales, el cubo rojo y el amarillo aparecen siempre en posiciones fijas, de modo que la política podía ignorar el color indicado en la instrucción y limitarse a la posición.

La aportación del autor es un conjunto de demostraciones sintéticas contrafactuales generadas en un gemelo digital, en las que se intercambian las posiciones de los cubos rojo y amarillo manteniendo el resto de la escena idéntico. Al mezclar estos datos con las demostraciones reales, se rompe la correlación color-posición y se fuerza al modelo a fundamentar la instrucción lingüística. El modelo tiene 450 millones de parámetros, de los cuales solo 99,9 millones son entrenables durante el fine-tuning (el codificador visual y el VLM permanecen congelados).

Es relevante como ejemplo práctico de aumento de datos sintéticos para robustez semántica en políticas VLA pequeñas, un patrón cada vez más habitual para reducir el coste de recolección de demostraciones reales. La licencia Apache 2.0 y el formato LeRobot facilitan su reutilización, aunque el checkpoint no se ha validado todavía en el robot físico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM congelado + expert de acciones, transformer) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenables en este fine-tuning | 99,9 M (expert de acciones, proyecciones de acción/tiempo y de estado) |
| Longitud de contexto | no disponible (política de acción con chunk de 50 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones en inglés en las tareas descritas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | robotics |
| Entrada de estado | 6 posiciones articulares en grados so_follower, pinza 0–100 |
| Entrada visual | imagen de muñeca 480×640 en vertical, mapeada a `observation.images.camera2` |
| Chunk de acción | 50 pasos (`n_action_steps` 50), acciones articulares absolutas |

## Arquitectura y entrenamiento

SmolVLA combina un modelo vision-language preentrenado (congelado en este fine-tuning) con un expert de acciones que consume el estado del robot y produce secuencias de acciones. En este checkpoint se entrenan únicamente el expert de acciones, las proyecciones de acción y tiempo y la proyección de estado, sumando 99,9 M de parámetros sobre los 450 M totales. La inicialización proviene del checkpoint base shilpitha-03/smolvla_sharpener_cube, con optimizador y scheduler reiniciados.

Los datos de entrenamiento mezclan tres fuentes. Las demostraciones reales del dataset shilpitha-03/so101_sharpener_cube_lang incluyen 120 episodios aceptados (se excluyen los episodios 8, 60, 63, 71 y 85) duplicados por dos, totalizando 240 episodios y 159.646 fotogramas. Los datos sintéticos de entrenamiento aportan 36 grupos contrafactuales por 6, es decir, 216 episodios y 151.922 fotogramas, y existe además un conjunto sintético de validación de 4 grupos (24 episodios, 16.550 fotogramas) usado solo para medir pérdida. Aproximadamente el 51,25 % de los fotogramas muestreados durante el entrenamiento fueron reales.

La configuración usa AdamW con learning rate 2e-5, 500 micro-pasos de warmup y decaimiento coseno hasta 5e-7, micro-batch de 16 con acumulación de gradiente 2 (batch efectivo 32) y 20.000 micro-pasos (10.000 actualizaciones) con semilla 42. El aumento de datos es de imagen preservando el tono: brillo, contraste y saturación entre 0,8 y 1,2, nitidez y transformaciones afines pequeñas (±5°, ±5 %), sin jitter de tono. La normalización de estado y acción es idéntica a la del checkpoint base (estadísticas del dataset real). La pérdida de validación final sobre los episodios sintéticos de validación fue 0,084.

## Capacidades

- Generación de acciones de manipulación robótica de 6 grados de libertad (5 articulaciones más pinza) para el robot SO-101.
- Ejecución de tres tareas de instrucción en lenguaje natural: coger el cubo rojo y ponerlo en la taza marrón, coger el cubo amarillo y ponerlo en la taza marrón, y coger el sacapuntas y ponerlo en la taza roja.
- Fundamentación del color nombrado en la instrucción, gracias al entrenamiento con datos contrafactuales que rompen la correlación color-posición.
- Condicionamiento multimodal: imagen de muñeca de 480×640, estado articular y cadena de tarea.
- Producción de chunks de 50 acciones absolutas por inferencia.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni capacidades de audio o visión general más allá del codificador visual de la política.

## Casos de uso

- Investigación en robustez semántica de políticas VLA: sirve como caso de estudio reproducible de cómo el aumento de datos contrafactuales sintéticos corrige un sesgo de correlación espuria en un modelo entrenado solo con datos reales.
- Evaluación comparativa de aumento sintético: permite comparar directamente el checkpoint base (solo real) con este fine-tuning (real más sintético) sobre las mismas tareas y entradas, aislando el efecto del dataset sintético.
- Prototipado de tareas pick-and-place en laboratorio: el modelo ejecuta las tres instrucciones descritas sobre el montaje SO-101, útil para validar pipelines de LeRobot antes de invertir en demostraciones reales adicionales.
- Generación de datos sintéticos como servicio interno: el gemelo digital y el esquema de grupos contrafactuales documentados sirven de plantilla para producir datasets balanceados en otras tareas de manipulación.
- Formación y docencia en robótica de imitación: el modelo, su dataset y su configuración de entrenamiento completamente documentada permiten reproducir el flujo de fine-tuning en un entorno académico con recursos modestos.
- Base para fine-tuning en tareas análogas: al ser un checkpoint SmolVLA con licencia Apache 2.0, puede reutilizarse como inicialización para nuevas tareas de manipulación con el mismo robot y cámara de muñeca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la pérdida de validación final sobre los episodios sintéticos de validación: 0,084. No se reportan tasas de éxito en robot real ni en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,9 GB en safetensors (450 M de parámetros en precisión de entrenamiento); en FP32 serían aproximadamente 1,8 GB de pesos, y en FP16/BF16 unos 0,9 GB, más el coste de activaciones del codificador visual y del expert de acciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería acomodar la inferencia en FP16; una RTX 4090, A100 o H100 ofrecen margen amplio para inferencia por lotes o para reentrenar el expert de acciones.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque el dato exacto de VRAM en inferencia no está publicado.
- Opciones de despliegue: librería LeRobot mediante `SmolVLAPolicy.from_pretrained`, cargando los pre/post-procesadores guardados para respetar la normalización y el mapeo de cámara. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Datos de entrenamiento | Contexto / chunk | Licencia | Validado en robot físico |
|---|---|---|---|---|---|
| vanil1/smolvla_sharpener_cube_synth | 450 M (99,9 M entrenables) | Real (240 episodios) + sintético contrafactual (216 episodios) | chunk de 50 acciones | apache-2.0 | No |
| shilpitha-03/smolvla_sharpener_cube | 450 M | Solo real (120 episodios duplicados) | chunk de 50 acciones | no disponible | no disponible |
| SmolVLA base (Hugging Face) | ~450 M | Preentrenamiento VLA general | no disponible | no disponible | no disponible |

La comparación directa más informativa es con su checkpoint base, ya que comparten arquitectura, entradas y normalización, y solo difieren en la composición del dataset de fine-tuning. Frente al SmolVLA genérico, este modelo está especializado en un montaje y tres tareas concretas, por lo que no es un sustituto generalista.

## Limitaciones y advertencias

- Las demostraciones sintéticas provienen de un gemelo digital: sus imágenes son algo más oscuras que los fotogramas reales y el timing del movimiento scriptado difiere del de las demostraciones humanas, lo que puede introducir una brecha de dominio sim-to-real.
- El checkpoint no se ha validado en el robot físico; no hay evidencia publicada de tasa de éxito en hardware real.
- El modelo está especializado en tres tareas y un montaje concretos (cubos rojo y amarillo, sacapuntas, tazas marrón y roja); fuera de ese dominio no se espera un comportamiento fiable.
- Solo usa una cámara de muñeca (480×640 vertical); cambios de cámara, iluminación o disposición de objetos pueden degradar el rendimiento.
- Riesgo de alucinación de acciones: como toda política de imitación, puede generar trayectorias plausibles pero incorrectas ante estados fuera de distribución, sin mecanismo interno de verificación.
- Sesgos conocidos: el entrenamiento con aumento de imagen preserva el tono precisamente para no alterar la señal de color, pero persisten sesgos derivados de la escena y la iluminación del gemelo digital y del laboratorio original.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar también las condiciones de los datasets de origen.
- No se documentan idiomas soportados ni comportamiento multilingüe; las instrucciones descritas están en inglés.
- No se han publicado benchmarks ni métricas de éxito, por lo que la evaluación en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanil1/smolvla_sharpener_cube_synth
- Modelo base: https://huggingface.co/shilpitha-03/smolvla_sharpener_cube
- Dataset real: https://huggingface.co/datasets/shilpitha-03/so101_sharpener_cube_lang
- Dataset sintético: https://huggingface.co/datasets/vanil1/so101_sharpener_cube_lang_synth
- Librería LeRobot: https://github.com/huggingface/lerobot
