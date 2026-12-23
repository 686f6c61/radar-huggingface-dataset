# rbk418-2002/expressivity-research

## Resumen

`rbk418-2002/expressivity-research` (nombre interno del proyecto: **a5frontier**) no es un modelo de lenguaje generativo al uso, sino un paquete de investigación que contiene una batería de pequeños transformers entrenados para estudiar la **expresividad** de redes neuronales en tareas de composición de prefijos sobre grupos finitos: el grupo alternante A5 (no resoluble) y el grupo simétrico S3 (resoluble). El autor, `rbk418-2002`, publica el código de entrenamiento, los scripts de evaluación y los checkpoints resultantes en un repositorio de Hugging Face de 1,6 GB.

El objetivo científico es medir la llamada **frontera** (*frontier*): el número de posiciones iniciales de una secuencia que el modelo predice con una precisión muestreada de al menos 0,99 dentro de la longitud de entrenamiento, y comprobar cómo escala esa frontera con la profundidad de la red (hipótesis de trabajo: frontera ~ k^d). El barrido completo comprende 63 modelos (A5: 3 profundidades × 3 longitudes × 3 semillas; S3: 3 × 4 × 3) entrenados en Modal como seis trabajos de GPU, más un experimento separado de convergencia de 24 modelos con longitud de entrenamiento 64 y validación 128.

Su relevancia es metodológica: ofrece un protocolo reproducible (entrenamiento en FP32 con matmuls TF32, validación estricta en FP32 sobre 50.000 secuencias, intervalos de Wilson puntuales, conjunto de test retenido de 100.000 secuencias) para estudiar límites de expresividad y generalización en transformers pequeños, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (`StackedTransformer` para el barrido; `Transformer` de referencia con puntos de hook y `run_with_cache` para análisis por modelo) |
| Parametros totales | no disponible (no se publica el recuento por modelo; el repo pesa 1,6 GB e incluye 63+24 checkpoints) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Variable por configuración: longitudes de entrenamiento del barrido (3 en A5, 4 en S3) y 64 en el experimento de convergencia; validación hasta 128 |
| Tipos de cuantizacion | no disponible (checkpoints en FP32; no se documenta cuantización) |
| Idiomas soportados | no aplica (tarea simbólica sobre grupos finitos; no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.safetensors` (checkpoints por paso, p. ej. `weights/step_002000.safetensors`) y `.pt` (estado del optimizador, `state/step_002000.pt`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer estándar de tipo decoder. En el barrido, cada trabajo de GPU entrena simultáneamente 9 o 12 modelos empaquetados en un único `StackedTransformer`: los miembros **no comparten** pesos, gradientes, clipping ni estado del optimizador, y las longitudes de entrenamiento más cortas se gestionan mediante *loss masking*. Existe además un `Transformer` de referencia con puntos de hook y `run_with_cache` para inspección por modelo mediante `a5frontier.checkpoint.load_unstacked(path)`.

Los datos son secuencias de composición de prefijos generadas sobre A5 y S3. El experimento de convergencia T64 entrena 24 modelos (A5 y S3, profundidades 1 a 4, tres semillas independientes por trabajo de GPU) con longitud de entrenamiento 64 y validación 128, en FP32 con matmuls TF32; cada pasada de validación es FP32 estricto sobre 50.000 secuencias muestreadas. El protocolo es escalonado: `--stop-after 2000` produce el checkpoint piloto de infraestructura y `--stop-after 100000` el checkpoint de presupuesto común solo para validación; el *plateau stopping* no es elegible antes del paso 150.000. El entrenamiento nunca lee el conjunto retenido de 100.000 secuencias, que solo puede evaluarse tras congelar `selection_manifest.json`. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Predicción de secuencias de composición de prefijos sobre grupos finitos (A5 y S3), con métrica principal de frontera de prefijo contiguo al 99 % y métrica secundaria al 99,9 %, ambas con topes de 64 y 128.
- Evaluación de precisión por posición: el índice `j` del array de precisión corresponde a longitud de prefijo `j + 1`, excluyendo BOS; la frontera es el número de posiciones iniciales consecutivas que superan el umbral inclusivo.
- Entrenamiento y validación reproducibles con configuración declarativa (`configs/`), incluyendo pilotos de 5.000 pasos y barridos completos.
- Ejecución orquestada en Modal con reanudación tras interrupción (`--stop-after` y reanudación con el mismo comando sin esa bandera).
- Estimación de coste por GPU-hora y por pasos (`scripts/estimate_cost.py`), con registro de tiempos de reloj y de eventos CUDA en `validation_timing.jsonl`.
- Análisis de modelos individuales mediante carga desempaquetada (`--unstack`), hooks y caché de activaciones.
- Suite de tests en CPU (unos 10 s) y ejecución local de humo de 200 pasos que verifica todos los ficheros de salida.
- No soporta tool calling, agentes, visión, audio, ni capacidades multilingües: no es un modelo de propósito general.

## Casos de uso

- **Estudio de escalado de expresividad en profundidad**: entrenar el barrido de 63 modelos y ajustar la relación frontera ~ k^d por grupo (A5 frente a S3) para contrastar si la no resolubilidad del grupo limita la composición aprendida.
- **Investigación en generalización fuera de longitud**: usar el protocolo T64 (entrenamiento 64, validación 128) para medir hasta dónde extrapola un transformer pequeño más allá de su longitud de entrenamiento, con validación en FP32 estricto.
- **Reproducción de experimentos en la nube**: lanzar los seis trabajos de GPU en Modal con `configs/sweep.yaml`, descargar resultados con `scripts/download.py --sweep sweep --unstack` y resumir con `scripts/summarize.py`.
- **Auditoría de protocolo estadístico**: reutilizar el código de intervalos de Wilson puntuales, la comprobación de precisión y el congelado de decisiones mediante `selection_manifest.json` como plantilla para experimentos con conjunto retenido.
- **Análisis mecanicista de modelos pequeños**: cargar un miembro con `load_unstacked` y usar `run_with_cache` y hooks para inspeccionar activaciones por capa y posición en tareas de composición.
- **Planificación de presupuesto de cómputo**: proyectar el coste del experimento completo a partir de `validation_timing.jsonl` y `estimate_cost.py --steps 100000`, separando el coste de validación del de entrenamiento.
- **Validación de infraestructura de entrenamiento**: ejecutar el smoke run local de 200 pasos y los tests de CPU como comprobación previa antes de gastar GPU-hora en Modal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las métricas que el propio proyecto calcula (frontera de prefijo contiguo al 99 % y al 99,9 %, con topes 64 y 128, y precisión muestreada por posición sobre 50.000 secuencias de validación), pero no incluye valores numéricos de esos resultados.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. Los modelos son transformers pequeños entrenados en FP32; el repositorio completo ocupa 1,6 GB, pero no se publica el tamaño por checkpoint ni la VRAM necesaria.
- **GPU recomendadas**: el entrenamiento se ejecuta en Modal; la model card menciona H100 para el cálculo de coste de las pasadas de validación (`--steps 100000`), lo que indica que los trabajos se lanzaron sobre H100.
- **GPU de consumo**: no se documenta. Por el tamaño del repositorio y el uso de FP32, es plausible que los modelos individuales quepan en GPU de consumo, pero no hay dato confirmado en la información disponible.
- **Opciones de despliegue**: no es un modelo de servicio. El uso previsto es ejecución de scripts Python (`scripts/run_local.py`, `scripts/summarize.py`, `scripts/download.py`) y entrenamiento con `modal run modal_app.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible. Solo se registran tiempos de reloj y de eventos CUDA de las pasadas de validación en `validation_timing.jsonl`, sin cifras publicadas.

## Comparativa con modelos similares

No disponible. Se trata de un artefacto de investigación sobre expresividad en grupos finitos, sin modelos comparables identificados en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto libre, no responde instrucciones y no sirve para tareas de NLP, código o diálogo.
- Las fronteras reportadas son **fronteras empíricas muestreadas**, no cotas certificadas; los intervalos de Wilson son puntuales, no simultáneos.
- La licencia no está declarada en la información disponible, por lo que el uso comercial queda sin autorización explícita.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de revisión por pares ni de validación externa de los resultados.
- El protocolo exige no leer el conjunto retenido de 100.000 secuencias hasta congelar `selection_manifest.json`; cualquier evaluación que lo haga antes invalida la comparación.
- El *plateau stopping* está deshabilitado antes del paso 150.000, de modo que los checkpoints intermedios (2.000 y 100.000 pasos) no representan modelos convergidos.
- Los pesos se distribuyen en FP32 y el entrenamiento usa TF32 en las matmuls, con validación en FP32 estricto; mezclar precisiones en la evaluación puede alterar la métrica de frontera.
- No se documentan sesgos, riesgos de alucinación ni cobertura multilingüe porque el dominio es simbólico y cerrado; esos caveats no aplican, pero tampoco existe garantía de robustez fuera de la distribución de secuencias generadas.

## Enlaces

- Hugging Face: https://huggingface.co/rbk418-2002/expressivity-research
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información proporcionada.
