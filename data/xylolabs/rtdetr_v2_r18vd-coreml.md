# Xylolabs/rtdetr_v2_r18vd-CoreML

## Resumen

`rtdetr_v2_r18vd-CoreML` es una conversión a Core ML del detector de objetos RT-DETRv2 con backbone ResNet-18-vd, originalmente publicado por PekingU como `PekingU/rtdetr_v2_r18vd`. La versión de Xylolabs cuantiza los pesos a int8 (21 MB) y está orientada a ejecutarse en el Neural Engine de Apple silicon, con macOS 15 o posterior. El modelo detecta las 80 clases de COCO y devuelve hasta 300 cajas por imagen sin necesidad de supresión de no máximos.

La relevancia de esta ficha radica en el binomio precisión/eficiencia energética: sobre COCO val2017 con imágenes de 640 x 640, la build int8 en Neural Engine obtiene 47,8 Box AP frente a 47,9 del original en PyTorch FP32, con 25,4 ms por imagen y 137 mJ de consumo en un Mac mini con Apple M4. Frente a la build Core ML FP16 en GPU (23,5 ms, 350 mJ) y en CPU (38,9 ms, 372 mJ), la versión int8 en Neural Engine reduce el consumo energético aproximadamente un 61 % respecto a la GPU con una latencia muy similar.

Es un modelo de visión por computador para despliegue local en dispositivos Apple, no un modelo de lenguaje: no genera texto ni admite instrucciones en lenguaje natural. Su utilidad está en pipelines de detección en tiempo real en macOS e iOS sin depender de servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone ResNet-18-vd (detector transformer end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1 x 3 x 640 x 640) |
| Tipos de cuantizacion | Pesos int8 (21 MB); el autor tambien reporta builds Core ML FP16 |
| Idiomas soportados | no aplica (deteccion de objetos; etiquetas de clase en `config.json`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete Core ML (`.mlpackage`/`.mlmodel`), libreria `coreml` |

## Arquitectura y entrenamiento

El modelo base es RT-DETRv2, un detector de objetos end-to-end basado en transformer que elimina la necesidad de supresión de no máximos (NMS) mediante consultas de objeto aprendidas. El backbone es ResNet-18-vd, una variante de ResNet-18 con convoluciones de dilatación variable. La cabeza produce 300 consultas, cada una con 80 logits de clase (antes de sigmoid) y 4 coordenadas de caja (centro x, centro y, ancho y alto, relativas a la imagen).

La conversión a Core ML cuantiza los pesos a int8 y compila el paquete para el Neural Engine de Apple silicon. El autor no documenta en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo fases de ajuste adicionales; esos datos corresponden al modelo original `PekingU/rtdetr_v2_r18vd` y no se detallan en esta ficha. Como innovación destacable, la build int8 en Neural Engine mantiene prácticamente la precisión del original FP32 (47,8 frente a 47,9 Box AP) con un consumo energético muy inferior al de las builds FP16 en GPU y CPU.

## Capacidades

- Detección de objetos en imágenes para las 80 clases de COCO, con hasta 300 detecciones por imagen.
- Salida de puntuaciones de clase (logits antes de sigmoid) y cajas delimitadoras normalizadas.
- Inferencia end-to-end sin NMS (aunque, como el original, puede devolver un objeto duplicado en aproximadamente el 1,5 % de las detecciones con puntuación superior a 0,5).
- Ejecución en Neural Engine de Apple silicon (macOS 15 o posterior), con opción de `computeUnits` `.cpuAndNeuralEngine` en Swift.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.
- No dispone de modo thinking ni de entrada de audio.

## Casos de uso

- Detección de objetos en tiempo real en aplicaciones macOS e iOS: el modelo procesa una imagen de 640 x 640 en 25,4 ms en Neural Engine, lo que permite análisis de vídeo o fotogramas a más de 30 FPS en un Mac con Apple silicon sin servidor externo.
- Etiquetado automático de imágenes en local: el script `detect.py` descarga el paquete, imprime cada objeto con su puntuación y caja y dibuja las cajas sobre la imagen, útil para preanotar datasets antes de revisión humana.
- Pipelines de visión en el dispositivo con restricciones de privacidad: al ejecutarse íntegramente en Neural Engine, las imágenes no salen del dispositivo, lo que encaja en escenarios con datos sensibles (documentos, imágenes médicas o de vigilancia).
- Aplicaciones de bajo consumo en portátiles y dispositivos alimentados por batería: con 137 mJ por imagen en Neural Engine frente a 350 mJ en GPU, es adecuado para procesos continuos de detección en segundo plano.
- Integración en apps Swift: el paquete Core ML se carga directamente con `computeUnits` `.cpuAndNeuralEngine`, y las salidas `logits` y `boxes` se consumen sin dependencias de PyTorch.
- Prototipado rápido de sistemas de detección: la instalación con `coremltools`, `pillow` y `huggingface_hub` permite ejecutar el detector en minutos en un Mac con macOS 15 o posterior.
- Filtrado previo en pipelines de análisis de imagen: usar las 300 cajas y sus puntuaciones para descartar imágenes sin objetos de interés antes de enviarlas a etapas más costosas.

## Benchmarks y rendimiento

Datos publicados por el autor sobre COCO val2017 (5.000 imágenes, 640 x 640, mejores 100 detecciones por imagen) y velocidad/energía en un Mac mini con Apple M4 y macOS 27.3, una imagen a la vez:

| Build | Ejecución | Box AP | Tiempo por imagen | Energía por imagen |
|---|---|---:|---:|---:|
| Original, PyTorch FP32 | Servidor CPU | 47,9 | no disponible | no disponible |
| Esta build, int8 | Neural Engine | 47,8 | 25,4 ms | 137 mJ |
| Core ML FP16 | GPU | no disponible | 23,5 ms | 350 mJ |
| Core ML FP16 | CPU | no disponible | 38,9 ms | 372 mJ |

La energía es la estimación del propio chip para CPU, GPU, Neural Engine y memoria, incluyendo potencia en reposo; no contabiliza la carga ni el redimensionado de la imagen. Los intervalos y condiciones detallados están en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/memoria: el paquete int8 ocupa 21 MB, por lo que el requisito de memoria es mínimo; no se publican cifras de memoria en ejecución.
- GPU recomendadas: no aplica GPU dedicada; el destino es el Neural Engine de Apple silicon (el autor reporta pruebas en un Mac mini con Apple M4).
- Compatibilidad con consumer GPU: no aplica; el formato Core ML está pensado para hardware Apple, no para GPU NVIDIA o AMD.
- Requisito de sistema: Apple silicon con macOS 15 o posterior.
- Opciones de despliegue: Core ML en macOS/iOS (por ejemplo, con `coremltools` desde Python o directamente en Swift); no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este formato.
- Latencia y throughput: 25,4 ms por imagen en Neural Engine (aproximadamente 39 imágenes por segundo en inferencia secuencial); 23,5 ms en GPU y 38,9 ms en CPU con FP16. La primera carga tarda unos segundos porque macOS compila el paquete para el Neural Engine.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/rtdetr_v2_r18vd-CoreML` (esta ficha) | no disponible (21 MB en int8) | Imagen 640 x 640 | 47,8 Box AP en COCO val2017; 25,4 ms/imagen en Neural Engine | Apache-2.0 | Hugging Face, formato Core ML |
| `PekingU/rtdetr_v2_r18vd` (original) | no disponible | Imagen 640 x 640 | 47,9 Box AP en COCO val2017 (PyTorch FP32) | Apache-2.0 | Hugging Face, PyTorch |
| Build Core ML FP16 del mismo modelo | no disponible | Imagen 640 x 640 | 23,5 ms en GPU; 38,9 ms en CPU; Box AP no disponible | Apache-2.0 | Incluida en el mismo repositorio |
| Otros detectores COCO (YOLO, DETR) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de otros detectores comparables (por ejemplo, familias YOLO o DETR) para una comparación cuantitativa directa.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no reconoce categorías fuera de ese conjunto sin reentrenamiento.
- Puede devolver un objeto duplicado en aproximadamente el 1,5 % de las detecciones con puntuación superior a 0,5, ya que no aplica NMS.
- La entrada debe ser RGB en el rango 0 a 1, redimensionada a 640 x 640 sin mantener la relación de aspecto, lo que puede distorsionar objetos muy alargados.
- Requiere Apple silicon con macOS 15 o posterior; no es desplegable en GPU NVIDIA, AMD ni en servidores Linux convencionales sin reconversión.
- En Swift debe configurarse `computeUnits` como `.cpuAndNeuralEngine`; no se documentan otras configuraciones.
- No se publican datos sobre sesgos del modelo, idiomas ni rendimiento fuera del dominio COCO.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- El tamaño del repositorio figura como 0.0 GB en los metadatos, aunque el paquete int8 se describe como de 21 MB; conviene verificar los archivos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/rtdetr_v2_r18vd-CoreML
- Modelo base: https://huggingface.co/PekingU/rtdetr_v2_r18vd
- Revisión del modelo base citada en la model card: https://huggingface.co/PekingU/rtdetr_v2_r18vd/tree/5650961749fa93567c0d46fc7f43ea4f9e914107
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de ejemplo `detect.py`: incluido en el repositorio de Hugging Face del modelo
- Documentación de benchmarks: `BENCHMARKS.md` en el repositorio de Hugging Face del modelo
- Aviso de licencia: `NOTICE` en el repositorio de Hugging Face del modelo
