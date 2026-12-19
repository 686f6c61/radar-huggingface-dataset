# w732857315/nncoss-chestnut-vision

## Resumen

`nncoss-chestnut-vision` es un modelo de visión por computador para inspección de calidad de castañas (*Castanea mollissima*) en tiempo real, publicado por el usuario `w732857315` bajo el identificador `w732857315/nncoss-chestnut-vision`. No es un modelo de lenguaje: es un paquete nativo `.nncoss` (`kind = "vision"`) con `849.741` parámetros en precisión f32 (`3,40 MB`) que combina detección multiescala sin anclas con FPN, una cabeza principal de clasificación bueno/malo mediante RoIAlign, clasificación fina de cuatro morfologías de fruto sano, detección multietiqueta de seis tipos de defecto y un embedding de apariencia Re-ID de 64 dimensiones.

Su rasgo diferencial es el flujo de entrenamiento y despliegue: se entrena de extremo a extremo y se exporta en Rust puro (`nncoss vision train`), sin Python, PyTorch ni OpenCV, con fusión sin pérdida de todas las capas Conv+BN en un único archivo. El motor `nncoss-vision` añade seguimiento multiobjeto persistente, reidentificación entre fotografías y bloqueo monotónico irreversible de defectos (`Good → Bad`), de modo que una castaña marcada como defectuosa no vuelve a estado bueno aunque se gire.

Es relevante para desarrolladores que necesitan inspección industrial en el borde con un binario pequeño, ejecución idéntica en CPU nativa, GPU Vulkan (verificada con coincidencia bit a bit 0-ULP) y WebAssembly (`wasm32-unknown-unknown`, 15 MiB de memoria lineal), y posibilidad de reentrenamiento o ajuste fino con imágenes reales de la propia línea de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector multiescala sin anclas con FPN + RoIAlign, sobre capas de visión 2D de `nncoss-nn`; cabezas de detección bueno/malo, forma de fruto (4 clases), defecto multietiqueta (6 clases) y embedding Re-ID de 64 dimensiones |
| Parametros totales | 849.741 (50 tensores f32 fusionados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; tamaño de entrada por defecto 256 px) |
| Tipos de cuantizacion | No disponible (pesos en f32; el autor no documenta cuantizaciones alternativas) |
| Idiomas soportados | zh, en (etiquetas y metadatos del paquete) |
| Licencia | No disponible |
| Formato de pesos | `.nncoss` nativo (archivo único de 3.400.064 bytes con 50 tensores f32 + `config.json`) |

## Arquitectura y entrenamiento

El modelo se construye exclusivamente con capas genéricas de visión 2D de `nncoss-nn` y sigue un esquema de detección sin anclas con pirámide de características (FPN), al que se añade una cabeza principal de clasificación bueno/malo mediante RoIAlign. Sobre esa base se superponen tres cabezas auxiliares: clasificación de cuatro morfologías de fruto sano (grande redondo, medio estándar, pequeño y achatado), clasificación multietiqueta de seis defectos (agujero de insecto, moho, grieta o rotura, fruto seco o vacío, brote y mancha negra o deformidad) y un embedding de apariencia de 64 dimensiones para reidentificación. Todas las capas Conv+BN se fusionan de forma irreversible en tiempo de exportación, lo que reduce el grafo a 50 tensores f32.

El entrenamiento se realizó con el entrenador en Rust puro del propio motor (`nncoss vision train`), con tamaño de entrada 256, 320 pasos, lote 8 y tasa de aprendizaje 0,003, sin dependencias de Python, PyTorch, OpenCV ni Pillow. No se documentan en la información disponible el número de tokens, la composición exacta del dataset, ni el uso de RLHF o DPO (no aplicables a un modelo de visión). El autor indica que el paquete se puede ajustar con datos reales de cámara o línea de clasificación mediante `nncoss vision train --resume` sobre un directorio con estructura `good/<subclase>/*.jpg` y `bad/<defecto>/*.jpg`.

## Capacidades

- Detección multiescala sin anclas de castañas en imagen, con localización por cajas.
- Clasificación binaria bueno/malo mediante cabeza RoIAlign.
- Clasificación fina de cuatro morfologías de fruto sano.
- Detección multietiqueta de seis tipos de defecto (agujero de insecto, moho, grieta o rotura, fruto seco o vacío, brote, mancha negra o deformidad).
- Extracción de embedding Re-ID de 64 dimensiones para reidentificación entre fotografías.
- Seguimiento multiobjeto persistente y bloqueo monotónico irreversible de defectos (`Good → Bad`) proporcionados por el motor `nncoss-vision`.
- Estimación calibrada de volumen mediante elipsoide triaxial y peso teórico, a partir del parámetro `--mm-per-px`.
- Ejecución con resultados idénticos en CPU nativa, GPU Vulkan (0-ULP bit a bit) y WebAssembly con 15 MiB de memoria lineal.
- Entrada desde imagen individual, vídeo, cámara local, flujo MJPEG en red o directorio de fotogramas, con servidor MJPEG integrado para monitorización en navegador sin JavaScript.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni modalidad de audio.

## Casos de uso

- Inspección en línea de clasificación de castañas: el modelo procesa fotogramas a 28,3 FPS en CPU (35,36 ms por fotograma con 6 hilos en un i7-9750H) y marca cada fruto como bueno o malo con su defecto concreto, lo que permite accionar un soplador o brazo de descarte sin hardware dedicado.
- Control de calidad en puesto de empaquetado con cámara USB: la entrada `--camera 0` con `--mm-per-px 0.15` permite estimar volumen y peso teórico de cada castaña y registrar el archivo de seguimiento en JSON para trazabilidad del lote.
- Monitorización remota en planta: el servidor MJPEG integrado (`--serve 127.0.0.1:8766`) y la entrada `--mjpeg-url` permiten ver la salida del modelo desde cualquier navegador de la red local sin instalar cliente alguno.
- Reidentificación y auditoría entre fotografías: el embedding de 64 dimensiones separa el mismo fruto de frutos distintos (similitud 0,959 frente a -0,010 en la validación del autor), útil para seguir una pieza concreta a lo largo de varias estaciones.
- Detección fiable de defectos intermitentes: el bloqueo monotónico `Good → Bad` evita que una castaña defectuosa se reclasifique como buena al girarse y mostrar una cara sana, lo que reduce falsos negativos en la cinta.
- Despliegue en dispositivos de borde o navegador: el paquete WASM de 15 MiB de memoria lineal permite ejecutar la inferencia en un cliente web o en un dispositivo sin GPU, con resultados equivalentes a la CPU nativa.
- Ajuste fino con datos propios: una línea con variedades o iluminación distintas puede reentrenar con `nncoss vision train --resume` usando fotos reales etiquetadas por subclase y defecto, sin salir del ecosistema Rust.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (validación independiente, 320 pasos de entrenamiento):

| Metrica | Resultado |
|---|---|
| Precisión bueno/malo | 99,4% (306/308) |
| Clasificación fina de fruto sano | 93,0% (147/158) |
| Recuerdo multietiqueta de defectos | 93,8% |
| F1 multietiqueta de defectos | 61,2% |
| Similitud Re-ID mismo objeto | 0,959 |
| Similitud Re-ID objetos distintos | -0,010 |
| Tiempo de entrenamiento (6 hilos CPU) | 377,1 s (1,18 s por paso) |
| Inferencia por fotograma (6 hilos CPU) | 35,36 ms (28,3 FPS) |
| Memoria en inferencia | Menos de 60 MiB |
| Coincidencia CPU frente a GPU Vulkan | 0-ULP bit a bit |
| Coincidencia WASM frente a CPU nativa | Idéntica por elemento |

No se han publicado resultados de benchmarks estándar (COCO, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete pesa 3,40 MB en f32; la memoria lineal de la variante WASM es de 15 MiB y el consumo en CPU se mantiene por debajo de 60 MiB.
- GPU recomendadas: cualquier GPU con soporte Vulkan; el autor verificó con una AMD Radeon Pro 555X. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, por tamaño de modelo (3,40 MB), aunque la información disponible solo acredita la ejecución en la GPU mencionada.
- Opciones de despliegue: binario `nncoss` (CLI Rust), motor `nncoss-vision`, runtime WebAssembly (`nncoss_runtime.wasm`) y servidor MJPEG integrado. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 35,36 ms por fotograma y 28,3 FPS en CPU con 6 hilos (Intel Core i7-9750H); no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio autor cita únicamente el ecosistema `nncoss` (motor y entrenador), sin listar alternativas de detección de defectos en frutos secos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `w732857315/nncoss-chestnut-vision` | 849.741 (f32) | No aplica (visión, entrada 256 px) | 99,4% bueno/malo; 28,3 FPS en CPU | No disponible | Hugging Face, repo de 0,0 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del paquete; conviene contactar con el autor antes de integrarlo en producción.
- Sesgos conocidos: no se documentan, pero el modelo se entrenó con 320 pasos y un dataset no descrito; es probable que su precisión dependa de la iluminación, la variedad de castaña y la cámara empleadas.
- Riesgo de falsos positivos y negativos: el F1 multietiqueta de defectos es de 61,2% pese al recuerdo del 93,8%, lo que indica una tasa apreciable de etiquetas de defecto incorrectas; no debe usarse como único criterio de descarte sin revisión humana.
- Limitaciones de contexto e idioma: es un modelo de visión sin capacidad lingüística; los idiomas zh y en solo afectan a metadatos y etiquetas.
- Dependencia del ecosistema: la inferencia requiere el motor `nncoss` (CLI Rust o runtime WASM); no se ofrecen pesos en formatos estándar como safetensors, ONNX o GGUF.
- Caveat de producción: la estimación de volumen y peso teórico depende del parámetro `--mm-per-px`, que debe calibrarse por cámara y distancia; un valor incorrecto invalida esas medidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0,0 GB, por lo que la adopción y el mantenimiento del proyecto no están contrastados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/w732857315/nncoss-chestnut-vision
- Repositorio del motor nncoss: https://github.com/732857315/nncoss
- Paquete de pesos: https://huggingface.co/w732857315/nncoss-chestnut-vision/resolve/main/chestnut-vision-v1.nncoss
