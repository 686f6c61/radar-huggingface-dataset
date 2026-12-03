# thebenmerlin/Vigil

## Resumen

Vigil es un detector de objetos basado en YOLO11, desarrollado por el usuario thebenmerlin y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo preentrenado `yolo11s.pt` de Ultralytics sobre el conjunto de datos VisDrone2019-DET, especializado en la deteccion de peatones, personas, bicicletas, motocicletas y vehiculos de carretera en imagenes aereas captadas por drones. El modelo se distribuye principalmente en formato ONNX para su ejecucion en CPU mediante ONNX Runtime, con un tamano de fichero de aproximadamente 38 MB.

El modelo aborda el problema de la deteccion de objetos en escenarios de vigilancia aerea, donde los objetos son pequenos y la densidad es alta. Con 50 epocas de entrenamiento a 960 pixeles de resolucion y un conjunto de 10 clases (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor), Vigil alcanza un mAP@0.5 de 0.3719 en el split test-dev de VisDrone2019-DET. Es relevante para investigadores y desarrolladores que necesitan un punto de partida reproducible y con metricas detalladas para flujos de trabajo de vigilancia con dron, siempre con supervision humana.

La ficha tecnica del autor incluye informacion exhaustiva sobre calibracion de confianza, paridad entre PyTorch y ONNX, latencias medidas y desglose de precision por clase y por tamano de objeto, lo que facilita la evaluacion rigurosa antes de su adopcion. La licencia AGPL-3.0 y las restricciones del dataset VisDrone limitan su uso comercial sin verificacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 960x960) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX float32; no se documentan otras) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`best.onnx`, 38.152.385 bytes) y PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Vigil emplea la arquitectura YOLO11s de Ultralytics, un detector de objetos de una sola etapa basado en una red neuronal convolucional con cabecera de deteccion. La entrada es una imagen RGB de 960x960 en float32 con normalizacion a [0, 1] y letterbox cuadrado; la salida sigue el formato cx, cy, w, h seguido de las puntuaciones de clase (opset 17, formas estaticas). El modelo se sirve a traves de ONNX Runtime en CPU.

El entrenamiento parte de los pesos preentrenados `yolo11s.pt` y se ejecuta durante 50 epocas con un batch de 16, tamano de imagen 960 y una tasa de aprendizaje inicial (lr0) de 0.001, usando Ultralytics 8.4.224. La duracion total del entrenamiento fue de 6220,3 segundos. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al tratarse de un modelo de vision supervisado. Como innovacion destacable, el autor incluye una calibracion isotonica de las puntuaciones de confianza ajustada sobre el split de validacion (56.730 predicciones con score bruto >= 0,05, 64 puntos de corte), que reduce el error de calibracion esperado (ECE) de 0,0603 a 0,0397 en test-dev fuera de muestra.

## Capacidades

- Deteccion de objetos en imagenes aereas (vista de dron) para 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia en CPU mediante ONNX Runtime con latencias medidas (p50 de 289,8 ms; p95 de 311,6 ms con 2 hilos de CPU).
- Paridad verificada entre PyTorch y ONNX: diferencia absoluta de mAP@0.5 de 0,0000 (tolerancia 0,005, superada).
- Puntuaciones de confianza calibradas mediante regresion isotonica, con ECE de 0,0397 en test-dev.
- Parametros de postproceso documentados: NMS con IoU 0,45, umbral operativo de 0,24, maximo de 300 detecciones por imagen.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No se documentan capacidades de vision mas alla de la deteccion (sin segmentacion, sin clasificacion, sin vision-lenguaje).

## Casos de uso

- **Vigilancia aerea con supervision humana**: el modelo detecta peatones y vehiculos en imagenes de dron, adecuado para flujos de investigacion donde un operador revisa las detecciones antes de actuar. Su calibracion de confianza permite priorizar alertas con umbrales fiables.
- **Analisis de trafico urbano en imagenes aereas**: la clase `car` alcanza un AP@0.5 de 0,7706, lo que lo hace util para conteo y monitorizacion de vehiculos en vias captadas desde el aire, con la salvedad de que los objetos pequenos rinden peor.
- **Evaluacion de modelos de deteccion aerea**: sirve como referencia reproducible en investigacion gracias a la documentacion de la escalera de baselines (empty_predictor, zero-shot COCO YOLO11s, fine-tuned YOLO11n y fine-tuned YOLO11s) y a los intervalos de confianza por bootstrap.
- **Prototipado en CPU sin GPU**: al distribuirse en ONNX y ejecutarse en CPU con ONNX Runtime (p50 de 289,8 ms), permite desplegar un detector aereo en entornos sin acelerador hardware, aunque con throughput limitado.
- **Investigacion academica sobre VisDrone2019-DET**: el modelo y sus metricas detalladas (por clase y por tamano de objeto) facilitan la comparacion con otros trabajos sobre el mismo dataset en el ambito academico no comercial.
- **Sistemas de apoyo a la decision en vigilancia**: las detecciones pueden alimentar paneles de revision humana en los que el operador valida las alertas, dado que el autor prohibe explicitamente decisiones autonomas sin revision.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`).

| Metrica | Valor | IC 95% (1.000 remuestreos, semilla 42) |
|---|---|---|
| mAP@0.5 (test-dev) | 0,3719 | [0,3606, 0,3852] |
| mAP@0.5:0.95 (test-dev) | 0,2178 | [0,2106, 0,2267] |

Punto operativo (score bruto >= 0,24, umbral elegido en validacion para maximizar F1 a IoU 0,5):

| Split | Precision | Recall | F1 |
|---|---|---|---|
| val (seleccion) | 0,7342 | 0,6004 | 0,6606 |
| test-dev | 0,6875 | 0,5216 | 0,5932 |

AP@0.5 por clase (test-dev):

| Clase | AP@0.5 |
|---|---|
| pedestrian | 0,3796 |
| people | 0,1988 |
| bicycle | 0,1533 |
| car | 0,7706 |
| van | 0,3417 |
| truck | 0,4699 |
| tricycle | 0,2416 |
| awning-tricycle | 0,1749 |
| bus | 0,5785 |
| motor | 0,4102 |

AP@0.5 por tamano de objeto (area en pixeles^2 de la imagen original):

| Bucket | Rango de area | Cajas GT | AP@0.5 |
|---|---|---|---|
| small | 0 a 1024 | 50.837 | 0,2467 |
| medium | 1024 a 9216 | 21.856 | 0,5331 |
| large | 9216 a infinito | 2.409 | 0,5968 |

Escalera de baselines (val, 548 imagenes):

| Escalon | Modelo | mAP@0.5 | mAP@0.5:0.95 | IC 95% mAP@0.5 |
|---|---|---|---|---|
| 0 | empty_predictor | 0,0000 | 0,0000 | [0,0000, 0,0000] |
| 1 | zero_shot_coco_yolo11s | 0,1578 | 0,0966 | [0,1489, 0,1679] |
| 2 | finetuned_yolo11n | 0,3825 | 0,2254 | [0,3702, 0,3967] |
| 3 | finetuned_yolo11s | 0,4527 | 0,2752 | [0,4399, 0,4684] |

Calibracion de confianza (ECE):

| Split | Bruto | Calibrado |
|---|---|---|
| val (en muestra) | 0,1004 | 0,0030 |
| test-dev (fuera de muestra) | 0,0603 | 0,0397 |

Paridad de exportacion y latencia:

| Comprobacion | Valor |
|---|---|
| mAP@0.5 PyTorch | 0,3719 |
| mAP@0.5 ONNX | 0,3719 |
| Diferencia absoluta (tolerancia 0,005) | 0,0000 (superada) |
| Latencia p50 / p95, `session.run`, 2 hilos CPU | 289,8 ms / 311,6 ms |
| Latencia p50 / p95, preproceso + run + decode | 298,7 ms / 320,2 ms |

Latencia medida en 100 ejecuciones tras 10 de calentamiento, 16 imagenes distintas, CPUExecutionProvider, onnxruntime 1.32.0, Linux-6.18.55+-x86_64-with-glibc2.39, 4 CPUs logicas.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El modelo se distribuye y evalua en CPU mediante ONNX Runtime; no se documentan requisitos de GPU ni estimaciones de VRAM.
- **GPU recomendadas**: no documentadas por el autor. Al ser un YOLO11s, es plausible que quepa en GPUs de consumo, pero no hay datos oficiales que lo confirmen.
- **Cabida en GPU de consumo**: no confirmada en la informacion disponible.
- **Opciones de despliegue**: ONNX Runtime en CPU (documentado y medido). El formato PyTorch (`best.pt`) permite, en principio, otros backends de Ultralytics, pero no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de vision).
- **Latencia y throughput**: p50 de 289,8 ms y p95 de 311,6 ms por imagen (`session.run`, 2 hilos de CPU); p50 de 298,7 ms y p95 de 320,2 ms incluyendo preproceso y decodificacion. Entorno de medida: 4 CPUs logicas, onnxruntime 1.32.0.

## Comparativa con modelos similares

Comparacion con las alternativas documentadas en la propia model card (escalera de baselines sobre val, 548 imagenes). No se dispone de datos de otros modelos externos.

| Modelo | Base | mAP@0.5 (val) | mAP@0.5:0.95 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vigil (finetuned_yolo11s) | yolo11s.pt | 0,4527 | 0,2752 | AGPL-3.0 | Hugging Face |
| finetuned_yolo11n | yolo11n.pt | 0,3825 | 0,2254 | AGPL-3.0 | no disponible como artefacto publicado |
| zero_shot_coco_yolo11s | COCO | 0,1578 | 0,0966 | AGPL-3.0 | pesos publicos de Ultralytics |
| empty_predictor | ninguno | 0,0000 | 0,0000 | no aplica | no aplica |

Nota: los valores de val de Vigil (0,4527) y los de test-dev (0,3719) corresponden a splits distintos y no son directamente comparables entre si.

## Limitaciones y advertencias

- **Dominio restringido**: entrenado y evaluado solo sobre VisDrone2019-DET; el rendimiento en otros dominios es desconocido.
- **Fuera de alcance**: CCTV a nivel de suelo y otras vistas no aereas (fuera de distribucion, no validadas); imagenes termicas, de vision nocturna o maritimas (no validadas).
- **Dependencia del tamano del objeto**: AP@0.5 de 0,2467 para objetos pequenos frente a 0,5331 para medianos y 0,5968 para grandes; la mayoria de las cajas GT (50.837 de 75.102) son pequenas, lo que lastra el rendimiento global.
- **Clases debiles**: bicycle (0,1533), awning-tricycle (0,1749) y people (0,1988) presentan un AP@0.5 bajo.
- **Deriva de calibracion**: la calibracion isotonica se ajusto solo en val; puede degradarse en otros dominios.
- **Riesgo de alucinacion**: no aplica en el sentido generativo, pero si existen falsos positivos; el punto operativo en test-dev ofrece precision de 0,6875 y recall de 0,5216, lo que implica un volumen relevante de errores.
- **Licencia AGPL-3.0**: el codigo y los pesos de YOLO11 de Ultralytics estan bajo AGPL-3.0, lo que impone obligaciones de copyleft en servicios en red.
- **Restriccion del dataset**: VisDrone se proporciona por el equipo AISKYEYE (Universidad de Tianjin) solo para investigacion academica no comercial; los modelos entrenados con el pueden heredar esa restriccion. Verificar los terminos antes de cualquier uso comercial.
- **Prohibicion de decisiones autonomas**: el autor declara explicitamente que el modelo no debe usarse para decisiones autonomas sin revision humana.
- **Sin datos de robustez en la informacion disponible**: el autor remite a `docs/ROBUSTNESS.md` para degradaciones de imagen, documento no incluido en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thebenmerlin/Vigil
- Dataset VisDrone2019-DET: no disponible enlace directo en la informacion proporcionada
- Ultralytics YOLO11: no disponible enlace directo en la informacion proporcionada
- Documentacion de robustez (`docs/ROBUSTNESS.md`): no disponible enlace directo en la informacion proporcionada
