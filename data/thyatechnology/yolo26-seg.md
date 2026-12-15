# ThyaTechnology/yolo26-seg

## Resumen

YOLO26n-seg es un modelo de segmentacion de instancias basado en la arquitectura YOLO26 de Ultralytics, exportado a formato ONNX en precision FP32. El modelo detecta objetos de las 80 clases del conjunto COCO y genera una mascara binaria por cada instancia detectada, lo que permite tareas como recorte de objetos con fondo transparente. La variante "n" corresponde a la version nano del modelo, disenada para inferencia en tiempo real en dispositivos con recursos limitados.

El repositorio, publicado por ThyaTechnology, contiene una copia sin modificar de la exportacion dinamica realizada por unileon-robotics del modelo original de Ultralytics. Se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios. El modelo esta pensado para aplicaciones web progresivas (PWA) y moviles, con resoluciones de entrada de 640x640 para fotografias y 384x384 para fotogramas en vivo.

La relevancia de esta ficha radica en que documenta un modelo de segmentacion ligero listo para produccion en formato ONNX, con detalles concretos sobre la estructura de las salidas (`output0` y `output1`) y el preprocesado necesario, lo que facilita su integracion en pipelines de vision por computador sin depender del framework de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante nano, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (ONNX opset 12); no se documentan otras |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`yolo26n_seg.onnx`) |

## Arquitectura y entrenamiento

Se trata de un modelo de segmentacion de instancias de la familia YOLO26 de Ultralytics, en su variante nano. La arquitectura sigue el esquema de deteccion en una sola etapa con una rama adicional de prediccion de mascaras: la salida `output0` tiene forma [1, 116, 8400] a resolucion 640x640, donde cada propuesta contiene cuatro coordenadas de caja, 80 puntuaciones de clase (correspondientes a las 80 clases de COCO) y 32 coeficientes de mascara. La salida `output1` tiene forma [1, 32, 160, 160] y contiene los planos prototipo con los que se combinan los coeficientes para generar las mascaras finales, que despues se recortan a cada caja.

El modelo se exporto a ONNX con opset 12 en precision FP32 y con ejes dinamicos, lo que permite variar la resolucion de entrada. No se proporcionan en la informacion disponible datos sobre el numero de tokens, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision). Tampoco se detalla el esquema de aumento de datos ni el proceso de destilacion, si lo hubo.

## Capacidades

- Deteccion de objetos de las 80 clases del conjunto COCO.
- Segmentacion de instancias: genera una mascara por cada objeto detectado.
- Salida de cajas delimitadoras junto con las mascaras correspondientes.
- Postprocesado mediante supresion no maxima (NMS) por clase.
- Inferencia en tiempo real con resoluciones reducidas (384x384) para fotogramas en vivo.
- Procesamiento de imagenes a 640x640 para fotografias de mayor calidad.
- Exportacion a ONNX con ejes dinamicos, compatible con multiples runtimes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- Recorte de objetos con fondo transparente: el modelo genera una mascara por instancia que puede usarse para eliminar el fondo de una fotografia y guardar un PNG con transparencia, tal como hace la PWA de Thya.
- Segmentacion en aplicaciones web progresivas: al estar en ONNX y ejecutarse en el navegador o en el cliente, permite procesar imagenes localmente sin enviar datos a un servidor, con resoluciones de 640x640 para fotos y 384x384 para video en vivo.
- Vision por computador en dispositivos de borde: la variante nano y la exportacion ONNX facilitan el despliegue en Raspberry Pi, moviles o navegadores con WebGPU/WASM.
- Analisis de imagenes medicas o industriales de baja complejidad: la segmentacion por instancia permite medir areas de objetos detectados, aunque las areas son estimaciones en pixeles y no establecen superficies fisicas reales.
- Automatizacion de inventario o conteo de objetos: la deteccion y segmentacion simultaneas permiten contar y localizar productos en imagenes de estanterias o almacenes.
- Preprocesado para pipelines de vision: las mascaras generadas pueden alimentar etapas posteriores como clasificacion, OCR o analisis de color sobre regiones segmentadas.
- Prototipado rapido de aplicaciones de segmentacion: al ser un modelo preentrenado en COCO y listo para ONNX, sirve como linea base antes de entrenar un modelo especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Al ser una variante nano en FP32, el peso del modelo es reducido, pero no se documenta el tamano exacto del archivo ni el consumo de memoria.
- GPU recomendadas: no disponible. La variante nano esta disenada para inferencia en tiempo real, por lo que es adecuada para GPU de gama media y dispositivos de borde, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el caracter nano del modelo, aunque no se confirma con datos de la ficha.
- Opciones de despliegue: ONNX Runtime, navegadores con WebGPU/WASM (la PWA de Thya lo usa), y cualquier runtime compatible con ONNX opset 12. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-seg (este) | no disponible | no aplica | Segmentacion de instancias COCO | AGPL-3.0 | ONNX en Hugging Face |
| YOLO26 (Ultralytics) | no disponible | no aplica | Deteccion/segmentacion | AGPL-3.0 | Repositorio Ultralytics |
| YOLO26-ONNX (unileon-robotics) | no disponible | no aplica | Exportacion ONNX dinamica | AGPL-3.0 | Hugging Face |

No se dispone de datos de rendimiento ni de parametros concretos para establecer una comparativa cuantitativa con alternativas como YOLOv8-seg, YOLOv11-seg o Mask R-CNN. La informacion disponible solo permite confirmar que este modelo es una copia de la exportacion de Ultralytics YOLO26 realizada por unileon-robotics.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en producto propietario o servicio en red obliga a liberar el codigo fuente bajo la misma licencia, lo que puede ser incompatible con modelos de negocio cerrados.
- Sesgos conocidos: al entrenarse sobre COCO, hereda los sesgos de ese conjunto en cuanto a clases representadas y contextos visuales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en falsos positivos de deteccion y mascaras imprecisas en objetos ocluidos o de baja resolucion.
- Limitaciones de idioma: no aplica, es un modelo de vision.
- Las areas de las mascaras son estimaciones en pixeles; una sola imagen no establece superficies fisicas reales, tal como advierte la model card.
- El modelo es una copia sin modificar de una exportacion de terceros; no se documenta el proceso de entrenamiento ni validacion propia por parte de ThyaTechnology.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan cuantizaciones alternativas (INT8, FP16) ni versiones optimizadas para moviles, lo que limita el despliegue en dispositivos con restricciones severas de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThyaTechnology/yolo26-seg
- Exportacion original de unileon-robotics: https://huggingface.co/unileon-robotics/YOLO26-ONNX/blob/e046fc5125ee6b579f1801f0b6df68a60b949c42/dynamic/yolo26n-seg.onnx
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Instrucciones de exportacion: https://docs.ultralytics.com/modes/export/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Demo PWA de Thya: https://demo.thya-technology.com/mobile/
