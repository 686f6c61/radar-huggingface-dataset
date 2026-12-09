# neulab/muse-glimmer-30b-tbs-seen1

## Resumen

Muse-Glimmer-30B-tbs-seen1 es un checkpoint de ajuste fino supervisado (SFT) de tipo investigación, derivado del modelo base meta-models/Muse-Glimmer-30B. Lo publica el laboratorio neulab y su propósito no es ofrecer un modelo de propósito general, sino medir experimentalmente si el ajuste sobre las propias trayectorias exitosas del modelo base eleva su tasa de éxito en un conjunto reducido de tareas. El autor lo declara explícitamente como un artefacto de experimento interno y no como un modelo de resultados.

El modelo conserva la arquitectura, el tokenizador, la plantilla de chat y el dtype (bf16) del modelo base, con 29.776.626.688 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de 30B. El repositorio ocupa 59,6 GB y los pesos se distribuyen en formato safetensors, con nombres y formas de tensor idénticos a los del modelo base.

Su relevancia es metodológica más que de producto: documenta con detalle un ciclo de autoentrenamiento (self-training) sobre trayectorias propias de un agente OpenHands, con hiperparámetros, presupuesto de tokens supervisados y procedimiento de conversión desde Megatron. No se han publicado resultados de benchmarks ni datos de capacidades generales, por lo que debe tratarse como material de estudio reproducible, no como un modelo listo para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base meta-models/Muse-Glimmer-30B; no se detalla en la información proporcionada) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; consultar términos del modelo base) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base (no se confirma si es un transformer denso, un MoE o una arquitectura híbrida). Lo que sí se documenta es que este checkpoint es un ajuste fino de parámetros completos (full-parameter SFT) sobre meta-models/Muse-Glimmer-30B, revisión base a4e59da52a7bc87ae7251dd5545c0dd437c44b68, y que tras la conversión los nombres, formas y dtype de los tensores son idénticos a los del base, con config, tokenizador y plantilla de chat copiados.

El entrenamiento se realizó sobre las propias trayectorias exitosas del modelo base en OpenHands, seleccionadas con recompensa 1 del evaluador de la tarea y finalización limpia, en 28 tareas del pool de entrenamiento cuya tasa de éxito base medida estaba entre 0,1 y 0,8 (4 muestras por tarea a temperatura 1). Se recogieron hasta 3 trayectorias por tarea: 72 trayectorias y 134 secuencias, con 3 épocas que equivalen a 402 filas y 26 actualizaciones, sumando 6.249.060 tokens supervisados. Los hiperparámetros incluyen learning rate con warmup lineal en las 2 primeras actualizaciones hasta 2e-06 y decaimiento lineal posterior, batch de 16 (una secuencia por microbatch), Adam con beta1 0,9, beta2 0,95, eps 1e-08, weight decay 0,017, grad clip 1,0 y semilla 42. El cómputo se ejecutó en AMD 8xMI350X (job 601883, run S-full). La conversión pasó de Megatron torch-DCP (TP4) a safetensors de HF con el mismo conversor que la exportación v2, y el repositorio incluye un export-manifest.json con sha256 por fichero y cambio relativo de pesos por tensor respecto al base. Los datos de entrenamiento no se publican.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base; no se documentan evaluaciones específicas en este checkpoint.
- Ejecución de tareas de agente: el entrenamiento se hizo sobre trayectorias OpenHands, por lo que el modelo está expuesto a formato de agente con prompts de servidor y salidas de herramientas.
- Tool calling / function calling: implícito en el formato de trayectorias OpenHands empleado durante el SFT, aunque no se detalla el esquema exacto de herramientas.
- Razonamiento multi-paso: el modelo base resolvía las 28 tareas con tasas entre 0,1 y 0,8, lo que indica capacidad de completar episodios multi-paso en ese subconjunto.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, modo thinking): no disponible.
- Ajuste específico: el checkpoint está optimizado para las 28 tareas del pool de entrenamiento; su rendimiento fuera de ellas no está caracterizado.

## Casos de uso

- Estudio de autoentrenamiento en agentes: sirve para reproducir y analizar si el SFT sobre trayectorias exitosas propias mejora la tasa de éxito en las mismas tareas, comparando contra el modelo base con el mismo evaluador.
- Investigación sobre sobreajuste a tareas: permite medir la brecha entre el rendimiento en las 28 tareas vistas y el rendimiento en tareas no vistas, usando el export-manifest.json para auditar los cambios de pesos.
- Análisis de dinámica de pesos: el manifiesto con cambio relativo por tensor facilita estudiar qué capas se mueven más con un presupuesto de 6,25M de tokens supervisados y 26 actualizaciones.
- Reproducción de pipelines Megatron a HF: el procedimiento de conversión documentado (torch-DCP TP4 a safetensors bf16) es útil como referencia para equipos que exportan checkpoints entrenados en Megatron.
- Evaluación de agentes en OpenHands: el checkpoint puede usarse como variante de referencia en arneses de evaluación de agentes que ya integren el modelo base, siempre etiquetando los resultados como específicos de las tareas de entrenamiento.
- Docencia y formación: como ejemplo didáctico de un experimento controlado de SFT con datos sintéticos propios, hiperparámetros explícitos y trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no reclama resultados de benchmark y que las puntuaciones en las 28 tareas de entrenamiento no miden capacidad general. Tampoco se aportan métricas de la mejora observada respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 60 GB solo para pesos (29,78B parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda 80 GB o más por GPU para contexto largo.
- Cuantización: no se documentan cuantizaciones oficiales; al ser safetensors bf16, sería necesario generar versiones GGUF/AWQ/GPTQ por cuenta propia, sin garantía de calidad.
- GPU recomendadas: A100 80 GB, H100 80 GB, MI300X/MI350X (familia AMD usada en el entrenamiento) para inferencia en bf16; configuraciones multi-GPU con tensor parallelism para mayor contexto o throughput.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bf16; requeriría cuantización agresiva (por ejemplo, 4 bits) para acercarse a 16-24 GB, con degradación no evaluada.
- Opciones de despliegue: vLLM, TGI o SGLang para safetensors bf16; llama.cpp/Ollama solo tras conversión a GGUF, que no está publicada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-seen1 | 29,78B | no disponible | sin benchmarks publicados | other | Hugging Face (repo público) |
| meta-models/Muse-Glimmer-30B (base) | ~30B (según checkpoint derivado) | no disponible | no disponible | no disponible | referenciado como base |
| Alternativas de 30B de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente sobre modelos comparables de la misma categoría para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo declara un artefacto de experimento interno y no un modelo de resultados; no debe presentarse como modelo de propósito general.
- Sesgo de evaluación: las puntuaciones en las 28 tareas de entrenamiento no miden capacidad general y están contaminadas por construcción (se entrenó sobre trayectorias exitosas de esas mismas tareas).
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni métricas de agente comparables; cualquier afirmación de rendimiento carece de respaldo.
- Datos no publicados: las trayectorias de entrenamiento no se liberan, lo que limita la reproducibilidad completa del experimento.
- Riesgo de sobreajuste: con 26 actualizaciones y 6,25M de tokens supervisados sobre 28 tareas, es esperable un ajuste estrecho a esos dominios y un comportamiento degradado fuera de ellos.
- Idiomas y contexto: no se documentan, por lo que no pueden asumirse capacidades multilingües ni ventanas de contexto concretas.
- Licencia: "other" con términos no detallados en la información disponible; es imprescindible revisar la licencia del modelo base antes de cualquier uso comercial.
- Alucinación y sesgos: no evaluados en este checkpoint; deben asumirse los del modelo base, que tampoco están documentados aquí.
- Producción: no recomendado para despliegues productivos sin una evaluación propia exhaustiva y sin una licencia verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neulab/muse-glimmer-30b-tbs-seen1
- Modelo base referenciado: meta-models/Muse-Glimmer-30B (no se proporciona URL directa en la información disponible)
- Manifiesto de exportación: export-manifest.json dentro del repositorio de Hugging Face
- Paper, blog, repositorio de código o demo: no disponible
