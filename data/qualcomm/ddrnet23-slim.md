# qualcomm/DDRNet23-Slim

## Resumen

DDRNet23-Slim es un modelo de segmentacion semantica de imagenes orientado a escenas de carretera, desarrollado originalmente en el ecosistema DDRNet y redistribuido por Qualcomm con artefactos pre-exportados y optimizados para sus dispositivos (Snapdragon y Dragonwing). Resuelve el problema de segmentacion densa en tiempo real con un presupuesto computacional muy reducido: 6,13 millones de parametros y 21,7 MB en float, lo que lo hace apto para inferencia en NPU de movil y plataformas embebidas.

La relevancia actual radica en su empaquetado listo para produccion: el repositorio incluye pesos en ONNX (float y w8a8), QNN_DLC y TFLite, con metricas de latencia medidas sobre NPU de distintos chipsets. No es un modelo de lenguaje ni multimodal generativo, sino un segmentador convolutional con 19 clases de salida pensado para conduccion autonoma y asistencia a la conduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (DDRNet, Deep Dual-Resolution Network) |
| Parametros totales | 6,13 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 2048x1024) |
| Tipos de cuantizacion | float y w8a8 (cuantizacion de 8 bits en pesos y activaciones) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth de origen), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

DDRNet (Deep Dual-Resolution Network) es una arquitectura convolucional de dos ramas con resolucion dual: una rama de alta resolucion que preserva detalle espacial y una rama de baja resolucion que captura contexto semantico, con fusiones bilaterales entre ambas a lo largo de la red. La variante DDRNet23-Slim reduce el numero de canales y bloques respecto a DDRNet23 completo, lo que explica su tamano de 6,13 M de parametros y su latencia de milisegundos en NPU.

El checkpoint de origen es `DDRNet23s_imagenet.pth`, es decir, el backbone se inicializa con pesos preentrenados en ImageNet y se afina para segmentacion semantica de escenas de carretera con 19 clases de salida. La informacion disponible no detalla el numero de tokens ni la composicion exacta del dataset de segmentacion, ni si se empleo RLHF/DPO (no aplica en un modelo discriminativo). La innovacion practica destacable no es arquitectonica sino de despliegue: Qualcomm compila, perfila y evalua el modelo con Qualcomm AI Hub Workbench sobre NPU de sus chipsets.

## Capacidades

- Segmentacion semantica densa de imagenes con 19 clases de salida, orientada a escenas de carretera (vehiculos, peatones, carril, vegetacion, etc.).
- Inferencia en tiempo real: 9,26 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile (ONNX float, NPU) a resolucion 2048x1024.
- Ejecucion en NPU de movil y plataformas embebidas con consumo de memoria reducido (rangos de 5 a 289 MB segun chipset y precision).
- Doble precision de despliegue: float (mayor fidelidad) y w8a8 (menor huella, 6,11 MB frente a 21,7 MB).
- Exportacion a ONNX, QNN_DLC y TFLite para distintos runtimes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y discriminativo.

## Casos de uso

- Asistencia a la conduccion en vehiculo: el modelo segmenta la escena frontal a 2048x1024 y 9-25 ms por fotograma en NPU, lo que permite alimentar modulos de deteccion de carril y obstaculos dentro del bucle de percepcion.
- Sistemas ADAS embebidos en movil o SoC automotriz: al ocupar 6,11 MB en w8a8 y ejecutarse en NPU, cabe en plataformas Dragonwing con presupuesto de memoria muy ajustado.
- Robotica de interior y exterior con camaras de bajo coste: la segmentacion a 19 clases sirve para navegacion basada en regiones transitables y evitacion de obstaculos en robots moviles.
- Analisis de video para infraestructura vial: procesado offline de grabaciones de trafico para clasificar carretera, vehiculos, peatones y vegetacion en pipelines de analitica.
- Prototipado rapido en Android: el asset TFLite permite integrar el segmentador en una app Android sin cadena de exportacion propia.
- Fine-tuning para dominios especificos: al estar bajo licencia MIT y en PyTorch, se puede reentrenar con pesos propios y reexportar con Qualcomm AI Hub Models para nuevas clases o resoluciones.
- Evaluacion comparativa de NPU: las metricas publicadas por chipset permiten usar el modelo como referencia de rendimiento de segmentacion en dispositivos Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, accuracy) en la informacion disponible. La model card solo reporta metricas de latencia y memoria por chipset. Extracto representativo en ONNX float (NPU):

| Chipset | Precision | Tiempo de inferencia (ms) | Rango de memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 9,26 | 5 - 208 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 9,066 | 30 - 212 |
| Snapdragon X2 Elite | float | 9,521 | 24 - 24 |
| Snapdragon 8 Gen 3 Mobile | float | 19,643 | 29 - 289 |
| Snapdragon 8 Gen 1 Mobile | float | 35,777 | 29 - 295 |
| Dragonwing IQ-8275 | float | 32,533 | 5 - 33 |

En w8a8 la latencia aumenta en los chipsets listados (por ejemplo, 26,648 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile y 53,05 ms en Snapdragon 8 Gen 1 Mobile), a cambio de reducir el tamano del modelo de 21,7 MB a 6,11 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo pesa 21,7 MB en float y 6,11 MB en w8a8, con memoria pico medida entre 5 y 295 MB segun chipset.
- GPU recomendadas: el despliegue objetivo son NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, QCS6490). Para ejecucion en GPU de escritorio se puede usar el ONNX float en cualquier GPU convencional, aunque no hay metricas publicadas para ese escenario.
- Cabe en consumer GPU: si, con enorme holgura; es un modelo de 6,13 M de parametros.
- Opciones de despliegue: ONNX Runtime (float y w8a8), Qualcomm AI Engine Direct / QAIRT con QNN_DLC, TFLite, y exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- Latencia y throughput estimados: 9,066-35,777 ms por inferencia en float sobre NPU de movil a 2048x1024; 26,648-109,793 ms en w8a8 segun chipset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DDRNet23-Slim (este) | 6,13 M | Imagen 2048x1024, 19 clases | MIT | Hugging Face + Qualcomm AI Hub |
| DDRNet23 completo | No disponible en la informacion | Imagen de segmentacion | No disponible | Repositorio DDRNet.pytorch |
| Otras redes de segmentacion en tiempo real (p. ej. variantes de la familia BiSeNet) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de los modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- El modelo esta especializado en escenas de carretera con 19 clases; su rendimiento fuera de ese dominio (interiores, imagenes medicas, documentos) no esta documentado y previsiblemente sera pobre.
- No se han publicado metricas de calidad (mIoU) en la informacion disponible, por lo que no se puede verificar la fidelidad de la segmentacion.
- La cuantizacion w8a8 reduce el tamano pero incrementa la latencia en los chipsets reportados; conviene medir el impacto en calidad antes de usarla en produccion.
- Riesgo de sesgo por dominio: el dataset de entrenamiento no esta descrito, por lo que pueden existir sesgos geograficos, de iluminacion o de tipo de via.
- Licencia MIT: permite uso comercial y modificacion, pero no incluye garantias ni soporte.
- Las metricas de latencia corresponden a compilaciones concretas (QAIRT 2.51, ONNX Runtime 1.30.0) y pueden variar con otras versiones de SDK o configuraciones.
- El repositorio ocupa 1,9 GB por los multiples artefactos exportados; el modelo en si es de apenas decenas de MB.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/DDRNet23-Slim
- Qualcomm AI Hub - DDRNet23-Slim: https://aihub.qualcomm.com/models/ddrnet23_slim
- Repositorio Qualcomm AI Hub Models (DDRNet23-Slim): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/ddrnet23_slim
- Implementacion original DDRNet.pytorch: https://github.com/chenjun2hao/DDRNet.pytorch
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv 2101.06085): https://arxiv.org/abs/2101.06085
