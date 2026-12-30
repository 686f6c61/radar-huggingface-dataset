# Pao-Shiou/PCB

## Resumen
Pao-Shiou/PCB es un repositorio de pesos (no una librería de inferencia ni un modelo de lenguaje) publicado en Hugging Face por el usuario Pao-Shiou el 27 de diciembre de 2026 y actualizado el 29 de diciembre del mismo año. Contiene los checkpoints entrenados para un pipeline de detección de defectos en placas de circuito impreso (PCB, *printed circuit boards*) basado en RF-DETR-Large, un detector de objetos transformer en tiempo real. El repositorio acompaña al proyecto de código abierto `franzeskawang/PCB` y al dataset `datasets/Pao-Shiou/PCB`, y está pensado para reproducir los experimentos de ajuste fino descritos en la model card.

Los pesos se organizan en dos grupos: pesos de partida (`pcb_morph_lora_best_merged.pth` y `checkpoint_best_ema.pth`, este último como línea base oficial de BoardEye en RGB de 3 canales y 9 clases) y pesos entrenados en carpetas `outputs/` con cuatro configuraciones (Exp 2 y Exp 3 sobre PKU de 6 clases con preprocesado de cobre o RGB crudo, y Exp 4 con 10 clases unificadas y *experience replay*). La innovación técnica principal es la adaptación de un detector DETR a un dominio industrial muy específico mediante un adaptador de fusión de características morfológicas de 5 canales y ajuste fino con DoRA/LoRA fusionado.

El repositorio ocupa 1,7 GB y no registra descargas ni *likes* en el momento de la ficha. Su relevancia es práctica para equipos de visión artificial industrial: ofrece checkpoints listos para inferencia (LoRA ya fusionado) y reanudación de entrenamiento, con licencia Apache 2.0, en un nicho (inspección de PCB) donde escasean los pesos abiertos de detección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector de objetos RF-DETR-Large (transformer type DETR) con adaptador `MorphFeatureFusionAdapter` de 5 canales y ajuste DoRA/LoRA fusionado |
| Parámetros totales | No disponible (el repositorio no publica recuento de parámetros) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (visión por computador; sin soporte lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), con checkpoints `*_best_merged.pth` y `*_best_raw.pth` |

## Arquitectura y entrenamiento
El modelo es un detector de objetos basado en RF-DETR-Large, una arquitectura de la familia DETR (transformer *end-to-end*, sin anclas ni NMS obligatorio) orientada a detección en tiempo real. Sobre ese esqueleto, el proyecto incorpora un `MorphFeatureFusionAdapter` que pasa de 3 canales RGB a 5 canales, lo que indica la inyección de dos mapas derivados de la imagen (consistente con el preprocesado de cobre por umbralizado de Otsu mencionado en la model card). El ajuste se realizó con DoRA/LoRA sobre el *backbone* y, para inferencia, las adaptaciones se fusionan en los pesos finales (`*_best_merged.pth`), mientras que se conservan versiones sin fusionar (`*_best_raw.pth`) para continuar el entrenamiento.

Los datos proceden de los datasets DsPCBSD+, PKU (6 clases) y de un conjunto unificado de 10 clases en el experimento 4, con la técnica de *experience replay* para mitigar el olvido catastrófico al añadir clases. La model card no detalla el número de imágenes, el desglose exacto por clase, los hiperparámetros de entrenamiento ni si hubo aumentos de datos o validación cruzada. Tampoco se documentan métricas de validación ni curvas de entrenamiento.

## Capacidades
- Detección de defectos en placas de circuito impreso, con modelos de 9 clases (DsPCBSD+/BoardEye), 6 clases (PKU) y 10 clases unificadas (Exp 4).
- Detección basada en imagen RGB de 3 canales o en representación de 5 canales con características morfológicas del cobre.
- Inferencia en tiempo real por la naturaleza RF-DETR/DETR.
- Reanudación de entrenamiento (carpeta `_checkpoints/` del experimento 4).
- Ajuste fino incremental con *experience replay* para añadir nuevas clases sin degradar las existentes.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.
- Capacidades especiales: fusión de adaptadores LoRA/DoRA en punto de inferencia; no se documentan modos *thinking*, audio ni vídeo.

## Casos de uso
- Inspección automatizada en línea de producción de PCB: el modelo recibe capturas de la placa y devuelve cajas con la clase de defecto (cortos, circuitos abiertos, restos de cobre, etc.) en un único pase de inferencia, aprovechando la naturaleza end-to-end de DETR que evita NMS y simplifica la integración en cadenas de visión.
- Control de calidad en laboratorio de prototipos: con los checkpoints de 6 clases de PKU se pueden clasificar defectos en placas de pequeño lote antes de pasar a fabricación, usando el preprocesado de cobre (Otsu) o RGB crudo según la calidad de la iluminación.
- Detección con iluminación variable: el experimento 2 (preprocesado de cobre) frente al experimento 3 (RGB crudo) permite elegir la configuración más robusta según el entorno de captura del cliente.
- Extensión a nuevas clases de defecto: el experimento 4 con *experience replay* sirve como base para incorporar nuevas categorías manteniendo el rendimiento en las clases originales, algo crítico en líneas de fabricación que cambian de producto.
- Investigación y reproducción: los checkpoints de partida y las recetas de los cuatro experimentos permiten reproducir resultados y comparar variantes de preprocesado y adaptación LoRA/DoRA en un dominio de visión industrial poco cubierto por pesos abiertos.
- Integración en pipelines de inspección con reentrenamiento continuo: al conservar los pesos sin fusionar (`*_best_raw.pth`) y los checkpoints de reanudación, se puede seguir entrenando con datos de planta acumulados.
- Benchmarking de detectores DETR en dominio industrial: sirve como referencia para comparar RF-DETR-Large frente a YOLO u otros detectores en tareas de defectos de PCB.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo describe los experimentos y los ficheros, sin métricas como mAP, precisión, recall ni latencia.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; el repositorio pesa 1,7 GB y contiene varios checkpoints, por lo que el tamaño de un único `*_best_merged.pth` es inferior a esa cifra. Para RF-DETR-Large se espera un consumo de VRAM en inferencia del orden de varios GB, pero no hay medición publicada.
- GPU recomendadas: no especificadas por el autor; por la arquitectura RF-DETR-Large, serían razonables GPUs con al menos ~8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) y, para entrenamiento, A100/H100 o GPUs de 24 GB o más.
- Cabe en GPU de consumo: no confirmado por el autor; probablemente sí en GPUs de 12 GB o más en inferencia, sin datos publicados.
- Opciones de despliegue: el proyecto referencia PyTorch (`.pth`) y el repositorio `franzeskawang/PCB`; no se documentan exportaciones a ONNX, TensorRT, llama.cpp, vLLM ni Ollama (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pao-Shiou/PCB (RF-DETR-Large) | Detección de defectos PCB | No disponible | No aplica | No publicado | Apache 2.0 | Pesos en HF |
| YOLO (v8/v11) ajustado a PCB | Detección de defectos PCB | No disponible (depende de variante) | No aplica | No disponible | AGPL-3.0 o Ultralytics | Pesos y código abiertos |
| BoardEye (línea base citada) | Detección de defectos PCB | No disponible | No aplica | No disponible | No disponible | Usado como baseline |
| DETR / RF-DETR genéricos | Detección de objetos | No disponible | No aplica | Benchmarks en COCO, no en PCB | Apache 2.0 / MIT (según repo) | Repositorios oficiales |

La comparación cuantitativa no es posible con la información proporcionada: no hay métricas de mAP ni datos de parámetros para ninguno de los modelos en el contexto de PCB.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; los sesgos vendrán del dataset de entrenamiento (DsPCBSD+, PKU) y de las condiciones de captura de las imágenes originales, probablemente iluminación y cámara de laboratorio.
- Riesgo de alucinación: como detector, puede producir falsos positivos en objetos o texturas que se parezcan a defectos; no hay estudio de tasas de falsos positivos publicado.
- Limitaciones de contexto o idioma: no aplica idioma; el dominio de clases está limitado a los conjuntos 9, 6 y 10 clases descritos, y no hay garantías fuera de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del código `franzeskawang/PCB` y de los datasets subyacentes (DsPCBSD+, PKU), que no se detallan en la model card.
- Caveats para producción: la model card no reporta métricas de validación, número de imágenes de entrenamiento ni pruebas en condiciones reales de planta, por lo que no se recomienda desplegar en producción sin una evaluación propia.
- Los pesos están en formato `.pth` de PyTorch; no hay versiones cuantizadas ni exportadas a formatos de despliegue (ONNX, TensorRT).
- El repositorio no indica los parámetros totales ni el tamaño exacto de cada archivo, lo que dificulta planificar el hardware.
- Hay que respetar la estructura de rutas (`PCB_Project/weights/`, `outputs/`) para que los scripts del proyecto encuentren los ficheros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Pao-Shiou/PCB
- Dataset: https://huggingface.co/datasets/Pao-Shiou/PCB
- Repositorio de código: https://github.com/franzeskawang/PCB
- No se encontraron otros enlaces (paper, blog, demo) en la información proporcionada.
