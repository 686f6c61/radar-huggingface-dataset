# UGREENDEV/RK182X-CNN-YOLO26s-Seg

## Resumen

RK182X-CNN-YOLO26s-Seg es un paquete de modelos de segmentación de imagen en formato RKNN, derivado del modelo YOLO26s-Seg de Ultralytics y convertido por UGREENDEV para su ejecución sobre los NPU de los SoC Rockchip RK1820 y RK1828. El modelo se distribuye con el identificador de repositorio `UGREENDEV/RK182X-CNN-YOLO26s-Seg` y el nombre interno `CNN-YOLO26s-Seg-T20`.

Se trata de un modelo CNN de segmentación de instancias, con una única configuración publicada: resolución de entrada de 640x640, cuantización de pesos y activaciones de 8 bits (w8a8) y un solo núcleo NPU. Requiere RKNN Runtime v1.1.0 y el driver correspondiente en el dispositivo, por lo que su uso está restringido a hardware Rockchip de la familia RK182X en lugar de servidores GPU convencionales.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de despliegue empaquetado para inferencia en el borde, con verificación de integridad mediante SHA-256 y requisitos explícitos de licencia GPL. No se han publicado métricas de rendimiento ni especificaciones de entrenamiento más allá de la procedencia desde Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (YOLO26s-Seg de Ultralytics, convertido a RKNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; entrada fija 640x640) |
| Tipos de cuantizacion | w8a8 (pesos de 8 bits, activaciones de 8 bits) |
| Idiomas soportados | no disponible (tarea de vision, sin componentes linguisticos) |
| Licencia | other (modelo fuente bajo GNU Affero General Public License v3.0; se aplican tambien las licencias de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (artefactos binarios propietarios de Rockchip), con `config.json`, `SHA256SUMS`, `LICENSE` y `NOTICE` |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentacion de instancias basada en YOLO26s-Seg del proyecto Ultralytics, exportada y convertida al formato RKNN mediante las herramientas de Rockchip. La configuracion publicada opera a 640x640 pixeles con cuantizacion w8a8 y un unico nucleo NPU, compatible con los chips RK1820 y RK1828 y con RKNN Runtime v1.1.0.

No se proporcionan datos sobre el entrenamiento del modelo fuente: ni numero de tokens o imagenes, ni composicion del dataset, ni si hubo post-entrenamiento. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion y de la conversion a RKNN. Las unicas cifras operativas disponibles son la resolucion de entrada (640x640), la profundidad de cuantizacion (8 bits en pesos y activaciones) y el numero de nucleos NPU empleados (1).

## Capacidades

- Segmentacion de instancias sobre imagenes RGB de 640x640 pixeles, con salida de mascaras por objeto.
- Deteccion de objetos acoplada a la segmentacion, heredada de la formulacion YOLO-Seg.
- Inferencia en hardware de borde Rockchip RK1820 y RK1828 mediante RKNN Runtime v1.1.0.
- Verificacion de integridad de los pesos mediante sumas SHA-256 incluidas en el repositorio.
- Capacidad de ejecucion con un solo nucleo NPU, lo que permite despliegue en chips de recursos limitados.
- Generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso, audio y capacidades multilingues: no disponibles (modelo especializado en vision).
- Modos de pensamiento o vision-ampliada: no disponibles.

## Casos de uso

- Inspeccion visual en dispositivo en placas RK1820 o RK1828: el modelo segmenta objetos en imagenes capturadas por camaras IP y devuelve mascaras para conteo y control de calidad, sin necesidad de servidores GPU externos.
- Vigilancia perimetral con segmentacion: al trabajar a 640x640 con un nucleo NPU, puede ejecutarse en camaras inteligentes para delimitar personas, vehiculos y objetos frente a areas prohibidas.
- Analisis de imagenes agricolas en drones o estaciones de campo: segmentacion de cultivos o plagas sobre fotografia aerea, aprovechando el bajo consumo de un NPU embebido.
- Control industrial de cadenas de montaje: deteccion y mascara de piezas defectuosas a pie de linea, con inferencia local que evita el envio de imagenes fuera de la fabrica.
- Segmentacion de organos o tejidos en imagen medica de baja resolucion, siempre que la tarea no requiera precision sanitaria critica y la cuantizacion w8a8 sea aceptable.
- Automatizacion de inventario con robots moviles: segmentacion de mercancias en estanterias con inferencia en el propio robot, integrada en un ecosistema Rockchip.
- Prototipado de pipelines de segmentacion: al derivarse de Ultralytics, permite validar la logica de segmentacion en RKNN antes de llevar el flujo a produccion en hardware Rockchip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifica VRAM ni huella de memoria del modelo; el tamano del repositorio se indica como 0.0 GB, sin detalle de bytes por fichero.
- Hardware objetivo: chips Rockchip RK1820 y RK1828, con un nucleo NPU disponible para esta configuracion.
- Entorno de ejecucion obligatorio: RKNN Runtime v1.1.0 y driver compatible; la version del dispositivo se comprueba con `rknn-smi -v`.
- No esta pensado para GPU de consumo ni para aceleracion CUDA: es un artefacto RKNN propietario de Rockchip.
- No aplica el ecosistema habitual de despliegue de LLM (vLLM, llama.cpp, Ollama, TGI); el despliegue se realiza mediante RKNN Toolkit y RKNN Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-CNN-YOLO26s-Seg | no disponible | 640x640 | w8a8 | other (fuente AGPL v3.0) | Hugging Face (UGREENDEV) |
| YOLO26s-Seg de Ultralytics (modelo fuente) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | AGPL v3.0 | Repositorio Ultralytics |
| Modelos YOLO-Seg para borde de otros proveedores | no disponible | no disponible | no disponible | diversas | no disponible |

Solo se dispone de la relacion de dependencia explicita con el modelo fuente de Ultralytics; no hay datos comparativos de rendimiento ni de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Entrada fija a 640x640 pixeles; imagenes de mayor resolucion requieren redimensionado o teselado manual.
- La cuantizacion w8a8 puede degradar la precision de las mascaras frente al modelo original en punto flotante.
- Requiere RKNN Runtime v1.1.0 y driver compatible; una version distinta o no coincidente en el dispositivo puede impedir la carga.
- Solo funciona en RK1820 y RK1828; no es portable directamente a otros SoC ni a GPU.
- Uso de los ficheros de la configuracion conjuntamente y verificacion SHA-256 previa obligatoria segun las instrucciones del autor.
- Licencia del modelo fuente GNU AGPL v3.0: implica obligaciones de licencia y attribution; se deben revisar tambien las condiciones de RKNN Toolkit y RKNN Runtime.
- Riesgo de alucinacion no aplica en sentido linguistico, pero la segmentacion puede producir falsos positivos en escenas no cubiertas por el entrenamiento original.
- No se documentan sesgos, idiomas ni rendimiento especifico para deteccion de personas o clases sensibles.
- El repositorio no muestra descargas ni likes en el momento de consulta, lo que limita la evidencia comunitaria sobre su fiabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/UGREENDEV/RK182X-CNN-YOLO26s-Seg
- Modelo fuente (Ultralytics): https://github.com/ultralytics/ultralytics
