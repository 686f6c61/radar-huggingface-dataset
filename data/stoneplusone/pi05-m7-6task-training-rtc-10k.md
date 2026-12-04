# stoneplusone/pi05-m7-6task-training-rtc-10k

## Resumen

π0.5 M7_XHAND1 6-task Training-Time RTC (10k) es un checkpoint de investigación del modelo vision-language-action π0.5, desarrollado por el usuario stoneplusone sobre la base `pi05_base` de openpi (Physical Intelligence). El modelo parte de un checkpoint SFT de 30.000 pasos y se post-entrena durante 10.001 actualizaciones adicionales con una técnica novedosa denominada Training-Time RTC (T-RTC), que condiciona el modelo de flow matching sobre un prefijo limpio del futuro chunk de acciones.

El modelo está especializado en un robot real de doble brazo con manos diestras duales, afinado sobre seis tareas de pick-and-place. La cabeza de acciones se ha reajustado de 32 a 38 dimensiones para acomodar el espacio de control completo del robot (posición del efector final más 12 articulaciones por mano). Cuenta con aproximadamente 3.350 millones de parámetros, un horizonte de acción de 50 pasos a 20 fps (2,5 segundos) y un contexto de prompt de hasta 256 tokens.

Es relevante porque implementa una variante de tiempo de entrenamiento de Real-Time Chunking (RTC), una técnica que permite ejecutar chunks de acción en tiempo real manteniendo un prefijo fijo en cada paso de integración Euler, sin necesidad de retropropagación adicional en inferencia. No obstante, se trata de un artefacto de investigación sin evaluación en bucle cerrado ni tasas de éxito publicadas, por lo que no debe considerarse una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5) basada en flow matching, con backbone VLM PaliGemma/Gemma y cabeza de acciones; implementación JAX/Orbax |
| Parametros totales | ~3,35 mil millones (heredados de `pi05_base`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Prompt de hasta 256 tokens; horizonte de acción de 50 pasos a 20 fps (2,5 s) |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; cómputo bf16 durante entrenamiento) |
| Idiomas soportados | no disponible (modelo orientado a instrucciones robóticas, no a texto general) |
| Licencia | other (código openpi Apache-2.0; pesos derivados de π0.5/PaliGemma/Gemma, revisar términos upstream) |
| Formato de pesos | Orbax checkpoint JAX (fp32, shards FSDP de 16 vías, ~12 GB); no hay safetensors ni GGUF |
| Dimension de accion | 38 (7 EEF derecho + 12 mano derecha + 7 EEF izquierdo + 12 mano izquierda) |
| Dimension de estado | 38 (reordenado desde 57-D bruto) |
| Camaras | 3 RGB: high, left wrist, right wrist |
| Tamano del repo | 12,4 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre π0.5, un transformer vision-language-action que combina un backbone VLM (PaliGemma/Gemma) con una cabeza de acciones entrenada mediante flow matching. La entrada incluye tres cámaras RGB (vista alta y muñecas izquierda y derecha) y un estado del robot de 38 dimensiones reordenado desde el estado bruto de 57 dimensiones. La cabeza de acciones original de 32 dimensiones se alineó en forma a 38 dimensiones; las 6 dimensiones adicionales no están preentrenadas y se aprenden durante el ajuste fino.

El entrenamiento parte de un checkpoint SFT de 30.000 pasos (M7) con la misma arquitectura y aplica 10.001 actualizaciones adicionales de T-RTC sobre 5.643 episodios de teleoperación real (652.148 fotogramas, 6 tareas, 20 fps). Se usó un nodo con 16 PPU, FSDP completo (`fsdp_devices=16`), batch global de 256, optimizador AdamW con recorte de gradiente 1.0, learning rate coseno de 1e-5 a 1e-6 con 500 pasos de warmup, precisión bf16 en cómputo y fp32 en parámetros/optimizador, sin EMA. El entrenamiento duró 9 h 44 m y la pérdida pasó de 0,0139 a 0,0024 (media de los últimos 1.000 pasos: 0,00237).

La innovación técnica central es Training-Time RTC: durante el entrenamiento se muestrea un retardo uniforme de 0 a 15 por muestra del batch, se mantienen limpias las primeras `delay` filas de acciones (t=0) y se añade ruido al postfijo. El condicionamiento de timestep es por token de acción, la pérdida se calcula solo sobre el postfijo (excluyendo el prefijo y el relleno de fin de episodio, con ratio de padding observado ~0,21) y no se añaden parámetros aprendibles nuevos. En inferencia, el modo correspondiente mantiene el prefijo fijo en cada paso Euler e integra solo el postfijo, sin VJP ni retropropagación extra.

## Capacidades

- Control robótico visuomotor de doble brazo con manos diestras duales: genera chunks de 50 acciones a 20 fps a partir de observaciones visuales y estado del robot.
- Seguimiento de instrucciones en lenguaje natural mediante prompts de hasta 256 tokens.
- Ejecución de chunks en tiempo real con prefijo fijo (modo RTC) o inferencia por chunks vanilla con replanificación cada 10-20 acciones.
- Percepción multimodal: procesa tres flujos RGB (vista alta, muñeca izquierda, muñeca derecha).
- Manipulación pick-and-place en seis tareas específicas de un robot concreto (M7_XHAND1).
- Compatibilidad con el stack openpi JAX/Orbax (requiere fork con `action_dim=38`, `action_horizon=50`, `max_token_len=256`).
- No soporta tool calling, function calling, agentes multi-paso, ni capacidades de texto general más allá de la interpretación de instrucciones.
- Idiomas: no se documentan capacidades multilingües; el modelo está orientado a instrucciones robóticas, presumiblemente en inglés, aunque no se especifica.

## Casos de uso

- Investigación en manipulación bimanual con manos diestras: el modelo sirve como punto de partida para estudiar políticas visuomotoras de 38 dimensiones en robots de doble brazo con manos de 12 articulaciones, gracias a su cabeza de acciones adaptada y a los tres flujos de cámara.
- Estudio de Real-Time Chunking: permite reproducir y analizar el efecto del prefijo fijo en la integración Euler frente a la inferencia por chunks vanilla, comparando latencia y suavidad de ejecución en un robot real.
- Benchmark de flow matching aplicado a robótica: útil para comparar la pérdida de postfijo RTC con la pérdida SFT vanilla en configuraciones controladas, dado que el checkpoint expone ambas rutas de muestreo.
- Reanudación de entrenamiento o ajuste fino sobre tareas pick-and-place: al inicializarse desde un SFT de 30k pasos, puede servir como base para nuevas tareas dentro del mismo robot y espacio de acciones.
- Desarrollo de adaptadores de despliegue cliente/servidor: el checkpoint permite probar arquitecturas de chunking en tiempo real (replanificación cada 0,5-1 s) en pipelines de investigación, aunque el adaptador no se incluye.
- Docencia y divulgación sobre VLA: como artefacto abierto (pesos descargables, 12,4 GB) permite ilustrar el flujo completo de preprocesado (reordenación de estado, canonicalización de cuaterniones, undo de delta xyz) en cursos de robótica.
- Validación de pipelines de normalización: los `norm_stats.json` incluidos permiten verificar la reproducibilidad del preprocesado antes de integrar el modelo en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluación en bucle cerrado en robot real ni tasas de éxito reportadas, y que no existe evaluación held-out para este checkpoint RTC. La única métrica reportada es la pérdida de entrenamiento (flow loss de postfijo RTC), que pasó de 0,0139 a 0,0024, y que el autor advierte que no es comparable con la pérdida SFT vanilla ni constituye una métrica de rendimiento de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint es fp32 con ~12 GB de pesos; en fp32 se necesitan aproximadamente 13-14 GB solo para pesos, más activaciones y buffers de las tres cámaras. En bf16 (si se convierte) bajaría a ~7 GB de pesos.
- GPU recomendadas: el entrenamiento se realizó en 16 PPU (aceleradores propietarios) con FSDP; para inferencia se recomienda una GPU con al menos 24 GB (RTX 4090, A10G, L4 no suficiente) o profesional (A100 40/80 GB, H100) para margen con activaciones y procesamiento de imágenes.
- Cabe en GPU de consumo: potencialmente en RTX 4090 (24 GB) en fp32 ajustado o bf16, siempre que se disponga del fork JAX de openpi; no se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI (no es un LLM de texto). Requiere el stack openpi JAX/Orbax con el fork específico (`action_dim=38`, `action_horizon=50`, `max_token_len=256`) y el sampler RTC entrenado.
- Latencia y throughput: no disponibles. El horizonte de 50 pasos a 20 fps implica chunks de 2,5 s; la replanificación vanilla se sugiere cada 10-20 acciones (0,5-1 s), pero no se reportan latencias medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| π0.5 M7_XHAND1 RTC 10k (este) | ~3,35 B | Prompt 256 tokens; 50 acciones @ 20 fps | other (derivada de π0.5/PaliGemma/Gemma) | Orbax JAX | Checkpoint de investigación, sin código ni datos |
| π0.5 `pi05_base` (openpi) | ~3,35 B | Prompt y horizonte configurables | Apache-2.0 (código) / términos upstream para pesos | Orbax JAX / conversiones openpi | Público en openpi |
| π0 (openpi) | ~3,3 B (referencia) | Configurable | Apache-2.0 (código) / términos upstream | Orbax JAX | Público en openpi |

No se dispone de datos de rendimiento comparativo (tasas de éxito, MMLU, HumanEval u otras métricas) en la información proporcionada, por lo que la comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- No hay evaluación en bucle cerrado en robot real ni tasas de éxito; el checkpoint no ha sido validado en tareas fuera de las seis de entrenamiento.
- No existe evaluación held-out para este checkpoint RTC; la pérdida de entrenamiento no es una métrica de rendimiento de tarea.
- Es un artefacto de investigación, no una política de producción; el autor lo declara explícitamente.
- El checkpoint está en JAX/Orbax y no se proporciona conversión a PyTorch/LeRobot, lo que limita su uso fuera del stack openpi.
- El adaptador de despliegue (chunking en tiempo real, M7 reanchor, cliente/servidor) no está incluido.
- El código del fork openpi necesario (`action_dim=38`, `action_horizon=50`, `max_token_len=256`, config T-RTC) no está en el repositorio.
- Los datos de entrenamiento y los prompts de tarea no se incluyen, lo que impide reproducir el ajuste fino.
- Las 6 dimensiones adicionales de la cabeza de acciones no están preentrenadas, lo que puede afectar a la calidad en esas articulaciones.
- Licencia "other": los pesos derivan de π0.5 y de PaliGemma/Gemma; es necesario revisar los términos upstream antes de redistribuir o usar comercialmente.
- Riesgo de sesgo y alucinación no documentado; al ser un modelo robótico, el fallo se manifiesta como acciones incorrectas o inseguras, no como texto alucinado.
- Idiomas soportados no documentados; no se garantiza el rendimiento con instrucciones en castellano u otros idiomas.
- Sin datos sobre sesgos conocidos ni sobre robustez ante cambios de iluminación, objetos o configuraciones del robot.

## Enlaces

- Hugging Face: https://huggingface.co/stoneplusone/pi05-m7-6task-training-rtc-10k
- openpi (repositorio oficial de Physical Intelligence): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
- Paper de Real-Time Chunking (RTC): no disponible en la información proporcionada
- Documentación de LeRobot (`action_is_pad`): no disponible en la información proporcionada
- Repositorio de PaliGemma/Gemma (términos de licencia upstream): no disponible en la información proporcionada
