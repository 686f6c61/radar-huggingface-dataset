# Xylolabs/regnet-x-032-QC

## Resumen

`regnet-x-032-QC` es un paquete de binarios de contexto QNN cuantizados del modelo torchvision RegNetX-3.2GF, orientado a clasificacion de imagenes en ImageNet-1K con entrada fija de 1x3x224x224. Lo publica Xylolabs como proyecto comunitario independiente, sin afiliacion con Qualcomm, y su proposito es ejecutar la red sobre la NPU Hexagon de plataformas Qualcomm mediante el ejecutor `onnxruntime-qnn`.

El modelo original es una red neuronal convolucional de la familia RegNet, con 3.2 GFLOPs y parametros en el orden de decenas de millones (el dato exacto no figura en la informacion proporcionada). El repositorio ocupa 0.1 GB e incluye dos builds cuantizados, W8A8 y W8A16, junto con scripts de ejecucion y evaluacion. Su relevancia practica radica en que permite inferencia de vision a cientos de cuadros por segundo en hardware embebido de Qualcomm, algo util para despliegues en el borde con presupuesto de latencia muy ajustado.

La ficha se limita a describir lo documentado en la model card y en los metadatos de Hugging Face; los datos ausentes se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RegNetX-3.2GF (CNN, torchvision), exportada y compilada a binarios de contexto QNN |
| Parametros totales | No disponible (el nombre indica 3.2 GFLOPs, no numero de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija 1x3x224x224 |
| Tipos de cuantizacion | W8A8 y W8A16 (pesos a 8 bits; activaciones a 8 o 16 bits) |
| Idiomas soportados | No disponible (tarea de clasificacion de imagenes, sin componente linguistico) |
| Licencia | BSD-3-Clause (heredada de torchvision RegNetX-3.2GF) |
| Formato de pesos | Binarios de contexto QNN en ONNX (`*_htpv68_ctx.onnx`), mas fichero de evaluacion `regnet_x_3_2gf_eval.npz` |

Datos adicionales del repositorio: tamano aproximado de 0.1 GB, libreria `onnxruntime`, pipeline `image-classification`, tags `qualcomm`, `hexagon`, `qnn`, `onnxruntime-qnn`. El binario W8A8 pesa 20.85 MB y el W8A16 20.86 MB.

## Arquitectura y entrenamiento

La red base es RegNetX-3.2GF de torchvision, una CNN de la familia RegNet disenada mediante busqueda de diseno de espacios de redes (design space exploration). No hay informacion en la model card sobre el procedimiento de entrenamiento, el numero de tokens o imagenes vistas, la composicion del dataset ni el uso de tecnicas de ajuste adicionales; el unico dato implicito es que se trata del checkpoint estandar de torchvision entrenado para ImageNet-1K.

La innovacion tecnica de este repositorio no reside en la arquitectura sino en el pipeline de despliegue: compilacion del grafo a binarios de contexto QNN para el Hexagon Tensor Processor v68 (HTP v68) y cuantizacion en dos configuraciones, W8A8 y W8A16. La variante W8A16 preserva mas precision en activaciones a costa de throughput, mientras que W8A8 prioriza velocidad. El paquete incluye un script `run_edge_vision_qc.py` para ejecutar la inferencia y evaluar con el fichero NPZ de referencia.

## Capacidades

- Clasificacion de imagenes en ImageNet-1K con entrada RGB de 224x224.
- Inferencia acelerada en NPU Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Dos perfiles de precision intercambiables: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numerica).
- Ejecucion en modo `burst` sobre el HTP, segun los benchmarks publicados.
- Evaluacion reproducible con el fichero `regnet_x_3_2gf_eval.npz` y el script incluido.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un clasificador de imagenes puro.
- No se documentan capacidades de vision mas alla de la clasificacion cerrada sobre las clases de ImageNet-1K.

## Casos de uso

- Clasificacion de imagenes en tiempo real en dispositivos embebidos con SoC Qualcomm: con 2.286 ms de latencia mediana en W8A8 sobre QCS6490, el modelo permite procesar video a mas de 400 FPS, suficiente para pipelines de camara con margen amplio.
- Inspeccion visual en linea de fabricacion: la latencia inferior a 3 ms por imagen encaja en cadenas de produccion donde cada pieza debe clasificarse antes de la siguiente estacion.
- Prefiltrado en sistemas de camaras inteligentes: el modelo actua como primera etapa que descarta fotogramas sin interes antes de enviarlos a un modelo mayor en la nube o en otro acelerador.
- Clasificacion de producto en terminales de punto de venta o logistica: el bajo consumo de memoria (binarios de unos 21 MB) permite cargar el modelo en dispositivos con recursos limitados.
- Prototipado de aplicaciones de vision en el borde: el script `run_edge_vision_qc.py` y el NPZ de evaluacion facilitan validar precision y latencia antes de integrar el modelo en una aplicacion mayor.
- Benchmarking de aceleradores Hexagon: al publicar throughput, latencia y similitud coseno frente a FP32, el paquete sirve como referencia para comparar configuraciones de cuantizacion y modos de ejecucion del HTP.
- Deteccion de contenido en flujos de camaras de vigilancia o domotica: la clasificacion por clases de ImageNet permite etiquetar escenas y disparar alertas sin depender de conectividad.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 20.85 MB | 437.52 FPS | 2.286 ms | 0.987690 |
| QCS6490 DragonWing | W8A16 | 20.86 MB | 303.21 FPS | 3.298 ms | 0.995819 |

No se han publicado en la informacion disponible resultados de benchmarks de precision top-1/top-5 sobre ImageNet ni comparaciones con otros modelos. La model card remite a `BENCHMARKS.md` para el desglose completo, pero ese contenido no forma parte de la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm, con el ejecutor `onnxruntime-qnn`. Los binarios de contexto QNN son especificos de esa generacion de HTP; no se documenta compatibilidad con otras versiones.
- Plataforma de referencia en los benchmarks: QCS6490 DragonWing.
- VRAM/memoria: no se indica un requisito de VRAM; los binarios ocupan unos 21 MB cada uno, por lo que el modelo cabe holgadamente en memoria de sistemas embebidos.
- GPU de escritorio: no disponible. Al ser binarios de contexto QNN para Hexagon, no se documenta ejecucion en A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el paquete no esta pensado para GPU de consumo.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn`, mediante el script `run_edge_vision_qc.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 2.286 ms / 437.52 FPS en W8A8 y 3.298 ms / 303.21 FPS en W8A16 sobre QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia interna del propio paquete, la comparacion entre sus dos builds es la siguiente:

| Build | Precision | Tamano | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| W8A8 | Pesos 8 bits, activaciones 8 bits | 20.85 MB | 437.52 FPS | 2.286 ms | 0.987690 |
| W8A16 | Pesos 8 bits, activaciones 16 bits | 20.86 MB | 303.21 FPS | 3.298 ms | 0.995819 |

El resto de alternativas (otras variantes de RegNet, MobileNet, EfficientNet u otros clasificadores compilados para Hexagon) no aparecen en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de clasificacion cerrada sobre las clases de ImageNet-1K: no genera texto, no responde preguntas y no admite etiquetas personalizadas sin reentrenamiento.
- Entrada fija de 1x3x224x224: cualquier imagen debe redimensionarse y normalizarse segun el preprocesado estandar de torchvision.
- Los binarios de contexto QNN estan compilados para HTP v68; no hay garantia de funcionamiento en otras generaciones de Hexagon ni en CPU o GPU.
- La cuantizacion W8A8 reduce la fidelidad numerica (coseno 0.987690 frente a FP32); en aplicaciones sensibles a pequenas diferencias de probabilidad conviene evaluar W8A16 (coseno 0.995819) a costa de menor throughput.
- No se documentan sesgos especificos, pero al heredar el checkpoint de torchvision para ImageNet-1K arrastra los sesgos de dicho dataset y de sus clases.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin endoso; deben respetarse las condiciones del fichero NOTICE.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated.
- No se documenta soporte multilingue ni ningun componente linguistico.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/regnet-x-032-QC
- RegNet en torchvision: https://pytorch.org/vision/stable/models/regnet.html
- Repositorio de assets referenciado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciados, no incluidos en la informacion): BENCHMARKS.md dentro del repositorio del modelo
- Aviso de licencia (referenciado, no incluido en la informacion): NOTICE dentro del repositorio del modelo
