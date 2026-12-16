# Xylolabs/regnet-y-004-QC

## Resumen

regnet-y-004-QC es una conversión cuantizada del modelo de clasificación de imágenes facebook/regnet-y-004 (ImageNet-1K, entrada 1x3x224x224) empaquetada como context binaries de QNN para la NPU Hexagon de Qualcomm. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm, y se distribuye bajo licencia Apache-2.0 heredada del modelo original.

El paquete incluye dos builds cuantizados, W8A8 y W8A16, ejecutables mediante onnxruntime-qnn sobre el backend QNN/HTP. El interés práctico está en que permite ejecutar un clasificador RegNetY-004 (arquitectura convolutional de la familia RegNet de Facebook AI Research) en hardware edge con aceleración NPU, alcanzando 767,47 FPS en modo W8A8 sobre un QCS6490 DragonWing con HTP v68.

Es relevante ahora porque los context binaries precompilados eliminan la necesidad de compilar el grafo con el QNN SDK en el dispositivo, reduciendo la fricción de despliegue de visión por computador en plataformas Qualcomm de bajo consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional RegNetY (familia RegNet, diseño de facebook/regnet-y-004) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A8 y W8A16 (context binaries QNN) |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | Apache-2.0 (heredada de facebook/regnet-y-004) |
| Formato de pesos | ONNX context binary para QNN/HTP (`*_ctx.onnx`), con fichero de evaluacion `regnet-y-004_eval.npz` |

## Arquitectura y entrenamiento

El modelo base es RegNetY-004, una red convolucional de la familia RegNet desarrollada por Facebook AI Research, con normalizacion por grupos y bloques residuales, entrenada sobre ImageNet-1K para clasificacion en 1000 clases. La informacion disponible no detalla el numero de tokens ni el esquema de entrenamiento del modelo original; esos datos corresponden a la model card de facebook/regnet-y-004, no incluida en la informacion proporcionada.

Sobre ese modelo, Xylolabs ha generado context binaries cuantizados para la NPU Hexagon (HTP v68) mediante el flujo de QNN/onnxruntime-qnn, en dos variantes: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). La variante W8A8 prioriza throughput (767,47 FPS, latencia mediana de 1,303 ms) con una similitud coseno frente a FP32 de 0,995214; la W8A16 sacrifica velocidad (405,04 FPS, 2,469 ms) a cambio de mayor fidelidad numerica (coseno 0,999000). Los binarios ocupan aproximadamente 6,08 MB (W8A8) y 6,14 MB (W8A16).

## Capacidades

- Clasificacion de imagenes en ImageNet-1K (1000 clases) con entrada fija 1x3x224x224.
- Inferencia acelerada en NPU Qualcomm Hexagon mediante el backend QNN de onnxruntime (`onnxruntime-qnn`).
- Ejecucion en modo `burst` sobre HTP v68, pensada para maximizar throughput en hardware edge.
- Dos niveles de precision seleccionables (W8A8 y W8A16) para balancear velocidad y fidelidad numerica.
- Script de evaluacion incluido (`run_edge_vision_qc.py`) con soporte de fichero de referencia `regnet-y-004_eval.npz` y parametro `--iters`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un clasificador de vision.

## Casos de uso

- Clasificacion de imagenes en camaras edge: el modelo procesa fotogramas 224x224 a mas de 700 FPS en W8A8 sobre QCS6490, lo que permite clasificar en tiempo real flujos de video en dispositivos con NPU Hexagon sin saturar la CPU.
- Control de calidad industrial en linea de produccion: con latencias de 1,3 ms por imagen, se puede inspeccionar cada pieza en cintas transportadoras rapidas y descartar defectos mediante las clases de ImageNet o un fine-tuning posterior.
- Deteccion de contenido en dispositivos IoT: clasificar imagenes capturadas por sensores de bajo consumo antes de decidir si se envian a la nube, reduciendo ancho de banda y coste de transmision.
- Prototipado rapido en placas Qualcomm: los context binaries precompilados permiten validar pipelines de vision en QCS6490 DragonWing sin montar el QNN SDK ni recompilar el grafo, acelerando la fase de pruebas.
- Clasificacion en robots moviles o drones: el consumo reducido de la NPU Hexagon y el tamano de 6 MB del binario encajan en plataformas con restricciones severas de energia y memoria.
- Componente de preprocesado en pipelines multimodales: usar la salida de clases como etiqueta auxiliar para enrutar imagenes hacia modelos mayores o hacia reglas de negocio, aprovechando el bajo coste de inferencia del clasificador.
- Benchmarking de cuantizacion en hardware Qualcomm: las dos variantes W8A8/W8A16 permiten medir el impacto de la precision en latencia y fidelidad (coseno 0,995214 frente a 0,999000) como referencia para otros modelos convertidos al mismo flujo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 6,08 MB | 767,47 FPS | 1,303 ms | 0,995214 |
| QCS6490 DragonWing | W8A16 | 6,14 MB | 405,04 FPS | 2,469 ms | 0,999000 |

No se han publicado en la informacion disponible resultados de benchmarks de precision top-1/top-5 sobre ImageNet-1K para estas variantes cuantizadas; la model card remite a un fichero BENCHMARKS.md no incluido en los datos proporcionados.

## Requisitos de hardware

- Inferencia exclusivamente en NPU Qualcomm Hexagon con soporte QNN; el contexto precompilado esta orientado a HTP v68 (plataforma QCS6490 DragonWing).
- VRAM/RAM estimada: el binario ocupa 6,08 MB (W8A8) y 6,14 MB (W8A16); el consumo de memoria en ejecucion no esta detallado en la informacion proporcionada.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU NVIDIA/AMD, sino para aceleradores Hexagon integrados en SoCs Qualcomm.
- No cabe ni se ejecuta en GPU consumer convencional (RTX 4090, etc.) mediante este paquete; requeriria reconvertir el modelo original a otro runtime.
- Opciones de despliegue: onnxruntime con el proveedor `onnxruntime-qnn`; el script `run_edge_vision_qc.py` del repositorio sirve como ejemplo de ejecucion.
- Latencia y throughput: 1,303 ms / 767,47 FPS en W8A8 y 2,469 ms / 405,04 FPS en W8A16 sobre QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/regnet-y-004-QC (W8A8) | no disponible | 1x3x224x224 | 767,47 FPS en QCS6490 HTP v68 | Apache-2.0 | Hugging Face, ONNX QNN context binary |
| Xylolabs/regnet-y-004-QC (W8A16) | no disponible | 1x3x224x224 | 405,04 FPS en QCS6490 HTP v68 | Apache-2.0 | Hugging Face, ONNX QNN context binary |
| facebook/regnet-y-004 (FP32 original) | no disponible en la informacion | 1x3x224x224 | no disponible en la informacion | Apache-2.0 | Hugging Face, pesos PyTorch |
| Otros clasificadores ImageNet en NPU Hexagon | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de benchmarks de modelos comparables en el mismo hardware, por lo que la comparativa se limita a las dos variantes del propio paquete y al modelo original referenciado.

## Limitaciones y advertencias

- Modelo de clasificacion de vision: no genera texto ni mantiene conversaciones; no debe evaluarse como modelo de lenguaje.
- Entrada fija 1x3x224x224: cualquier imagen debe redimensionarse y normalizarse segun el preprocesado de RegNet antes de la inferencia.
- Los context binaries estan compilados para HTP v68 (QCS6490 DragonWing); en otras versiones de Hexagon o SoCs Qualcomm puede requerirse recompilacion con el QNN SDK.
- La cuantizacion introduce perdida de fidelidad: coseno 0,995214 en W8A8 y 0,999000 en W8A16 frente a FP32; no se han publicado metricas top-1/top-5 que cuantifiquen la caida de precision en ImageNet-1K.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm.
- Licencia Apache-2.0 heredada de facebook/regnet-y-004; el uso comercial esta permitido con las obligaciones habituales de atribucion y aviso de licencia (ver NOTICE).
- El repositorio figura con 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere que los binarios pueden no estar materializados o que el paquete es muy reciente; conviene verificar la disponibilidad real de los ficheros antes de integrarlo en produccion.
- No se dispone de informacion sobre sesgos del modelo original ni sobre su comportamiento fuera del dominio de ImageNet-1K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/regnet-y-004-QC
- Modelo base: https://huggingface.co/facebook/regnet-y-004/tree/53c29f91f4e4
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks referenciado (no incluido en la informacion): BENCHMARKS.md dentro del repositorio del modelo
- Fichero de licencia y avisos referenciado: NOTICE dentro del repositorio del modelo
