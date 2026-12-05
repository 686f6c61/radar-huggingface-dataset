# qualcomm/FFNet-78S-LowRes

## Resumen

FFNet-78S-LowRes es un modelo de segmentacion semantica de imagenes de escenas urbanas desarrollado por Qualcomm AI Research. Forma parte de la familia "fuss-free network" (FFNet), una arquitectura disenada para ofrecer segmentacion densa de alta calidad con un coste computacional reducido, pensada para ejecutarse en tiempo real sobre hardware de movilidad. El modelo asigna una clase por pixel a 19 categorias propias del dataset Cityscapes (carretera, acera, peaton, vehiculo, vegetacion, etc.).

La version publicada en este repositorio es una exportacion optimizada para dispositivos Qualcomm: incluye pesos precompilados en ONNX, QNN_DLC y TFLite, en precision float y cuantizacion w8a8, listos para desplegarse sobre la NPU de los chipsets Snapdragon y Dragonwing. El checkpoint base es `ffnet78S_BCC_cityscapes_state_dict_quarts_pre_down` y el modelo cuenta con 26,8 millones de parametros.

Su relevancia actual reside en que demuestra un pipeline completo de segmentacion en tiempo real sobre hardware movil: con cuantizacion w8a8 alcanza tiempos de inferencia de 2,3 ms en el Snapdragon 8 Elite Gen 5, lo que lo hace viable para sistemas de asistencia a la conduccion, realidad aumentada o robotica embebida sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFNet (fuss-free network), red convolucional para segmentacion semantica densa |
| Parametros totales | 26,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float y w8a8 (entero 8 bits) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLite |
| Resolucion de entrada | 1024 x 512 |
| Clases de salida | 19 |
| Tamano del modelo (float) | 102 MB |
| Tamano del modelo (w8a8) | 26,0 MB |
| Dataset de entrenamiento | Cityscapes |

## Arquitectura y entrenamiento

FFNet es una red convolucional encoder-decoder disenada bajo el principio de "fuss-free": evita operaciones costosas y artificios arquitectonicos complejos para maximizar la eficiencia en inferencia. La variante 78S corresponde a un escalado concreto de la familia, y el sufijo LowRes indica que opera sobre entradas de baja resolucion (1024x512) para reducir la carga computacional. El modelo fue entrenado sobre el dataset Cityscapes, que contiene imagenes urbanas anotadas a nivel de pixel con 19 clases semanticas.

La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de Cityscapes, ni si se emplearon tecnicas de RLHF o ajuste fino adicional. La innovacion principal del repositorio no esta en el entrenamiento sino en el pipeline de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalua el modelo para cada chipset, generando artefactos precompilados que aprovechan la NPU del dispositivo. Se ofrecen variantes float y w8a8 para ONNX, QNN_DLC y TFLite.

## Capacidades

- Segmentacion semantica densa por pixel sobre imagenes de escenas urbanas.
- Clasificacion en 19 categorias de Cityscapes: carretera, acera, edificio, muro, valla, poste, semaforo, senal de trafico, vegetacion, terreno, cielo, persona, ciclista, coche, motocicleta, camion, autobus, tren y moto.
- Inferencia en tiempo real sobre NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Ejecucion en el dispositivo (on-device), sin necesidad de conexion a la nube.
- Soporte de cuantizacion w8a8 para reducir el tamano del modelo de 102 MB a 26 MB y acelerar la inferencia.
- Exportacion con formas de entrada personalizadas y pesos ajustados mediante la libreria Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Asistencia a la conduccion: el modelo segmenta la calzada, los peatones y los vehiculos en tiempo real sobre la NPU del vehiculo o del telefono, permitiendo alertas de colision o de salida de carril con latencias de pocos milisegundos.
- Realidad aumentada urbana: la segmentacion por pixel permite superponer elementos virtuales respetando los limites de la carretera, la acera y los edificios en aplicaciones de navegacion o turismo.
- Robotica movil y drones: un modelo de 26 MB en w8a8 cabe en el presupuesto de memoria de sistemas embebidos y proporciona percepción semantica del entorno a mas de 100 FPS en chipsets de gama alta.
- Analisis de video de trafico: procesamiento de grabaciones de camaras de vigilancia para contar peatones y vehiculos por clase, con despliegue en dispositivos de borde Dragonwing.
- Automatizacion agricola o de maquinaria: adaptando el modelo a escenas propias mediante fine-tuning y reexportacion con AI Hub Models.
- Prototipado rapido en Android: los artefactos TFLite y ONNX permiten integrar segmentacion semantica en apps Android sin entrenar desde cero.
- Investigacion en eficiencia de modelos: sirve como referencia de segmentacion convolucional ligera para comparar tecnicas de cuantizacion y despliegue en NPU.

## Benchmarks y rendimiento

Los datos disponibles son tiempos de inferencia y memoria pico por chipset, no metricas de calidad de segmentacion (mIoU). No se han publicado resultados de benchmarks de calidad (mIoU en Cityscapes) en la informacion disponible.

| Chipset | Precision | Runtime | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | float | ONNX | 7,223 | 0 - 187 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | float | ONNX | 8,445 | 7 - 189 | NPU |
| Snapdragon 8 Elite Gen 6 | float | ONNX | 8,879 | 0 - 178 | NPU |
| Snapdragon X2 Elite | float | ONNX | 10,236 | 10 - 10 | NPU |
| Snapdragon 8 Elite For Galaxy | float | ONNX | 10,87 | 17 - 192 | NPU |
| Snapdragon 8 Gen 3 | float | ONNX | 13,497 | 13 - 249 | NPU |
| Snapdragon X Elite | float | ONNX | 19,334 | 48 - 48 | NPU |
| Snapdragon 8 Gen 1 | float | ONNX | 33,014 | 0 - 228 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | w8a8 | ONNX | 2,263 | 2 - 199 | NPU |
| Snapdragon X2 Elite | w8a8 | ONNX | 2,685 | 8 - 8 | NPU |
| Snapdragon 8 Elite For Galaxy | w8a8 | ONNX | 3,046 | 0 - 192 | NPU |
| Snapdragon 8 Gen 3 | w8a8 | ONNX | 3,858 | 3 - 248 | NPU |
| Snapdragon 8 Gen 1 | w8a8 | ONNX | 6,932 | 3 - 250 | NPU |
| Snapdragon X Elite | w8a8 | ONNX | 5,604 | 24 - 24 | NPU |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para NPU movil. En float ocupa 102 MB de pesos y en w8a8 26 MB.
- GPU recomendadas: el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite, Dragonwing QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750). Para ejecucion en GPU convencional puede usarse la variante ONNX float, pero sin las optimizaciones de la NPU.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de memoria libre para la variante float ONNX; la variante w8a8 requiere aun menos.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Engine Direct (QAIRT 2.51), TFLite, QNN_DLC. La libreria Qualcomm AI Hub Models permite recompilar y exportar para configuraciones propias.
- Latencia y throughput: entre 2,3 ms (w8a8, Snapdragon 8 Elite Gen 5) y 38,12 ms (float, Dragonwing IQ-8275). En los chipsets de gama alta se superan los 100 FPS en w8a8.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de calidad (mIoU) ni de especificaciones de modelos alternativos de segmentacion semantica ligera (por ejemplo, DeepLabV3+, BiSeNet, DDRNet o SegFormer), por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Calidad (mIoU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FFNet-78S-LowRes | 26,8 M | no aplica | no disponible | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| Alternativas de segmentacion ligera | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Cityscapes: el rendimiento puede degradarse en dominios visuales distintos (interiores, escenas nocturnas, climatologia adversa, imagenes aereas).
- Solo 19 clases: no cubre categorias fuera del esquema de Cityscapes.
- No se han publicado metricas de calidad (mIoU) en la model card, por lo que la precision real del checkpoint no puede verificarse a partir de la informacion disponible.
- La cuantizacion w8a8 puede introducir una perdida de precision respecto a la variante float; conviene validar en el caso de uso concreto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de segmentaciones erroneas en pixeles ambiguos u oclusiones.
- Sesgos: el dataset Cityscapes esta sesgado hacia ciudades europeas y condiciones diurnas; puede infrarrepresentar escenas de otras regiones.
- Licencia BSD-3-Clause: permite uso comercial y modificacion con atribucion; no impone restricciones de copyleft.
- El repositorio ocupa 11 GB por incluir multiples artefactos precompilados; conviene descargar solo la variante necesaria.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/FFNet-78S-LowRes
- Pagina en Qualcomm AI Hub: https://aihub.qualcomm.com/models/ffnet_78s_lowres
- Repositorio AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/ffnet_78s_lowres
- Implementacion original de FFNet: https://github.com/Qualcomm-AI-research/FFNet
- Paper de referencia (arXiv:2206.08236): https://arxiv.org/abs/2206.08236
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
