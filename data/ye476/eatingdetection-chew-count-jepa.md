# ye476/EatingDetection-chew-count-jepa

## Resumen

EatingDetection-chew-count-jepa es un modelo de conteo de masticaciones a partir de senales de wearables, concretamente de dos pendientes inteligentes (izquierdo y derecho) que registran fotopletismografia (PPG) y acelerometria triaxial. Lo desarrolla el usuario ye476 y se publica como un artefacto de investigacion completo de un estudio con 10 participantes, orientado a la monitorizacion automatica de la conducta alimentaria. El modelo no es un LLM: es una red convolucional temporal (TCN) de serie temporal con una cabeza ordinal calibrada que predice el numero de masticaciones en ventanas de 12 segundos.

La relevancia del modelo reside en su precision a nivel de comida: con un ensemble de dos semillas alcanza un MAPE por comida del 5,175 % sobre 120 comidas, con una correlacion de Pearson de 0,994. El repositorio incluye tanto el tronco preentrenado con JEPA entre orejas (auto-supervisado, sin etiquetas) como el modelo final afinado con una perdida de calibracion condicionada al conteo, ademas de las predicciones puntuadas y las metricas de las diez particiones leave-one-subject-out (LOSO). Es un ejemplo interesante de aplicacion de JEPA a senales fisologicas multimodales y de calibracion para agregacion de conteos.

El modelo es pequeno (tronco convolucional con anchos de canal de 16, 32 y 24) y esta pensado para inferencia sobre ventanas de 4 canales x 600 muestras a 50 Hz, no para generacion de texto ni tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (tres bloques Conv1d-BatchNorm-ReLU) con pooling estadistico y cabeza ordinal; preentrenamiento JEPA entre orejas |
| Parametros totales | no disponible (el repo tiene 0,0 GB y no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 s a 50 Hz (600 muestras por canal) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pt`; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de senales, no de lenguaje) |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | PyTorch state dict (`.pt`); `cc1_fold{i}.pt` carga con `strict=True`; `trunk_fold{i}.pt` contiene solo los bloques 1-3 (21 tensores) |

## Arquitectura y entrenamiento

El modelo, denominado `WindowOrdinalTwoEarTCNv2` en el codigo, recibe dos entradas `x_self` y `x_other` de forma `(B, 4, 600)`, con canales `[ppg_green, acc_x, acc_y, acc_z]` a 50 Hz durante 12 segundos. Un tronco compartido entre ambas orejas aplica tres bloques Conv1d-BatchNorm-ReLU con tamanos de kernel 7, 5 y 5, dilataciones 1, 2 y 4, y anchos de canal 16, 32 y 24, lo que da un campo receptivo de 620 ms manteniendo la longitud temporal en 600. Cada oreja se agrega con concat(mean, max, std) sobre el tiempo (72 dimensiones por oreja), se concatenan ambas (144) y se pasa por fc1 (144 a 32), ReLU y una cabeza ordinal (32 a 40) con logits acumulativos P(count > k) para k = 0 a 39. La decodificacion usa count = suma de sigmoid(logit_k), redondeando para obtener un entero; el conteo por comida es la suma de los conteos por ventana.

El entrenamiento tiene dos etapas. La etapa 1 es un preentrenamiento auto-supervisado tipo JEPA entre orejas: el tronco codifica ventanas sincronizadas izquierda y derecha y el embedding agregado de cada oreja predice el embedding stop-gradient de la otra, en ambas direcciones, con terminos de varianza y covarianza estilo VICReg para evitar el colapso y sin target EMA. Se usan como maximo 40 epocas con paciencia 10 y parada temprana sobre la perdida JEPA de validacion; cada fold se preentrena solo con los participantes de su conjunto de entrenamiento. La etapa 2 inicializa el tronco desde la etapa 1 y afina todo el modelo con BCE sobre objetivos ordinales acumulativos mas un termino de calibracion condicionada al conteo con peso 16 sobre 6 bins de cuantiles del conteo real, que impone E[pred | true] = true. La seleccion de checkpoint se hace por MAPE minimo de conteo redondeado en validacion y luego por MAE.

## Capacidades

- Conteo de masticaciones por ventana de 12 segundos a partir de PPG y acelerometria de dos pendientes.
- Agregacion a nivel de comida sumando los conteos de ventana (unas 4 minutos por comida en el estudio).
- Procesamiento simetrico de dos orejas: cada ventana se puntua dos veces intercambiando las orejas (filas L y R).
- Salida ordinal calibrada: distribucion P(count > k) para k = 0 a 39, con conteo esperado y redondeo opcional.
- Inferencia sobre ventanas con ventana de contexto fija; no es un modelo autorregresivo ni generativo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye deteccion de ingesta: asume ventanas de comida con ground truth.

## Casos de uso

- Monitorizacion de conducta alimentaria en estudios de nutricion: el modelo cuenta masticaciones por comida con un MAPE del 5,175 % en el ensemble de dos semillas, suficiente para comparar patrones de ingesta entre participantes y alimentos.
- Wearables de salud: integracion en pendientes inteligentes para estimar la velocidad de ingesta y el numero de masticaciones en tiempo casi real, procesando ventanas de 12 s a 50 Hz.
- Investigacion en trastornos de la conducta alimentaria: cuantificar la tasa de masticacion como biomarcador objetivo en lugar de autoinformes, con la advertencia de que solo se valido en 10 participantes.
- Desarrollo de pipelines de analisis offline: re-scoring de predicciones por ventana con `report_full_metrics.py` para reproducir exactamente el 5,175240540623547 % reportado, util en replicacion cientifica.
- Transferencia a otras senales fisiologicas: el esquema JEPA entre dos modalidades sincronizadas mas cabeza ordinal calibrada sirve como plantilla para conteo de eventos en series temporales con etiquetas escasas.
- Evaluacion comparativa de tecnicas de calibracion: el repositorio incluye el ablation controlado que muestra que `cal_weight=16` mejora el MAPE por comida en 1,01 pp (6,19 a 5,18 %, t pareada = -3,15, p = 0,0017, n = 120), lo que lo hace util como referencia metodologica.
- Prototipado en hardware de consumo: al ser un TCN pequeno con ventanas de 600 muestras y 4 canales, es viable en microcontroladores o moviles para inferencia local, aunque no se publican latencias.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 12 s, LOSO y ventanas de comida con ground truth (120 comidas, 2.402 ventanas no solapadas):

| Metrica | Semilla 42 | Semilla 43 | Ensemble 2 semillas |
|---|---:|---:|---:|
| MAPE por comida (conteos redondeados y sumados) | 5,974 % | 5,694 % | 5,175 % |
| MAPE por comida (conteos continuos sumados) | 5,949 % | 5,752 % | 5,132 % |
| MAE por comida (masticaciones/comida) | 20,8 | 19,3 | 18,5 |
| Sesgo firmado por comida (masticaciones/comida) | -14,3 | -11,4 | -12,8 |
| Error por segundo (masticaciones/s) | 0,0828 | 0,0797 | 0,0733 |
| Pearson por comida | 0,993 | 0,993 | 0,994 |
| MAPE por ventana | 10,04 % | 10,03 % | 9,58 % |
| Pearson por ventana | 0,757 | 0,763 | 0,774 |

MAPE por participante del ensemble (por comida): P2 3,29; P3 4,18; P4 4,94; P5 7,16; P7 8,51; P8 8,07; P9 2,11; P10 3,65; P11 3,23; P12 6,61. La desviacion entre participantes es de 2,1 pp.

Ablation del preentrenamiento JEPA (cal_weight=16, semilla 42, un brazo de referencia en el mismo job): tronco inicializado aleatoriamente 6,588 %; tronco JEPA 6,407 %; tronco JEPA sin el termino de prediccion entre orejas 6,360 %. Los tres brazos caen dentro del ruido de aproximadamente 0,4 pp entre jobs, por lo que el preentrenamiento JEPA no se demuestra como ganancia. El beneficio establecido es la perdida de calibracion: -1,01 pp de MAPE por comida con el ensemble de dos semillas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un TCN pequeno con ventanas de 4 x 600 muestras y anchos de canal de 16, 32 y 24, por lo que la huella deberia ser de pocos MB, pero no se publican cifras.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer reciente deberia bastar, pero no se documenta.
- Cabe en GPU consumer: probablemente si, dado el tamano del tronco, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: PyTorch con los state dicts `.pt` (`cc1_fold{i}.pt` carga con `strict=True`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la informacion proporcionada modelos comparables de conteo de masticaciones con JEPA entre orejas y cabeza ordinal calibrada. No disponible.

## Limitaciones y advertencias

- Solo 10 participantes: los resultados en conjuntos mayores no fueron producidos por estos pesos.
- Los conteos se evaluan sobre ventanas de comida con ground truth; no hay detector de ingesta delante y el modelo no genera tiempos de masticacion.
- El 5,1 % proviene del ensemble de dos semillas; cada semilla por separado obtiene 5,7-6,0 %.
- El preentrenamiento JEPA no muestra una ganancia establecida: los tres brazos del ablation caen dentro del ruido de aproximadamente 0,4 pp entre jobs.
- Sesgo firmado negativo de -12,8 masticaciones por comida en el ensemble, lo que implica subestimacion sistematica.
- Variabilidad entre participantes: MAPE por comida entre 2,11 % (P9) y 8,51 % (P7).
- Licencia "other" sin terminos detallados: no se aclaran las restricciones de uso comercial; conviene contactar con el autor antes de un despliegue en produccion.
- Sin datos de sesgo demografico, idioma ni robustez fuera de la poblacion del estudio.
- Repositorio con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ye476/EatingDetection-chew-count-jepa
