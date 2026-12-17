# shadow-cann/hispark-modelzoo-yolo26s

## Resumen

YOLO26s es un modelo de deteccion de objetos en tiempo real de la familia Ultralytics YOLO, en su variante "small", empaquetado y compilado para aceleradores NPU de HiSilicon. El repositorio `shadow-cann/hispark-modelzoo-yolo26s` es un espejo del catalogo de modelos del portal para desarrolladores de HiSilicon (HiSpark ModelZoo), publicado bajo la cuenta `shadow-cann`. No es un modelo de lenguaje: es un detector de objetos de vision por computador con 9,538 millones de parametros y 23,250 GFLOPs de coste computacional sobre entradas de 640x640.

El interes practico del repositorio no reside en el algoritmo YOLO en si, sino en los artefactos ya compilados (`.om`) para tres configuraciones de hardware: Hi3403V100 con motor SVP_NNN y NNN, y Hi3516CV610 con SVP_NNN. Esto permite desplegar deteccion en tiempo real sobre OpenHarmony y Linux en dispositivos con NPU HiSilicon sin pasar por el proceso de conversion y compilacion desde PyTorch.

La relevancia es acotada: el modelo esta pensado para evaluacion y estudio, y el propio autor indica que cualquier integracion en producto requiere contactar con el titular original para obtener licencia comercial. El repositorio tiene 0 descargas y 0 likes, y el tamano total es de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de deteccion de objetos (familia Ultralytics YOLO, variante small) |
| Parametros totales | 9,538 M (9.538M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | A16W8 (activaciones 16 bits, pesos 8 bits) y FP16, segun artefacto compilado |
| Idiomas soportados | zh (etiqueta declarada en el repositorio; no aplica a un detector de imagenes) |
| Licencia | no disponible en el repositorio; referencia a la licencia de Ultralytics (AGPL-3.0 en el enlace proporcionado) |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); framework de origen PyTorch |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Coste computacional | 23,250 GFLOPs |
| Resolucion de entrada | 640x640 |
| Plataformas de computo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Sistemas operativos soportados | OpenHarmony, Linux |
| Categoria | Vision por computador / deteccion |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card describe YOLO26s como un modelo de deteccion de objetos de la serie Ultralytics YOLO, en variante small, orientado a deteccion en tiempo real en dispositivos de borde. No se proporciona detalle sobre la arquitectura interna concreta (bloques, neck, cabeza de deteccion), ni sobre el dataset de entrenamiento, el numero de tokens o imagenes vistas, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO, que en cualquier caso no aplican a un detector.

La informacion tecnica disponible se limita a las metricas de coste: 9,538 M de parametros, 23,250 GFLOPs y entrada de 640x640. Los artefactos distribuidos son modelos compilados (`.om`) para los motores NPU de HiSilicon, en dos precisiones: A16W8 para las variantes SVP_NNN de Hi3403V100 y Hi3516CV610, y FP16 para la variante NNN de Hi3403V100. No se documenta en la informacion disponible ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Deteccion de objetos en imagenes de 640x640 con un coste de 23,250 GFLOPs por inferencia.
- Inferencia en tiempo real sobre NPU HiSilicon (Hi3403V100 y Hi3516CV610) mediante artefactos `.om` precompilados.
- Ejecucion en OpenHarmony y Linux.
- Cuantizacion A16W8 y FP16 ya aplicada en los binarios distribuidos.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni modo de razonamiento extendido.
- No se documenta soporte multilingue relevante; la etiqueta `zh` del repositorio no tiene implicacion funcional en un detector de imagenes.

## Casos de uso

- Deteccion de objetos en dispositivos de borde con OpenHarmony: el modelo se carga como `.om` en el motor NPU del SoC y ejecuta inferencia local sobre flujo de camara, sin depender de la nube, gracias a los 23,250 GFLOPs y a la cuantizacion A16W8.
- Vigilancia y videovigilancia industrial: integracion en camaras IP o unidades de vision con Hi3516CV610 para detectar presencia, intrusion o conteo de personas en tiempo real.
- Automatizacion de linea de produccion: inspeccion visual de piezas sobre Hi3403V100 en configuracion NNN con FP16, donde la precision de la inferencia es critica para descartar falsos positivos.
- Robotica movil y drones: deteccion de obstaculos a bordo con latencia baja al ejecutarse en la NPU local en lugar de en CPU o GPU externa.
- Sistemas de conteo y analitica de aforo: procesamiento de video en el propio dispositivo para obtener conteos sin enviar imagenes a servidores externos, lo que reduce el consumo de ancho de banda y las implicaciones de privacidad.
- Evaluacion y prototipado de pipelines de vision en HiSilicon: el repositorio sirve como referencia para comparar el rendimiento de A16W8 frente a FP16 en el mismo hardware antes de decidir la configuracion de despliegue.
- Educacion e investigacion: la model card indica explicitamente que el modelo es solo para aprendizaje; es adecuado para practicas de despliegue de modelos en NPU y estudio de compilacion de grafos para aceleradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP, recall, precision) ni de latencia o throughput para ninguna de las configuraciones de hardware.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se distribuye para NPU HiSilicon, no para GPU, por lo que la magnitud relevante es la memoria del acelerador y no la VRAM.
- GPU recomendadas: no aplica; los artefactos `.om` estan compilados para Hi3403V100 (SVP_NNN y NNN) y Hi3516CV610 (SVP_NNN).
- Cabe en GPU consumer: no disponible; no se distribuyen pesos en formatos ejecutables en GPU (safetensors, GGUF, ONNX runtime) en este repositorio, aunque el tag `onnx` aparece en los metadatos del repositorio.
- Opciones de despliegue: carga directa del artefacto `.om` en el runtime NPU de HiSilicon sobre OpenHarmony o Linux. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Coste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s (este repositorio) | 9,538 M | 640x640 | 23,250 GFLOPs | no disponible en el repo; referencia a licencia de Ultralytics | Artefactos `.om` para NPU HiSilicon |
| Otras variantes de la familia Ultralytics YOLO | no disponible | no disponible | no disponible | AGPL-3.0 (referencia del enlace proporcionado) | Pesos PyTorch en el repositorio upstream de Ultralytics |
| Detectores de objetos para NPU HiSilicon del mismo ModelZoo | no disponible | no disponible | no disponible | no disponible | Catalogo HiSpark ModelZoo |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables, por lo que la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Licencia: el repositorio no declara licencia propia; la model card remite a la licencia de Ultralytics (AGPL-3.0 en el enlace proporcionado) y advierte de que el modelo es solo para estudio y que su integracion en producto requiere contactar con el autor original para obtener licencia comercial.
- Los nombres de fichero incluyen la advertencia de que el material es solo para aprendizaje y evaluacion, y que el uso comercial requiere compra de autorizacion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos propios de cualquier detector de objetos; no se publican metricas de precision que permitan acotarlo.
- La cuantizacion A16W8 puede degradar la precision frente a FP16; no se documenta la magnitud de esa degradacion.
- El repositorio es un espejo de un portal de terceros, con 0 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- Los artefactos estan compilados para versiones concretas de NPU (Hi3403V100, Hi3516CV610); no son portables a otras plataformas sin recompilacion.
- La etiqueta de idioma `zh` no implica capacidades linguisticas; el modelo no procesa texto.
- No se documenta el dataset de entrenamiento ni posibles sesgos en las clases detectadas.
- El campo `pipeline` del repositorio esta vacio, lo que dificulta la integracion automatica en herramientas que dependen de esa metadata.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolo26s
- Ficha del portal HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=kuhsoe9kts00
- Repositorio upstream en GitCode: https://gitcode.com/HiSpark/modelzoo/blob/master/samples/samples_GPL/built-in/yolo26s
- Referencia de licencia de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
