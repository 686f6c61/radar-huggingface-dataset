# odran-ai/circuit-detector

## Resumen

Circuit detector es un modelo de deteccion de objetos basado en RT-DETRv2 con backbone ResNet-18-vd, desarrollado por odran-ai y afinado a partir de PekingU/rtdetr_v2_r18vd. Su proposito especifico es localizar y clasificar los componentes que aparecen en esquemas de circuitos electricos, tanto diagramas impresos como dibujados a mano. El modelo se distribuye en formato ONNX con un peso de 81 MB y un coste de inferencia de aproximadamente 100 ms por imagen en CPU.

La relevancia del modelo radica en su especializacion: no es un detector generico, sino un fine-tuning orientado a 25 clases de componentes de circuitos, entrenado con una combinacion de datos reales (el dataset CGHD de esquemas manuscritos) y 1.600 esquemas sinteticos generados en CircuiTikZ. Esto lo hace util para pipelines de digitalizacion de documentacion tecnica, verificacion automatica de esquemas y herramientas educativas.

El modelo se encuentra en una fase temprana de desarrollo: la model card indica que solo se ha completado una epoca de entrenamiento y que se planea continuar el ajuste. Los resultados son solidos en esquemas impresos (mAP 0,801) pero muy limitados en esquemas dibujados a mano (mAP 0,136).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (transformer de deteccion en tiempo real) con backbone ResNet-18-vd |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; el modelo base aparece como cuantizado en los tags) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Entrada | `pixel_values`, tensor 1x3x640x640 |
| Salidas | `logits` (1x300x25) y `pred_boxes` (1x300x4) |
| Clases detectadas | 25 |
| Tamano del repo | 0,1 GB (81 MB de ONNX) |

## Arquitectura y entrenamiento

El modelo emplea RT-DETRv2, un detector basado en transformer que elimina la necesidad de supresion no maxima (NMS) mediante consultas de objeto aprendidas. El backbone es ResNet-18-vd, una variante de ResNet-18 con convoluciones deformables, lo que reduce el coste computacional frente a backbones mas pesados y permite inferencia en CPU. El checkpoint de partida es PekingU/rtdetr_v2_r18vd en la revision `5650961749fa93567c0d46fc7f43ea4f9e914107`.

El entrenamiento combina dos fuentes de datos. Por un lado, el dataset CGHD ("A Public Ground-Truth Dataset for Handwritten Circuit Diagram Images", Zenodo 15333233, version 15), del que se usaron los drafters 0 a 19: el drafter 8 para validacion, los drafters 4 y 12 para test y el resto para entrenamiento. Las imagenes se redimensionaron y las anotaciones se mapearon a 25 clases. Por otro lado, 1.600 esquemas impresos sinteticos generados aleatoriamente en CircuiTikZ y compilados con Tectonic. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La model card indica que solo se ha completado una epoca de entrenamiento y que se planea continuar el ajuste.

## Capacidades

- Deteccion de objetos en imagenes de esquemas de circuitos electricos, con 25 clases de componentes.
- Localizacion con cajas delimitadoras (`pred_boxes`) y clasificacion con puntuaciones (`logits`) para hasta 300 detecciones por imagen.
- Procesamiento de esquemas impresos (generados en CircuiTikZ o similares) con buen rendimiento.
- Procesamiento de esquemas dibujados a mano, aunque con rendimiento bajo en el estado actual.
- Inferencia en CPU con latencia aproximada de 100 ms por imagen.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.
- No dispone de modo de razonamiento (thinking), vision multimodal ni audio.

## Casos de uso

- Digitalizacion de documentacion tecnica: el modelo detecta y localiza componentes en esquemas impresos escaneados, permitiendo extraer una representacion estructurada de los elementos del circuito para su posterior procesamiento o conversion a formato editable. Su mAP de 0,801 en esquemas impresos lo hace adecuado para este escenario.
- Verificacion automatica de esquemas: en un pipeline de control de calidad, el modelo puede comprobar que un esquema contiene los componentes esperados y que su disposicion coincide con la especificacion, reduciendo la revision manual.
- Herramientas educativas: en aplicaciones de aprendizaje de electronica, el modelo puede identificar componentes en diagramas de ejercicios y proporcionar retroalimentacion al estudiante sobre los elementos presentes.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en ONNX con unos 100 ms por imagen en CPU, es viable procesar grandes volumenes de esquemas en infraestructura sin aceleracion hardware.
- Extraccion de componentes para busqueda y catalogacion: en un repositorio de documentacion tecnica, el modelo permite indexar esquemas por los componentes que contienen, facilitando la busqueda por tipo de componente.
- Asistencia a la conversion de esquemas manuscritos: aunque el rendimiento actual en dibujos a mano es bajo (mAP 0,136), el modelo puede emplearse como base para un flujo de revision asistida donde un operador valida las detecciones, o como punto de partida para un fine-tuning adicional con datos propios.
- Integracion en herramientas CAD o de simulacion: las cajas y clases detectadas pueden alimentar un modulo que reconstruya la topologia del circuito o que genere una representacion intermedia para simuladores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| mAP | 0,801 | Esquemas impresos (held-out) |
| mAP | 0,136 | Esquemas dibujados a mano (drafters held-out de CGHD) |
| Latencia | ~100 ms por imagen | CPU |
| Epocas de entrenamiento | 1 | — |

No se han publicado resultados de benchmarks adicionales (como comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 81 MB de pesos ONNX y entrada de 640x640, el consumo es reducido y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecutarse en CPU (~100 ms por imagen), por lo que cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) aceleraria la inferencia.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano reducido del modelo.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: ~100 ms por imagen en CPU segun la model card; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| odran-ai/circuit-detector | RT-DETRv2 + ResNet-18-vd | no disponible | no aplica | mAP 0,801 (impresos), 0,136 (manuscritos) | Apache-2.0 | ONNX en Hugging Face |
| PekingU/rtdetr_v2_r18vd | RT-DETRv2 + ResNet-18-vd | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | Hugging Face (modelo base) |
| Detectores genericos COCO (p. ej. RT-DETR estandar) | RT-DETR | no disponible | no aplica | no disponible en la informacion | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas especializadas en deteccion de componentes de circuitos.

## Limitaciones y advertencias

- Rendimiento muy bajo en esquemas dibujados a mano (mAP 0,136), lo que limita su uso directo en ese dominio sin revision humana o fine-tuning adicional.
- Entrenamiento incompleto: solo una epoca completada, con planes de continuar el ajuste; los resultados pueden variar en futuras versiones.
- Posibles sesgos derivados de los datos: los esquemas sinteticos se generaron en CircuiTikZ y los manuscritos provienen de un conjunto limitado de drafters (0 a 19), lo que puede reducir la generalizacion a estilos de dibujo o simbolos no representados.
- Riesgo de detecciones erroneas o incompletas en esquemas con componentes poco frecuentes, solapamientos o baja resolucion.
- Ambiguedad en la licencia de los datos de entrenamiento: el registro de Zenodo de CGHD indica CC BY 4.0, pero el README del archivo indica CC BY-SA 3.0; conviene revisar las implicaciones para uso comercial y redistribucion.
- La licencia del modelo es Apache-2.0, pero las obligaciones de atribucion de los datos de entrenamiento deben respetarse (la model card menciona un archivo `NOTICE` junto a los pesos).
- No apto para tareas fuera de la deteccion de componentes de circuitos: no genera texto, no razona y no soporta tool calling ni agentes.
- La model card no documenta el numero de parametros ni el desglose por clase de los resultados, lo que dificulta evaluar el rendimiento en clases concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/odran-ai/circuit-detector
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Dataset CGHD (Zenodo): https://zenodo.org/records/15333233
