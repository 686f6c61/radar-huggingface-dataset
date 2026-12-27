# ruisv/rcdl-d-fine

## Resumen

`ruisv/rcdl-d-fine` es un modelo de deteccion de objetos D-FINE Nano ya compilado para la NPU de los SoC Rockchip RK3588 y RK3588S, distribuido como un unico fichero `.rnpu` de 9,8 MB en fp16. No requiere exportar a ONNX ni convertir a `.rknn`: el fichero lo carga directamente el runtime de NPU propio de RCDL, que habla con el driver `rknpu` del kernel BSP del fabricante. El modelo base es `ustc-community/dfine-nano-coco`, la variante Nano de D-FINE de la Universidad de Ciencia y Tecnologia de China, un detector DETR con backbone HGNetv2 a 640x640 entrenado sobre COCO (80 clases, 300 queries).

Su relevancia practica es doble: por un lado ofrece un detector sin NMS (cada par query-clase con sigmoide por encima del umbral es una deteccion) con 76,46 ms de inferencia en RK3588S a un solo nucleo de NPU, y por otro elimina por completo la cadena de herramientas de Rockchip (`rknn-toolkit2`, `librknnrt`) del flujo de despliegue. La licencia Apache-2.0 cubre tanto el codigo como los pesos, por lo que es redistribuible tambien en uso comercial. El repo tiene 0 descargas y 0 likes en el momento de la consulta y el tamano del repositorio aparece como 0.0 GB en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (D-FINE) con backbone HGNetv2, 300 queries, resolucion de entrada 640x640 |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 (build `.rnpu`); no hay build `.rknn` publicado |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes; etiquetas COCO en ingles) |
| Licencia | Apache-2.0 (codigo D-FINE y pesos Nano; RCDL tambien Apache-2.0, con terminos independientes) |
| Formato de pesos | `.rnpu` (formato propio de RCDL); fichero `dfine_n_640_fp16.rnpu` de 9,8 MB |
| Entrada | uint8 RGB, 640x640, imagen estirada (no letterbox), division por 255 incluida en el build |
| Salida | 300 queries, cada una con caja (cx, cy, w, h en 0..1) y 80 logits de clase; sin NMS |
| Modelo base | `ustc-community/dfine-nano-coco` (exportado desde `DFineForObjectDetection` de transformers, opset 17) |
| Libreria | `rcdl` (C++17 / Python) |
| Funciones de perdida | no disponible |

## Arquitectura y entrenamiento

D-FINE Nano es un detector de la familia DETR (end-to-end, sin necesidad de supresion no maxima) con backbone HGNetv2, exportado desde la implementacion `DFineForObjectDetection` de transformers. El cabezal emite 300 queries que producen directamente cajas normalizadas en el rango 0..1 y 80 logits de clase correspondientes a los indices contiguos de las categorias COCO. La decodificacion especulativa que da nombre a D-FINE se emplea en el entrenamiento del detector; en el artefacto compilado lo relevante es que la salida es directamente filtrable por umbral de sigmoide sin paso posterior de NMS.

No se dispone de detalles del entrenamiento en la informacion proporcionada: ni numero de tokens o imagenes, ni composicion del dataset (se sabe que es COCO), ni si hubo ajuste fino adicional o RLHF. Lo que si esta documentado es la cadena de compilacion: el modelo se exporta a ONNX en opset 17 y se compila a `.rnpu` con el compilador de NPU de RCDL, que genera los segmentos que corren en NPU y deja en CPU la operacion que no puede ejecutar la NPU. Segun la model card, la parte ejecutada en CPU corresponde al muestreo de atencion deformable (GridSample) del decodificador. La validacion frente al modelo ONNX en coma flotante sobre 20 imagenes COCO (estiradas igual, detecciones a score 0.5 emparejadas por clase e IoU 0.5) da una F1 de 0.998 y una diferencia mediana de score de 0.0012.

## Capacidades

- Deteccion de objetos sobre 80 clases COCO con 300 queries y salida end-to-end sin NMS.
- Cajas en coordenadas de pixel de la imagen origen: el runtime devuelve las cajas en pixeles de la fuente, no en el espacio 640x640.
- Ejecucion en NPU de Rockchip: RK3588 y RK3588S (verificado en kernels 6.1.118 y 6.1.141 con `rknpu` 0.9.8); RK3576 desde RCDL 0.12.0 (kernel 6.1.141).
- Ejecucion en uno o en los tres nucleos de NPU mediante `rcdl.NpuCore.ALL`.
- Entrada directa desde memoria de imagen: el runtime acepta un array de numpy o un frame de video decodificado por VPU con `det.process_frame(frame)`, dentro de un pipeline sin copias (NPU + RGA + VPU).
- Sin tool calling, sin capacidades de agentes, sin razonamiento multi-paso y sin capacidad multilingue: es un detector de imagenes.
- Filtrado por umbral configurable `conf_thresh` (0.5 por defecto) aplicado a cada par (query, clase).

## Casos de uso

- Deteccion de personas y vehiculos en camaras IP embarcadas: el modelo procesa frames de un decodificador de video VPU mediante `det.process_frame`, con 87,0 ms por tarea completa en RK3588 y 79,8 ms en RK3588S, lo que permite llevar varias camaras en un mismo SoC.
- Analitica de afluencia en comercio y espacios publicos: al emitir 80 clases COCO sin NMS, se obtienen directamente conteos de personas, bolsos, vehiculos o animales con un umbral unico, simplificando la logica de negocio en el dispositivo.
- Robotica de bajo coste y drones: un detector de 9,8 MB y fp16 cabe holgadamente en la memoria de un RK3588S y deja los nucleos ARM libres para el control, sin depender de la nube para la percepcion.
- Control de calidad industrial en cinta de produccion: con inferencia sub-100 ms y coordenadas en pixeles de la imagen original, se pueden definir zonas de rechazo sin transformar las cajas.
- Sistemas de vigilancia con alertas locales: el modelo se ejecuta en el borde y solo se envian eventos (clase, score, caja) a un servidor, reduciendo el ancho de banda y evitando enviar video fuera del sitio.
- Purga y prototipado de pipelines MLOps: al ejecutarse el formato `.rnpu` dentro de RCDL junto a modelos `.rknn`, sirve para comparar detectores DETR con y sin NMS en la misma placa en fase de evaluacion.
- Automatizacion de medidas y conteo en obra o logistica: las cajas normalizadas y el score permiten aplicar reglas de tamano o distancia sin postproceso adicional.

## Benchmarks y rendimiento

| Modelo | Inferencia RK3588S | Tarea completa RK3588S | Inferencia RK3588 | Tarea completa RK3588 | Resultado en `bus.jpg` |
|---|---|---|---|---|---|
| D-FINE Nano (`.rnpu`, 9,8 MB) | 76,46 ms | 79,8 ms | 82,76 ms | 87,0 ms | 1 autobus, 4 personas |
| RF-DETR Nano (`.rnpu`, 186,3 MB) | 131,41 ms | no disponible | no disponible | no disponible | 1 autobus, 4 personas |

Mediciones de RCDL 0.3.0 con paquetes conda sobre el runtime de NPU propio de RCDL, driver de NPU 0.9.8, un nucleo de NPU, gobernador de CPU `performance` y proceso fijado a los nucleos A76, mediana de nueve ejecuciones tras al menos un segundo de calentamiento. Con los tres nucleos de NPU y los gobernadores por defecto de la placa, un RK3588 tardo 49 ms frente a 73 ms con un solo nucleo.

Validacion frente al ONNX en coma flotante en 20 imagenes COCO (imagen estirada igual, detecciones a score 0.5 emparejadas por clase e IoU 0.5): F1 de 0.998 y diferencia mediana de score de 0.0012; todas las detecciones no emparejadas quedan a menos de 0,03 del umbral. No se han publicado otros resultados de benchmarks de precision (AP/AR en COCO, mAP) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 y RK3588S (NPU via driver `rknpu` de los kernels BSP 6.1.118 y 6.1.141); RK3576 soportado desde RCDL 0.12.0. RK356x no esta soportado y el driver `rocket` del kernel mainline tampoco.
- Consumo de memoria del modelo: fichero de 9,8 MB en fp16; no se publica un desglose de memoria de inferencia en NPU.
- Aceleradores alternativos (A100, H100, RTX 4090): no aplica, el artefacto solo corre en la NPU de Rockchip a traves de RCDL.
- Despliegue: paquetes conda de RCDL (0.3.1 o posterior para el ejemplo de uso) en linux-aarch64; runtime propio de NPU. No intervienen `librknnrt` ni `rknn-toolkit2`.
- Latencia medida: 76,46 ms de inferencia y 79,8 ms de tarea completa en RK3588S; 82,76 ms y 87,0 ms en RK3588 (un nucleo de NPU, gobernador `performance`).
- Throughput estimado: del orden de 12-13 detecciones por segundo por nucleo de NPU en RK3588S, y aproximadamente 20 fps con los tres nucleos activos en RK3588. No se publica throughput medido como tal.
- Aviso de latencia: con el gobernador `schedutil` por defecto, las filas de benchmark que alternan NPU y CPU pueden medir hasta cuatro veces esos tiempos, con variacion entre ejecuciones, sin cambios en los resultados.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto / entrada | Inferencia RK3588S | Licencia | Notas |
|---|---|---|---|---|---|
| D-FINE Nano (`ruisv/rcdl-d-fine`) | 9,8 MB (fp16, `.rnpu`) | 640x640 estirada | 76,46 ms | Apache-2.0 | Formato `.rnpu` propio de RCDL, runtime experimental |
| RF-DETR Nano (`ruisv/rcdl-rf-detr`) | 186,3 MB | 640x640 | 131,41 ms | no disponible | Mismo autor y runtime; su cabezal puntua ids de categoria COCO entre 1 y 90 |
| D-FINE Nano COCO (`ustc-community/dfine-nano-coco`) | no disponible | 640x640 | no aplica (pesos sin compilar) | Apache-2.0 | Modelo base de este artefacto, en formato PyTorch/transformers |

No se han publicado datos comparativos de precision (mAP o AP COCO) en la informacion disponible, por lo que la comparacion se limita a tamano, latencia medida en la misma plataforma y licencia.

## Limitaciones y advertencias

- Formato y pila experimental: el fichero usa el formato `.rnpu` de RCDL, que segun la model card puede cambiar, y la pila de NPU de RCDL esta marcada como experimental. No existe build `.rknn` de este modelo.
- Sin NMS: el umbral `conf_thresh` es el unico filtro y se aplica por cada par (query, clase). Un umbral bajo puede producir detecciones redundantes de la misma instancia; no hay logica de supresion que lo mitigue.
- Preprocesado obligatorio: la imagen debe estirarse a 640x640, no aplicar letterbox. Imagenes muy panoramicas o verticales se deforman, lo que penaliza la deteccion de objetos alargados.
- Valores por defecto del runtime: hay que crear el detector con `coco_category_ids=False`. El valor por defecto (`True`) esta pensado para RF-DETR, cuyas clases usan los ids de categoria COCO y no los indices contiguos 0..79 de D-FINE.
- Precision limitada a fp16 y a la cuantizacion del build: la unica comparativa publicada es frente al ONNX en coma flotante sobre 20 imagenes, con F1 0.998, no frente al modelo original en PyTorch.
- Dependencia de plataforma: solo RK3588, RK3588S y, desde RCDL 0.12.0, RK3576. Sin soporte para RK356x ni para el driver `rocket` del kernel mainline.
- Riesgo de fallo por gobernador de CPU: con `schedutil` los tiempos medidos se disparan hasta 4x por la alternancia NPU/CPU. En produccion conviene fijar `performance` o fijar el proceso a los nucleos A76.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible. El modelo esta entrenado sobre COCO, con las clases y la distribucion de escenas que esa base de datos introduce; las clases fuera de las 80 de COCO no se detectan.
- Riesgo de alucinacion: no aplica como tal en un detector, pero si el riesgo de falsos positivos con umbral bajo, ya que no hay supresion por solapamiento.
- Restricciones de licencia: Apache-2.0 cubre los pesos y el fichero compilado; permite uso comercial y redistribucion. La licencia de RCDL (tambien Apache-2.0) es independiente y no condiciona a los pesos.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, y 0.0 GB reportados en el tamano del repo; el proyecto tiene poca validacion externa o adopcion publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-d-fine
- Fichero de pesos: https://huggingface.co/ruisv/rcdl-d-fine/resolve/main/dfine_n_640_fp16.rnpu
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion de la pila de NPU de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Documentacion de modelos y contratos de entrada de RCDL: https://github.com/ruisv/rcdl/blob/main/docs/MODELS.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Repositorio original D-FINE: https://github.com/Peterande/D-FINE
- Modelo base en Hugging Face: https://huggingface.co/ustc-community/dfine-nano-coco
- Modelo comparable del mismo autor (RF-DETR Nano): https://huggingface.co/ruisv/rcdl-rf-detr
- Espejo de paquetes conda de RCDL: https://mirrors.ruis.ai/conda
