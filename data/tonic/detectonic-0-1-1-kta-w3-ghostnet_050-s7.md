# Tonic/detectonic-0.1.1-KTA-w3-ghostnet_050-s7

## Resumen

Detectonic 0.1.1-KTA-w3-ghostnet_050-s7 es un clasificador de audio orientado a la deteccion de drones y a la activacion acustica (wake) en sistemas de defensa contra drones (C-UAS). Lo desarrolla el usuario Tonic y se distribuye como modelo ONNX bajo licencia Apache 2.0, con acceso restringido (gated) que obliga a aceptar condiciones en Hugging Face. Deriva del modelo base Tonic/detectonic-0.1.0-KTA mediante cuantizacion, y su nombre indica una variante con backbone GhostNet, factor de ancho w3 y ventanas de 5 segundos con paso (stride) 7.

El modelo resuelve un problema concreto de despliegue en el borde (edge): decidir cuando hay un dron en el entorno acustico con el minimo coste computacional posible, de ahi su empaquetado en ONNX Runtime y su orientacion a dispositivos con recursos limitados. No es un modelo de lenguaje generativo, sino un clasificador de audio supervisado que emite una decision de activacion y una etiqueta de sonido.

Su relevancia actual radica en el auge de las amenazas con drones y la necesidad de pipelines de deteccion pasivos (solo microfonos) que funcionen en sensores de bajo consumo. La ficha se limita a los datos publicados en la model card y en el model-index; no hay informacion sobre arquitectura detallada, dataset de entrenamiento ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificacion de audio, backbone GhostNet, variante w3, ventanas de 5 s con stride 7 (segun nomenclatura del ID) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 5 segundos |
| Tipos de cuantizacion | modelo ya cuantizado (sufijo w3 en el nombre); no se detallan los esquemas exactos |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

La informacion disponible indica una red convolucional de clasificacion de audio con backbone GhostNet y una variante de ancho w3, empaquetada en ONNX para inferencia con onnxruntime. El nombre incluye "w3" y "ghostnet_050-s7", lo que sugiere una configuracion de ancho y una segmentacion de audio en ventanas de 5 segundos con paso 7. No se publican el numero de parametros, la composicion del dataset de entrenamiento, el numero de horas de audio ni si hubo aumentacion de datos o tecnicas de destilacion.

El modelo es una version cuantizada del base Tonic/detectonic-0.1.0-KTA (se indica base_model:quantized). El dataset asociado es Tonic/unified-drone-acoustic-cuas, del que solo se conoce el nombre; no se detalla su composicion, balance de clases ni procedencia de las grabaciones. No hay informacion sobre el proceso de entrenamiento, funciones de perdida ni estrategias de validacion mas alla del split "windows_5s validation" usado en los benchmarks.

## Capacidades

- Clasificacion de audio para deteccion de drones en entornos acusticos.
- Deteccion de activacion (wake) a partir de audio, con una metrica de ciclo de trabajo (wake_duty_cycle) reportada por el autor.
- Clasificacion de sonidos asociada a la tarea de wake (la metrica se denomina "Drone wake detection + sound classification").
- Inferencia en el borde mediante ONNX Runtime, pensada para dispositivos con recursos limitados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio generativo ni multilingues; es un clasificador, no un modelo generativo.

## Casos de uso

- Vigilancia perimetral con microfonos: el modelo se ejecutaria en nodos acusticos de bajo consumo para activar una alarma cuando detecta el patron de un dron, reduciendo el trafico de red al enviar solo eventos.
- Sensores C-UAS en infraestructuras criticas (aeropuertos, plantas industriales, recintos penitenciarios): clasificacion continua de audio ambiente con una ventana de 5 s para disparar protocolos de contramedida.
- Sistemas de bajo consumo alimentados por bateria o solar: al ser una CNN cuantizada en ONNX, puede desplegarse en SoC de borde sin GPU dedicada, lo que encaja en despliegues distribuidos de muchos sensores.
- Filtrado previo en pipelines multimodales: usar la deteccion acustica como etapa de wake que active camaras o radar solo cuando hay indicios de dron, ahorrando energia y ancho de banda.
- Monitorizacion de flotas de drones propios: distinguir la firma acustica de drones autorizados frente a intrusos en entornos industriales o agricolas.
- Investigacion en acustica C-UAS: servir como linea base reproducible (formato ONNX y licencia Apache 2.0) para comparar tecnicas de deteccion en el borde, siempre que se acepte la condicion de acceso restringido.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| unified_val_F1 | windows_5s validation (Tonic/unified-drone-acoustic-cuas) | 0.9977 |
| wake_duty_cycle | windows_5s validation | 0.777 |
| heldout_wake_F1 | windows_5s validation | 0 |

El valor de heldout_wake_F1 igual a 0 es llamativo y sugiere que el modelo no generaliza la tarea de wake a datos no vistos, pese al alto F1 en validacion. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una CNN cuantizada en ONNX, la huella debe ser pequena, pero no se publican cifras.
- GPU recomendadas: no disponible; el modelo esta pensado para CPU y aceleradores de borde (NPU, DSP) mas que para GPU de datacenter.
- Cabe en GPU consumer: previsiblemente si, dado el formato ONNX y la cuantizacion, aunque no hay datos confirmados.
- Opciones de despliegue: onnxruntime (libreria declarada), con posibilidad de ejecucion en CPU, GPU o aceleradores compatibles con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de deteccion acustica de drones con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede limitar su uso en produccion o en entornos automatizados.
- El heldout_wake_F1 es 0, lo que indica un fallo de generalizacion en la tarea de wake sobre datos no vistos; no debe asumirse que el 0.9977 de validacion se traslade a un entorno real.
- Los resultados del model-index estan marcados como no verificados (verified: false) y proceden del propio autor.
- No hay informacion sobre sesgos, composicion del dataset ni condiciones de grabacion, por lo que se desconoce el comportamiento ante ruido, reverberacion o tipos de dron no representados.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones adicionales de acceso gated pueden imponer restricciones que deben revisarse antes de desplegar.
- Es un clasificador binario/multiclase de audio, no un modelo generativo: no admite instrucciones en lenguaje natural ni razonamiento.
- La fecha de creacion indicada (2026) y el tamano de repo de 0.0 GB generan dudas sobre la completitud de los artefactos publicados; conviene verificar la integridad de los pesos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/detectonic-0.1.1-KTA-w3-ghostnet_050-s7
- Modelo base: https://huggingface.co/Tonic/detectonic-0.1.0-KTA
- Dataset asociado: https://huggingface.co/datasets/Tonic/unified-drone-acoustic-cuas
- No se han encontrado en la busqueda web enlaces relevantes al modelo, su paper o su repositorio; los resultados devueltos corresponden a entidades no relacionadas.
