# w732857315/nncoss-chestnut-vision

## Resumen

nncoss Chestnut Vision es un modelo de visión por computador para la inspección en tiempo real de castañas (*Castanea mollissima*), desarrollado por el usuario w732857315 y publicado bajo el identificador `w732857315/nncoss-chestnut-vision`. No es un modelo de lenguaje: se trata de un detector multi-tarea de objetos empaquetado como un único fichero nativo `.nncoss` (tipo `vision`) para el motor propio nncoss, escrito en Rust. Con 849.741 parámetros y 3,40 MB en precisión f32, está pensado como línea base de arranque en frío para líneas de clasificación y control de calidad de castañas.

El modelo combina un detector FPN multi-escala sin anclas con una cabeza principal RoIAlign de clasificación bueno/malo, cuatro subtipos morfológicos de fruta buena (extra grande redonda, mediana estándar, pequeña y aplanada) y seis etiquetas de defecto en fruta mala (agujero de insecto, moho, rotura por grieta, cáscara seca y vacía, germinación y mancha negra deforme). Además incorpora un embedding de apariencia Re-ID de 64 dimensiones que permite reidentificar la misma castaña entre fotos distintas y un bloqueo monotónico irreversible de defectos (`Good → Bad`).

Su relevancia actual es acotada pero clara: demuestra un pipeline de inspección visual completo que corre de forma idéntica en CPU nativa (26–31 FPS en un i7-9750H), GPU Vulkan (bit a bit idéntico a CPU, 0 ULP) y WebAssembly (`wasm32-unknown-unknown`), sin dependencia de frameworks de deep learning convencionales. El repositorio de Hugging Face está vacío (0,0 GB) y no registra descargas ni likes, por lo que debe considerarse un artefacto experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector FPN multi-escala sin anclas + cabeza RoIAlign (bueno/malo) + cabezas auxiliares de morfología y defectos + embedding Re-ID; construido sobre capas de visión 2D generales de `nncoss-nn` |
| Parametros totales | 849.741 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; no disponible) |
| Tipos de cuantizacion | No disponible (pesos f32 en el paquete publicado) |
| Idiomas soportados | Chino (zh) e inglés (en), según metadatos de la model card |
| Licencia | No disponible |
| Formato de pesos | `.nncoss` nativo (50 tensores f32 fusionados + `config.json`); no safetensors ni GGUF |
| Tamano del paquete | 3.400.128 bytes (3,40 MB) |
| Tarea | Object detection / inspección de calidad |
| Entrada | Imágenes y flujos de cámara |
| Salida | Cajas, clase bueno/malo, subtipo morfológico, etiquetas de defecto, embedding Re-ID de 64 dimensiones, volumen elipsoidal y peso teórico calibrados |

## Arquitectura y entrenamiento

La arquitectura es un detector de objetos multi-tarea sin anclas con pirámide de características (FPN) multi-escala, sobre el que se aplica RoIAlign para extraer regiones y alimentar una cabeza principal de clasificación bueno/malo. A esta se suman cabezas auxiliares: cuatro clases de morfología de fruta buena, seis etiquetas multi-etiqueta de defectos en fruta mala y un embedding de apariencia de 64 dimensiones para Re-ID. Todo el modelo se construye exclusivamente con capas de visión 2D genéricas del runtime `nncoss-nn`, sin operadores específicos de frameworks como PyTorch o TensorFlow. Tras el entrenamiento se fusionan todas las capas Conv+BN y se empaqueta con la herramienta `nncoss pack` en un único fichero `.nncoss`.

El entrenamiento parte de un conjunto de recortes reales de castaña publicado en Hugging Face bajo licencia CC-BY-4.0 (`InriaXagriscienceFM/castanea_spp_chestnutdetdataset_detection`) y se complementa con un currículo multi-vista de defectos, morfología y Re-ID durante 360 pasos. La model card no detalla el número de tokens ni la composición exacta del dataset, ni menciona fases de RLHF o DPO (no aplicables a un modelo de visión). Como innovación técnica destacable, el motor garantiza ejecución bit a bit idéntica entre CPU nativa, GPU Vulkan (0 ULP) y WebAssembly, lo que facilita la validación y el despliegue en entornos heterogéneos. La model card recomienda reentrenar con `tools/train_chestnut_vision.py` usando anotaciones reales de la cámara o línea de clasificación objetivo.

## Capacidades

- Detección de objetos multi-escala sin anclas sobre imágenes y secuencias de vídeo.
- Clasificación fina bueno/malo de cada castaña detectada.
- Clasificación de cuatro subtipos morfológicos de fruta buena: extra grande redonda, mediana estándar, pequeña y aplanada.
- Detección multi-etiqueta de seis defectos en fruta mala: agujero de insecto, moho, rotura por grieta, cáscara seca y vacía, germinación y mancha negra deforme.
- Seguimiento multi-objeto persistente y reidentificación (Re-ID) entre fotos mediante embedding de 64 dimensiones, con bloqueo monotónico irreversible de defectos (`Good → Bad`).
- Estimación calibrada de volumen mediante elipsoide triaxial y de peso teórico, usando el parámetro `--mm-per-px`.
- Ejecución idéntica en CPU nativa, GPU Vulkan y WebAssembly (`wasm32-unknown-unknown`), con salida de vídeo MJPEG en navegador sin JavaScript.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni capacidades de lenguaje natural; es un modelo puramente visual.

## Casos de uso

- Inspección en línea de clasificación de castañas: el modelo procesa cada fruta que pasa por la cinta y emite clase bueno/malo, subtipo y defectos a 26–31 FPS en CPU, suficiente para cintas de velocidad moderada.
- Control de calidad en almacén con cámara fija: el seguimiento multi-objeto y el bloqueo monotónico `Good → Bad` garantizan que una castaña marcada como defectuosa no vuelva a considerarse buena en fotogramas posteriores.
- Reidentificación y trazabilidad entre fotos: el embedding Re-ID de 64 dimensiones (0,965 para el mismo cuerpo frente a 0,026 para cuerpos distintos) permite archivar y correlacionar la misma castaña en imágenes tomadas en momentos o ángulos diferentes.
- Estimación de volumen y peso teórico: con la calibración `--mm-per-px`, el modelo calcula el volumen elipsoidal y el peso aproximado, útil para clasificación por calibre y cálculo de rendimiento en báscula.
- Despliegue en navegador o dispositivo sin GPU: al compilar a WebAssembly y ejecutarse de forma idéntica a la CPU nativa, puede integrarse en una interfaz web de inspección o en un equipo de campo sin infraestructura de aceleración.
- Monitorización remota en tiempo real: el script `tools/vision_camera.py` sirve un flujo MJPEG en `http://127.0.0.1:8766/stream.mjpg`, lo que permite supervisar una cámara desde el navegador sin escribir JavaScript.
- Prototipado e investigación en visión embebida: sirve como línea base reproducible para experimentar con el runtime nncoss antes de entrenar variantes específicas con `tools/train_chestnut_vision.py`.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de validación y rendimiento del autor, no comparativas con otros modelos:

| Metrica | Resultado |
|---|---|
| Precisión bueno/malo (validación independiente) | 91,4 % |
| Precisión de subtipo de fruta buena | 91,9 % |
| Similitud Re-ID mismo cuerpo | 0,965 |
| Similitud Re-ID cuerpos distintos | 0,026 |
| Latencia CPU (6 hilos, i7-9750H) | 32,8–37,6 ms por fotograma |
| Throughput CPU | 26,6–30,5 FPS |
| Memoria en inferencia | < 60 MiB |
| Consistencia GPU Vulkan vs CPU | 0 ULP (bit a bit idéntica) |
| Consistencia WASM vs CPU nativa | Idéntica elemento a elemento |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, COCO mAP, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU Vulkan el modelo f32 ocupa unos 3,40 MB de pesos, por lo que la VRAM necesaria es mínima (muy por debajo de 1 GB).
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor valida con una AMD Radeon Pro 555X. No se han publicado pruebas con A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo con Vulkan; también funciona sin GPU en CPU nativa.
- CPU de referencia: Intel Core i7-9750H, 6 hilos, con 26,6–30,5 FPS y menos de 60 MiB de memoria.
- Opciones de despliegue: binario `nncoss-cli` (Rust, `cargo build --release -p nncoss-cli`), script `tools/vision_camera.py` para cámara y servidor MJPEG, y runtime WebAssembly `nncoss_runtime.wasm`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia y throughput: 32,8–37,6 ms por fotograma en la CPU de referencia; no se publican cifras para GPU Vulkan más allá de la equivalencia bit a bit.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los detectores de objetos convencionales (YOLO, Faster R-CNN, DETR) no son directamente comparables porque este modelo está empaquetado para un runtime propietario y especializado en castañas, y la model card no ofrece métricas estándar de detección (mAP en COCO u otros conjuntos) que permitan una comparación rigurosa. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo de dominio muy específico (castañas): no es un detector de objetos general y no debe esperarse un rendimiento correcto fuera de esa clase.
- Entrenado principalmente sobre un dataset público de recortes de castaña más un currículo sintético de 360 pasos; la model card recomienda explícitamente reentrenar con anotaciones reales de la cámara o línea de producción objetivo.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido. El dataset base es CC-BY-4.0, pero la licencia del modelo empaquetado no se declara.
- Repositorio de Hugging Face vacío (0,0 GB) y sin descargas ni likes: el artefacto puede no estar realmente disponible o ser un prototipo sin validación externa.
- Riesgo de alucinación en sentido amplio: como todo detector, puede producir falsos positivos y falsos negativos; las precisiones publicadas (91,4 % y 91,9 %) proceden de una validación del propio autor, no de un conjunto de test independiente.
- El bloqueo monotónico `Good → Bad` es irreversible por diseño; un falso positivo de defecto no puede revertirse dentro de la misma sesión de seguimiento.
- Idiomas declarados zh y en, pero el modelo no procesa lenguaje natural; la etiqueta se refiere probablemente a la documentación.
- Dependencia total del runtime nncoss y del formato `.nncoss`: no es portable a PyTorch, ONNX, TensorFlow ni a otros motores de inferencia sin conversión, que no se documenta.
- No se publican datos sobre sesgos, robustness ante iluminación, oclusiones o variaciones de cámara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-chestnut-vision
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Dataset base de castañas: https://huggingface.co/datasets/InriaXagriscienceFM/castanea_spp_chestnutdetdataset_detection
