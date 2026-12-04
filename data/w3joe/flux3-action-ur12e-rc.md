# w3joe/flux3-action-ur12e-rc

## Resumen

FLUX 3 Action UR12e RC es un ajuste fino comunitario del modelo base `black-forest-labs/flux-3-action-base`, un world-action model de la familia FLUX 3 Action especializado en robótica de manipulación. Lo desarrolla el usuario w3joe como experimento de investigación durante el hackathon Reality Check (noviembre de 2026), y está orientado a un brazo robótico UR12e de 6 grados de libertad con pinza paralela y tres cámaras (muñeca, izquierda y derecha). El modelo convierte observaciones visuales y estado articular en comandos de acción en el espacio de articulaciones, sin necesidad de cinemática inversa.

La arquitectura es un transformer de difusión de 6.947 millones de parámetros en bf16, con una cabeza de acción específica para el UR12e, y un total de 5.500 actualizaciones de entrenamiento sobre el checkpoint base. Genera chunks de 16 pasos a 20 Hz y utiliza el sampler `cosmos_unipc` con 4 pasos de inferencia y guidance 4.0, con una latencia aproximada de 420 ms por llamada en una RTX PRO 6000.

Su relevancia actual es doble: por un lado, demuestra el estado del arte en fine-tuning de world-action models para tareas de ensamblaje de precisión; por otro, es un artefacto de investigación honesto que documenta con transparencia sus límites (cero en inserción milimétrica, no probado en hardware real). No es una política lista para producción, y el propio autor lo advierte. La licencia FLUX Kommunity v1.0 restringe el uso a fines no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (world-action model) con cabeza de acción UR12e |
| Parametros totales | 6.947.046.656 (6,95 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa una ventana de observación por llamada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (instrucciones de texto; idioma no especificado) |
| Licencia | FLUX Kommunity License v1.0 (uso no comercial) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint `flux-3-action-base` (revisión `d540a6a8`) de Black Forest Labs. La arquitectura subyacente es un transformer de difusión que integra un VAE de vídeo y un codificador de texto (no incluidos en este repositorio, deben cargarse desde el modelo base). La cabeza de acción está adaptada al UR12e: recibe una imagen RGB de cada una de las tres cámaras (tiled en un lienzo de 320x576), el estado articular (6 articulaciones más pinza) y la instrucción de texto, y produce un chunk de 16 pasos de acción a 20 Hz. Las dimensiones 0-5 son deltas articulares relativos a la posición actual (en radianes, `joint_relative`) y la dimensión 6 es el comando absoluto de pinza (0 = abierta, 1 = cerrada). Al emitir acciones directamente en espacio articular, no requiere cinemática inversa.

El entrenamiento partió de un warm start de 1.500 actualizaciones sobre UR12e, seguidas de 4.000 actualizaciones adicionales (5.500 en total), con FSDP en 8x H100, 32 ventanas por actualización, learning rate del tronco de 8e-5 (cabezas de acción 5x), peso de pérdida de acción 50 y canal de pinza ponderado 2x. El dataset consta de 3.502 episodios y 1,58 millones de fotogramas: 90 episodios reales de teleoperación con UR12e, 643 episodios de experto scriptado en el simulador MuJoCo de Reality Check y 2.769 episodios generados que cubren 10 composiciones de tarea (tornillos, tuercas y arandelas en bandejas, taladros y alojamientos hexagonales). La validación reporta un MAE articular de 1,79 grados en el split original y 2,00 grados en el split de tareas generadas, para chunks de 16 pasos. El checkpoint publicado es la EMA (decay 0.10) del paso final.

## Capacidades

- Generación de acciones robóticas en espacio articular para un brazo UR12e de 6 DoF con pinza paralela, en chunks de 16 pasos a 20 Hz.
- Percepción visual multi-cámara: procesa simultáneamente imágenes de muñeca, izquierda y derecha en un lienzo de 320x576.
- Condicionamiento por instrucción de texto: la tarea se especifica mediante lenguaje natural.
- Control de pinza: comando absoluto de apertura/cierre en la dimensión 6 de la acción.
- Ejecución sin cinemática inversa: las acciones son deltas articulares directos.
- Pick-and-place grueso: aprendió a colocar tornillos en bandejas con una tasa de éxito del 11/16 en el simulador.
- Generalización limitada a variaciones de tamaño: 6/8 en tornillos M24 no vistos en entrenamiento.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM; es un modelo de política robótica.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües documentadas.

## Casos de uso

- Investigación en world-action models: servir como punto de partida reproducible para estudiar cómo el fine-tuning de un modelo de difusión base se adapta a un robot concreto; el autor documenta hiperparámetros, normalización y estadísticas en `config.json`.
- Benchmark de políticas clásicas frente a políticas aprendidas: el propio model card compara este modelo con un stack clásico de visión + IK en seis tareas, lo que lo hace útil como baseline en experimentos de robótica.
- Generación de datos sintéticos y aumento de dataset: los 2.769 episodios generados y las 10 composiciones de tarea pueden reutilizarse para entrenar otras políticas o para estudiar la transferencia sim-a-real.
- Prototipado de pipelines de manipulación gruesa: para tareas de pick-and-place sin requisitos de precisión milimétrica, el modelo puede integrarse en un bucle cerrado con una capa de seguridad (paradas protectoras, límites de espacio de trabajo).
- Enseñanza y divulgación: como ejemplo didáctico de un fine-tune de FLUX 3 Action para robótica, con licencia no comercial y documentación transparente de limitaciones.
- Híbridos aprendizaje-clásico: el autor reporta un experimento en el que el modelo se usa para el agarre y un controlador clásico para la colocación final, con 7/8 de hand-offs correctos en tareas de bandeja; este patrón es replicable en investigación.
- Estudio de fallos en inserción de precisión: las tareas de tuerca en fixtura y arandela en taladro quedan a cero, lo que convierte al modelo en un caso de estudio útil sobre los límites de la precisión posicional (±1,5-3 mm y ±1 grado de yaw hexagonal).

## Benchmarks y rendimiento

Resultados en bucle cerrado en el simulador Reality Check, 1.200 pasos por episodio, comparados con una política clásica de visión + IK:

| Tarea | Semillas | Este modelo | Visión + IK clásica |
|---|---:|---:|---:|
| Tornillo a bandeja | 0-15 | 11/16, media 71,4 | 16/16, media 106,8 |
| Tornillo M24 a bandeja (no visto) | 0-7 | 6/8, media 77,1 | 8/8, media 108,3 |
| Tornillo y tuerca en fixtura | 0-15 | 0/16, media 0,2 | 16/16, media 76,5 |
| Dos tuercas en alojamientos hexagonales | 0-7 | 0/8 | 8/8 |
| Arandela y tornillo en taladro | 0-7 | 0/8 | 5/8 |
| Arandela sobre tornillo vertical | 0-7 | 0/8 (1 parada protectora) | 8/8 |

Antes de esta ronda de entrenamiento, la misma tarea de bandeja estaba en 2/16. El híbrido que usa el modelo para el agarre y un controlador clásico para la colocación final logró 7/8 de hand-offs correctos en tareas de bandeja, pero por debajo de la política clásica en solitario, principalmente por tiempo perdido en timeouts de FLUX. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 suman aproximadamente 13,9 GB (tamaño del repo); con overhead de activaciones y el VAE de vídeo y el codificador de texto del modelo base, se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: el autor reporta inferencia en una RTX PRO 6000 (Blackwell, 96 GB). Para entrenamiento se usaron 8x H100 con FSDP.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) si se carga en bf16 con el VAE y el text encoder del modelo base y se ajusta el tamaño de lote; no confirmado por el autor.
- Opciones de despliegue: el autor usa el código `flux-action` de Black Forest Labs (Apache-2.0) con el sampler `cosmos_unipc`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para este tipo de modelo de difusión robótica.
- Latencia y throughput: aproximadamente 420 ms por llamada (p50) en una RTX PRO 6000, con 4 pasos de inferencia y guidance 4.0. No se documenta throughput en lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 Action UR12e RC (este) | 6,95 B | no disponible | 11/16 en bandeja; 0 en inserción precisa | FLUX Kommunity v1.0 (no comercial) | Hugging Face, 15 descargas |
| FLUX 3 Action Base | no disponible | no disponible | no disponible | FLUX Kommunity v1.0 | Hugging Face (BFL) |
| Política clásica visión + IK (Reality Check) | no aplica (no es red neuronal) | no aplica | 16/16 en bandeja; 16/16 en fixtura | no disponible | Referencia en el model card |

No se dispone de datos de otros world-action models comparables en la información proporcionada; la comparativa se limita al modelo base y a la política clásica de referencia del hackathon.

## Limitaciones y advertencias

- Artefacto de investigación, no una política usable: el propio autor lo declara explícitamente. Aprende pick-and-place grueso pero puntúa cerca de cero en inserción milimétrica.
- No probado en un brazo real: entrenado y evaluado solo en simulación más 90 episodios reales de teleoperación; nunca se ha ejecutado en hardware físico.
- Dependencia de la calibración de cámaras: la disposición y calibración de las cámaras son específicas del simulador; se espera fallo con poses de cámara distintas.
- Sin conciencia de colisión ni de fuerza: debe ejecutarse solo detrás de una capa de seguridad (paradas protectoras, límites de espacio de trabajo).
- Precisión insuficiente para tareas de ensamblaje: las tareas que requieren ±1,5-3 mm de posición y ±1 grado de yaw hexagonal se quedan a cero.
- Licencia restrictiva: FLUX Kommunity License v1.0, solo uso no comercial. Requiere atribución y aviso de modificación según `NOTICE`.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras: al no tener modelo de colisión, puede generar comandos que violen límites físicos.
- Idiomas soportados no documentados; las instrucciones de texto no especifican cobertura lingüística.
- Timeouts de FLUX reportados en el experimento híbrido, que degradan el rendimiento en comparación con la política clásica.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso en el sentido de los LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w3joe/flux3-action-ur12e-rc
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-action-base
- Código de inferencia `flux-action` (Apache-2.0): https://github.com/black-forest-labs/flux-action
- Licencia FLUX Kommunity v1.0: `LICENSE.md` en el repositorio del modelo
- Hackathon Reality Check (noviembre de 2026): no disponible enlace directo en la información proporcionada
