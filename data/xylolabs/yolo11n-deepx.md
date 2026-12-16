# Xylolabs/YOLO11n-DEEPX

## Resumen

YOLO11n-DEEPX es un binario INT8 en formato DXNN v9 del detector de objetos Ultralytics YOLO11 en su variante nano (`yolo11n`), cuantizado y compilado específicamente para el acelerador NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye a través de Hugging Face con la librería `dxrt` y el pipeline `object-detection`.

El modelo resuelve la inferencia de detección de objetos sobre hardware edge especializado: en lugar de ejecutar el grafo en CPU o GPU, entrega un único grafo DXNN con tres cabezas de detección crudas (strides 8, 16 y 32) y normalización RGB fusionada, pensado para cargarse con `dx-open-runtime` sobre una tarjeta DX-M1. El interés actual es la eficiencia: 3,72 MB de binario y 96,03 FPS en un solo stream sobre una tarjeta M.2 con PCIe Gen3 x4, lo que lo hace relevante para despliegues de visión en el borde con presupuesto de potencia y latencia muy ajustados.

Al ser una cuantización del modelo oficial `Ultralytics/YOLO11` (clases COCO de 80 categorías, entrada 640x640), hereda su licencia AGPL-3.0 y su arquitectura, pero no es un modelo de lenguaje: no tiene parámetros de lenguaje, contexto de texto ni capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de detección de objetos YOLO11 (variante nano), grafo único con tres cabezas de detección (strides 8, 16 y 32) y normalización RGB fusionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 (binario DXNN v9) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | GNU AGPL-3.0 (heredada de Ultralytics/YOLO11, `ultralytics/assets` v8.3.0) |
| Formato de pesos | DXNN v9 (binario propietario del runtime DEEPX `dxrt`), 3,72 MB, 1 grafo |

## Arquitectura y entrenamiento

YOLO11n-DEEPX no entrena un modelo nuevo: es una cuantización a INT8 y compilación a DXNN v9 del checkpoint `yolo11n` de Ultralytics, con entrada fija de 640x640 y 80 clases COCO. El grafo resultante expone tres salidas crudas correspondientes a las cabezas de detección con strides 8, 16 y 32, e incorpora la normalización RGB dentro del propio grafo para evitar preprocesado adicional en el host. El postprocesado (decodificación de cajas y NMS) queda fuera del binario y se realiza en el host con el ejemplo `vision.py` de `dx-open-runtime`.

Los datos de entrenamiento originales son los del YOLO11n de Ultralytics (conjunto COCO para detección), aunque la model card no detalla número de tokens, composición del dataset ni si hubo etapas de ajuste adicionales en la cuantización. No se documenta en la información disponible ningún método de calibración concreto (por ejemplo, calibración de rangos por capa o QAT). La innovación técnica destacable es la integración completa en un solo grafo DXNN con normalización fusionada y la paridad reportada frente al modelo en FP32: coseno de 0,999571 en las cabezas crudas sobre 5 imágenes.

## Capacidades

- Detección de objetos en imágenes: 80 clases COCO, entrada 640x640, salida en tres cabezas crudas (strides 8, 16 y 32).
- Inferencia cuantizada a INT8 sobre NPU DEEPX DX-M1 mediante `dx-open-runtime` y el driver `dx-open-driver`.
- Normalización RGB integrada en el grafo, lo que simplifica el pipeline de preprocesado en el host.
- Ejecución en un único grafo (1 graph, 3,72 MB), adecuada para despliegues con memoria muy limitada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión.
- No tiene capacidades multilingües ni modo de razonamiento (thinking).
- El postprocesado (decodificación de cajas, IoU, NMS) no está incluido y debe implementarse en el host.

## Casos de uso

- Inspección visual en línea de producción: el modelo detecta defectos o piezas en cintas transportadoras a 96 FPS en un solo stream, lo que permite procesar vídeo en tiempo real en una tarjeta M.2 de bajo consumo sin depender de una GPU dedicada.
- Vigilancia y analítica de aforo en el borde: al ejecutarse sobre una NPU DX-M1 con 6,985 ms de tiempo de firmware por frame, es adecuado para cámaras IP que necesitan contar personas o vehículos localmente sin enviar vídeo a la nube.
- Robótica móvil y drones: el binario de 3,72 MB y la latencia de 10,413 ms por frame encajan en plataformas embebidas con presupuesto térmico y de potencia reducido, donde la detección de obstáculos debe ser reactiva.
- Sistemas de control de calidad en retail y logística: detección de productos, huecos en estanterías o paquetes en cintas, con la ventaja de que el modelo corre íntegramente en el dispositivo y reduce el ancho de banda de red.
- Puertas de acceso y control de presencia: detección de personas en cámaras fijas con procesamiento local, útil cuando la privacidad o la conectividad impiden el análisis en servidor.
- Prototipado y evaluación de hardware DEEPX: el repositorio sirve como referencia para validar el pipeline `dx-open-driver` + `dx-open-runtime` + `dx_open_rt` antes de compilar modelos propios a DXNN.
- Integración en pipelines de visión existentes: al mantener las tres cabezas crudas de YOLO11n, se puede reutilizar el postprocesado estándar de Ultralytics en el host tras adaptar la lectura de los ficheros `head8_0.bin`, `head16_0.bin` y `head32_0.bin`.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con `dx_open_rt` sobre `dxm1-open 3.0.0`, un solo stream, 10 calentamientos y 100 ejecuciones del frame cero (excluye decodificación de imagen y NMS):

| Metrica | Valor |
|---|---:|
| Tamano del binario | 3,72 MB (1 grafo) |
| Throughput (single stream) | 96,03 FPS (10,413 ms por frame) |
| Tiempo de firmware en NPU | 6,985 ms por frame |
| Coseno de cabezas crudas vs FP32 (5 imagenes) | 0,999571 |
| Objetos COCO detectados a IoU >= 0,50 | 9/17 |

No se han publicado resultados de benchmarks estándar (mAP en COCO val, latencia en otras plataformas) en la información disponible. La model card remite a `BENCHMARKS.md` del repositorio para tiempos completos, baselines y paridad, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, en formato tarjeta M.2 con PCIe Gen3 x4 y firmware 2.7.6 (probado con `dxm1-open 3.0.0`).
- VRAM estimada: no aplica en el sentido habitual; el binario ocupa 3,72 MB y se ejecuta en la NPU DX-M1, no en GPU. No se dispone de cifras de memoria del dispositivo.
- GPU recomendadas: no aplica; el formato DXNN v9 es específico de DEEPX y no se ejecuta en A100, H100 ni RTX 4090 sin reconversión.
- Cabe en GPU consumer: no, al ser un binario propietario para NPU DEEPX. Para ejecutar YOLO11n en GPU consumer habría que usar el checkpoint original de Ultralytics en otro formato.
- Opciones de despliegue: `dx-open-driver` (driver) + `dx-open-runtime` (runtime) + el binario `dx_open_rt`; el ejemplo `vision.py` del runtime gestiona la preparación de entradas y la decodificación de salidas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 10,413 ms por frame y 96,03 FPS en un solo stream; 6,985 ms de tiempo de firmware en NPU por frame. No se reportan cifras para múltiples streams ni para otras configuraciones de PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n-DEEPX (este) | no disponible | no aplica | 96,03 FPS en DX-M1, coseno 0,999571 vs FP32 | AGPL-3.0 | Hugging Face, formato DXNN v9 |
| Ultralytics/YOLO11 (yolo11n) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Hugging Face, pesos PyTorch |
| Otras cuantizaciones de YOLO11n (ONNX, TensorRT, TFLite) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 (heredada) | Depende del runtime |

La comparación directa más relevante es con el checkpoint original `Ultralytics/YOLO11`, del que este binario es una cuantización INT8: misma arquitectura y licencia, pero distinto formato y hardware objetivo. No se dispone en la información proporcionada de cifras de rendimiento de alternativas comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics/YOLO11: el uso comercial en productos o servicios en red puede obligar a liberar el código fuente; conviene revisar las obligaciones antes de integrarlo en producción.
- Dependencia total de hardware DEEPX DX-M1 y del stack `dx-open-driver` / `dx-open-runtime`; no es portable a GPU, CPU ni a otras NPU sin reconversión.
- El binario no incluye postprocesado (decodificación de cajas ni NMS); el host debe implementarlo, lo que afecta a la latencia extremo a extremo.
- La cuantización INT8 introduce pérdida de precisión: la model card reporta 9/17 objetos COCO detectados a IoU >= 0,50 en la prueba de paridad, lo que indica que la tasa de detección puede ser inferior a la del modelo FP32 en escenas con objetos pequeños o poco contrastados.
- Los benchmarks se midieron con un solo stream y sobre el frame cero; no hay datos publicados de mAP en COCO val ni de comportamiento en condiciones variadas de iluminación, oclusión o resolución.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- Sin datos de sesgos: al ser un detector COCO, hereda los sesgos de clase y de dominio del dataset original (predominio de escenas cotidianas, posibles sesgos demográficos en clases de personas).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/YOLO11n-DEEPX
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos (referenciados en la model card): BENCHMARKS.md dentro del repositorio del modelo en Hugging Face
- Licencia (referenciada en la model card): LICENSE y NOTICE dentro del repositorio del modelo en Hugging Face
