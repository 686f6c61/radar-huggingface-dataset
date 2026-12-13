# softandsweet/giangndm-yolo11-onnx-rngd-fxbex

## Resumen

YOLO11n RNGD FXBEX es un artefacto empaquetado del modelo de deteccion de objetos YOLO11n (variante nano de Ultralytics), exportado a ONNX y posteriormente convertido al formato propietario FXBX para su ejecucion sobre aceleradores Furiosa RNGD. Lo publica el usuario `softandsweet` como derivado del modelo original `giangndm/yolo11-onnx`, aplicando fusion de convoluciones y activaciones junto con un diseno de layout de entrada contiguo. No es un modelo de lenguaje ni un transformer generativo: es un detector convolucional de una sola etapa orientado a inferencia de baja latencia en hardware especifico.

El paquete esta pensado para ejecutarse mediante la herramienta de linea de comandos `fxbx run yolo11-onnx`, que lanza un ejemplo incluido y muestra los resultados de deteccion sobre una imagen de 640x640. El repositorio ocupa aproximadamente 0,1 GB e incluye el binario FXBX, instrucciones de uso y referencias al modelo original.

Su relevancia es acotada: sirve como ejemplo de referencia para validar el stack de compilacion y ejecucion de Furiosa (Furiosa Torch 2026.4.0, PyTorch 2.10.0+cpu, ONNX 1.23.2, onnx2torch 1.5.15 y TorchVision 0.25.0+cpu) sobre el acelerador RNGD, mas que como modelo de proposito general. La licencia AGPL-3.0 heredada del modelo original condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos de una etapa (YOLO11n), exportada a ONNX y empaquetada en formato FXBX con fusion de convolucion y activacion |
| Parametros totales | no disponible (la variante YOLO11n es la mas pequena de la familia; el numero exacto no se indica en la informacion) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | FXBX (artefacto propietario); modelo origen en ONNX |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11n, un detector convolucional de una etapa de la familia Ultralytics, en su variante nano. El proceso aplicado para este artefacto consiste en fusionar convoluciones con sus activaciones y adoptar un layout de entrada contiguo, optimizaciones orientadas a reducir overhead en el acelerador. El resultado se valida sobre una unica imagen de 640x640, cuyo resultado de deteccion se comprobo en las tres combinaciones de entorno listadas.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, el regimen de aumento de datos ni si hubo destilacion o ajuste posterior. El autor solo documenta el proceso de empaquetado y la validacion de ejecucion, no el entrenamiento del modelo base. La innovacion tecnica destacable es el propio pipeline de conversion a FXBX y su verificacion sobre el NPU Furiosa RNGD, con una traza que registra 260 tareas por ejecucion.

## Capacidades

- Deteccion de objetos en imagenes de 640x640 en una sola pasada, con salida de cajas y clases segun el modelo YOLO11n original.
- Inferencia acelerada sobre hardware Furiosa RNGD mediante el runtime FXBX.
- Ejecucion reproducible a traves del comando `fxbx run yolo11-onnx`, que incluye un ejemplo de muestra.
- Compatibilidad verificada con Python 3.10.12 y 3.11.18, Furiosa TCC 2026.4.0 y 2026.4.1.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No incluye modo thinking, vision multimodal, audio ni otras capacidades generativas.

## Casos de uso

- Validacion de la cadena de compilacion Furiosa: usar el paquete como smoke test para comprobar que el stack (Furiosa Torch, PyTorch, ONNX, onnx2torch) funciona correctamente antes de desplegar modelos propios en RNGD.
- Pruebas de regresion de runtime: comparar la salida de deteccion del ejemplo incluido entre versiones de driver o firmware para detectar cambios de comportamiento en el acelerador.
- Prototipado de deteccion en el borde: servir como punto de partida para medir latencia y throughput de un detector convolucional pequeno sobre NPU antes de invertir en un modelo mayor.
- Benchmarking de aceleradores: emplear la traza de 260 tareas por ejecucion como referencia para comparar el rendimiento de RNGD frente a otras plataformas en cargas de vision.
- Demostraciones tecnicas: ilustrar en un entorno controlado como se empaqueta y ejecuta un modelo ONNX en formato FXBX, util para documentacion interna o formacion de equipos.
- Integracion en pipelines de vision industrial: como base para experimentar con deteccion de objetos en lineas de inspeccion, siempre que se valide con los datos reales del dominio y se respete la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evidencia de rendimiento es cualitativa: el ejemplo de deteccion 640x640 produjo resultados en las tres combinaciones de entorno probadas, con una traza de 260 tareas por ejecucion en el NPU. No se aportan latencias, throughput ni metricas de precision (mAP).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un detector nano, la huella de memoria es reducida, pero no se documenta.
- GPU recomendadas: el artefacto esta orientado al acelerador Furiosa RNGD, no a GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato FXBX es especifico del runtime Furiosa, por lo que no se ejecuta directamente en RTX 4090 u otras GPU de consumo sin reconvertir el ONNX original.
- Opciones de despliegue: `fxbx` (runtime Furiosa) sobre RNGD; el modelo origen en ONNX podria desplegarse con ONNX Runtime o TensorRT, aunque no se documenta en esta ficha.
- Latencia y throughput estimados: no disponibles; solo se conoce el recuento de 260 tareas por ejecucion en la traza del NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n RNGD FXBEX (este) | no disponible (variante nano) | 640x640 | FXBX | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLO11n (Ultralytics original) | variante nano | 640x640 | PyTorch, ONNX | AGPL-3.0 | Ampliamente disponible |
| giangndm/yolo11-onnx (origen) | variante nano | 640x640 | ONNX | AGPL-3.0 | Hugging Face |

La comparativa se limita al linaje directo del modelo, ya que no se aportan datos de rendimiento que permitan contrastarlo con otros detectores. No disponible informacion sobre alternativas de la misma categoria con metricas comparables.

## Limitaciones y advertencias

- Modelo de vision especializado: no sirve para tareas de lenguaje, razonamiento ni generacion de texto.
- Validacion muy limitada: solo se comprobo una imagen de 640x640; no hay evidencia sobre robustez en otros dominios, condiciones de iluminacion o resoluciones.
- Sin metricas de precision: no se publican mAP ni curvas de error, por lo que no puede evaluarse su calidad de deteccion frente al YOLO11n original.
- Dependencia de hardware propietario: el formato FXBX solo se ejecuta en el runtime Furiosa, lo que limita la portabilidad.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede resultar incompatible con productos comerciales cerrados; requiere revision legal antes de uso en produccion.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos propios de cualquier detector.
- Sesgos: no disponibles; dependen del dataset de entrenamiento del YOLO11n original, no documentado aqui.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la confianza en su mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/softandsweet/giangndm-yolo11-onnx-rngd-fxbex
- Modelo original: https://huggingface.co/giangndm/yolo11-onnx/tree/8b180c762d5cf217886d16e64403508042207e4d
- Instrucciones de uso (USAGE.md): https://huggingface.co/softandsweet/giangndm-yolo11-onnx-rngd-fxbex/blob/main/releases/2026.4.0-opt3-fxbx1/d40ec9f9fc18c8cb5ad247513859ea130938ec09527bb99527d109e0899511b8/USAGE.md
- Artefacto FXBX: https://huggingface.co/softandsweet/giangndm-yolo11-onnx-rngd-fxbex/blob/main/releases/2026.4.0-opt3-fxbx1/d40ec9f9fc18c8cb5ad247513859ea130938ec09527bb99527d109e0899511b8/yolo11-onnx.fxbx
