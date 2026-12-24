# qualcomm/CavaFace

## Resumen

CavaFace es un modelo de reconocimiento facial basado en una red neuronal convolucional profunda (IR_SE_100, variante de ResNet-IR/SE-ResNet con 100 capas) que genera embeddings faciales para tareas de verificacion e identificacion. Lo publica Qualcomm en su espacio de Hugging Face como parte del ecosistema Qualcomm AI Hub Models, con el objetivo de ofrecer una version pre-exportada y optimizada para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing.

El modelo original proviene del framework CavaFace (repositorio de cavalleria), una implementacion en PyTorch para entrenar sistemas de reconocimiento facial. Qualcomm distribuye el checkpoint IR_SE_100_Combined_Epoch_24.pt compilado para ONNX, QNN_DLC y TFLite, con inferencia acelerada en la NPU de los chipsets Qualcomm. La entrada es una imagen de 112x112 pixeles y el modelo tiene 65,5 millones de parametros (249,96 MB en float).

Su relevancia actual radica en que permite desplegar reconocimiento facial en tiempo real directamente en movil, automocion y dispositivos IoT con latencias medidas de entre 2 y 7 ms en NPU en los chipsets mas recientes, lo que habilita casos de uso como desbloqueo biometrico, control de acceso o analitica de aforo sin depender de la nube. El repositorio ocupa 2,0 GB e incluye los artefactos exportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN profunda IR_SE_100 (ResNet-IR con Squeeze-and-Excitation), checkpoint IR_SE_100_Combined_Epoch_24.pt |
| Parametros totales | 65,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 112x112 pixeles) |
| Tipos de cuantizacion | Float (los artefactos publicados son float; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

La arquitectura corresponde a IR_SE_100, una red convolucional residual con bloques de Squeeze-and-Excitation (SE) y un modulo de embedding de 100 capas. Es una variante del linaje ResNet-IR popularizada por InsightFace/ArcFace para reconocimiento facial, donde la cabeza de clasificacion se sustituye por una capa de embedding que se entrena con funciones de perdida de margen angular. El checkpoint concreto es IR_SE_100_Combined_Epoch_24.pt, lo que indica una epoca 24 de un entrenamiento combinado de datasets faciales, aunque la model card no detalla la composicion exacta del dataset ni el numero de tokens o imagenes utilizados.

El modelo genera un vector de embedding por cara que se compara mediante similitud coseno o distancia euclidiana para verificar si dos imagenes pertenecen a la misma persona. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un modelo discriminativo de vision y no generativo. La innovacion principal del repositorio de Qualcomm es la exportacion y compilacion del checkpoint para los runtimes ONNX Runtime, QNN y TFLite, con profiling en NPU de multiples chipsets.

## Capacidades

- Extraccion de embeddings faciales para verificacion (1:1) e identificacion (1:N).
- Reconocimiento facial en tiempo real: latencias de 2 a 7 ms en NPU segun chipset.
- Procesamiento de imagenes de entrada de 112x112 pixeles.
- Ejecucion en dispositivos moviles, automocion e IoT con aceleracion NPU Qualcomm.
- Exportacion a ONNX, QNN_DLC y TFLite para distintos runtimes.
- Posibilidad de re-exportar con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo mediante la libreria Qualcomm AI Hub Models.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Desbloqueo biometrico en movil: el modelo se ejecuta en la NPU del Snapdragon con latencias de 2 a 4 ms en chipsets de gama alta, lo que permite verificar la identidad del usuario en menos de 10 ms y sin conexion a la nube.
- Control de acceso en edificios: se integra en terminales con SoC Qualcomm para comparar el embedding capturado contra una base de usuarios registrados, con inferencia local que evita enviar imagenes biometricas a servidores externos.
- Automocion (DMS/OMS): el modelo cabe en el presupuesto de computo de plataformas como SA8295P (7,81 ms en QNN_DLC) para detectar y reconocer al conductor o pasajeros y habilitar funciones personalizadas.
- Analitica de aforo y presencia: combinado con un detector de caras previo, permite contar personas unicas en retail o eventos mediante comparacion de embeddings, ejecutandose en dispositivos Dragonwing IQ-9075 con 6,54 ms de inferencia.
- Verificacion de identidad en kioscos y terminales de pago: el modelo de 65,5 M de parametros y 250 MB en float cabe en dispositivos edge y ofrece inferencia determinista en NPU, adecuada para flujos de onboarding con verificacion local.
- Investigacion en reconocimiento facial: el checkpoint IR_SE_100 es una referencia habitual en benchmarks de verificacion facial; los desarrolladores pueden re-exportarlo con pesos afinados y formas de entrada personalizadas usando la libreria de Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (verificacion, MMLU, HumanEval, etc.) en la informacion disponible. La model card unicamente reporta metricas de rendimiento en inferencia por chipset y runtime:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|---|
| CavaFace | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 2,033 | 0 - 96 | NPU |
| CavaFace | ONNX | float | Snapdragon 8 Elite Gen 5 for Galaxy | 2,267 | 0 - 96 | NPU |
| CavaFace | ONNX | float | Snapdragon X2 Elite | 2,277 | 1 - 1 | NPU |
| CavaFace | ONNX | float | Snapdragon X Elite | 4,261 | 127 - 127 | NPU |
| CavaFace | ONNX | float | Snapdragon 8 Gen 1 Mobile | 7,104 | 0 - 228 | NPU |
| CavaFace | ONNX | float | Dragonwing IQ-9075 | 6,569 | 0 - 4 | NPU |
| CavaFace | QNN_DLC | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,978 | 0 - 86 | NPU |
| CavaFace | QNN_DLC | float | Snapdragon 8 Elite Gen 5 for Galaxy | 2,247 | 0 - 87 | NPU |
| CavaFace | QNN_DLC | float | Snapdragon X2 Elite | 2,636 | 0 - 0 | NPU |
| CavaFace | QNN_DLC | float | Snapdragon 8 Gen 1 Mobile | 7,075 | 0 - 214 | NPU |
| CavaFace | QNN_DLC | float | SA8295P | 7,81 | 0 - 193 | NPU |
| CavaFace | QNN_DLC | float | SA7255P | 24,647 | 0 - 84 | NPU |
| CavaFace | TFLITE | float | Snapdragon 8 Elite Gen 5 for Galaxy | 2,266 | 0 - 100 | NPU |
| CavaFace | TFLITE | float | Snapdragon 8 Gen 1 Mobile | 7,015 | 0 - 329 | NPU |
| CavaFace | TFLITE | float | Dragonwing IQ-8275 | 7,401 | 0 - 130 | NPU |

## Requisitos de hardware

- VRAM para inferencia en host: el modelo en float ocupa 249,96 MB de pesos; en GPU generica se puede ejecutar con menos de 1 GB de VRAM adicional para activaciones y buffers.
- GPU compatibles: cualquier GPU con soporte PyTorch/ONNX Runtime (RTX 4090, A100, H100, etc.) sirve para desarrollo y validacion, aunque el modelo esta optimizado para NPU Qualcomm.
- Dispositivos objetivo principales: Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite Extreme Gen 6, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, SA8295P y SA7255P.
- Cabe en hardware de consumo: en moviles con Snapdragon 8 Gen 1 o superior la inferencia es de 7 ms o menos; en plataformas mas antiguas como SA7255P sube a 24,6 ms.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QNN (QAIRT 2.51), TFLite y PyTorch para inferencia local; los artefactos pre-exportados se descargan desde los enlaces de la model card.
- Latencia y throughput estimados: entre 1,978 y 2,636 ms en chipsets de gama alta de 2025-2026, y entre 6,5 y 7,8 ms en plataformas de generaciones anteriores; el throughput en NPU equivale a varias centenares de imagenes por segundo en los chipsets mas rapidos (derivado de 1/0,002 ms, orientativo, no publicado).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| CavaFace (IR_SE_100) | 65,5 M | 112x112 | MIT | Hugging Face + Qualcomm AI Hub | Inferencia 2-7 ms en NPU Snapdragon |
| ArcFace / InsightFace (R100) | No disponible en la informacion | 112x112 | MIT (InsightFace) | Amplia | No disponible en la informacion |
| AdaFace | No disponible en la informacion | 112x112 | MIT | Reconocimiento facial con calidad adaptativa | No disponible en la informacion |
| FaceNet (InceptionResNet-v1) | ~22,9 M | 160x160 | Apache 2.0 | Amplia | No disponible en la informacion |

No se dispone de datos de benchmarks de precision en la informacion proporcionada para comparar numericamente con ArcFace, AdaFace o FaceNet. La ventaja diferencial de CavaFace en este repositorio es la disponibilidad de artefactos pre-exportados y con profiling para NPU Qualcomm, aspecto que las alternativas no ofrecen de serie.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; los modelos de reconocimiento facial entrenados en datasets combinados suelen presentar sesgos de genero, edad y etnia no cuantificados aqui.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la verificacion 1:N puede producir falsos positivos si no se fija un umbral de similitud adecuado.
- Limitacion de entrada: solo acepta imagenes de 112x112; imagenes de mayor resolucion requieren recorte y reescalado previos.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales, pero el uso de reconocimiento facial esta sujeto a la normativa aplicable (RGPD en la UE, BIPA en Illinois, etc.) y requiere consentimiento y base legal.
- Caveat para produccion: no se documentan metricas de precision (TAR/FAR en LFW, IJB-C, etc.); es necesario evaluar el modelo con datos propios antes de desplegarlo en un caso critico.
- El checkpoint concreto (Combined_Epoch_24) no detalla que datasets se combinaron; la trazabilidad del entrenamiento es limitada.
- Las latencias reportadas son de NPU en chipsets concretos; el rendimiento en CPU o en GPUs genericas puede ser muy distinto.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/CavaFace
- Repositorio original CavaFace: https://github.com/cavalleria/cavaface
- Qualcomm AI Hub Models (codigo modelo): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/cavaface
- Qualcomm AI Hub (pagina del modelo): https://aihub.qualcomm.com/models/cavaface
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio general Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Web Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
