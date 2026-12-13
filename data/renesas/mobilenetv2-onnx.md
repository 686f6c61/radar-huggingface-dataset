# Renesas/MobilenetV2-ONNX

## Resumen

MobileNetV2-ONNX es un paquete de despliegue publicado por Renesas que contiene el modelo de clasificación de imágenes MobileNetV2 en formato ONNX FP32, optimizado para ejecutarse sobre la NPU NPX6-48K del SoC Renesas R-Car X5H. El modelo subyacente procede del ONNX Model Zoo (`mobilenetv2-12`) y resuelve una tarea clásica de visión por computador: clasificación de imágenes en las 1000 clases de ImageNet ILSVRC2012. Su relevancia no reside en la arquitectura en sí, sino en que constituye una referencia validada de extremo a extremo (modelo, runtime y acelerador) para inferencia en hardware embebido de automoción.

La arquitectura es MobileNetV2, una red convolucional ligera basada en convoluciones separables en profundidad y bloques residuales invertidos con cuello de botella lineal, con 3,5 millones de parámetros y entrada fija de 3×224×224. El repositorio entrega únicamente los pesos FP32 en ONNX; la conversión a INT8 la realizan automáticamente los runtimes de Renesas (ONNX Runtime con el Execution Provider propietario, o el runtime MWMX) en el momento de la carga, sin necesidad de un paso de cuantización separado por parte del usuario.

El interés práctico es que Renesas publica latencias y precisiones medidas sobre silicio real (R-Car X5H, 1 NPU, 1 núcleo de IA a 850 MHz), con cifras del orden de 1,05 ms por inferencia (952 fps) bajo MWMX y 1,616 ms (618,8 fps) bajo ONNX Runtime, además de la precisión Top-1/Top-5 en el conjunto de validación de ImageNet. Esto lo convierte en una pieza de referencia para validar pipelines de despliegue en plataformas R-Car antes de portar modelos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con convoluciones separables en profundidad y bloques residuales invertidos) |
| Parametros totales | 3,5 M (3,49 M contados a partir de los inicializadores del ONNX FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 3×224×224) |
| Tipos de cuantizacion | FP32 en el artefacto; INT8 aplicado automáticamente por el runtime en la carga |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32); ejecución INT8 en la NPU tras auto-cast |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional diseñada para eficiencia computacional en dispositivos con recursos limitados. Su bloque constructivo es el residual invertido con expansión lineal: una convolución 1×1 que expande canales, una convolución 3×3 separable en profundidad y una proyección 1×1 lineal (sin activación) que reduce canales, con conexión residual cuando las dimensiones coinciden. Emplea ReLU6 como activación. El modelo clasifica en 1000 clases de ImageNet y opera sobre entradas de 3×224×224 con normalización estándar de ImageNet.

Los detalles de entrenamiento (número de tokens o épocas, composición exacta del dataset, uso de destilación o ajuste fino) no están documentados en la información disponible; el modelo es una réplica del artefacto publicado en el ONNX Model Zoo (`mobilenetv2-12`, versión 1.12). La innovación relevante del repositorio no es arquitectónica sino de despliegue: el runtime de Renesas realiza el auto-cast de FP32 a INT8 en la carga y particiona el grafo entre la NPU y la CPU (en la versión del Execution Provider v2.1.0, 101 de 102 nodos se ejecutan en NPU, es decir, el 99,0 %, con un único nodo en CPU con nodos Q/DQ insertados). Los nodos que la NPU no puede ejecutar caen al Execution Provider de CPU.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet ILSVRC2012 a partir de entradas RGB de 3×224×224.
- Extracción de características visuales de bajo nivel mediante las capas convolucionales intermedias (uso como backbone, aunque no está documentado oficialmente como tal).
- Inferencia de baja latencia en NPU embebida: 1,05 ms por imagen con MWMX y 1,616 ms con ONNX Runtime en la configuración medida.
- Ejecución por lotes de tamaño 1 según la configuración de benchmark publicada.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües, de visión generativa, audio ni modo de razonamiento.
- No es un modelo generativo: no produce descripciones, etiquetas libres ni respuestas en lenguaje natural, solo puntuaciones por clase.

## Casos de uso

- Validación de pipelines de despliegue en R-Car X5H: sirve como modelo de referencia para comprobar que la cadena ONNX Runtime + Execution Provider de Renesas o el runtime MWMX funcionan correctamente sobre la NPU NPX6-48K antes de portar modelos propios, gracias a que sus cifras de latencia y precisión están medidas y publicadas.
- Clasificación de imágenes en sistemas de automoción embebidos: con 1,05 ms de latencia por inferencia y 952 fps en un solo núcleo de IA, es adecuado para tareas de percepción de baja complejidad (detección de presencia, clasificación de escenas o estados) dentro de la cabina o en módulos ADAS auxiliares.
- Preprocesado y filtrado en cadenas de visión multietapa: usar MobileNetV2 como primera etapa para descartar imágenes sin objeto de interés y reservar modelos más pesados para las candidatas, aprovechando su bajo coste computacional.
- Clasificación en dispositivos de borde con restricciones térmicas y de potencia: el modelo cabe en la NPU integrada del SoC sin GPU dedicada, lo que permite integrarlo en unidades de cámara o pasarelas industriales.
- Benchmarking comparativo de runtimes: al publicarse resultados de ONNX Runtime frente a MWMX sobre el mismo hardware, permite evaluar qué runtime conviene para un modelo convolucional pequeño en la plataforma X5H (MWMX resulta entre un 35 % y un 54 % más rápido en las mediciones publicadas).
- Docencia y prototipado de cuantización INT8 en NPU: el auto-cast FP32→INT8 en la carga simplifica la experimentación con precisión reducida sin necesidad de generar artefactos cuantizados propios.
- Integración en pipelines de CI para hardware Renesas: el modelo, con licencia Apache 2.0 y tamaño reducido, puede usarse como caso de prueba reproducible en la validación automatizada de toolchains de compilación para NPU.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre R-Car X5H físico con 1 NPU, 1 núcleo de IA a 850 MHz, entrada 3×224×224 y lote de tamaño 1.

| Runtime | Precisión | Latencia (ms) | Throughput (fps) | Tipo |
|---|---|---|---|---|
| ORT Custom NPU EP | INT8 (auto) | 1,616 | 618,8 | Medido |
| MWMX Runtime | INT8 (auto) | 1,05 | 952,4 | Medido |
| PPA Estimator (1066 MHz) | INT8 | 1,1 | no disponible | Estimado |
| MWMX Runtime | INT8 (auto) | 0,70 | 1425,1 | Medido (2026-09-16) |

Precisión en el conjunto de validación de ImageNet ILSVRC2012 (50 000 imágenes):

| Runtime / precisión | Top-1 | Top-5 | Notas |
|---|---|---|---|
| FP32 de referencia | 75,1 % | 92,3 % | ORT, ejecución FP32 nativa |
| ORT Custom NPU EP (INT8) | 74,0 % | 93,0 % | Auto-cast INT8, ejecución en NPU |
| MWMX Runtime (INT8) | no disponible | no disponible | Pendiente de medir |

Particionado del grafo y escalado de núcleos (ONNX Runtime + Renesas EP v2.1.0, MWMX 2.2 ENG4):

| Componente | Núcleos de IA | Latenzia (ms) | Throughput (fps) | Inferencia NPU (ms) | NPU % | CPU + overhead % |
|---|---|---|---|---|---|---|
| Modelo completo | 1 | 1,616 | 618,8 | 0,952 | 58,9 % | 41,1 % |
| Modelo completo | 12 | 2,414 | 414,3 | no disponible | no disponible | no disponible |

| Componente | Nodos totales | Nodos NPU | Nodos CPU (Q/DQ insertados) | NPU % | CPU % |
|---|---|---|---|---|---|
| Modelo completo | 102 | 101 | 1 (1) | 99,0 % | 1,0 % |

El autor advierte que, en modelos pequeños, el escalado a 12 núcleos no reduce la latencia porque el coste está dominado por el overhead del lado de la CPU.

## Requisitos de hardware

- Hardware objetivo: placa Renesas R-Car X5H con NPU NPX6-48K. No se documenta soporte para GPU de consumo ni de centro de datos.
- VRAM estimada: no disponible. El modelo (3,5 M de parámetros, unos 14 MB en FP32) está pensado para memoria compartida del SoC, no para VRAM de GPU.
- GPU recomendadas: no aplica; el despliegue objetivo es la NPU NPX6-48K. La ejecución en CPU es posible únicamente como fallback de los nodos no soportados por la NPU.
- GPU de consumo: no se documenta compatibilidad con RTX 4090, RTX 3090 ni similares; el paquete está orientado exclusivamente al ecosistema Renesas.
- Opciones de despliegue: ONNX Runtime con el Renesas Custom NPU Execution Provider (con fallback a CPUExecutionProvider) o el runtime nativo Renesas MWMX. También existe el PPA Estimator, que ofrece estimaciones software sin ejecución real.
- Latencia y throughput: 1,616 ms / 618,8 fps con ONNX Runtime y 1 núcleo; 1,05 ms / 952,4 fps con MWMX y 1 núcleo; 0,70 ms / 1425,1 fps con MWMX en la medición de 2026-09-16. La ejecución con 12 núcleos empeora la latencia (2,414 ms).

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV2-ONNX (Renesas) | 3,5 M | 3×224×224 | 75,1 % (FP32) / 74,0 % (INT8) | Apache 2.0 | Hugging Face, optimizado para NPX6 de R-Car X5H |
| MobileNetV2 (ONNX Model Zoo, `mobilenetv2-12`) | 3,5 M | 3×224×224 | 75,1 % (referencia FP32) | Apache 2.0 | ONNX Model Zoo, sin optimización de runtime específica |
| MobileNetV1 | no disponible en la información | 3×224×224 | no disponible | Apache 2.0 | ONNX Model Zoo y otros repositorios |
| ResNet-50 | no disponible en la información | 3×224×224 | no disponible | Apache 2.0 | Amplia disponibilidad en múltiples formatos |

No se dispone en la información proporcionada de datos de rendimiento de modelos alternativos sobre el mismo hardware Renesas, por lo que la comparación de latencia entre arquitecturas no está disponible.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- La precisión publicada (74,0 % Top-1 en INT8) es inferior a la del FP32 de referencia (75,1 %); la degradación por cuantización es de aproximadamente 1,1 puntos porcentuales en Top-1, aunque el Top-5 mejora ligeramente (93,0 % frente a 92,3 %).
- El rendimiento depende críticamente del hardware: todas las cifras medidas corresponden a R-Car X5H con NPX6-48K y no son extrapolables a otras plataformas.
- El escalado a más núcleos de IA no mejora la latencia en este modelo por el overhead de CPU; no debe asumirse un speedup lineal.
- La precisión del MWMX Runtime en INT8 no está medida; solo se publican latencias para ese runtime.
- El repositorio tiene un tamaño de 0,0 GB según los metadatos, lo que sugiere que los pesos pueden no estar materializados o que la información de tamaño es incompleta; conviene verificar la descarga real antes de usarlo en producción.
- El modelo no incluye documentación sobre sesgos del dataset de entrenamiento (ImageNet) ni sobre clases problemáticas o desequilibrios; estos riesgos son heredados del modelo original.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el despliegue real requiere hardware y runtimes propietarios de Renesas, cuya licencia es independiente.
- El ejemplo de código de la model card contiene una errata en el nombre del proveedor (`ReneasNPUExecutionProvider` en lugar de `RenesasNPUExecutionProvider`); debe corregirse antes de ejecutarlo.
- No hay información sobre el proceso de entrenamiento, la composición del dataset ni posibles ajustes posteriores, lo que limita la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/MobileNetV2-ONNX
- Modelo base en Hugging Face: https://huggingface.co/onnxmodelzoo/mobilenetv2-12
- ONNX Model Zoo (repositorio de modelos): https://github.com/onnx/models
- Sitio corporativo de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Información corporativa de Renesas: https://www.renesas.com/en/about
- Wikipedia (Renesas Electronics): https://en.wikipedia.org/wiki/Renesas_Electronics
