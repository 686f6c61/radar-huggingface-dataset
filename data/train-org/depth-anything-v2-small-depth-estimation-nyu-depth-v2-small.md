# train-org/depth-anything-v2-small-depth-estimation-nyu-depth-v2-small

## Resumen

Depth Anything V2 Small es un modelo de estimación de profundidad monocular basado en la arquitectura DPT (Dense Prediction Transformer) con un backbone ViT-Small, desarrollado originalmente por el equipo de Depth Anything (Li et al.). Esta ficha concreta corresponde a un fine-tuning realizado por el usuario `train-org` sobre el checkpoint base `depth-anything/Depth-Anything-V2-Small-hf`, aparentemente especializado en el dataset NYU Depth V2 (interiores). El modelo resuelve la tarea de predecir un mapa de profundidad denso a partir de una única imagen RGB, devolviendo un tensor de profundidad relativa o métrica según la configuración.

Con 24,78 millones de parámetros y un repositorio de solo 0,2 GB, es un modelo extremadamente ligero, pensado para inferencia en tiempo real incluso en hardware de consumo. Su relevancia radica en que ofrece un equilibrio entre calidad (Delta1 de 0,9064 y Abs Rel de 0,1037 en el conjunto de evaluación reportado) y coste computacional muy bajo, lo que lo hace adecuado para pipelines de visión por computador en producción, robótica o generación de efectos de desenfoque.

Es importante señalar que se trata de un modelo generado automáticamente mediante Hugging Face Jobs (entrenado en hardware `a10g-small`), sin model card completada por el autor, sin benchmarks publicados en el model-index y sin información sobre el dataset exacto de entrenamiento. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPT (Dense Prediction Transformer) con backbone ViT-Small |
| Parametros totales | 24.785.089 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización INT8 posible vía PyTorch) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Depth Anything V2, que combina un encoder ViT-Small (patches de 14x14, 12 capas, dimensión oculta 384) con un decodificador DPT que reconstruye mapas de profundidad densos a resolución progresiva mediante operaciones de fusión y upsampling. El checkpoint base fue preentrenado por el equipo de Depth Anything sobre una mezcla masiva de datos sintéticos y reales (incluyendo Hypersim, Virtual KITTI y datos no etiquetados), y este fine-tuning parte de ese estado.

El entrenamiento de este checkpoint concreto se realizó con Hugging Face Jobs en hardware `a10g-small`, con un learning rate de 5e-06, batch size de 8, optimizador AdamW fused, scheduler coseno con warmup del 10% y 2000 pasos totales. El dataset de entrenamiento no está especificado en la model card ("unknown dataset"), aunque el nombre del modelo sugiere NYU Depth V2. La pérdida final de validación fue de 0,1383, con métricas de profundidad Delta1 de 0,9064, Abs Rel de 0,1037 y RMSE de 0,4331. No se documenta el uso de RLHF ni DPO (no aplica a un modelo de regresión densa).

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB.
- Predicción de profundidad relativa (por defecto) o métrica si se configura adecuadamente.
- Generación de mapas de disparidad/profundidad con resolución espacial completa.
- Funciona con imágenes de escenas interiores (presumiblemente NYU Depth V2) y, por herencia del modelo base, también exteriores.
- No soporta tool calling, function calling ni agentes (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking" ni razonamiento simbólico.
- Inferencia rápida en GPU de consumo gracias a su reducido tamaño (24,8 M de parámetros).

## Casos de uso

- **Robótica móvil y navegación**: el modelo puede generar mapas de profundidad en tiempo real a partir de la cámara monocular de un robot, permitiendo evitar obstáculos y planificar trayectorias sin necesidad de sensores LiDAR. Su bajo coste computacional lo hace viable en GPUs embebidas como Jetson Orin Nano.
- **Generación de efectos de desenfoque (bokeh) en postproducción**: a partir de una foto, se obtiene un mapa de profundidad que permite aplicar desenfoque selectivo por planos, simulando profundidad de campo en imágenes tomadas con apertura pequeña.
- **Reconstrucción 3D y fotogrametría ligera**: integrado en pipelines de estructura-from-motion o multi-view stereo, el mapa de profundidad por imagen sirve como inicialización densa, reduciendo el coste de reconstrucción en escenas interiores.
- **Realidad aumentada**: inserción de objetos virtuales con oclusión correcta respecto a la escena real, usando la profundidad estimada para determinar qué píxeles del objeto deben quedar ocultos.
- **Segmentación y detección asistida por profundidad**: el mapa de profundidad se usa como canal adicional en modelos de segmentación para separar instancias que se solapan en la imagen pero están a distancias distintas.
- **Análisis de escenas interiores para inmobiliaria o domótica**: estimación de distancias relativas entre muebles y paredes para generar planos aproximados o para control de iluminación adaptativa.
- **Preprocesado para modelos de difusión condicionados por profundidad**: ControlNet y variantes aceptan mapas de profundidad como condición; este modelo puede generarlos a bajo coste para pipelines de generación de imágenes.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados publicados (`"results": []`). Sin embargo, la model card reporta métricas del conjunto de evaluación interno durante el entrenamiento. Se presentan a continuación los valores finales (paso 2000) y la evolución:

| Metrica | Paso 250 | Paso 1000 | Paso 1750 | Paso 2000 (final) |
|---|---|---|---|---|
| Validation loss | 0,1998 | 0,1456 | 0,1381 | 0,1383 |
| Delta1 | 0,7643 | 0,8902 | 0,9079 | 0,9064 |
| Abs Rel | 0,1652 | 0,1111 | 0,1025 | 0,1037 |
| RMSE | 0,6221 | 0,4577 | 0,4335 | 0,4331 |

No se han publicado resultados de benchmarks estándar (NYU Depth V2 test, KITTI, etc.) en la información disponible, por lo que no es posible comparar directamente con el modelo base original ni con otros modelos de profundidad.

## Requisitos de hardware

- **VRAM estimada para inferencia**: menos de 1 GB en fp32 (24,8 M de parámetros × 4 bytes ≈ 100 MB de pesos, más activaciones). En fp16, aproximadamente 50 MB de pesos.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM. Funciona en NVIDIA T4, RTX 3060, RTX 4090, A10G, A100, H100. También es viable en CPU para imágenes de resolución moderada (latencia de cientos de milisegundos).
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU de consumo de los últimos 8 años, incluidas GTX 1050 Ti o superiores.
- **Opciones de despliegue**: transformers (PyTorch), ONNX Runtime, TensorRT, TorchScript. No hay soporte nativo en llama.cpp ni Ollama (no es un modelo de lenguaje). Para serving se puede usar un endpoint HTTP personalizado o Hugging Face Inference Endpoints (el tag `endpoints_compatible` está presente).
- **Latencia y throughput estimados**: no disponibles de forma oficial. Por el tamaño del modelo, se espera latencia de decenas de milisegundos por imagen en GPU moderna y throughput de decenas de imágenes por segundo en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (Depth Anything V2 Small fine-tuned) | 24,8 M | Imagen RGB de resolución variable | Apache 2.0 | Hugging Face |
| Depth Anything V2 Small (base) | 24,8 M | Imagen RGB de resolución variable | Apache 2.0 | Hugging Face |
| Depth Anything V2 Base | ~97 M | Imagen RGB de resolución variable | Apache 2.0 | Hugging Face |
| MiDaS Small | ~21 M | Imagen RGB de resolución variable | MIT | Hugging Face / PyTorch Hub |

No se dispone de datos de rendimiento comparativo publicados en la información proporcionada para establecer una comparación cuantitativa con estos modelos. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- **Model card incompleta**: el autor no ha documentado el dataset de entrenamiento, los usos previstos ni las limitaciones. La información sobre el fine-tuning es mínima y generada automáticamente.
- **Riesgo de sobreajuste al dominio**: si el fine-tuning se realizó exclusivamente sobre NYU Depth V2 (interiores), el rendimiento en escenas exteriores puede degradarse respecto al modelo base.
- **Sin benchmarks públicos**: no hay resultados en el model-index ni comparación con el checkpoint original, por lo que no se puede verificar la mejora real del fine-tuning.
- **Alucinación en regiones ambiguas**: como todo modelo de profundidad monocular, puede producir mapas inconsistentes en superficies reflectantes, transparentes o con texturas repetitivas.
- **Sesgos de dominio**: los datasets de profundidad suelen estar dominados por escenas de interiores occidentales; el rendimiento puede caer en otros contextos.
- **Licencia Apache 2.0**: permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y se indique si se han realizado cambios. No hay restricciones adicionales conocidas.
- **Fecha de creación futura**: el campo `createdAt` indica 2026-12-09, lo que puede ser un error de metadatos o un artefacto del sistema; conviene verificar la integridad del repositorio antes de usarlo en producción.
- **Cero descargas y likes**: el modelo no tiene validación comunitaria; úsese con precaución y valídese en el dominio objetivo antes de desplegarlo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/train-org/depth-anything-v2-small-depth-estimation-nyu-depth-v2-small)
- [Modelo base: Depth Anything V2 Small](https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf)
- [Repositorio oficial de Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2)
- [Paper Depth Anything V2 (arXiv)](https://arxiv.org/abs/2406.09414)
- [Paper Depth Anything V1 (arXiv)](https://arxiv.org/abs/2401.10891)
- [Dataset NYU Depth V2](https://cs.nyu.edu/~silberman/datasets/nyu_depth_v2.html)
