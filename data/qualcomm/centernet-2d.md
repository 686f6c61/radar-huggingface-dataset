# qualcomm/CenterNet-2D

## Resumen

CenterNet-2D es un modelo de deteccion de objetos basado en la arquitectura CenterNet, publicada originalmente en el paper "Objects as Points" (arXiv:1904.07850). La implementacion de referencia procede del repositorio de Xingyi Zhou y el modelo ha sido reempaquetado y optimizado por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing mediante Qualcomm AI Hub. El modelo detecta objetos localizando sus puntos centrales y regresando el tamano de las cajas delimitadoras a partir de esos centros, en lugar de usar anchors o propuestas regionales.

El repositorio de Hugging Face no contiene pesos en formato generico (safetensors o GGUF) sino artefactos precompilados para el runtime QNN de Qualcomm, en formato PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY, orientados a inferencia en el NPU/Hexagon de los SoC. Esto lo convierte en una pieza de despliegue edge mas que en un modelo para servidores GPU. Su relevancia actual radica en la creciente demanda de deteccion de objetos en tiempo real en movil, IoT y computo de borde con bajo consumo.

La informacion disponible sobre el modelo es limitada: no se detallan parametros, contexto (no aplica, es vision), idiomas ni resultados de benchmarks en la model card accesible. Esta ficha refleja unicamente los datos verificables del repositorio y marca explicitamente como "no disponible" todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet (deteccion de objetos basada en puntos centrales, backbone no especificado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (los artefactos publicados son de precision float) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY (runtime QNN de Qualcomm); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

CenterNet, descrito en "Objects as Points", formula la deteccion como un problema de estimacion de puntos clave: una red totalmente convolucional predice un mapa de calor de centros de objeto, un mapa de offsets y un mapa de tamanos de caja. No utiliza anchors ni NMS dependiente de umbrales multiples en la etapa de propuesta, lo que simplifica el postprocesado y facilita su despliegue en hardware de borde. La model card no especifica el backbone concreto (ResNet, DLA u otro) ni la resolucion de entrada utilizada en esta exportacion.

Respecto al entrenamiento, la informacion proporcionada no detalla el numero de tokens (no aplica), la composicion del dataset, ni si hubo etapas de ajuste fino o RLHF/DPO (no aplica a un detector). Qualcomm indica que el modelo se basa en la implementacion de referencia de Xingyi Zhou y que los artefactos se compilan y perfilan mediante Qualcomm AI Hub Workbench, pero no se aportan detalles sobre el proceso de entrenamiento ni sobre posibles modificaciones respecto al original. Tampoco se documentan innovaciones tecnicas adicionales mas alla de las propias de CenterNet.

## Capacidades

- Deteccion de objetos 2D en imagenes mediante localizacion de puntos centrales y regresion de cajas delimitadoras.
- Salida de cajas con clase y puntuacion de confianza (segun el pipeline object-detection declarado).
- Inferencia optimizada para el NPU de chipsets Snapdragon y Dragonwing mediante el runtime QNN.
- Despliegue en dispositivos moviles y de borde (Android y plataformas Snapdragon X).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No dispone de capacidades multilingues ni de generacion de texto.
- No se documentan modos especiales como thinking, vision-lenguaje, audio ni similares.

## Casos de uso

- Deteccion de objetos en aplicaciones Android en tiempo real: el modelo se integra mediante los artefactos QNN precompilados para Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite y sucesores, permitiendo inferencia en el NPU con bajo consumo energetico en apps de camara o realidad aumentada.
- Vision artificial en IoT industrial: despliegue en modulos con Dragonwing IQ-8275 o QCS8550 para contar piezas, detectar defectos o monitorizar lineas de produccion sin depender de la nube.
- Sistemas de vigilancia y analitica de video en el borde: procesamiento local de flujos de camara en dispositivos Snapdragon X Elite o X Plus, reduciendo latencia y preservando la privacidad al no enviar video a servidores.
- Robotica y drones: deteccion de obstaculos y objetos en plataformas embebidas con SoC Qualcomm, donde el bajo consumo y la inferencia en NPU son criticos para la autonomia.
- Automocion y asistencia al conductor en prototipos: deteccion de peatones, vehiculos y senalizacion en unidades de computo de borde basadas en Dragonwing, como componente de un pipeline de percepcion.
- Aplicaciones de retail inteligente: conteo de personas y deteccion de productos en camaras de tienda desplegadas sobre hardware Snapdragon, con inferencia local y sin coste recurrente de GPU en la nube.
- Prototipado rapido con Qualcomm AI Hub: uso del SDK ai-hub-models para exportar el modelo con configuraciones personalizadas y perfilarlo en dispositivos alojados antes de pasar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de "performance summary" con datos por dispositivo, pero los valores concretos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecutarse en NPU de SoC Qualcomm, no en GPU de escritorio.
- GPU recomendadas: no aplica para el despliegue objetivo; los artefactos son para QNN. Para experimentacion con PyTorch se requeriria una GPU convencional, pero no se documentan requisitos.
- Cabe en GPU de consumo: no disponible; el foco es movil y borde, no consumer GPU.
- Chipsets soportados segun la model card: Snapdragon 8 Elite Gen 5 For Galaxy, Snapdragon 8 Elite For Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 3, Snapdragon 8 Gen 1, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Dragonwing IQ-8275, Dragonwing QCS8550 (proxy) y Dragonwing IQ-9075.
- Opciones de despliegue: runtime QNN de Qualcomm (QAIRT 2.50/2.51) con ONNX Runtime 1.30.0 para los artefactos PRECOMPILED_QNN_ONNX; QNN_CONTEXT_BINARY para carga directa en el contexto QNN. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card remite a la seccion de rendimiento por dispositivo, cuyos valores no se incluyen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterNet-2D (Qualcomm) | Detector CenterNet optimizado para QNN | no disponible | no aplica | MIT | Artefactos QNN en Hugging Face |
| YOLOv8 / YOLO11 | Detector one-stage | no disponible en esta ficha | no aplica | AGPL-3.0 (Ultralytics) | Pesos PyTorch/ONNX ampliamente disponibles |
| SSD / MobileNet-SSD | Detector one-stage | no disponible en esta ficha | no aplica | Apache-2.0 (varia) | Pesos ONNX/TFLite disponibles |

La comparacion cuantitativa de rendimiento (mAP, latencia) no esta disponible en la informacion proporcionada. La ventaja diferencial de CenterNet-2D de Qualcomm es la disponibilidad de artefactos precompilados para NPU Snapdragon/Dragonwing, algo que los detectores genericos no ofrecen de serie.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un detector entrenado sobre un dataset no especificado, puede heredar sesgos de clase y de dominio de dicho dataset.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; no se aportan metricas de precision o recall para calibrar umbrales.
- Limitacion de dominio: no se especifica el dataset de entrenamiento ni las clases soportadas, por lo que el rendimiento en dominios distintos al de entrenamiento es incierto.
- No es un modelo de lenguaje: no soporta contexto textual ni idiomas; la fila de idiomas no aplica.
- Restricciones de licencia: MIT permite uso comercial, pero los artefactos dependen del runtime QNN de Qualcomm, cuyos terminos de uso deben revisarse por separado.
- Dependencia de hardware: los artefactos precompilados estan ligados a chipsets y versiones de SDK concretas (QAIRT 2.50/2.51, ONNX Runtime 1.30.0); cambiar de chipset o de version puede requerir recompilacion.
- La informacion publica es escasa (0 descargas, 0 likes en el momento de la consulta), lo que limita la validacion por parte de la comunidad.
- El tamano del repositorio (2,5 GB) corresponde a multiples artefactos precompilados, no a un unico conjunto de pesos reutilizable en frameworks genericos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/CenterNet-2D
- Repositorio de referencia CenterNet: https://github.com/xingyizhou/CenterNet
- Paper "Objects as Points": https://arxiv.org/abs/1904.07850
- Qualcomm AI Hub Models (libreria de exportacion): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/centernet_2d
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro Qualcomm ID: https://myaccount.qualcomm.com/signup
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Catalogo de productos Qualcomm: https://www.qualcomm.com/products
- Wikipedia (Qualcomm): https://en.wikipedia.org/wiki/Qualcomm
