# Renesas/CenterNet-R18-ONNX

## Resumen

CenterNet-R18-ONNX es la exportación a ONNX del detector de objetos CenterNet con backbone ResNet18, publicada por Renesas para su plataforma R-Car X5H. Se trata de un modelo de visión por computador anchor-free y basado en keypoints, orientado a inferencia sobre la NPU NPX6 integrada en el SoC R-Car X5H. El checkpoint de origen procede de la configuración `centernet_resnet18_140e_coco` de OpenMMLab MMDetection, entrenada presumiblemente sobre COCO.

El interés del repositorio no radica en el modelo en sí (una arquitectura de detección consolidada y ligera), sino en su cadena de despliegue: el ONNX en FP32 se compila con el toolchain MWMX de Renesas, que realiza un auto-cast a INT8 en tiempo de compilación, sin necesidad de un paso de cuantización separado. El resultado se ejecuta en la NPU NPX6-48K con latencias medidas de 3,467 ms usando 12 cores a 850 MHz y 11,978 ms con un solo core.

Es relevante para desarrolladores de sistemas embebidos y automoción que necesiten detección de objetos de baja latencia sobre hardware Renesas, aunque su utilidad fuera de ese ecosistema es limitada: no hay pesos en formatos estándar como GGUF o safetensors, ni métricas de precisión publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet (detector anchor-free basado en keypoints) con backbone ResNet18 |
| Parametros totales | no disponible (la model card indica que se cuenten del grafo ONNX) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 3 x 512 x 512) |
| Tipos de cuantizacion | FP32 en ONNX; auto-cast a INT8 en tiempo de compilacion por el toolchain MWMX |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`fp32/centernet_r18_8xb16_crop512_140e_coco.onnx`) |

## Arquitectura y entrenamiento

CenterNet es un detector de objetos anchor-free que representa cada objeto mediante un punto clave (el centro) y regresiona simultáneamente el tamaño de la caja y el mapa de calor de clases, evitando el uso de anchors y de supresión no máxima compleja. En esta variante el backbone es ResNet18, una red convolucional de 18 capas, lo que da un modelo compacto y adecuado para inferencia en hardware embebido. La resolución de entrada es de 512 x 512 píxeles, inferida del nombre del checkpoint (`crop512`).

El checkpoint de origen es la configuración `centernet_resnet18_140e_coco` de MMDetection, entrenada durante 140 épocas sobre COCO según el nombre del fichero. No se documentan en la model card detalles sobre composición del dataset, técnicas de aumento de datos, funciones de pérdida ni si hubo ajuste posterior. La innovación destacable del repositorio es de despliegue: el toolchain MWMX de Renesas compila el ONNX FP32 y aplica un auto-cast a INT8 en tiempo de compilación, de modo que no se distribuye un fichero INT8 separado ni se requiere un paso de cuantización manual por parte del usuario.

## Capacidades

- Detección de objetos en imágenes (tarea `object-detection`) mediante CenterNet con backbone ResNet18.
- Detección anchor-free basada en mapas de calor de centros, con regresión de tamaño de caja.
- Inferencia sobre NPU NPX6-48K integrada en el SoC Renesas R-Car X5H mediante el runtime MWMX.
- Ejecución en precisión INT8 tras el auto-cast del toolchain MWMX, a partir de una entrada ONNX FP32.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, capacidades de agente ni soporte multilingüe: es exclusivamente un modelo de detección visual.

## Casos de uso

- Detección de objetos en sistemas de automoción embebidos: el modelo se ejecuta sobre la NPU NPX6 del R-Car X5H con 3,467 ms de latencia usando 12 cores, lo que permite integrarlo en pipelines de percepción en tiempo real dentro de la propia unidad de cómputo del vehículo.
- Sistemas de vigilancia o monitorización en el borde: al ser un detector ligero (ResNet18) con entrada de 512 x 512, puede desplegarse en dispositivos con NPU de bajo consumo para detectar personas, vehículos u objetos en flujos de vídeo.
- Conteo y localización de objetos en líneas de producción industrial: CenterNet proporciona centros y cajas, útil para contar piezas o verificar presencia de componentes en imágenes de cámara con latencia de milisegundos.
- Prototipado de pipelines de visión en hardware Renesas: el flujo ONNX FP32 con auto-cast a INT8 simplifica la puesta en marcha, ya que el desarrollador no necesita gestionar calibración de cuantización.
- Detección en robótica móvil o drones con SoC R-Car X5H: la latencia de 11,978 ms con un solo core deja margen para ejecutar otras tareas en los cores restantes de la NPU.
- Validación de rendimiento en pipelines de CI de hardware (HIL): el repositorio documenta mediciones hardware-in-the-loop en silicio físico, útil como referencia para comparar configuraciones de cores y frecuencia.
- Detección de objetos en aplicaciones de análisis de imagen offline: al ser un ONNX estándar en FP32, puede ejecutarse también con runtimes ONNX convencionales fuera del ecosistema Renesas, aunque sin las optimizaciones del MWMX.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP u otras); indica explícitamente "Accuracy: TBD — not yet measured/published for this repo". Sí se publican latencias medidas en hardware real:

| Runtime | Precision | Dispositivo | Latencia (ms) | Tipo |
|---|---|---|---|---|
| MWMX Runtime | INT8 (auto) | X5H, 1 NPU, 1 core, 850 MHz | 11,978 | Medida |
| MWMX Runtime | INT8 (auto) | X5H, 1 NPU, 1 core, 850 MHz | 11,989 | Medida (2026-09-16) |
| MWMX Runtime | INT8 (auto) | X5H, 1 NPU, 12 cores, 850 MHz | 3,467 | Medida |

Configuración del benchmark: una NPU, batch size 1, entrada 3 x 512 x 512 (inferida). Las mediciones se realizaron hardware-in-the-loop sobre silicio físico R-Car X5H mediante el pipeline de CI `metawaremx_runtime` (objetivo "APM80"). No se han publicado resultados de benchmarks de precisión (MMLU, COCO mAP, etc.) en la información disponible.

## Requisitos de hardware

- Hardware de destino principal: placa Renesas R-Car X5H con NPU NPX6-48K.
- Runtime necesario: Renesas MWMX Runtime para la ejecución optimizada en la NPU; el ONNX FP32 también puede cargarse con runtimes ONNX convencionales, aunque sin el auto-cast a INT8 del toolchain MWMX.
- VRAM estimada: no disponible. El tamaño del repositorio es de 0,1 GB, lo que da una cota superior aproximada del peso del ONNX FP32; el modelo es lo bastante pequeño para caber en memoria de sistemas embebidos.
- GPU recomendadas: no aplica para el flujo principal (ejecución en NPU). Para ejecución alternativa con ONNX Runtime en GPU no se proporcionan datos de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño (0,1 GB de repo), aunque no hay mediciones publicadas en GPU consumer.
- Opciones de despliegue: MWMX Runtime sobre NPX6 (flujo documentado); ONNX Runtime como alternativa genérica no documentada por el autor.
- Latencia y throughput: 11,978 ms con 1 core y 3,467 ms con 12 cores a 850 MHz en R-Car X5H (batch 1). El throughput no se publica, pero a partir de la latencia de 12 cores se deduce un máximo teórico aproximado de 288 inferencias por segundo en esa configuración.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos. Como referencia estructural, CenterNet con ResNet18 es una arquitectura de detección ligera comparable a otros detectores anchor-free de tamaño similar (por ejemplo, variantes de YOLO o FCOS con backbones pequeños), pero no hay datos de precisión ni de latencia de esos modelos en la información proporcionada para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterNet-R18-ONNX (Renesas) | no disponible | 512 x 512 | 3,467 ms (12 cores, X5H); precision no publicada | Apache-2.0 | Hugging Face, ONNX FP32 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado métricas de precisión (mAP u otras) para este repositorio; la model card las marca como "TBD". No es posible evaluar su calidad de detección sin medirla.
- El número de parámetros no está publicado y debe calcularse a partir del grafo ONNX.
- El flujo de despliegue documentado está ligado al ecosistema Renesas (placa R-Car X5H, NPU NPX6, runtime MWMX); fuera de ese hardware se pierden las optimizaciones y el auto-cast a INT8.
- El auto-cast a INT8 lo realiza el toolchain MWMX en tiempo de compilación; no se distribuye un fichero INT8 separado ni se documenta el proceso de calibración, lo que puede afectar a la precisión en dominios distintos de COCO.
- El modelo está entrenado presumiblemente sobre COCO (inferido del nombre del checkpoint); no se documenta su comportamiento en clases fuera de ese dataset ni en dominios específicos como automoción o industria.
- No hay información sobre sesgos, robustez ante condiciones de iluminación adversas, oclusiones o resoluciones distintas de 512 x 512.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base procede de MMDetection y conviene verificar las condiciones de los pesos de origen.
- No se documentan requisitos de versión del runtime MWMX ni compatibilidad con versiones futuras del toolchain.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/CenterNet-R18-ONNX
- Configuración de origen en MMDetection: https://github.com/open-mmlab/mmdetection/blob/main/configs/centernet/metafile.yml
- Descarga del modelo: `hf download Renesas/CenterNet-R18-ONNX --repo-type=model --include "fp32/*"`
