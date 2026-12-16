# qualcomm/Real-ESRGAN-x4plus

## Resumen

Real-ESRGAN-x4plus es un modelo de superresolucion de imagenes (image-to-image) que escala una imagen de entrada por un factor de 4x con perdida minima de calidad. El modelo original fue desarrollado por el equipo de Xintao Wang y colaboradores (paper arXiv:2107.10833) y esta ficha corresponde a la version optimizada y exportada por Qualcomm para dispositivos con chips Snapdragon y Dragonwing, dentro de su catalogo Qualcomm AI Hub Models.

La implementacion es una derivada de la arquitectura Real-ESRGAN-x4plus, una variante mas grande y potente que Real-ESRGAN-general-x4v3. El repositorio de Qualcomm contiene ficheros preexportados en ONNX, QNN_DLC y TFLITE, en precision float y w8a8, listos para desplegar en NPU de dispositivos Qualcomm con QAIRT 2.51 y ONNX Runtime 1.30.0.

Es relevante porque permite ejecutar superresolucion 4x en tiempo real en movil y edge (entre 8,6 ms y 127 ms por inferencia segun chipset y precision), con un modelo de solo 16,7 M de parametros y 63,9 MB en float (16,7 MB en w8a8), lo que lo hace viable en produccion embebida sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de superresolucion (derivada de Real-ESRGAN-x4plus); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 16,7 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float y w8a8 (cuantizacion de pesos y activaciones a 8 bits) |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (float y w8a8); checkpoint original RealESRGAN_x4plus |
| Resolucion de entrada | 128x128 |
| Factor de escala | 4x |
| Tamano del modelo | 63,9 MB (float), 16,7 MB (w8a8) |
| Tamano del repositorio | 6,9 GB |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo principal | NPU |

## Arquitectura y entrenamiento

Real-ESRGAN-x4plus es una red de superresolucion basada en el paradigma de Real-ESRGAN, que emplea un generador con bloques residuales densos (RRDB) y una estrategia de entrenamiento con degradaciones sinteticas realistas para reconstruir imagenes de baja calidad. La variante x4plus es la version de mayor capacidad frente a general-x4v3.

La informacion proporcionada no detalla el numero de tokens ni la composicion del dataset de entrenamiento (no aplica al ser un modelo de vision), ni si se empleo RLHF/DPO. Tampoco se especifican innovaciones tecnicas adicionales mas alla de la propia arquitectura Real-ESRGAN y del proceso de optimizacion y cuantizacion realizado por Qualcomm AI Hub Workbench para compilar, perfilar y evaluar el modelo en NPU.

## Capacidades

- Superresolucion de imagenes con factor de escala 4x sobre entradas de 128x128.
- Reconstruccion de detalle y reduccion de artefactos en imagenes degradadas.
- Inferencia acelerada en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550).
- Ejecucion en precision float y w8a8, con reduccion de tamano y latencia en w8a8.
- Exportacion con configuraciones personalizadas (pesos fine-tuned, formas de entrada propias, dispositivo y runtime objetivo) mediante la libreria Qualcomm AI Hub Models.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Restauracion de fotos en movil: el modelo escala imagenes 4x en el propio dispositivo con latencias de 8,6 a 127 ms segun chipset, permitiendo mejorar fotos antiguas o de baja resolucion sin enviar datos a la nube.
- Mejora de miniaturas y previsualizaciones en aplicaciones de galeria: al ejecutarse en NPU con 16,7 MB en w8a8, puede integrarse en apps Android para generar vistas ampliadas de calidad bajo demanda.
- Reconstruccion de capturas de pantalla y documentos escaneados: la superresolucion 4x mejora la legibilidad de texto en imagenes de baja resolucion antes de aplicar OCR.
- Pipeline de vision por computador en edge: como preprocesado para modelos de deteccion o reconocimiento que se benefician de entradas de mayor resolucion, ejecutandose en el mismo SoC Qualcomm.
- Procesado de video en tiempo real en dispositivos Dragonwing (IoT industrial, camaras): con latencias de decenas de milisegundos por fotograma en NPU, es viable para streaming de baja resolucion reescalado.
- Prototipado y evaluacion en Qualcomm AI Hub Workbench: usar el modelo preexportado para perfilar rendimiento y memoria en distintos chipsets antes de decidir el despliegue final.
- Fine-tuning y exportacion personalizada: partir del checkpoint RealESRGAN_x4plus y reexportar con formas de entrada o pesos adaptados a un caso concreto mediante la libreria ai-hub-models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la informacion disponible. Si se proporcionan metricas de rendimiento de inferencia por chipset y precision:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 22,436 | 7 - 331 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 24,745 | 1 - 337 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 25,693 | 5 - 339 | NPU |
| Snapdragon X2 Elite | ONNX | float | 35,02 | 8 - 8 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 38,063 | 10 - 336 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 49,905 | 0 - 718 | NPU |
| Snapdragon X Elite | ONNX | float | 65,251 | 38 - 38 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 65,767 | 6 - 10 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 105,767 | 7 - 11 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 116,883 | 3 - 720 | NPU |
| QCS8450 | ONNX | float | 116,883 | 3 - 720 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 127,461 | 6 - 11 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 8,629 | 2 - 465 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 9,593 | 3 - 3 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a8 | 12,354 | 6 - 462 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 15,407 | 2 - 727 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 23,542 | 21 - 21 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 37,783 | 2 - 741 | NPU |

La cuantizacion w8a8 reduce la latencia aproximadamente a un tercio respecto a float en los chipsets con datos comparables.

## Requisitos de hardware

- VRAM/RAM: el modelo ocupa 63,9 MB en float y 16,7 MB en w8a8; la memoria pico reportada durante la inferencia oscila entre 3 MB y 741 MB segun chipset y precision.
- GPU recomendadas: no se especifican GPU de escritorio; el despliegue objetivo son NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Cabe en dispositivos consumer: si, en moviles y portatiles con Snapdragon 8 Gen 1 o superior, X Elite/X2 Elite y Dragonwing.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC) y TFLITE; exportacion personalizada con la libreria Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: 8,6 a 127 ms por inferencia de 128x128 segun chipset y precision (ver tabla de benchmarks); no se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Escala | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Real-ESRGAN-x4plus (Qualcomm) | 16,7 M | 4x | BSD-3-Clause | ONNX, QNN_DLC, TFLITE en NPU Qualcomm | Optimizado y cuantizado w8a8 para edge |
| Real-ESRGAN-general-x4v3 | No disponible en la informacion | 4x | No disponible en la informacion | No disponible en la informacion | Variante mas ligera segun la model card |
| Real-ESRGAN-x4plus original (xinntao) | No disponible en la informacion | 4x | No disponible en la informacion | PyTorch | Implementacion de referencia citada por Qualcomm |

No se dispone de datos de benchmarks de calidad de imagen para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo esta optimizado y exportado especificamente para dispositivos Qualcomm; su uso en otras plataformas requeriria reexportar desde el checkpoint original.
- La resolucion de entrada documentada es 128x128; para imagenes mayores sera necesario trocear o redimensionar, con posible perdida de coherencia en bordes.
- La cuantizacion w8a8 reduce latencia y tamano, pero puede introducir degradacion de calidad frente a float; no se aportan metricas de PSNR/SSIM para cuantificarla.
- Riesgo de artefactos y alucinacion visual: como todo modelo generativo de superresolucion, puede inventar texturas o detalles no presentes en la imagen original.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endorsement; revisar obligaciones de redistribucion.
- No se especifican sesgos conocidos ni limitaciones por idioma (no aplica).
- La informacion de benchmarks se limita a latencia y memoria; no hay evaluaciones de calidad perceptual publicadas en la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Real-ESRGAN-x4plus
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/real_esrgan_x4plus
- Repositorio ai-hub-models (Real-ESRGAN-x4plus): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/real_esrgan_x4plus
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper arXiv:2107.10833: https://arxiv.org/abs/2107.10833
- Web de Qualcomm: https://www.qualcomm.com/
