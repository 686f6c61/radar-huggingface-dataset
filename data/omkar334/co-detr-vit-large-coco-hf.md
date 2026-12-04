# omkar334/co-detr-vit-large-coco-hf

## Resumen

Co-DETR (ViT-L, COCO) en formato Transformers es una conversion del checkpoint oficial `zongzhuofan/co-detr-vit-large-coco` realizada por el usuario omkar334. El modelo original, Co-DETR (DETRs with Collaborative Hybrid Assignments Training, Zong et al., ICCV 2023), es un detector de objetos basado en la familia DETR que introduce un esquema de asignacion hibrida colaborativa durante el entrenamiento para acelerar la convergencia y mejorar la precision del decodificador. Esta conversion solo incluye la ruta de inferencia del cabezal de consultas DINO, no las cabezas auxiliares de entrenamiento.

La relevancia de esta ficha es practica: permite cargar un detector Co-DETR ViT-L en el ecosistema Hugging Face mediante `AutoModelForObjectDetection`, sin necesidad de usar el repositorio original Sense-X/Co-DETR. Sin embargo, la implementacion `co_detr` en Transformers se encuentra en revision (issue #35882) y no forma parte de ninguna release estable, por lo que su uso requiere una rama especifica del repositorio de Transformers.

El modelo cuenta con 347,2 millones de parametros, backbone ViT-L de estilo EVA-02 con atencion por ventanas y RoPE 2D, piramide de caracteristicas simple, encoder deformable de 6 capas, seleccion en dos etapas de 1500 consultas y decoder DINO de 6 capas. La licencia es MIT y el repositorio pesa 1,4 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Co-DETR con backbone ViT-L (EVA-02 style, RoPE 2D, SwiGLU, window attention), feature pyramid simple, encoder deformable de 6 capas, decoder DINO de 6 capas |
| Parametros totales | 347.220.108 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada tipica 1280x2048 en test) |
| Tipos de cuantizacion | no disponible (solo safetensors en float32/float16 segun checkpoint) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | object-detection (COCO, 80 clases) |
| Modelo base | zongzhuofan/co-detr-vit-large-coco |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno Co-DETR: un backbone ViT-L con atencion por ventanas y RoPE 2D que genera caracteristicas multi-escala mediante una piramide simple, un encoder deformable de 6 capas que refina las representaciones, una seleccion en dos etapas de 1500 consultas y un decoder DINO de 6 capas que produce las cajas y logits finales. El entrenamiento original de Co-DETR combina asignaciones hibridas colaborativas (cabezas RPN, ROI y ATSS) con denoising de consultas para acelerar la convergencia del decodificador; estas cabezas auxiliares y el denoising no se incluyen en esta conversion, que solo preserva la ruta de inferencia.

La conversion ha sido verificada por el autor comparando etapa por etapa con una reimplementacion en PyTorch puro del camino de inferencia original: resultados identicos en float64 para backbone, neck, encoder, seleccion en dos etapas, capas del decoder, logits y cajas. A escala real de test (1280x2048) en GPU y float32, las cajas de las mejores detecciones coinciden con precision de 4e-6 o mejor. La unica diferencia conocida es que las tablas de posicion rotatoria de los bloques de atencion por ventanas se recalculan de forma exacta en lugar de cargarse del checkpoint original (que las almacena en precision reducida), lo que altera las caracteristicas del backbone en torno a 1e-3 relativo.

## Capacidades

- Deteccion de objetos en imagenes para las 80 clases de COCO, con cajas y puntuaciones de confianza.
- Backbone ViT-L de alta capacidad con atencion por ventanas y RoPE 2D, adecuado para imagenes de resolucion elevada (hasta 1280x2048 en la verificacion del autor).
- Seleccion en dos etapas de 1500 consultas y decoder DINO, lo que permite detecciones densas en escenas con muchos objetos.
- Soporte de tool calling / function calling: no aplica (modelo de vision, sin interfaz de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingues: no aplica.
- Capacidades especiales: ninguna adicional (sin thinking mode, sin vision-lenguaje, sin audio). Solo deteccion de objetos.
- Integracion con el ecosistema Transformers mediante `AutoImageProcessor` y `AutoModelForObjectDetection` (requiere rama con `co_detr`).

## Casos de uso

- Deteccion de objetos en produccion sobre imagenes COCO-like: el modelo devuelve cajas y etiquetas para las 80 clases de COCO con un pipeline estandar de Transformers, adecuado para tareas de conteo, localizacion y filtrado en imagenes de escenas cotidianas.
- Analisis de imagenes de vigilancia o retail: con resolucion de entrada alta (1280x2048) el backbone ViT-L mantiene detalle en objetos pequenos, util para conteo de personas, carritos o productos en estanterias.
- Preprocesado para pipelines de vision por computador: las detecciones pueden alimentar etapas posteriores (OCR, clasificacion de recortes, seguimiento) en sistemas donde se necesita un detector generico preentrenado en COCO.
- Investigacion en deteccion DETR: sirve como referencia para comparar variantes de Co-DETR, DINO y DETR clasico, ya que preserva la ruta de inferencia oficial verificada bit a bit en float64.
- Prototipado rapido con Hugging Face: al cargarse con `AutoModelForObjectDetection`, se integra en notebooks y scripts sin dependencias del repositorio original Sense-X/Co-DETR, lo que simplifica pruebas y demos.
- Evaluacion de conversiones de checkpoints: el repositorio documenta la metodologia de verificacion (comparacion etapa por etapa, test a escala real, sanity check en 60 imagenes de COCO val2017), util como plantilla para validar otras conversiones de modelos de vision.
- Generacion de datasets anotados: las detecciones con umbral de confianza ajustable pueden usarse para pre-anotar imagenes y reducir el trabajo manual en proyectos de etiquetado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| COCO val2017, primeras 60 imagenes | 72,6 box AP | Sanity check del autor, no es un benchmark completo; post-procesado top-100 simple |
| COCO val2017 completo (modelo original) | 65,9 box AP | Cifra del modelo original con soft-NMS sobre las 5000 imagenes; no reproducida en esta conversion |
| Verificacion float64 | Identico bit a bit | Backbone, neck, encoder, seleccion, decoder, logits y cajas |
| Verificacion float32 a 1280x2048 | Cajas con error <= 4e-6 | Top-100 identicas en 2 de 3 imagenes; en la tercera difiere una deteccion en empate cercano |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 347,2 millones de parametros, en float32 los pesos ocupan aproximadamente 1,4 GB; en float16 unos 0,7 GB. A esto hay que sumar activaciones y memoria del encoder/decoder deformable, que a resolucion 1280x2048 pueden ser considerables.
- GPU recomendadas: el autor verifico la conversion en GPU a escala real de test (1280x2048) en float32, sin especificar modelo. Para produccion se recomienda A100, H100 o L40S por memoria y throughput; una RTX 4090 (24 GB) es viable para inferencia a resolucion alta en float16.
- Cabe en GPU consumer: si, previsiblemente en RTX 3090, 4090 y similares con 24 GB o mas, especialmente en float16 y resoluciones moderadas. No hay datos oficiales de consumo exacto.
- Opciones de despliegue: Transformers con la rama que anade `co_detr` (issue #35882). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. El repositorio original Sense-X/Co-DETR (MMDetection) sigue siendo una alternativa para despliegue.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento COCO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Co-DETR ViT-L (esta conversion) | 347,2 M | hasta 1280x2048 en test | 65,9 box AP (original, soft-NMS); 72,6 en 60 imagenes (sanity check) | MIT | Hugging Face, requiere rama de Transformers |
| Co-DETR ViT-L original (zongzhuofan) | no disponible | no disponible | 65,9 box AP | MIT | Hugging Face / Sense-X/Co-DETR |
| DINO ViT-L | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| DETR clasico | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificados de otros detectores comparables en la informacion proporcionada; las filas de DINO y DETR clasico se incluyen solo como referencia de categoria y deben completarse con fuentes externas antes de publicar una comparativa numerica.

## Limitaciones y advertencias

- La implementacion `co_detr` en Transformers esta en revision (issue #35882) y no forma parte de ninguna release estable; el checkpoint no funciona con `pip install transformers` sin la rama correspondiente.
- Solo se convierte la ruta de inferencia: no incluye cabezas auxiliares (RPN, ROI, ATSS), denoising de consultas ni la loss de entrenamiento. `CoDetrForObjectDetection` no devuelve loss, por lo que no sirve para fine-tuning directo con esta clase.
- Las copias `ema_*` de los pesos se han descartado.
- Las tablas de posicion rotatoria se recalculan en lugar de cargarse, lo que introduce diferencias de ~1e-3 relativo en las caracteristicas del backbone respecto al original.
- La seleccion top-k en dos etapas es sensible al ranking: pueden aparecer diferencias en detecciones con puntuaciones muy cercanas.
- El sanity check de 72,6 box AP se realizo solo sobre 60 imagenes de COCO val2017 y no debe interpretarse como el rendimiento real del modelo; la cifra oficial (65,9 box AP) requiere soft-NMS sobre las 5000 imagenes y no se ha reproducido.
- Modelo limitado al dominio COCO (80 clases); no detecta clases fuera de ese vocabulario y no procesa lenguaje, audio ni video.
- No hay informacion sobre sesgos especificos, riesgo de alucinacion (no aplica en el sentido generativo, pero si puede producir falsos positivos) ni restricciones adicionales de licencia mas alla de MIT.
- Para uso comercial, la licencia MIT del modelo original y de esta conversion lo permite, pero conviene verificar la licencia del backbone EVA-02 y de los datos COCO en el contexto de despliegue concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omkar334/co-detr-vit-large-coco-hf
- Modelo base: https://huggingface.co/zongzhuofan/co-detr-vit-large-coco
- Paper Co-DETR: https://arxiv.org/abs/2211.12860
- Codigo original: https://github.com/Sense-X/Co-DETR
- Issue de Transformers para `co_detr`: https://github.com/huggingface/transformers/issues/35882
