# openEuler/pear_parameter_network

## Resumen

PEAR Parameter Network es la red de regresión de parámetros del sistema PEAR (Pixel-aligned Expressive humAn mesh Recovery), empaquetada por el proyecto openEuler para su uso dentro del marco IB-Robot. A partir de un recorte de persona en una imagen, el modelo regresa los parámetros de SMPL-X, FLAME y cámara necesarios para reconstruir una malla humana expresiva en 3D, incluyendo pose corporal, de manos y facial. Está pensado para interacción humano-robot (HRI) y despliegue en hardware de borde.

El modelo es un fine-tune del checkpoint original `BestWJH/PEAR_models` y se distribuye como un paquete de despliegue para el acelerador Ascend 310P1, con los pesos PyTorch originales y un modelo compilado en formato OM generado mediante ATC. El repositorio ocupa 5,4 GB y contiene únicamente el codificador de imagen y las cabezas de regresión de parámetros; el cálculo de la malla (SMPL-X LBS, EHM) y el renderizado permanecen en la CPU del host.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de reconstrucción humana 3D de la familia PEAR; por otro, ejemplifica el patrón de empaquetado de modelos para Ascend dentro del ecosistema openEuler, con contratos de preprocesado explícitos y validación numérica contra la referencia PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de regresión de parámetros (codificador de imagen + cabezas de regresión); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible (el checkpoint PyTorch pesa 2.685.908.343 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen fija) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 y en formato OM compilado para Ascend 310P1) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (los assets SMPL-X, FLAME y MANO tienen licencias de investigación separadas) |
| Formato de pesos | PyTorch (`.pt`), ONNX con datos externos y OM de Ascend (`artifacts/ascend_310p/pear_parameter_network_bs1.om`) |

## Arquitectura y entrenamiento

El bundle contiene el codificador de imagen de PEAR y las cabezas de regresión que producen ocho tensores de salida en orden fijo: `smplx_pose_raw` [1,312], `smplx_scale` [1,6], `smplx_shape` [1,200], `smplx_expression` [1,50], `flame_pose` [1,14], `flame_shape` [1,300], `flame_expression` [1,50] y `camera_raw` [1,3]. La entrada es un tensor float32 NCHW de [1,3,256,256] en BGR. El tensor de pose SMPL-X se descompone en orientación global (6 valores), pose corporal (21 articulaciones × 6D), mano izquierda (15 × 6D) y mano derecha (15 × 6D). Los valores 6D no son ángulos de Euler: deben decodificarse primero a matrices de rotación y después a radianes en eje-ángulo si es necesario.

El contrato de preprocesado (`pear-rgb-crop256-bgr-imagenet-v1`) exige recortes cuadrados de la persona en coordenadas de la imagen original, con lado igual a `max(w, h) × 1.25`, redimensionado a 256×256, normalización ImageNet y un recorte horizontal que deja al backbone viendo contenido de 256×192. Los recortes deben tomarse en coordenadas del vídeo fuente, no en el espacio letterbox de 640×640 de YOLOX. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO; el autor indica que se trata de la versión inicial del modelo, no la final del artículo, y que puede rendir por debajo en poses complejas.

La conversión a Ascend se realizó desde los pesos originales vía ONNX con datos externos y ATC con `--soc_version=Ascend310P1`, sin reentrenamiento. El OM resultante tiene sha256 `67798d9f1da61fba4e5b706b20acf82cf2daf030a3239f89709e655421c84e81`.

## Capacidades

- Regresión de parámetros SMPL-X completos: orientación global, pose corporal de 21 articulaciones, pose de manos izquierda y derecha y forma corporal.
- Regresión de parámetros FLAME: pose, forma y expresión facial.
- Estimación de parámetros de cámara (`camera_raw`, 3 valores).
- Reconstrucción de malla humana expresiva 3D a partir de un recorte de persona, incluyendo manos y cara.
- Integración con detección de personas mediante `openEuler/yolox_x_640` para obtener los recortes de entrada.
- Despliegue en acelerador Ascend 310P1 mediante runtime ACL, con modelo compilado en formato OM.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es un modelo puramente visual de regresión de parámetros.

## Casos de uso

- Interacción humano-robot en tiempo real: el modelo procesa recortes de persona a 30 FPS con una latencia media de 28,5 ms incluyendo el procesado de parámetros en CPU, lo que permite que un robot social adapte su comportamiento a la pose y expresión del interlocutor.
- Captura de movimiento sin marcadores en entornos de borde: al ejecutarse en Ascend 310P1, puede desplegarse en dispositivos de bajo consumo para digitalizar movimiento corporal y de manos sin depender de la nube.
- Teleoperación y avatares: los parámetros SMPL-X y FLAME regresados permiten animar un avatar en tiempo real a partir de vídeo monocular, incluyendo gestos de manos y expresiones faciales.
- Análisis de lenguaje corporal en estudios de HRI: la salida estructurada de pose y expresión facilita métricas cuantitativas de postura y gestualidad en experimentos con robots.
- Seguimiento de personas en robótica móvil: combinado con YOLOX para la detección, el modelo alimenta un pipeline de percepción que estima la pose 3D de las personas del entorno para planificación y evitación.
- Reconstrucción 3D para documentación o análisis ergonómico: a partir de vídeo de una sola cámara se obtienen mallas humanas paramétricas que pueden analizarse en la CPU del host con las bibliotecas SMPL-X, FLAME y MANO.
- Prototipado de aplicaciones de visión 3D en el ecosistema openEuler: el manifiesto de inferencia y el adaptador (`pear_parameter_network` / `predict_parameters`) permiten integrar el modelo en el framework IB-Robot con un contrato de entrada y salida bien definido.

## Benchmarks y rendimiento

La información disponible incluye validación numérica y de latencia sobre un Ascend 310P1 real con un clip de 368 fotogramas a 30 FPS, pero no benchmarks estándar de reconstrucción humana (MPJPE, PA-MPJPE, etc.).

| Metrica | Resultado | Umbral |
|---|---|---|
| Diferencia absoluta máxima en parámetros raw | 0,036261 | 0,05 |
| Peor P95 de rotación | 0,068421° | 1,0° |
| Error máximo en articulaciones del cuerpo | 0,332952° | 5,0° |
| Error máximo en articulaciones de mano izquierda | 0,211992° | 5,0° |
| Error máximo en articulaciones de mano derecha | 0,211410° | 5,0° |
| Intercambio izquierda/derecha | ninguno (media directa 0,027°; media intercambiada 45,964°) | — |
| NaN/Inf | ninguno; matrices de rotación ortonormales a ~1e-7 | — |

| Latencia (misma ejecución) | Media | P95 | Máximo |
|---|---|---|---|
| Solo OM | 26,298 ms | 27,559 ms | 31,641 ms |
| ACL completo | 27,784 ms | 29,602 ms | 33,094 ms |
| ACL + procesado de parámetros en CPU | 28,542 ms | 30,542 ms | 33,929 ms |

El estado declarado es `GO` en ingeniería y `CONDITIONAL` en tiempo real estricto: con un presupuesto de 33,33 ms a 30 Hz, la media, P50 y P95 caben, pero el peor fotograma lo supera en unos 0,60 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el despliegue validado es en Ascend 310P1, no en GPU.
- GPU recomendadas: no disponibles; el paquete está orientado exclusivamente al backend `ascend` con runtime ACL sobre Ascend 310P1.
- Cabe en GPU de consumo: no disponible; no se documenta un camino de despliegue en GPU para este bundle.
- Opciones de despliegue: runtime ACL de Ascend con el OM `pear_parameter_network_bs1.om`; el checkpoint PyTorch original puede ejecutarse con el código de `Pixel-Talk/PEAR`, pero no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 26,3 ms de media solo con el OM, 28,5 ms de media con ACL y procesado de parámetros en CPU; máximo de 33,9 ms. A 30 FPS el presupuesto por fotograma es de 33,33 ms, por lo que el peor caso se excede ligeramente.
- Memoria del host: el cálculo de la malla y el renderizado (SMPL-X LBS, EHM) se ejecutan en CPU y requieren los assets SMPL-X, FLAME y MANO, que no se redistribuyen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR Parameter Network (este) | Regresión SMPL-X/FLAME desde imagen | no disponible | no aplica | Apache-2.0 (assets corporales con licencia de investigación) | Hugging Face, formato OM para Ascend 310P1 |
| BestWJH/PEAR_models | Regresión SMPL-X/FLAME desde imagen | no disponible | no aplica | no disponible en la información proporcionada | Hugging Face, checkpoint PyTorch |
| Otros modelos de reconstrucción humana 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye comparaciones con alternativas como HMR, SMPLify, CLIFF o similares, por lo que no se presentan datos comparativos adicionales.

## Limitaciones y advertencias

- El checkpoint corresponde a la versión inicial de PEAR, no a la final del artículo, y el autor advierte que puede rendir por debajo en poses complejas.
- El bundle solo contiene el codificador de imagen y las cabezas de regresión; no incluye la generación de malla ni el renderizado, que deben ejecutarse en el host.
- Los assets SMPL-X, FLAME y MANO no se redistribuyen y tienen licencias de investigación que generalmente no permiten uso comercial sin un acuerdo separado; esto condiciona cualquier despliegue productivo que requiera reconstruir la malla.
- El modelo está validado únicamente en Ascend 310P1; `Ascend310P3` no es un objetivo válido para este dispositivo.
- En tiempo real estricto a 30 Hz, el peor fotograma supera el presupuesto de 33,33 ms en aproximadamente 0,60 ms; los sistemas con deadline duro deben presupuestar ese exceso.
- Los recortes deben calcularse en coordenadas del vídeo fuente y no en el espacio letterbox de YOLOX; un preprocesado incorrecto degrada la salida.
- Los valores de pose 6D no son ángulos de Euler; decodificarlos mal produce rotaciones erróneas.
- No se dispone de información sobre sesgos demográficos, robustez ante oclusiones o riesgo de alucinación en la reconstrucción; al ser un modelo de regresión visual, los errores se manifiestan como poses o formas incorrectas, no como texto inventado.
- No hay datos publicados de benchmarks estándar de reconstrucción humana en la información disponible.

## Enlaces

- Hugging Face: <https://huggingface.co/openEuler/pear_parameter_network>
- Modelo base: <https://huggingface.co/BestWJH/PEAR_models>
- Página del proyecto PEAR: <https://wujh2001.github.io/PEAR/>
- Código fuente: <https://github.com/Pixel-Talk/PEAR>
- Framework IB-Robot: <https://atomgit.com/openeuler/IB_Robot>
- Detector de personas: <https://huggingface.co/openEuler/yolox_x_640>
- SMPL-X: <https://smpl-x.is.tue.mpg.de/>
- FLAME 2020: <https://flame.is.tue.mpg.de/>
- MANO: <https://mano.is.tue.mpg.de/>
- arXiv referenciado en los tags: `arxiv:2601.22693` (no verificado en la información disponible)
