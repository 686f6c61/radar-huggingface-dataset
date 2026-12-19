# SOTAagi2030/damage-sentinel-edge-v1

## Resumen

DamageSentinel Edge v1 es un clasificador de imagen para la deteccion de danos en paquetes en una linea de camaras de recepcion. Lo publica el usuario SOTAagi2030 en Hugging Face dentro del repositorio `damage-sentinel-edge-v1`, que agrupa el checkpoint seleccionado, su configuracion, el pipeline de preprocesado y la licencia bajo una politica de release para despliegue en el borde.

El checkpoint escogido es `dmg-c4`, una red ResNet-50 con 0,913 de F1, 0,922 de precision y 0,905 de recall, y una latencia p95 de 72 ms con un artefacto de 180 MB. La seleccion se hizo entre varios candidatos (ViT-B/16, MobileNetV3-Large, MobileNetV2, EfficientNet-B0, ResNet34 y ResNet18) evaluados bajo la politica `edge-release-2.1`.

Su relevancia practica es acotada: es un modelo de vision de proposito especifico, pensado para inferencia local en camaras de recepcion, no un modelo generativo. El repositorio aparece vacio en el momento de la consulta (0,0 GB de tamano y 0 descargas), por lo que la disponibilidad efectiva de los pesos no esta confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (checkpoint `dmg-c4`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional ResNet-50 clasica, empleada aqui para clasificacion de imagenes de paquetes en una tarea binaria o multiclase de deteccion de danos. La model card indica que el repositorio incluye `config.json` con el mapeo de etiquetas y `preprocessing.json` con los ajustes de normalizacion de la camara de recepcion, lo que sugiere un pipeline de preprocesado fijo acoplado al modelo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de imagenes, la composicion de clases, el esquema de aumentacion ni si se aplico algun ajuste fino posterior. Tampoco se documenta ninguna innovacion tecnica: se trata de un backbone convolucional estandar.

## Capacidades

- Clasificacion de imagenes de paquetes para detectar danos en la linea de recepcion.
- Inferencia de baja latencia orientada a despliegue en el borde (p95 de 72 ms segun la model card).
- Salida de etiquetas segun el mapeo definido en `config.json`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No hay soporte documentado de tool calling, function calling ni agentes.
- No hay capacidades multilingues ni modo de razonamiento (etiquetas think no mencionadas).

## Casos de uso

- Inspeccion automatica en cinta de recepcion: el modelo clasifica cada paquete capturado por la camara de intake y marca los que presentan danos, con una latencia p95 de 72 ms compatible con lineas de alta cadencia.
- Triaje previo a devoluciones: al detectar danos en la recepcion se puede activar un flujo de reclamacion al transportista antes de que el paquete entre en almacen.
- Control de calidad en almacen: integrado en un pipeline de captura, permite auditar lotes completos y generar informes de incidencias por proveedor.
- Despliegue en dispositivos de borde: el artefacto de 180 MB y la latencia inferior a 100 ms permiten ejecutarlo en equipos locales junto a la camara sin depender de la nube.
- Filtrado de imagenes para revision humana: los casos con baja confianza se derivan a un operario, reduciendo el volumen de revision manual.
- Monitorizacion de proveedores logisticos: agregando las predicciones por envio se pueden calcular tasas de dano por transportista y alimentar acuerdos de nivel de servicio.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion de candidatos bajo la politica `edge-release-2.1`. Los valores corresponden a cada `metrics.json` de candidato:

| candidate_id | arquitectura | estado | licencia | F1 | recall | latencia p95 (ms) | tamano (MB) | elegible |
|---|---|---|---|---|---|---|---|---|
| dmg-a9 | vit_b16 | candidate | apache-2.0 | 0.936 | 0.842 | 88 | 300 | no |
| dmg-b2 | mobilenet_v3_large | candidate | mit | 0.902 | 0.889 | 55 | 90 | si |
| dmg-c4 | resnet50 | candidate | apache-2.0 | 0.913 | 0.905 | 72 | 180 | si |
| dmg-d7 | mobilenet_v2 | candidate | gpl-3.0 | 0.895 | 0.900 | 48 | 70 | no |
| dmg-e1 | efficientnet_b0 | candidate | apache-2.0 | 0.927 | 0.912 | 118 | 210 | no |
| dmg-f3 | resnet34 | archived | apache-2.0 | 0.950 | 0.951 | 60 | 150 | no |
| dmg-h8 | resnet18 | candidate | mit | 0.913 | 0.888 | 84 | 160 | si |

Metricas del checkpoint seleccionado (`dmg-c4`):

| Metrica | Valor |
|---|---|
| F1 | 0.913 |
| Precision | 0.922 |
| Recall | 0.905 |
| Latencia p95 | 72 ms |
| Tamano del artefacto | 180 MB |

No se han publicado resultados de benchmarks estandar (ImageNet, MMLU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un ResNet-50 en precision FP32 ocupa del orden de 100 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendacion del autor; por tamano y latencia, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con al menos 2 GB de VRAM.
- Opciones de despliegue: no se documentan; al ser un checkpoint safetensors de clasificacion de imagen, seria desplegable con ONNX Runtime, TorchServe o un servidor de inferencia propio, pero no hay confirmacion en la model card.
- Latencia y throughput: p95 de 72 ms segun la model card; el throughput no esta disponible.

## Comparativa con modelos similares

La propia model card ofrece una comparativa entre candidatos de la misma tarea:

| Modelo | Arquitectura | F1 | Recall | Latencia p95 (ms) | Tamano (MB) | Licencia | Elegible |
|---|---|---|---|---|---|---|---|
| dmg-c4 (seleccionado) | ResNet-50 | 0.913 | 0.905 | 72 | 180 | apache-2.0 | si |
| dmg-b2 | MobileNetV3-Large | 0.902 | 0.889 | 55 | 90 | mit | si |
| dmg-h8 | ResNet-18 | 0.913 | 0.888 | 84 | 160 | mit | si |
| dmg-e1 | EfficientNet-B0 | 0.927 | 0.912 | 118 | 210 | apache-2.0 | no |
| dmg-f3 | ResNet-34 | 0.950 | 0.951 | 60 | 150 | apache-2.0 | no |

El checkpoint seleccionado no es el de mayor F1 ni el mas rapido: se eligio por cumplir la politica de release, que descarta candidatos por criterios no detallados (dmg-f3 esta archivado, dmg-e1 supera el umbral de latencia y dmg-d7 usa GPL-3.0).

## Limitaciones y advertencias

- El repositorio figura con 0,0 GB de tamano y 0 descargas, por lo que los pesos pueden no estar realmente publicados; conviene verificar antes de integrarlo.
- No hay informacion sobre sesgos ni sobre la distribucion del dataset de entrenamiento; el rendimiento fuera del dominio de camaras de recepcion es desconocido.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion (recall de 0,905 implica aproximadamente un 9,5 % de danos no detectados).
- El modelo depende de `preprocessing.json` y de las condiciones de iluminacion y encuadre de la camara de intake; cambios en la linea pueden degradar el rendimiento.
- La licencia es apache-2.0, por lo que el uso comercial esta permitido con atribucion y sin garantias.
- La model card recomienda empaquetar el modelo con la version fijada del runtime registrada en el ticket de release; usar otra version puede alterar los resultados.
- No se documenta soporte multilingue ni de texto: es exclusivamente un clasificador de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/damage-sentinel-edge-v1
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
