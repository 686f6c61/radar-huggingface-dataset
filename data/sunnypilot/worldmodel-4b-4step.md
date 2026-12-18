# sunnypilot/worldmodel-4B-4step

## Resumen

`sunnypilot/worldmodel-4B-4step` es un modelo de mundo (world model) para conduccion autonoma, derivado por destilacion de `commaai/worldmodel-4B`. Lo publica el proyecto sunnypilot, una bifurcacion de openpilot de comma.ai. El modelo genera predicciones visuales de escenas de trafico a partir de datos de conduccion real del dataset `commaai/comma5k`.

Su aportacion principal es la reduccion del coste de inferencia: el modelo base emplea 15 pasos de muestreo con classifier-free guidance (CFG 2), mientras que esta version destilada genera la prediccion en 4 pasos. Segun la model card, la calidad medida en PSNR frente a video real se mantiene o incluso mejora a horizontes cortos (0,2 s y 2 s) y solo empeora ligeramente a 5 s, lo que lo hace mas viable para despliegue en tiempo real sobre hardware de vehiculo.

El identificador indica un tamano nominal de 4B parametros, pero el recuento no esta verificado en la informacion disponible. El repositorio ocupa 3,2 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mundo generativo para video de conduccion; arquitectura interna no detallada en la model card) |
| Parametros totales | 4B nominales segun el identificador; recuento sin verificar |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a video, no a texto) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 3,2 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se sabe que es un modelo de mundo para conduccion entrenado sobre `commaai/comma5k`, un dataset de clips de video de conduccion real de comma.ai, y que deriva de `commaai/worldmodel-4B` mediante destilacion de un muestreador de 15 pasos a uno de 4 pasos.

El proceso de destilacion reduce el numero de pasos de difusion o muestreo necesarios por prediccion, lo que disminuye de forma directa la latencia de inferencia. La evaluacion publicada compara PSNR frente al video real en 24 clips reservados (held-out): a 0,2 s el modelo de 4 pasos obtiene 33,28 dB frente a 32,55 dB del base de 15 pasos con CFG 2; a 2 s obtiene 25,37 dB frente a 24,49 dB; y a 5 s obtiene 21,22 dB frente a 21,97 dB. No se indica si hubo RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens o clips de entrenamiento.

## Capacidades

- Generacion de predicciones visuales de escenas de conduccion a partir de observaciones previas (modelo de mundo de video).
- Prediccion a multiples horizontes temporales: se reportan metricas a 0,2 s, 2 s y 5 s.
- Generacion en 4 pasos de muestreo, frente a los 15 pasos del modelo base.
- Escenarios documentados en la model card mediante imagenes y videos: trayectoria registrada (logged path), deriva a 1 m (drift_1m), cambios de carril a 3,5 m y a 5 m.
- No se documentan capacidades de texto, tool calling, agentes ni multilingues; el modelo es de dominio visual y conduccion.

## Casos de uso

- Simulacion de escenarios de conduccion para validacion de planificadores: el modelo genera futuros visuales plausibles a partir de un estado observado, lo que permite probar decisiones de planificacion (cambios de carril, deriva lateral) sin necesidad de rodaje real.
- Generacion de datos sinteticos para aumento de dataset: a partir de clips de `comma5k` se pueden producir variantes de escenas (deriva de 1 m, cambios de carril de 3,5 m y 5 m) para entrenar o evaluar modelos de percepcion.
- Evaluacion de modelos de mundo en investigacion: la metrica PSNR a 0,2 s, 2 s y 5 s sobre clips reservados permite comparar variantes destiladas frente al modelo base de 15 pasos.
- Inferencia en vehiculo o en hardware embebido: al requerir solo 4 pasos de muestreo frente a 15, reduce la carga computacional por prediccion, lo que facilita su integracion en pipelines de asistencia a la conduccion.
- Investigacion sobre destilacion de muestreadores: sirve como referencia reproducible de como destilar un modelo de mundo de 15 a 4 pasos manteniendo PSNR a corto y medio plazo.
- Analisis de degradacion temporal: los datos a 5 s (21,22 dB frente a 21,97 dB del base) permiten estudiar el compromiso entre velocidad de inferencia y fidelidad a largo horizonte en tareas de prediccion de trayectoria.

## Benchmarks y rendimiento

| PSNR vs real (dB), 24 clips reservados | 0,2 s | 2 s | 5 s |
|---|---|---|---|
| commaai/worldmodel-4B, 15 pasos, CFG 2 | 32,55 | 24,49 | 21,97 |
| este modelo, 4 pasos | 33,28 | 25,37 | 21,22 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo no es de texto y la unica metrica reportada es PSNR sobre video de conduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 3,2 GB, pero no se especifica el formato de pesos ni la precision, por lo que no se puede derivar una cifra fiable de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni frameworks de difusion o video).
- Latencia y throughput estimados: no disponible; la unica referencia es la reduccion de 15 a 4 pasos de muestreo, que implica una disminucion proporcional del coste por prediccion, sin cifras absolutas publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos de muestreo | PSNR 0,2 s | PSNR 2 s | PSNR 5 s | Licencia |
|---|---|---|---|---|---|---|
| sunnypilot/worldmodel-4B-4step | 4B nominales (sin verificar) | 4 | 33,28 dB | 25,37 dB | 21,22 dB | MIT |
| commaai/worldmodel-4B | 4B nominales (sin verificar) | 15 (CFG 2) | 32,55 dB | 24,49 dB | 21,97 dB | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse sobre `comma5k` (conduccion real de comma.ai), heredara las condiciones de captura, geografia y estilo de conduccion presentes en ese dataset.
- Riesgo de alucinacion visual: como modelo generativo, las predicciones pueden ser plausibles pero no fieles a la realidad; el PSNR cae de 33,28 dB a 0,2 s hasta 21,22 dB a 5 s, lo que indica degradacion notable a horizontes largos.
- A 5 s el modelo destilado rinde peor que el base (21,22 dB frente a 21,97 dB), por lo que no es adecuado para predicciones a largo plazo sin validacion adicional.
- No se documentan idiomas ni capacidades de texto; no debe usarse como modelo de lenguaje.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base `commaai/worldmodel-4B` y del dataset `commaai/comma5k`, cuya licencia no se detalla en la informacion disponible.
- El recuento de parametros no esta verificado y el formato de pesos no se especifica; antes de integrarlo en produccion hay que confirmar el formato y las dependencias de inferencia.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnypilot/worldmodel-4B-4step
- Modelo base: https://huggingface.co/commaai/worldmodel-4B
- Dataset: https://huggingface.co/datasets/commaai/comma5k
- Video de ejemplo 0: https://huggingface.co/sunnypilot/worldmodel-4B-4step/resolve/main/assets/videos/0.mp4
- Video de ejemplo 1: https://huggingface.co/sunnypilot/worldmodel-4B-4step/resolve/main/assets/videos/1.mp4
