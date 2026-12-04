# ruisv/rcdl-d-fine

## Resumen

D-FINE Nano para RK3588 es un modelo de detección de objetos DETR compilado para la NPU del SoC Rockchip RK3588/RK3588S. Lo publica el desarrollador `ruisv` como parte del ecosistema RCDL, una biblioteca en C++17 y Python que gestiona la NPU, la RGA y la VPU de estas placas como un único pipeline de copia cero. El modelo deriva del D-FINE Nano de código abierto (backbone HGNetv2, 640 píxeles de entrada, entrenado sobre COCO) publicado por el grupo USTC, y se distribuye como fichero `.rnpu` en fp16 de 9,8 MB, listo para cargar sin exportación a ONNX ni conversión a `.rknn`.

El modelo resuelve un problema muy concreto: desplegar un detector DETR sin NMS sobre hardware de borde Rockchip con una latencia de decenas de milisegundos. Al ser un DETR, cada una de las 300 consultas produce directamente una caja y 80 logits de clase, de modo que no hace falta supresión de no máximos: el umbral de confianza es el único filtro. Esto simplifica el postprocesado y reduce la carga de CPU en la placa.

Es relevante para quienes trabajan con visión embebida en RK3588 porque ofrece una alternativa ligera (9,8 MB) frente a detectores más pesados como RF-DETR Nano (186,3 MB), con una precisión numéricamente equivalente a la del modelo ONNX en fp32 y una licencia Apache-2.0 que permite redistribución comercial. El modelo está pensado exclusivamente para inferencia en la NPU de RK3588/RK3588S mediante el runtime propietario de RCDL, no para GPU ni CPU de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DETR (D-FINE Nano) con backbone HGNetv2, 300 consultas, sin NMS |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640×640 RGB) |
| Tipos de cuantización | fp16 (build `.rnpu` compilado por el compilador NPU de RCDL) |
| Idiomas soportados | no aplica (detección de objetos, 80 clases COCO) |
| Licencia | Apache-2.0 (código D-FINE y pesos Nano) |
| Formato de pesos | `.rnpu` (formato propio de RCDL, no `.rknn`, no ONNX, no safetensors) |
| Entrada | uint8 RGB 640×640, estirada (no letterbox), normalización `/255` interna |
| Salida | 300 consultas × (caja cx, cy, w, h en 0..1 + 80 logits de clase) |
| Tamaño del fichero | 9,8 MB |
| Pipeline | object-detection |
| Modelo base | ustc-community/dfine-nano-coco (exportado desde `DFineForObjectDetection` de transformers, opset 17) |
| Runtime | RCDL 0.3.1 o superior, sobre driver rknpu del BSP del fabricante |

## Arquitectura y entrenamiento

El modelo es un DETR de la familia D-FINE en su variante Nano, con backbone HGNetv2 y entrada de 640×640. La arquitectura sigue el esquema de detección end-to-end de DETR: un codificador-decodificador transformer con 300 consultas de objeto que predicen directamente cajas y clases, eliminando la necesidad de NMS. El decodificador incluye atención deformable, cuya operación de muestreo (GridSample) se ejecuta en CPU en el runtime de RCDL y constituye la parte no acelerada por la NPU.

Los pesos provienen del modelo `ustc-community/dfine-nano-coco`, entrenado sobre el conjunto COCO con las 80 clases estándar. El autor no detalla en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un detector). La innovación técnica destacable es el proceso de compilación: el modelo se exporta a ONNX (opset 17) y se compila a `.rnpu` en fp16 mediante el compilador NPU de RCDL, que genera segmentos ejecutables en la NPU con operadores de CPU intercalados. Frente al modelo ONNX en coma flotante, la build fp16 alcanza un F1 de 0,998 sobre 20 imágenes COCO con detecciones a score 0,5 emparejadas por clase e IoU 0,5, con una diferencia mediana de score de 0,0012.

## Capacidades

- Detección de objetos en 80 clases COCO (persona, vehículo, animal, objetos cotidianos) sobre imágenes RGB de cualquier resolución, reescaladas a 640×640.
- Detección end-to-end sin NMS: cada par (consulta, clase) con sigmoide por encima del umbral es una detección.
- Salida de cajas en píxeles de la imagen original, con coordenadas `x1, y1, x2, y2`.
- Procesamiento de fotogramas de vídeo decodificados por la VPU mediante `det.process_frame(frame)`, sin copia intermedia.
- Ejecución en uno o en los tres núcleos NPU del RK3588 mediante `rcdl.Engine(path, core=rcdl.NpuCore.ALL)`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector visual puro.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Videovigilancia en borde: el modelo procesa fotogramas decodificados por la VPU directamente en la NPU, con 76-83 ms de inferencia por fotograma en un solo núcleo, lo que permite análisis en tiempo real en una placa de bajo consumo sin enviar vídeo a la nube.
- Detección de personas y vehículos en cámaras IP: las 80 clases COCO cubren los objetos habituales en escenas urbanas, y la salida sin NMS simplifica el postprocesado en el propio dispositivo.
- Contadores de aforo y analítica de tráfico: al devolver cajas en píxeles de origen y admitir fotogramas de vídeo, se integra en pipelines de conteo por zona con lógica de aplicación en CPU.
- Robótica móvil y drones: el tamaño de 9,8 MB y la latencia de decenas de milisegundos encajan en presupuestos de cómputo y memoria de plataformas embebidas basadas en RK3588.
- Inspección industrial y control de calidad: detección de objetos y componentes en cadenas de producción donde se requiere inferencia local determinista y sin dependencia de conectividad.
- Sistemas de alerta con privacidad: al ejecutarse íntegramente en la placa, las imágenes no salen del dispositivo, lo que facilita el cumplimiento de normativas de protección de datos en despliegues de vigilancia.
- Prototipado de visión embebida: sirve como referencia para comparar el rendimiento de D-FINE Nano frente a RF-DETR Nano en el mismo hardware y benchmark.

## Benchmarks y rendimiento

| Modelo | Inferencia RK3588S | Tarea completa RK3588S | Inferencia RK3588 | Tarea completa RK3588 | Resultado en `bus.jpg` |
|---|---|---|---|---|---|
| D-FINE Nano | 76,46 ms | 79,8 ms | 82,76 ms | 87,0 ms | 1 autobús, 4 personas |
| RF-DETR Nano (referencia) | 131,41 ms | no disponible | no disponible | no disponible | 1 autobús, 4 personas |

Mediciones del benchmark de RCDL 0.3.0 sobre el runtime NPU propio, driver rknpu 0.9.8, un núcleo NPU, gobernador de CPU `performance` y proceso fijado a los núcleos A76, mediana de nueve ejecuciones tras al menos un segundo de calentamiento. El RK3588S ejecutó kernel BSP 6.1.118 y el RK3588 kernel 6.1.141. "Inferencia" incluye los segmentos NPU y los operadores de CPU intercalados; "tarea completa" añade el reescalado a la entrada y la decodificación.

Con los tres núcleos NPU y los gobernadores por defecto de las placas, un RK3588 tarda 49 ms frente a 73 ms en un solo núcleo. La parte de CPU del modelo corresponde al muestreo de atención deformable del decodificador (GridSample).

Frente al modelo ONNX en coma flotante sobre 20 imágenes COCO, estiradas de la misma forma, con detecciones a score 0,5 emparejadas por clase e IoU 0,5: F1 de 0,998 y diferencia mediana de score de 0,0012. Todas las detecciones no emparejadas quedan a menos de 0,03 del umbral.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU integrada; no se ejecuta en GPU ni CPU de propósito general.
- Memoria: el fichero pesa 9,8 MB en fp16; el consumo de memoria del runtime no está detallado en la información disponible.
- Kernels verificados: BSP 6.1.118 (RK3588S) y 6.1.141 (RK3588), con driver rknpu 0.9.8.
- No verificado en RK3576 ni RK356x; no soportado sobre el driver `rocket` del kernel mainline.
- Despliegue: exclusivamente mediante RCDL 0.3.1 o superior, instalable desde el canal conda `https://mirrors.ruis.ai/conda` para linux-aarch64.
- Latencia medida: 76,46 ms de inferencia y 79,8 ms de tarea completa en RK3588S a un núcleo; 82,76 ms y 87,0 ms en RK3588; 49 ms en RK3588 con los tres núcleos.
- Gobernador de CPU: se recomienda `performance`; con `schedutil` los tiempos pueden multiplicarse hasta por cuatro y variar entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Tamaño | Arquitectura | Entrada | Latencia en RK3588S | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| D-FINE Nano (este modelo) | 9,8 MB | DETR D-FINE, HGNetv2 | 640×640 | 76,46 ms (inferencia) | Apache-2.0 | `.rnpu` en Hugging Face |
| RF-DETR Nano | 186,3 MB | DETR RF-DETR | no disponible | 131,41 ms (inferencia) | no disponible | `.rnpu` en Hugging Face (`ruisv/rcdl-rf-detr`) |
| D-FINE Nano original (ustc-community) | no disponible | DETR D-FINE, HGNetv2 | 640×640 | no aplica (no compilado para NPU) | Apache-2.0 | Pesos transformers en Hugging Face |

El modelo compilado ofrece la menor latencia y el menor tamaño de los dos detectores COCO de RCDL, con resultados equivalentes en la imagen de prueba. Frente al D-FINE Nano original en formato transformers, la diferencia es el formato y el runtime: el original no está compilado para la NPU de RK3588 y requiere exportación y conversión propias.

## Limitaciones y advertencias

- El formato `.rnpu` es propio de RCDL y su especificación puede cambiar; el stack NPU de RCDL está marcado como experimental.
- Solo se ejecuta en RK3588/RK3588S con el driver rknpu del BSP del fabricante; no hay soporte para RK3576, RK356x ni el driver `rocket` del kernel mainline.
- No hay build `.rknn` disponible, por lo que no funciona con librknnrt ni rknn-toolkit2.
- El detector debe crearse con `coco_category_ids=False`; el valor por defecto (`True`) está pensado para RF-DETR y produce etiquetas incorrectas con este modelo.
- No hay NMS: el umbral `conf_thresh` es el único filtro y se aplica por par (consulta, clase), lo que puede producir detecciones solapadas.
- La imagen se estira al cuadrado de 640×640 en lugar de aplicar letterbox; pasar fotogramas con otra relación de aspecto deforma los objetos, tal como se entrenó el modelo.
- El rendimiento medido depende del gobernador `performance`; con `schedutil` los tiempos pueden ser hasta cuatro veces mayores y variables.
- Riesgo de sesgo y alucinación: al entrenarse sobre COCO, hereda los sesgos de ese conjunto en cuanto a clases, contextos y distribución geográfica; puede producir detecciones espurias en escenas fuera de distribución.
- Licencia Apache-2.0 sobre los pesos y el fichero compilado, con permiso de redistribución comercial; la licencia de RCDL es independiente y también Apache-2.0.
- El modelo se entrenó sobre COCO, cuyos términos de uso deben respetarse en despliegues comerciales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-d-fine
- Modelo base en Hugging Face: https://huggingface.co/ustc-community/dfine-nano-coco
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación del stack NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Documentación de modelos y contrato de entrada de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Benchmark de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Repositorio upstream D-FINE: https://github.com/Peterande/D-FINE
- RF-DETR Nano compilado para RK3588: https://huggingface.co/ruisv/rcdl-rf-detr
- Canal conda de RCDL: https://mirrors.ruis.ai/conda
