# Xylolabs/DenseNet-169-QC

## Resumen
DenseNet-169-QC es un paquete de binarios de contexto QNN cuantizados de DenseNet-169, la red convolucional densa de torchvision para clasificacion de imagenes en ImageNet-1K con entrada de 224x224 pixels y 3 canales. Lo publica el usuario Xylolabs dentro del ecosistema onnxruntime-qnn, con el objetivo de ejecutar la inferencia directamente sobre la NPU Hexagon de Qualcomm (HTP v68) en lugar de la CPU o la GPU.

El repositorio incluye dos variantes cuantizadas, W8A8 y W8A16, orientadas a dispositivos con el SoC QCS6490 DragonWing. La propuesta es relevante porque demuestra como una arquitectura clasica de vision por computador puede empaquetarse como binario de contexto QNN y desplegarse en el borde con latencias de milisegundos y throughput superior a los 240 FPS en la variante W8A8.

No se trata de un modelo entrenado desde cero por el autor: los pesos provienen de torchvision DenseNet-169 y la contribucion es el proceso de conversion y cuantizacion para el backend QNN de ONNX Runtime. El repositorio es muy reciente y tiene un tamano declarado de 0.0 GB en los metadatos de Hugging Face, aunque los binarios citados en la model card ocupan aproximadamente 15 MB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-169 (red convolucional densa, torchvision) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija 1x3x224x224 |
| Tipos de cuantizacion | W8A8 y W8A16 |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | BSD-3-Clause |
| Formato de pesos | binarios de contexto QNN (.onnx) para onnxruntime-qnn |

## Arquitectura y entrenamiento
La arquitectura subyacente es DenseNet-169, una red convolucional en la que cada capa recibe como entrada las salidas de todas las capas anteriores dentro de un mismo bloque denso, lo que reduce el numero de parametros respecto a ResNet de profundidad comparable y favorece la reutilizacion de caracteristicas. El modelo original esta entrenado sobre ImageNet-1K para clasificacion de imagenes con entradas de 224x224 pixels.

El proceso de entrenamiento no se describe en la informacion disponible: los pesos proceden del modelo preentrenado de torchvision y el autor no documenta fine-tuning ni cambios en el dataset. La innovacion tecnica del repositorio es la compilacion y cuantizacion al backend QNN de Qualcomm, con dos esquemas de precision: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits y activaciones en 16 bits). Los binarios se generan para el Hexagon Tensor Processor v68 y se ejecutan en modo burst.

## Capacidades
- Clasificacion de imagenes de una sola etiqueta sobre las 1000 clases de ImageNet-1K.
- Inferencia en NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecucion QNN.
- Ejecucion en dos niveles de precision cuantizada: W8A8 para maximo rendimiento y W8A16 para mayor fidelidad numerica.
- Procesamiento de entradas de imagen de tamano fijo 1x3x224x224.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No tiene capacidades multilingues ni de vision-lenguaje: es un clasificador puro.
- No dispone de modo thinking ni de salidas de audio.

## Casos de uso
- Clasificacion de imagenes en tiempo real en dispositivos de borde: con 245 FPS en W8A8 sobre QCS6490, el modelo puede procesar flujos de video a resolucion de entrada 224x224 y etiquetar cada fotograma sin saturar la CPU.
- Control de calidad industrial en linea de produccion: integrado en una camara con SoC Qualcomm, permite descartar piezas defectuosas por categoria visual con latencia mediana de 4 ms.
- Clasificacion de productos en comercio minorista o logistica: el modelo asigna categorias de ImageNet a fotos capturadas por terminales portatiles con NPU Hexagon.
- Filtrado previo en pipelines de vision: como primera etapa de un sistema mayor, reduce el coste computacional al descartar imagenes irrelevantes antes de pasar a modelos mas pesados.
- Prototipado de aplicaciones de reconocimiento visual en movilidad: al ejecutarse en NPU, deja libre la CPU y la GPU para otras tareas del sistema.
- Evaluacion de cuantizacion en hardware Qualcomm: el par W8A8/W8A16 permite medir el compromiso entre throughput y fidelidad (coseno 0.968 frente a 0.999 respecto a FP32) antes de decidir el despliegue.
- Demostracion de despliegue ONNX Runtime QNN: sirve como referencia reproducible para convertir otros modelos de torchvision al backend Hexagon.

## Benchmarks y rendimiento
Mediciones publicadas en la model card sobre QCS6490 DragonWing (Hexagon HTP v68, modo burst, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 15.21 MB | 245.38 FPS | 4.075 ms | 0.968129 |
| QCS6490 DragonWing | W8A16 | 15.49 MB | 117.63 FPS | 8.501 ms | 0.999207 |

No se han publicado resultados de benchmarks de precision top-1/top-5 sobre ImageNet en la informacion disponible. La model card remite a un archivo BENCHMARKS.md del repositorio para el desglose completo.

## Requisitos de hardware
- VRAM/RAM: los binarios ocupan aproximadamente 15.2 MB (W8A8) y 15.5 MB (W8A16); el consumo de memoria en ejecucion no esta detallado en la informacion disponible.
- GPU recomendadas: no aplica; el modelo esta compilado para la NPU Hexagon HTP v68 de Qualcomm, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no es el objetivo del paquete; los binarios QNN no se ejecutan en tarjetas NVIDIA o AMD sin reconversion.
- Hardware objetivo: SoC QCS6490 DragonWing con Hexagon HTP v68; otros chips Qualcomm con la misma generacion de HTP no estan verificados en la informacion disponible.
- Opciones de despliegue: ONNX Runtime con el proveedor QNN (paquetes onnxruntime y onnxruntime-qnn), mediante el script run_edge_vision_qc.py incluido en el repositorio.
- Latencia y throughput: 4.075 ms y 245.38 FPS en W8A8; 8.501 ms y 117.63 FPS en W8A16, medidos en modo burst sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenseNet-169-QC (W8A8/W8A16) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | Hugging Face, binarios QNN |
| DenseNet-169 (torchvision original) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | torchvision, pesos PyTorch |
| ResNet-50 (torchvision) | no disponible | 1x3x224x224 | no aplica | BSD-3-Clause | torchvision, pesos PyTorch |

La comparativa se limita a modelos de la misma familia y tarea porque no se han proporcionado datos de otras alternativas cuantizadas para Hexagon. No se dispone de cifras de precision top-1 para establecer una comparacion cuantitativa de rendimiento entre ellas.

## Limitaciones y advertencias
- El modelo solo clasifica imagenes en las 1000 clases de ImageNet-1K; no generaliza a categorias fuera de ese vocabulario sin reentrenamiento.
- La variante W8A8 presenta una similitud coseno de 0.968 frente a FP32, lo que implica una degradacion numerica apreciable; para aplicaciones sensibles conviene W8A16 (0.999).
- Los binarios estan compilados para Hexagon HTP v68 (QCS6490); no son portables a otras NPU o GPU sin reconversion.
- No se documentan sesgos del modelo original de torchvision ni evaluaciones de robustez en la informacion disponible.
- El riesgo de alucinacion no aplica en el sentido habitual, pero si el de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- La licencia BSD-3-Clause permite uso comercial con atribucion; debe conservarse el aviso de copyright y el archivo NOTICE.
- El repositorio figura con 0 descargas y 0 likes y un tamano declarado de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que el paquete es muy reciente; conviene verificar la integridad de los archivos antes de usarlo en produccion.
- El proyecto es independiente y no esta afiliado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/DenseNet-169-QC
- DenseNet-169 en torchvision: https://pytorch.org/vision/stable/models/densenet.html
- Repositorio del autor (assets y referencia): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo BENCHMARKS.md citado en la model card: https://huggingface.co/Xylolabs/DenseNet-169-QC/blob/main/BENCHMARKS.md
- Archivo NOTICE de licencias: https://huggingface.co/Xylolabs/DenseNet-169-QC/blob/main/NOTICE
