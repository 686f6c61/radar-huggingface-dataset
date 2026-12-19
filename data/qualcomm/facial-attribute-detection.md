# qualcomm/Facial-Attribute-Detection

## Resumen

Facial-Attribute-Detection es un modelo de vision por computador desarrollado por Qualcomm que detecta atributos faciales binarios: ojos cerrados, presencia de mascarilla, gafas de vision y gafas de sol. A diferencia de los modelos generativos, se trata de una red multitarea compacta de 12,1 millones de parametros y 46,3 MB en precision float, disenada especificamente para inferencia en tiempo real sobre dispositivos con NPU de Qualcomm (Snapdragon, Dragonwing y QCS).

El modelo se distribuye con pesos pre-exportados para los runtimes ONNX, QNN_DLC y TFLite, en precision float y cuantizacion w8a8, con una resolucion de entrada fija de 128x128 pixeles. Su relevancia radica en que ofrece latencias sub-milisegundo en NPU de gama alta (0,39-0,44 ms en Snapdragon 8 Elite Gen 6 y X2 Elite) con un consumo de memoria inferior a 60 MB, lo que lo hace adecuado para pipelines de vision en movil, IoT y automocion.

La licencia BSD-3-Clause permite uso comercial sin restricciones significativas, aunque el entrenamiento se realizo sobre un dataset propietario de rostros de Qualcomm cuyas caracteristicas no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multitarea para deteccion de atributos faciales (detalles de capas no disponibles) |
| Parametros totales | 12,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 128x128 pixeles) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (.pt), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

El modelo es una red multitarea disenada por Qualcomm que predice simultaneamente cuatro atributos faciales: cierre de ojos, presencia de mascarilla, gafas de vision y gafas de sol. La arquitectura concreta (tipo de backbone, numero de capas, mecanismos de atencion) no se detalla en la model card; solo se indica el checkpoint `multitask_FR_state_dict.pt` y una entrada de 128x128 pixeles. El pipeline asociado en Hugging Face es `object-detection`, aunque funcionalmente se trata de clasificacion de atributos por rostro.

El entrenamiento se realizo por Qualcomm sobre un dataset propietario de rostros no descrito publicamente. No hay informacion disponible sobre el numero de imagenes, la composicion demografica del dataset, el uso de tecnicas como data augmentation, RLHF o ajuste fino supervisado, ni sobre posibles innovaciones tecnicas mas alla de la optimizacion para NPU de Qualcomm. La exportacion a ONNX, QNN_DLC y TFLite se realiza mediante la libreria Qualcomm AI Hub Models (version v0.70.0), que permite recompilar con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.

## Capacidades

- Deteccion de atributos faciales binarios: ojos cerrados, presencia de mascarilla, gafas de vision y gafas de sol.
- Inferencia en tiempo real sobre NPU de Qualcomm con latencias inferiores a 2 ms en todos los chipsets documentados.
- Ejecucion en movil, IoT y plataformas embebidas (tags `bu_iot`, `android`).
- Exportacion a multiples runtimes: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLite.
- Cuantizacion w8a8 que reduce el tamano del modelo de 46,3 MB a 12,3 MB y aproximadamente duplica la velocidad de inferencia.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Desbloqueo y autenticacion facial en movil: el modelo puede ejecutarse en la NPU del telefono para verificar en menos de 1 ms si el usuario lleva gafas de sol o mascarilla, condiciones que pueden requerir un flujo de autenticacion alternativo.
- Deteccion de distraccion del conductor: integrado en sistemas de cabina (DMS), el atributo de ojos cerrados permite senales de somnolencia o microsueno con latencia inferior a 2 ms en chipsets QCS8550 o QCS8450.
- Control de acceso con mascarilla: en tornos o puertas de edificios, la deteccion de mascarilla y gafas permite decidir si se requiere verificacion adicional o si el rostro es lo bastante visible para un reconocimiento posterior.
- Analitica de aforo y cumplimiento normativo: en comercios o transporte publico, contar personas con mascarilla en tiempo real a partir de flujos de camara, aprovechando el bajo consumo de memoria (menos de 90 MB pico).
- Filtros y efectos en aplicaciones de camara: deteccion de gafas de sol o gafas de vision para activar filtros AR o avisos de "quitate las gafas" en apps de fotografia o videollamada.
- Robótica de servicio e interaccion humano-robot: en robots con SoC Qualcomm, detectar si la persona lleva mascarilla o gafas permite adaptar el dialogo o las instrucciones visuales mostradas.
- Wearables y dispositivos IoT con camara: el modelo cuantizado w8a8 (12,3 MB) cabe en dispositivos con memoria limitada y NPU de baja potencia, habilitando funciones de presencia y estado del usuario sin enviar imagenes a la nube.

## Benchmarks y rendimiento

La model card proporciona tiempos de inferencia por chipset y runtime (no incluye metricas de precision como accuracy, F1 o mAP). Los datos disponibles son:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,391 | 0-59 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,414 | 0-59 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,442 | 0-59 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,450 | 1-1 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 0,501 | 0-63 | NPU |
| Snapdragon X Elite | ONNX | float | 0,841 | 23-23 | NPU |
| Dragonwing QCS8550 (proxy) | ONNX | float | 0,848 | 0-26 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 1,133 | 0-4 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 1,166 | 0-83 | NPU |
| QCS8450 | ONNX | float | 1,166 | 0-83 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 1,233 | 0-4 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,217 | 0-58 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 0,241 | 0-57 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,180 | 1-1 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 0,387 | 12-12 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 0,536 | 0-89 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 1,285 | 0-3 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 0,368 | 0-4 | NPU |

No se han publicado resultados de benchmarks de precision (accuracy, F1, mAP) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en NPU de Qualcomm. Memoria pico observada entre 1 MB y 89 MB segun chipset y precision.
- Tamano del modelo: 46,3 MB en float y 12,3 MB en w8a8.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite; Dragonwing QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en consumer GPU: si, por tamano (46,3 MB), aunque la ruta de despliegue documentada es ONNX/QNN_DLC/TFLite sobre dispositivos Qualcomm; no se documentan benchmarks en RTX 4090, A100 o H100.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite, y exportacion personalizada mediante la libreria Qualcomm AI Hub Models (v0.70.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM y no aplican a este modelo).
- Latencia y throughput: latencias de 0,18-1,29 ms en NPU segun chipset y precision; el throughput no se reporta explicitamente, pero a 0,4 ms por inferencia en float corresponde a unas 2.500 inferencias por segundo por nucleo NPU en el chipset mas rapido.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes de deteccion de atributos faciales en la informacion proporcionada. La model card no incluye comparaciones con alternativas como redes de atributos faciales de terceros. Se puede senalar, a nivel de categoria, que el modelo compite con detectores de atributos faciales genericos, pero no hay datos de rendimiento o precision que permitan una comparativa rigurosa.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Facial-Attribute-Detection (Qualcomm) | 12,1 M | 128x128 px | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| Alternativas de atributos faciales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El dataset de entrenamiento es propietario y no se publica su composicion demografica; existe riesgo de sesgo por edad, genero, tono de piel, etnia o condiciones de iluminacion no documentadas.
- No se han publicado metricas de precision (accuracy, F1, mAP) en la model card, por lo que el rendimiento real en produccion no puede validarse a partir de la informacion oficial.
- La resolucion de entrada es fija en 128x128 pixeles, lo que limita la deteccion de atributos en rostros pequenos o lejanos en la imagen.
- El modelo predice atributos binarios por rostro; no realiza deteccion de rostros por si mismo, por lo que requiere un detector previo en el pipeline.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la clausula de exencion de responsabilidad.
- El modelo esta optimizado para NPU de Qualcomm; en otras plataformas (GPU de escritorio, CPU) el rendimiento no esta documentado y puede degradarse.
- No se documenta el comportamiento con rostros parcialmente ocluidos, perfiladas o en condiciones de baja luz.
- El uso de deteccion de atributos faciales en espacios publicos puede estar sujeto a normativa de proteccion de datos (RGPD en la UE) y a regulaciones sobre IA; conviene evaluar la base legal antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Facial-Attribute-Detection
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/face_attrib_net
- Repositorio GitHub de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/face_attrib_net
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
