# sunnypilot/pose-plan-model

## Resumen

`sunnypilot/pose-plan-model` es un modelo de planificación de trayectorias para conducción autónoma desarrollado por sunnypilot (proyecto de código abierto de la comunidad de openpilot). Con 4,5 millones de parámetros, predice el plan de 33x15 puntos que utiliza openpilot a partir de cinco anclas futuras de la trayectoria y el estado ego-motion del vehículo (velocidad, velocidad de guiñada y aceleración). El modelo devuelve en una sola llamada tanto el volante como la aceleración, y no genera frames de imagen.

Su relevancia radica en que ofrece una alternativa ligera (18 MB por checkpoint, 0,47 ms por plan en un hilo de CPU) al worldmodel-4B de comma.ai para simuladores y evaluación de planes, eliminando la dependencia de un modelo de visión de gran tamaño. Se distribuye junto con tres checkpoints de distintas semillas, código de inferencia y utilidades para extraer anclas de trayectos registrados. Según su informe de evaluación, supera a worldmodel-4B en 23 de 40 medidas, empata en 11 y queda por detrás en 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con rollout uniciclo y cabeza residual aprendida para aceleración; rama opcional para vertical, roll y pitch |
| Parametros totales | 4,5 millones (4.5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana temporal de planificación de 0,2 a 7,2 s; horizonte de salida 3 s) |
| Tipos de cuantizacion | No disponible (checkpoints en float32/float16 según `.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (modelo numérico de series temporales; no procesa texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), 18 MB por checkpoint |

## Arquitectura y entrenamiento

El backbone es un perceptrón multicapa (MLP) que realiza un rollout de modelo uniciclo (unicycle) para generar la secuencia de posiciones, velocidades, aceleraciones, orientaciones y derivadas de orientación del plan. Una cabeza residual aprendida corrige la aceleración, y una tercera rama opcional rellena las columnas de vertical, roll y pitch cuando se le proporcionan esas entradas. La entrada son anclas `(B, 5, 3)` en el marco del vehículo (metros hacia delante, metros a la derecha, radianes de heading), más velocidad, velocidad de guiñada y aceleración `(B,)`, y el instante temporal de la primera ancla (0,2 a 7,2 s). La salida es un tensor `(B, 33, 15)` muestreado en `t_i = 10 * (i/32)^2` s.

El modelo se entrenó sobre 498.000 minutos de ego-motion, sin imágenes (sin cámara, vehículo líder, semáforos ni señales). No se detalla la composición del dataset ni si se empleó RLHF o DPO; la pipeline declarada es `reinforcement-learning`, aunque el model card describe un entrenamiento supervisado sobre trayectorias. Se publican tres checkpoints con la misma configuración de entrenamiento pero distinta semilla (`plan_seed0.pt`, `plan_seed1.pt`, `plan_seed2.pt`).

## Capacidades

- Generación de un plan de trayectoria `(B, 33, 15)` compatible con el formato de salida `plan` de commaai/worldmodel-4B.
- Cálculo de curvatura, aceleración y punto de parada a partir del plan (vía `readout.py`).
- Cabeza residual para corregir aceleración.
- Rama opcional para vertical, roll y pitch cuando se proporcionan sus entradas.
- Entrada de anclas extraídas de un trayecto registrado (`anchors.py`) y de un estado de vehículo en entorno simulado.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de código, matemáticas, visión ni audio.
- No genera frames de imagen, lo que permite ejecutarlo junto a cualquier simulador.

## Casos de uso

- Simulación de bucle cerrado junto a un simulador de conducción: el modelo produce el plan a 0,47 ms en un hilo de CPU, permitiendo ciclos de simulación a alta frecuencia sin depender de una GPU.
- Evaluación comparativa frente a worldmodel-4B: permite medir diferencias en curvatura, aceleración y heading en 40 medidas documentadas para calibrar otros modelos de planificación.
- Generación de datasets sintéticos de trayectorias: dado un estado de vehículo y anclas de una carretera, se puede muestrear el plan de openpilot 256 veces en 18,8 ms para construir pares (estado, plan).
- Validación de cargadores y anclas: utilidades como `drive_from_motion` y `rolling_anchors` permiten comprobar que las anclas futuras se extraen correctamente de trayectos registrados antes de entrenar con ellas.
- Reconstrucción de trayectorias a partir de ego-motion sin cámara: útil en escenarios de privacidad o de sensores reducidos, donde solo se dispone de velocidad, giro y aceleración.
- Análisis offline de trayectorias registradas: la salida 33x15 y las funciones de lectura permiten estudiar la curvatura y la aceleración esperadas frente a las reales en logs de conducción.
- Control de prototipos en simulación (no en vehículo real) para estudiar el comportamiento del modelo uniciclo y de la cabeza residual ante condiciones cambiantes.

## Benchmarks y rendimiento

No hay tablas numéricas de benchmarks estándar publicadas en la información disponible. El model card cita un informe de evaluación contra worldmodel-4B con los siguientes resultados agregados:

| Medida | Resultado frente a worldmodel-4B |
|---|---|
| Mejor en | 23 de 40 medidas |
| Igual en | 11 de 40 medidas |
| Peor en | 6 de 40 medidas |
| Error de heading a 3 s | 0,86° en pose-plan-model frente a 0,42° en worldmodel-4B |
| Latencia por plan | 0,47 ms (1 hilo CPU, Ryzen 9 9950X) |
| Latencia en lote | 18,8 ms para 256 planes |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/GVRAM estimada: no aplica, el modelo corre en CPU. El tamaño por checkpoint es 18 MB; con 4,5M parámetros y float32 ocupa aproximadamente 18 MB de RAM.
- GPU recomendadas: no necesaria; opcionalmente cualquier GPU con PyTorch para procesamiento en lote.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en cualquier equipo actual, ya que el modelo es de 18 MB.
- Despliegue: el model card solo documenta inferencia directa con PyTorch (`load_model`). No se mencionan exportaciones a vLLM, llama.cpp, Ollama ni TGI (son herramientas de inferencia de modelos de lenguaje, no aplican aquí).
- Latencia: 0,47 ms por plan en un hilo de CPU sobre Ryzen 9 9950X; 18,8 ms para 256 planes.

## Comparativa con modelos similares

| Modelo | Parámetros | Salida | Licencia | Notas |
|---|---|---|---|---|
| sunnypilot/pose-plan-model | 4,5M | Plan 33x15 stadístico, 1 llamada | MIT | 0,47 ms por plan en CPU; sin frames; mejor en 23/40 medidas frente a worldmodel-4B |
| commaai/worldmodel-4B | No disponible en la información | Plan `plan` 33x15 | No disponible | Referencia de evaluación; error de heading a 3 s de 0,42° frente a 0,86° |
| Otros modelos de planificación | No disponible | No disponible | No disponible | No hay más comparables en la información proporcionada |

## Limitaciones y advertencias

- Solo para entrenamiento y simulación: requiere poses futuras como entrada y no ve cámara, vehículo líder, semáforos ni señales.
- Riesgo de rebase de parada: un coche que se detuvo 3 a 5 m antes puede rodar más de 0,3 m más allá de la parada del conductor en el 14 a 19 % de los recorridos con anclas a 1 s.
- El heading del plan a 3 s tiene aproximadamente el doble de error que worldmodel-4B (0,86° frente a 0,42°).
- No procesa texto ni idiomas: no es un modelo de lenguaje, por lo que las limitaciones habituales de sesgos lingüísticos no aplican, pero tampoco tiene capacidades de razonamiento o tool calling.
- Licencia MIT: permite uso comercial y modificación con atribución; no impone restricciones adicionales.
- Trabajo de la comunidad: las descargas y likes son 0 en la fecha de captura (2026-12-27), y no se proporciona información sobre pruebas en vehículo real o en condiciones adversas.
- Depende de que las anclas se seleccionen por tiempo y no por la posición más cercana; un uso incorrecto de `anchors.py` produce planes inválidos.
- No se documentan cuantizaciones disponibles; si se necesita menor huella, no hay versiones publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/sunnypilot/pose-plan-model
- Informe de evaluación contra worldmodel-4B: https://huggingface.co/spaces/sunnypilot/pose-plan-model-report
- Modelo de referencia comma.ai/worldmodel-4B: https://huggingface.co/commaai/worldmodel-4B
- `USAGE.md` (referenciado en el repositorio): https://huggingface.co/sunnypilot/pose-plan-model/blob/main/USAGE.md
