# neulab/muse-glimmer-30b-tbs-diag-dso

## Resumen

Muse-Glimmer-30B-TBS-Diag-DSO es un checkpoint de ajuste fino supervisado (SFT) de tipo diagnóstico, creado por el grupo NEU Lab a partir del modelo base meta-models/Muse-Glimmer-30B. No es un modelo de propósito general ni un resultado publicable: el autor lo describe explícitamente como un experimento de sobreajuste deliberado sobre tan solo 12 trayectorias de agente, entrenado durante 30 épocas con el único fin de verificar que su pipeline de entrenamiento, exportación, servicio y evaluación reproduce fielmente las trayectorias memorizadas.

El modelo resuelve un problema de ingeniería interna, no de capacidad: permite localizar en qué punto del pipeline (tokenización, plantilla de chat, conversión de pesos, servido) se producen desviaciones respecto a los identificadores de token exactos de las trayectorias originales. Por ello sus puntuaciones miden memorización, no competencia, y no deben interpretarse como indicador de rendimiento en tareas reales.

Técnicamente es un transformer denso de 29.776.626.688 parámetros (unos 29,8 mil millones) en precisión bf16, con pesos en safetensors y estructura de tensores idéntica a la del modelo base. El repositorio ocupa 59,6 GB. No se declaran idiomas soportados, pipeline ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia del modelo base Muse-Glimmer-30B); detalles internos no disponibles |
| Parámetros totales | 29.776.626.688 (29,8 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia distinta de las estándar; condiciones no detalladas) |
| Formato de pesos | safetensors (bf16), convertidos desde Megatron torch-DCP con TP4 |
| Modelo base | meta-models/Muse-Glimmer-30B (revisión a4e59da52a7bc87ae7251dd5545c0dd437c44b68) |
| Tamaño del repositorio | 59,6 GB |
| Fecha de creación | 2026-12-07 |

## Arquitectura y entrenamiento

El checkpoint conserva la arquitectura del modelo base Muse-Glimmer-30B: un transformer denso de aproximadamente 29,8 mil millones de parámetros. La conversión desde el formato Megatron torch-DCP (con paralelismo tensorial TP4) a safetensors de Hugging Face se realizó con el mismo conversor empleado en la exportación v2, manteniendo nombres de tensores, formas y dtype (bf16) idénticos a los del modelo base. La configuración, el tokenizador y la plantilla de chat también se copiaron del base.

El entrenamiento consistió en un SFT de parámetros completos sobre 12 trayectorias: 6 trayectorias exitosas del propio modelo base en el entorno OpenHands (con los identificadores exactos de prompt y salida del servidor) y 6 trayectorias exitosas de DeepSeek-V4.1-Flash en tareas difíciles de matemáticas y ciencia, reescritas como peticiones OpenHands y renderizadas con la plantilla de chat de Muse. Se entrenaron 30 épocas (360 filas, 90 actualizaciones, 11.312.850 tokens supervisados) con calentamiento lineal del learning rate durante las 7 primeras actualizaciones hasta 1e-5 y después constante, batch de 4, semilla 42 y recorte de gradiente de 1,0. Las 30 épocas equivalen a una época de Platoon sobre 360 filas dispuestas de modo que el recorrido equivale a 30 pasadas barajadas. El entrenamiento se ejecutó en AMD 8xMI350X (job 599408, run D-full). Se midió la NLL (log-verosimilitud negativa) de las 12 trayectorias de entrenamiento y de 38 trayectorias retenidas antes de la primera actualización y cada 10 épocas. Los datos de entrenamiento no se publican.

## Capacidades

- Generación de texto y razonamiento de agente heredados del modelo base, aunque condicionados por el sobreajuste extremo a 12 trayectorias.
- Reproducción paso a paso de las trayectorias de entrenamiento (objetivo principal del checkpoint).
- Ejecución de tareas en el entorno OpenHands, en la medida en que el modelo base lo permita.
- Soporte de tool calling y de razonamiento multi-paso: presumiblemente heredado del base, pero no verificado en este checkpoint.
- Capacidades multilingües: no disponibles.
- No se declaran modos especiales (thinking, visión, audio) en la información proporcionada.

## Casos de uso

- Verificación de pipelines de entrenamiento: comprobar que la tokenización, la plantilla de chat y el servidor de inferencia reproducen exactamente los identificadores de token de las trayectorias de referencia; el modelo está diseñado precisamente para que la reproducción sea medible.
- Depuración de conversión de pesos: al conservar nombres, formas y dtype del base, permite comparar tensores y detectar desviaciones introducidas por el conversor Megatron a safetensors.
- Validación de exportación y servido: comparar la salida del modelo servido con la salida esperada de las 12 trayectorias para aislar fallos en el stack de despliegue.
- Pruebas de regresión de evaluación: usar la NLL de las trayectorias de entrenamiento y de las 38 retenidas como señal de que el pipeline de evaluación mide lo que debe medir.
- Calibración de entornos de agente: ejecutar tareas OpenHands controladas para comprobar que el formateo de peticiones y la plantilla de chat se aplican de forma consistente.
- Estudio de dinámica de sobreajuste: analizar la curva de NLL a lo largo de 30 épocas para caracterizar el comportamiento de memorización en SFT de parámetros completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclaman resultados de benchmark y que las puntuaciones sobre las 12 tareas miden memorización, no capacidad. Las 12 tareas son colecciones de tareas de entrenamiento, no TBS ni TBS70.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 60 GB solo para pesos, más memoria para activaciones y caché KV; se requiere al menos una GPU de 80 GB o varias GPUs.
- GPU recomendadas: A100 80 GB, H100 80 GB, MI350X (familia usada en el entrenamiento, AMD 8xMI350X). Para cuantización a 8 bits o 4 bits, el requisito baja aproximadamente a 30 GB y 15-16 GB respectivamente, aunque no se han publicado cuantizaciones oficiales.
- GPU de consumo: no cabe en bf16 en ninguna GPU de consumo actual; con cuantización agresiva a 4 bits podría intentarse en GPUs de 24 GB, pero no hay artefactos publicados que lo confirmen.
- Opciones de despliegue: al ser safetensors compatibles con Hugging Face, puede servirse con vLLM, TGI o transformers; llama.cpp y Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| neulab/muse-glimmer-30b-tbs-diag-dso | 29,8 mil millones | No disponible | other | Hugging Face | Checkpoint de diagnóstico sobreajustado a 12 trayectorias |
| meta-models/Muse-Glimmer-30B | 29,8 mil millones (base) | No disponible | No disponible | Modelo base referenciado | Modelo de propósito general del que deriva el checkpoint |
| DeepSeek-V4.1-Flash | No disponible | No disponible | No disponible | Referenciado en la model card | Fuente de 6 de las trayectorias de entrenamiento |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sobreajuste deliberado: entrenado 30 épocas sobre 12 trayectorias con el objetivo de llevar la pérdida a casi cero; no es un modelo de resultado ni debe usarse en producción.
- Las puntuaciones sobre las tareas de entrenamiento miden memorización, no capacidad; no son extrapolables a tareas nuevas.
- Las 12 tareas son colecciones de tareas de entrenamiento, no TBS ni TBS70.
- Los datos de entrenamiento no se publican, lo que impide auditar la composición del dataset.
- Licencia "other": no se detallan condiciones de uso comercial; es necesario consultar los términos del modelo base y del autor antes de cualquier uso.
- Idiomas soportados no declarados; riesgo de comportamiento inconsistente fuera del inglés técnico de las trayectorias.
- Riesgo elevado de alucinación y de reproducción literal de trayectorias memorizadas fuera de contexto.
- No se han publicado cuantizaciones, benchmarks ni artefactos de despliegue; cualquier uso en producción requeriría validación propia.
- El modelo base pertenece a meta-models y su licencia y condiciones pueden imponer restricciones adicionales.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/neulab/muse-glimmer-30b-tbs-diag-dso)
- Modelo base: meta-models/Muse-Glimmer-30B (revisión a4e59da52a7bc87ae7251dd5545c0dd437c44b68), sin URL directa en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
