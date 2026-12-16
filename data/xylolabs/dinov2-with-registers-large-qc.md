# Xylolabs/dinov2-with-registers-large-QC

## Resumen

`Xylolabs/dinov2-with-registers-large-QC` es una version cuantizada y empaquetada como context binaries de QNN del backbone de vision `facebook/dinov2-with-registers-large`, un ViT-large auto-supervisado de DINOv2 con 4 register tokens, preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`. El modelo no genera texto ni etiquetas: su tarea es la extraccion de caracteristicas de imagen (`image-feature-extraction`), es decir, producir embeddings de 1024 dimensiones a partir de entradas de 224x224.

El paquete ocupa 0,5 GB en el repositorio, con un binario de encoder de 472,1 MB en precision W8A16, y esta pensado para despliegue en el borde (edge) sobre hardware Qualcomm como la placa QCS6490 DragonWing (Hexagon HTP v68). Su interes practico radica en que traslada un backbone de vision de referencia a la NPU con una paridad coseno de 0,9946 en el token CLS y 0,9932 en los tokens de patch frente al modelo original, a 285,2 ms por imagen (3,5 FPS) en modo `burst`.

La licencia es Apache-2.0, heredada del modelo base de Meta, y el proyecto es una iniciativa comunitaria independiente, sin afiliacion con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-large (Vision Transformer) con 4 register tokens, auto-supervisado DINOv2 |
| Parametros totales | no disponible (el modelo base ViT-large ronda los 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 224x224 |
| Tipos de cuantizacion | W8A16 (pesos de 8 bits, activaciones de 16 bits) en context binaries QNN |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | QNN context binaries para Hexagon NPU, consumidos via `onnxruntime-qnn` (repo de 0,5 GB; binario del encoder de 472,1 MB) |

## Arquitectura y entrenamiento

El modelo base es `facebook/dinov2-with-registers-large`, un Vision Transformer de escala large entrenado con el objetivo auto-supervisado de DINOv2 (destilacion auto-supervisada con discriminacion de instancias) sobre grandes colecciones de imagenes sin etiquetas. La variante "with registers" anade 4 register tokens al conjunto de tokens de entrada, un mecanismo introducido para absorber artefactos de alta norma en los tokens de patch y mejorar la calidad de los mapas de atencion y de las caracteristicas densas.

Esta ficha concreta no reentrena el backbone: toma un commit concreto del modelo de Meta (`e4c89a4e0558`) y lo convierte a un grafo cuantizado W8A16 ejecutable en la NPU Hexagon mediante el backend QNN de ONNX Runtime. La innovacion relevante aqui es de despliegue, no de arquitectura: la compilacion a context binaries QNN permite inferencia acelerada en hardware movil y de borde sin GPU dedicada. No se dispone de informacion sobre el proceso de cuantizacion (calibracion, dataset empleado, metodo exacto) en la documentacion proporcionada.

## Capacidades

- Extraccion de caracteristicas de imagen: genera embeddings (token CLS y tokens de patch) para entradas de 224x224.
- Representaciones densas de patch: utiles para tareas densas como segmentacion, profundidad o correspondencia de puntos, gracias a los register tokens.
- Backbone congelado para transfer learning: sirve como extractor de caracteristicas para clasificacion, recuperacion o deteccion con cabezales ligeros.
- Ejecucion en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`, con modo `burst`.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un encoder de vision.
- No dispone de modo "thinking", vision generativa ni audio.

## Casos de uso

- Recuperacion de imagenes (image retrieval) en el borde: el modelo produce embeddings normalizados que se indexan en una base vectorial local; su ejecucion en NPU permite busqueda visual en dispositivos sin GPU, a 3,5 FPS en QCS6490.
- Clasificacion de imagenes con cabezal ligero: se congela el backbone y se entrena una regresion logistica o MLP sobre el token CLS para tareas de inspeccion industrial o control de calidad en camaras embebidas.
- Segmentacion y estimacion de profundidad: los tokens de patch con register tokens alimentan cabezales densos (p. ej. DPT) para segmentacion semantica o monocular depth en robots y drones con SoC Qualcomm.
- Deduplicacion y agrupamiento de imagenes: calcular embeddings y aplicar clustering (k-means, HNSW) para detectar duplicados o agrupar un catalogo fotografico en un dispositivo local.
- Verificacion visual de bajo consumo: comparar la similitud coseno entre una imagen de referencia y capturas de camara para autenticacion de producto o control de presencia, aprovechando la latencia de 285 ms por imagen.
- Prototipado de pipelines de vision en edge: usar el paquete QNN como sustituto directo del backbone original en aplicaciones ONNX Runtime existentes, con paridad coseno superior a 0,99, para validar despliegue en NPU antes de portar a produccion.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Vision encoder (224x224) | QCS6490 DragonWing | W8A16 | 472,1 MB | 285,2 ms (3,5 FPS) | CLS 0,9946 / patch 0,9932 cos |

No se han publicado en la informacion disponible resultados de benchmarks de tareas downstream (ImageNet, ADE20K, etc.) para esta version cuantizada. El autor remite a `BENCHMARKS.md` del repositorio para el desglose completo de precision.

## Requisitos de hardware

- VRAM/RAM: el binario del encoder ocupa 472,1 MB en W8A16; el repo completo, 0,5 GB. No se indica el pico de memoria en ejecucion.
- GPU recomendadas: no aplica; el paquete esta compilado para NPU Qualcomm Hexagon (HTP v68). Para GPU convencional habria que usar el modelo base en PyTorch/ONNX estandar.
- Consumer GPU: no es el objetivo del paquete; no se documenta soporte en RTX 4090 ni similares.
- Hardware validado: QCS6490 DragonWing (Hexagon HTP v68).
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` (backend QNN), con script `run_dinov2_qc.py` incluido en el repo.
- Latencia y throughput: 285,2 ms por imagen (3,5 FPS) en QCS6490 en modo `burst`.

Instalacion y ejecucion segun la model card:

```sh
pip install onnxruntime onnxruntime-qnn numpy pillow huggingface-hub
hf download Xylolabs/dinov2-with-registers-large-QC --local-dir dinov2-with-registers-large-qc
python3 dinov2-with-registers-large-qc/run_dinov2_qc.py --iters 30
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/dinov2-with-registers-large-QC | no disponible (base ViT-large) | 224x224 | 3,5 FPS en QCS6490 HTP v68; paridad cos 0,9946 (CLS) | Apache-2.0 | Hugging Face, ONNX Runtime QNN |
| facebook/dinov2-with-registers-large | no disponible (base ViT-large) | 224x224 (soporta resoluciones mayores en PyTorch) | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, PyTorch |
| facebook/dinov2-large | no disponible (base ViT-large) | 224x224 | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, PyTorch |

La diferencia clave frente al modelo base es el formato de despliegue: esta version esta cuantizada a W8A16 y compilada a context binaries QNN para NPU Hexagon, mientras que el original se distribuye en pesos PyTorch. No se dispone de datos comparativos de rendimiento con otros backbones de vision en el mismo hardware.

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto ni responde a instrucciones; no debe usarse como modelo de lenguaje.
- Entrada fija de 224x224 en esta compilacion: no se documenta soporte para resoluciones mayores, que el modelo base si admite en PyTorch.
- Cuantizacion W8A16: introduce una perdida de paridad medible (coseno 0,9946 en CLS y 0,9932 en patch); para tareas sensibles a pequenas diferencias conviene validar con datos propios.
- Dependencia de hardware Qualcomm Hexagon: el paquete no es portable a GPU o CPU sin reconvertir; requiere `onnxruntime-qnn` y un SoC compatible.
- Licencia Apache-2.0: permite uso comercial con atribucion; revisar `NOTICE` del repositorio para avisos de terceros.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan sesgos especificos del modelo cuantizado; el backbone hereda los sesgos del dataset de entrenamiento de DINOv2, no detallado en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de embeddings poco fiables en dominios muy alejados de la distribucion de entrenamiento de DINOv2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/dinov2-with-registers-large-QC
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-large
- Commit del modelo base referenciado: https://huggingface.co/facebook/dinov2-with-registers-large/tree/e4c89a4e05589de9b3e188688a303d0f3c04d0f3
- Repositorio de la organizacion (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- ONNX Runtime QNN (backend Qualcomm): https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
