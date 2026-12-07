# tinylens/traffic-sign-light-detector-small

## Resumen

tinylens/traffic-sign-light-detector-small es un detector de objetos especializado en localizar senales de trafico y semaforos en fotografias de escenas urbanas. Lo desarrolla tinylens y se construye a partir de D-FINE nano, un detector transformer con arquitectura de refinamiento iterativo de cajas (D-FINE, "DEIM Fine-grained Distribution Refinement"). Con 3.748.761 parametros, es un modelo muy compacto pensado para inferencia en CPU o en dispositivos con recursos limitados.

El modelo resuelve una tarea acotada: indica donde estan las senales y los semaforos, pero no clasifica el tipo de senal ni el color del semaforo. Para esas tareas hay que emparejarlo con un clasificador. Se entreno exclusivamente con anotaciones de Open Images (cajas con licencia CC BY 4.0 sobre imagenes CC BY 2.0) y se distribuye con licencia Apache-2.0, lo que facilita su uso comercial.

Su relevancia practica esta en el rendimiento por parametro: con 3.7M parametros supera claramente a los detectores D-FINE de COCO en la clase senal (AP 44.95 frente a 27.23 de D-FINE nano) y se situa a la par en semaforos. Ademas ofrece pesos en ONNX fp32 (18 MB) e int8 (7 MB), con una latencia de unos 23-25 ms por imagen en CPU, lo que lo hace viable en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (transformer detector con refinamiento de distribucion de cajas), derivado de D-FINE nano |
| Parametros totales | 3.748.761 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 ONNX (18 MB) e int8 ONNX (7 MB); safetensors en fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un D-FINE nano adaptado a dos clases: senal de trafico (que agrupa las clases Traffic sign y Stop sign de Open Images) y semaforo. D-FINE es un detector transformer que refina las predicciones de cajas mediante distribuciones de probabilidad finas en lugar de regresion directa de coordenadas, lo que mejora la localizacion con pocos parametros. La entrada es una imagen RGB normalizada a [0, 1] y redimensionada a 640x640 sin mantener la relacion de aspecto.

El entrenamiento se realizo unicamente sobre el split de train de Open Images V7, usando las anotaciones de cajas disponibles (CC BY 4.0 sobre imagenes CC BY 2.0). No se especifica en la informacion disponible el numero de tokens, el numero de imagenes de entrenamiento ni si hubo etapas de ajuste adicionales. La model card indica que los criterios de aceptacion se fijaron antes del entrenamiento: superar a D-FINE nano de COCO en ambas clases (senal 27.23 y semaforo 36.24) y que la version int8 se mantuviera a menos de 1 punto de la fp32. Ambas condiciones se cumplieron en la primera y unica ejecucion de test.

## Capacidades

- Deteccion de senales de trafico de cualquier tipo, incluida la senal de stop, en fotografias de escenas urbanas.
- Deteccion de semaforos como objeto, sin determinar su color ni estado.
- Salida de hasta 300 detecciones por imagen con puntuaciones sigmoidales por clase y cajas en formato centro x, centro y, ancho y alto relativos a la imagen.
- Inferencia en CPU con ONNX Runtime (23-25 ms por imagen) y en GPU si se dispone de ella.
- Integracion nativa con transformers mediante `DFineForObjectDetection`, sin codigo remoto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector visual de dos clases.

## Casos de uso

- Inventario y auditoria de senalizacion urbana: procesar lotes de fotografias de calles para localizar senales y semaforos y generar mapas o informes de cobertura; el bajo coste por imagen en CPU permite ejecutarlo sobre miles de fotos sin GPU.
- Preprocesado para un clasificador de senales: usar las cajas detectadas como recorte y pasarlas a un segundo modelo que identifique el tipo concreto de senal; el detector acota la region de interes y reduce el coste del clasificador.
- Asistencia a la conduccion en prototipos: integrar el detector en un pipeline de vision a bordo para avisar de la presencia de senales y semaforos, con la advertencia de que no lee el color del semaforo.
- Moderacion y etiquetado de datasets: preanotar imagenes de escenas urbanas para acelerar el etiquetado manual de senales y semaforos en proyectos de vision artificial.
- Analisis de accesibilidad y mantenimiento vial: detectar senales en imagenes de inspeccion para priorizar revisiones de senalizacion deteriorada o ausente.
- Aplicaciones moviles o embebidas: desplegar el modelo int8 de 7 MB en dispositivos con poca memoria o en el navegador, como demuestra la demo publica del autor que se ejecuta en el cliente.
- Filtrado previo en pipelines de video: descartar fotogramas sin senales ni semaforos antes de aplicar modelos mas costosos, reduciendo el computo total.

## Benchmarks y rendimiento

Evaluacion con AP estilo COCO (IoU 0.50:0.95) y AP50 por clase sobre imagenes de test de Open Images V7. Cada clase se evalua solo en imagenes verificadas por humanos para esa clase: 175 imagenes (184 cajas de senal) para senales y 100 imagenes (141 cajas de semaforo) para semaforos. El autor advierte que la muestra es pequena y que hay unos pocos puntos de ruido.

| Modelo | Parametros | Licencia | AP senal (AP50) | AP semaforo (AP50) | ms/imagen en CPU |
|---|---|---|---|---|---|
| traffic-sign-light-detector-small, fp32 ONNX | 3.7M | Apache-2.0 | 44.95 (54.37) | 37.60 (61.13) | 23 |
| traffic-sign-light-detector-small, int8 ONNX | 3.7M | Apache-2.0 | 45.52 (55.28) | 37.67 (61.44) | 25 |
| traffic-sign-light-detector-base, fp32 ONNX | 10.2M | Apache-2.0 | 45.38 (57.06) | 41.39 (65.09) | 52 |
| traffic-sign-light-detector-base, int8 ONNX | 10.2M | Apache-2.0 | 45.29 (56.89) | 41.43 (65.53) | 56 |
| D-FINE small COCO (stop sign, traffic light) | 10.3M | Apache-2.0 | 26.94 (32.49) | 37.97 (63.03) | 72 |
| D-FINE nano COCO (stop sign, traffic light) | 3.8M | Apache-2.0 | 27.23 (33.37) | 36.24 (59.78) | 33 |
| dsilbermann YOLO26m (senales europeas) | 22.0M | AGPL-3.0 | 22.30 (37.99) | n/a | 67 |
| pgodlews multi8-v4-s (senales UK) | 9.4M | AGPL-3.0 | 11.69 (20.53) | n/a | 103 |
| pgodlews multi8-v4-n (senales UK) | 2.6M | AGPL-3.0 | 11.14 (20.35) | n/a | 40 |

El modelo queda por detras de D-FINE small COCO en AP de semaforo (37.67 int8 frente a 37.97) y en AP50 de semaforo (61.44 frente a 63.03). El autor senala que la ventaja en senales es amplia (unos 18 puntos) y que la ventaja en semaforos es pequena y dentro del ruido, por lo que debe considerarse a la par de D-FINE COCO en esa clase. Los modelos dedicados de senales se entrenaron con otros datos (camara de un coche, coleccion europea) y en su dominio probablemente rindan mejor, ademas de clasificar el tipo de senal.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo int8 ocupa 7 MB y el fp32 18 MB, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU a 23-25 ms por imagen. Con GPU (RTX 4090, A100, H100) la latencia baja de forma notable, aunque no se publican cifras concretas.
- Cabe en GPU consumer: si, en cualquier modelo con al menos unos cientos de MB libres, incluidas GTX 1050 o superiores.
- Opciones de despliegue: ONNX Runtime (recomendado para CPU), transformers con `DFineForObjectDetection`, y servidores compatibles con ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: 23 ms/imagen en fp32 y 25 ms/imagen en int8 sobre CPU (unos 40-43 imagenes por segundo en un solo nucleo, segun la medicion del autor); el throughput escala con el numero de hilos o de GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | AP senal | AP semaforo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/traffic-sign-light-detector-small | 3.7M | 640x640 | 44.95 | 37.60 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/traffic-sign-light-detector-base | 10.2M | 640x640 | 45.38 | 41.39 | Apache-2.0 | Hugging Face, ONNX y safetensors |
| D-FINE nano COCO | 3.8M | 640x640 | 27.23 | 36.24 | Apache-2.0 | Hugging Face, transformers |
| dsilbermann YOLO26m (senales europeas) | 22.0M | 640x640 | 22.30 | n/a | AGPL-3.0 | Hugging Face, pesos PyTorch |
| pgodlews multi8-v4-s (senales UK) | 9.4M | 1280x1280 | 11.69 | n/a | AGPL-3.0 | Hugging Face, pesos PyTorch |

La comparativa directa favorece a este modelo en la clase senal dentro de este conjunto de evaluacion, aunque los modelos dedicados de senales clasifican el tipo y se entrenaron con datos de dominio distinto. La licencia Apache-2.0 frente a AGPL-3.0 de las alternativas YOLO es una ventaja relevante para uso comercial.

## Limitaciones y advertencias

- No clasifica el tipo de senal ni el color del semaforo; solo localiza. Para esas tareas hace falta un clasificador adicional.
- La evaluacion se hizo sobre un conjunto pequeno (175 imagenes para senales y 100 para semaforos), con ruido de varios puntos; las cifras deben tomarse como orientativas.
- El entrenamiento uso fotografias cotidianas de Flickr, no imagenes de dashcam; en video de conduccion el rendimiento puede diferir del reportado.
- Riesgo de falsos positivos en escenas con objetos visualmente similares (paneles, carteles, luminarias) y de falsos negativos en senales pequenas, ocluidas o con poca luz.
- La entrada se redimensiona a 640x640 sin mantener la relacion de aspecto, lo que deforma imagenes muy panoramicas o muy verticales y puede afectar a la precision.
- No dispone de datos publicados sobre sesgos por geografia, condiciones meteorologicas o iluminacion; el dataset de Open Images no es representativo de todos los paises.
- La licencia Apache-2.0 permite uso comercial, pero las imagenes de entrenamiento tienen licencias CC BY 2.0 y CC BY 4.0 que deben respetarse si se redistribuyen datos derivados.
- No es un modelo de lenguaje: no soporta instrucciones en texto, tool calling ni razonamiento; cualquier expectativa en ese sentido es erronea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/traffic-sign-light-detector-small
- Modelo hermano (base, 10.2M): https://huggingface.co/tinylens/traffic-sign-light-detector-base
- Demo en el navegador: https://huggingface.co/spaces/tinylens/traffic-sign-light-detector
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Detector de senales europeas (dsilbermann): https://huggingface.co/dsilbermann/traffic_sign_detection_europe
- Detector de senales UK (pgodlews): https://huggingface.co/pgodlews/uk-traffic-signs-yolo11
