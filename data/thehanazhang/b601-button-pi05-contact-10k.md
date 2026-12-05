# thehanazhang/b601-button-pi05-contact-10k

## Resumen

El modelo `b601-button-pi05-contact-10k` es una política robótica de tipo π0.5 (pi05) publicada por el usuario thehanazhang en Hugging Face, orientada al control de un brazo robótico B601-RS. La tarea concreta que resuelve es el contacto con uno de dos botones rojos: el modelo recibe imágenes de muñeca y laterales, el estado articular y un prompt textual, y devuelve posiciones absolutas en grados para seis articulaciones del brazo y la pinza a 15 Hz. No es un modelo de lenguaje general, sino un checkpoint de imitación entrenado sobre demostraciones reales.

Se trata de una continuación de entrenamiento (finetune) sobre el checkpoint `thehanazhang/b601-button-pi05-contact-v1`. El autor lo presenta como el paso 10.000 de entrenamiento, con 6.640 actualizaciones adicionales sobre las 3.360 del checkpoint padre. La arquitectura subyacente es la de π0.5 de Physical Intelligence, con un experto de acciones entrenable y una proyección de salida de acciones; el resto de los pesos permanecen congelados.

Su relevancia es acotada: es un artefacto de investigación reproducido públicamente con métricas de validación offline detalladas, útil para quienes trabajan en manipulación robótica con políticas de imitación y quieren inspeccionar contratos de inferencia, configuraciones de entrenamiento y trazas de replay. No está pensado para uso general ni para producción fuera del entorno experimental del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (pi05), política de imitación con experto de acciones; librería lerobot |
| Parametros totales | 4.143.404.816 (~4,14 mil millones) |
| Parametros activos | no disponible (no es MoE según la información; el autor indica que solo se entrenan los cuatro bloques finales del experto de acciones y la proyección de salida) |
| Longitud de contexto | no disponible (la política opera por chunks de acciones, no por contexto textual medido en tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt es textual pero no se documenta cobertura idiomática) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,4 GB) |

## Arquitectura y entrenamiento

La política sigue el diseño π0.5: un modelo base multimodal con un experto de acciones especializado que produce comandos motores de baja dimensión. Según la model card, en esta continuación solo fueron entrenables los cuatro bloques finales del experto de acciones y la proyección de salida de acciones, partiendo del checkpoint `b601-button-pi05-contact-v1` (3.000 actualizaciones originales más 360 de contacto). El entrenamiento añadió 6.640 actualizaciones con un optimizador AdamW nuevo y una tasa de aprendizaje coseno de 0,000015 a 0,000002, y el checkpoint publicado corresponde al paso final.

El conjunto de datos de ajuste contiene 1.460 observaciones de 65 episodios. Cada lote muestrea cuatro observaciones de aproximación por lado. Los objetivos futuros siguen la demostración medida cuatro fotogramas por delante y se mantienen en la pose de contacto marcada visualmente. Catorce episodios del take 007 se usaron para desarrollo y ocho del take 009 quedaron reservados para comparación. La salida son posiciones absolutas en grados para seis articulaciones y la pinza, a 15 Hz; el estado del interruptor no interviene ni en entrenamiento ni en evaluación.

## Capacidades

- Generación de comandos motores: devuelve posiciones absolutas en grados para seis articulaciones del brazo B601-RS y la pinza, a 15 Hz.
- Percepción multimodal: consume imágenes de muñeca y laterales junto con el estado articular y un prompt textual.
- Ejecución de tareas de contacto: la tarea objetivo es tocar cualquiera de los dos botones rojos desde una pose de aproximación.
- Seguimiento de trayectorias demostradas: los objetivos de entrenamiento siguen la demostración cuatro fotogramas por delante.
- Replay y validación offline: el autor publica trazas de replay con límites de velocidad articular (22°/s por articulación) e inyección de ruido.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en imitación robótica: reproducir el ajuste fino de una política π0.5 sobre un brazo B601-RS para estudiar cómo evoluciona la precisión de contacto entre checkpoints (v1 frente al paso 10.000).
- Evaluación de contratos de inferencia: el archivo `b601_contract.json` documenta la interfaz exacta (entradas de imagen, estado articular y prompt; salidas en grados), lo que permite integrar el modelo en un bucle de control simulado sin ambigüedad.
- Análisis de deriva y sesgo de altura: las métricas de error de altura (18,5 mm de error absoluto medio en v1 frente a 8,1 mm en el paso 10.000) sirven para estudiar cómo el ajuste fino corrige sesgos sistemáticos de la política.
- Replay offline con límites de velocidad: usar `limited_replay.json` para validar pipelines de evaluación que imponen restricciones cinemáticas antes de desplegar en hardware real.
- Comparación de checkpoints en un mismo conjunto reservado: el take 009 reservado permite comparar políticas de forma controlada, útil en publicaciones o informes internos de laboratorio.
- Prototipado de tareas de pulsación en entornos de laboratorio: el modelo puede servir como punto de partida para tareas de contacto con botones en montajes similares, siempre con validación física previa.

## Benchmarks y rendimiento

Los datos de validación offline publicados por el autor comparan el checkpoint padre (contact v1, 3.360 actualizaciones) con el paso 10.000:

| Medida | Contact v1 (3.360) | Paso 10.000 |
|---|---:|---:|
| Alcanzó cualquiera de los botones desde una aproximación registrada, con límite de velocidad | 20/64 | 23/64 |
| Salió del hueco entre botones tras diez acciones con límite de velocidad | 26/32 | 29/32 |
| Alcanzó cualquiera de los botones desde el inicio de un episodio, hasta seis chunks | 8/32 | 19/32 |
| Salió de la cobertura de cámara registrada antes del contacto en replay de seis chunks | 24/32 | 13/32 |
| Punto final bruto dentro de la región de algún botón en el fotograma marcado | 17/96 | 39/96 |
| Error absoluto medio de altura en el fotograma marcado | 18,5 mm | 8,1 mm |
| Error de altura medio con signo (positivo es por encima) | -13,6 mm | -1,1 mm |
| Punto final bruto más de 8 mm por debajo de la altura demostrada | 57/96 | 24/96 |
| Punto final bruto más bajo relativo a la altura demostrada | -61,1 mm | -26,1 mm |

El autor advierte que el contacto geométrico se define como que la punta predicha quede a menos de 12 mm en horizontal y 8 mm en vertical de la referencia del botón, y que no se ha medido contacto físico ni fuerza con estos pesos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable en una política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4,14 mil millones de parámetros en safetensors y un repo de 9,4 GB, una carga en precisión completa requiere del orden de 16 GB de VRAM; en fp16 o bf16, alrededor de 8-9 GB; en cuantizaciones de 8 bits, en torno a 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponibles en la información. Por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090 en fp16, y en A100 o H100 para entrenamiento o inferencia a mayor throughput.
- Cabe en GPU de consumo: probablemente sí en RTX 3090/4090 en fp16, aunque el autor no lo confirma.
- Opciones de despliegue: la librería es lerobot; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son adecuadas para una política de control motor.
- Latencia y throughput: la política emite comandos a 15 Hz según la model card; no se publican latencias medidas por paso de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b601-button-pi05-contact-10k | 4,14 mil millones | no disponible | Contacto con botones en brazo B601-RS | no disponible | Hugging Face, 0 descargas |
| b601-button-pi05-contact-v1 (checkpoint padre) | no disponible | no disponible | Misma tarea, 3.360 actualizaciones | no disponible | Hugging Face |
| Políticas π0.5 de Physical Intelligence | no disponible | no disponible | Manipulación robótica general | no disponible | no disponible en esta búsqueda |

No se dispone de información sobre otros modelos comparables de la misma categoría (políticas π0.5 ajustadas para brazos B601-RS) en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Validación exclusivamente offline: el autor indica explícitamente que no se ha medido contacto físico ni fuerza con estos pesos.
- Replays con supuestos ideales: todas las trazas de replay comparten un único diseño de montaje y asumen seguimiento ideal de las articulaciones, lo que limita la generalización a otros montajes.
- Cobertura de cámara limitada: en el replay de seis chunks, 13 de 32 intentos del paso 10.000 salieron de la cobertura de cámara registrada antes del contacto.
- Sesgo de altura residual: aunque el error medio con signo baja de -13,6 mm a -1,1 mm, el punto final más bajo sigue estando 26,1 mm por debajo de la altura demostrada, lo que indica tendencia a quedarse corto en algunos casos.
- Tarea muy específica: el modelo está entrenado para tocar dos botones rojos concretos; no se documenta transferencia a otras tareas, objetos o brazos.
- Idiomas no documentados: el prompt textual no tiene cobertura idiomática declarada.
- Dataset pequeño: 1.460 observaciones de 65 episodios, con posibles problemas de sobreajuste al montaje y a las condiciones de iluminación del laboratorio.
- Sin benchmarks estándar: no hay resultados en MMLU, HumanEval ni similares, lo que impide comparaciones con modelos de lenguaje.
- Riesgo de alucinación motora: como toda política de imitación, puede generar comandos plausibles pero incorrectos fuera de la distribución de entrenamiento; requiere supervisión y límites de seguridad en hardware real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thehanazhang/b601-button-pi05-contact-10k
- Checkpoint padre: https://huggingface.co/thehanazhang/b601-button-pi05-contact-v1
- Pesos del padre (revisión concreta): https://huggingface.co/thehanazhang/b601-button-pi05-contact-v1/tree/ac422e07b0b7c3d625686468b228de441eefa906
- Dataset de entrenamiento: https://huggingface.co/datasets/thehanazhang/b601-button-press-pi05
- Revisión del dataset: https://huggingface.co/datasets/thehanazhang/b601-button-press-pi05/tree/7d36436053fc48d496fdac2ca55f3c7d2cf1b771
- Configuración de entrenamiento: train_config.json (en el repositorio del modelo)
- Métricas completas: metrics_summary.json (en el repositorio del modelo)
- Validación por sonda: validation.json (en el repositorio del modelo)
- Trazas de replay: limited_replay.json (en el repositorio del modelo)
- Contrato de inferencia: b601_contract.json (en el repositorio del modelo)
