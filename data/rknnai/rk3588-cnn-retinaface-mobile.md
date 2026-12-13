# RKNNAI/RK3588-CNN-retinaface-mobile

## Resumen

RK3588-CNN-retinaface-mobile es un paquete de despliegue del detector de caras RetinaFace en formato RKNN, optimizado para ejecutarse sobre la NPU del SoC Rockchip RK3588. No se trata de un modelo de lenguaje ni de un modelo fundacional: es una conversión de inferencia de una CNN de detección facial de una sola etapa, derivada del repositorio original Pytorch_Retinaface de biubug6, publicada por el colectivo RKNNAI dentro del ecosistema RKNN Model Zoo.

El modelo resuelve la detección de caras en imágenes con cajas delimitadoras y cinco puntos faciales clave (ojos, nariz y comisuras de la boca), una tarea clásica en pipelines de visión por computador para sistemas embebidos. Su relevancia actual radica en que permite ejecutar detección facial en tiempo real sobre hardware de bajo consumo (placas SBC con RK3588) sin necesidad de GPU dedicada, gracias a la cuantización w8a8 y al uso de la NPU integrada.

La información disponible es limitada: la model card solo documenta la configuración de despliegue, sin datos de entrenamiento, benchmarks ni parámetros del modelo original. Esta ficha refleja exclusivamente lo que el autor publica, marcando como "no disponible" todo aquello que no se especifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (RetinaFace, detector facial de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | RKNN (runtime v2.4.0) |
| Resolucion de entrada | 320x320 |
| Chips soportados | RK3588 |
| Nucleos NPU | 1 |
| Version de runtime RKNN | v2.4.0 |
| Modelo origen | biubug6/Pytorch_Retinaface |

## Arquitectura y entrenamiento

RetinaFace es un detector facial de una etapa que combina un backbone CNN con cabeceras de detección multi-escala para predecir cajas, confianza de presencia facial y cinco landmarks faciales. La variante "mobile" emplea un backbone ligero (habitualmente MobileNet) en lugar de ResNet, lo que reduce el coste computacional para despliegue en dispositivos. La conversión publicada fija la entrada a 320x320 píxeles y cuantiza a w8a8 para maximizar el rendimiento en la NPU del RK3588.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, las técnicas de aumento de datos ni si se aplicó algún proceso de destilación o ajuste fino en esta conversión. La model card únicamente documenta el proceso de conversión a RKNN y la verificación de integridad mediante SHA-256, sin detallar el pipeline de entrenamiento del modelo original.

## Capacidades

- Detección de caras en imágenes: localización de rostros mediante cajas delimitadoras con puntuación de confianza.
- Predicción de cinco puntos faciales clave (landmarks): ojos, nariz y comisuras de la boca.
- Inferencia acelerada por NPU en el SoC Rockchip RK3588 con cuantización w8a8.
- Ejecución en un único núcleo NPU según la configuración publicada.
- No soporta generación de texto, razonamiento, código ni matemáticas (no es un modelo de lenguaje).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni de visión general más allá de la detección facial.

## Casos de uso

- Control de acceso facial en dispositivos empotrados: el modelo detecta caras y landmarks en tiempo real sobre una placa RK3588, sirviendo como etapa previa a un pipeline de reconocimiento facial para desbloqueo de puertas o terminales.
- Analítica de aforo y presencia: integrado en cámaras IP con RK3588, permite contar personas o detectar la presencia de rostros en una escena sin enviar vídeo a la nube, reduciendo latencia y coste de ancho de banda.
- Preprocesado para reconocimiento facial: los cinco landmarks permiten alinear y recortar el rostro antes de pasarlo a un modelo de embeddings faciales, mejorando la precisión del reconocimiento.
- Moderación y privacidad de imágenes: detección automática de caras para aplicar desenfoque o anonimización en fotos antes de su publicación, ejecutándose localmente en el dispositivo.
- Fotografía y vídeo inteligente: detección de caras para autofoco, seguimiento o encuadre automático en cámaras y drones basados en RK3588.
- Sistemas de videovigilancia en el borde: procesamiento en el propio dispositivo de flujos de vídeo para alertar de la presencia de personas en zonas restringidas, con la ventaja de la cuantización w8a8 para mantener el consumo energético bajo.
- Kioscos interactivos y señalización digital: detección de la presencia y atención de un usuario frente a una pantalla para activar contenido personalizado o medir la interacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 con NPU integrada; no está pensado para GPU de escritorio ni para CPU genérica.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU y la memoria compartida del SoC, no sobre VRAM de GPU dedicada.
- GPU recomendadas: no aplica; el despliegue es específico para la NPU del RK3588.
- Cabe en hardware de consumo: sí, en placas SBC con RK3588 (por ejemplo, Orange Pi 5, Radxa Rock 5, Banana Pi M7), siempre que se use el runtime RKNN v2.4.0.
- Opciones de despliegue: runtime RKNN (rknn-toolkit2 / rknn-lite2) y los ejemplos de RKNN Model Zoo; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| RK3588-CNN-retinaface-mobile | Detector facial CNN | 320x320 | w8a8 | NPU RK3588 | MIT |
| RetinaFace original (Pytorch_Retinaface) | Detector facial CNN | variable | FP32 | GPU/CPU | MIT |
| Alternativas de deteccion facial (MTCNN, YOLO-face) | Detectores faciales | variable | variable | GPU/CPU | variable |

La comparación con el modelo original de Pytorch_Retinaface es la más directa: la versión RKNN sacrifica precisión numérica por velocidad y eficiencia energética en la NPU del RK3588, manteniendo la misma arquitectura de detección. No se dispone de datos de precisión comparada entre ambas versiones en la información publicada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en detección facial; no sirve para otras tareas de visión ni para procesamiento de lenguaje.
- La cuantización w8a8 puede degradar ligeramente la precisión respecto al modelo en punto flotante original; no se publican métricas de dicha degradación.
- Compatibilidad restringida al chip RK3588 y al runtime RKNN v2.4.0; no funcionará en otras plataformas sin reconversión.
- La resolución de entrada está fijada a 320x320, lo que limita la detección de caras muy pequeñas en imágenes de alta resolución sin un preprocesado adecuado.
- Riesgo de sesgos del modelo original: el rendimiento puede variar según condiciones de iluminación, ángulo, oclusión y demografía, sin que se documenten evaluaciones de equidad.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserven los avisos de copyright y atribución del proyecto original.
- El repositorio tiene un tamaño de 0.0 GB y cero descargas en el momento de la consulta, lo que sugiere que es una publicación reciente o de baja difusión; conviene verificar la integridad con los SHA-256 incluidos antes de desplegar.
- No se documentan limitaciones específicas de idioma porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/RKNNAI/RK3588-CNN-retinaface-mobile
- Repositorio del modelo original: https://github.com/biubug6/Pytorch_Retinaface
- RKNN Model Zoo (ejemplo RetinaFace): https://github.com/airockchip/rknn_model_zoo/tree/main/examples/RetinaFace
- Configuración de despliegue: https://huggingface.co/RKNNAI/RK3588-CNN-retinaface-mobile/tree/main/retinaface-mobile-320x320-w8a8-1
- Documentación en chino: https://huggingface.co/RKNNAI/RK3588-CNN-retinaface-mobile/blob/main/README_CN.md
