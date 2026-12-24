# SawantTej/road-damage-yolo

## Resumen

Road-damage-yolo es una coleccion de checkpoints de deteccion de objetos basados en Ultralytics YOLO (YOLO11n y YOLO26n de escala nano) entrenados para localizar y clasificar cuatro tipos de dano en carretera sobre imagenes de tipo dashcam: fisura longitudinal (D00), fisura transversal (D10), fisura piel de cocodrilo (D20) y bache (D40). Lo publica Tejas Sawant (usuario SawantTej de Hugging Face) junto con el codigo de entrenamiento en GitHub y una demo en Spaces.

El modelo parte de pesos preentrenados en COCO y se afina durante 50 epocas sobre RDD2022 (CRDDC2022, sin China_Drone): 35.984 imagenes y 51.938 cajas repartidas entre seis paises, con una particion agrupada 70/15/15 (25.355 / 5.163 / 5.018) y controles de fuga por MD5 y hash perceptual. El checkpoint principal, `yolo11n_800.pt`, alcanza un mAP@0.5 de 0,530 en el split de test con entrada de 800 px, y el mejor resultado de validacion corresponde a `yolo26n_800.pt` con 0,562.

Es relevante para desarrolladores que necesitan un detector ligero (unos 2,6 millones de parametros, 9,9 ms por imagen en una Tesla T4) desplegable en CPU, navegador o dispositivos con recursos limitados, con versiones ONNX exportadas que incluyen NMS integrada y un protocolo de evaluacion documentado de forma inusualmente explicita para un repositorio de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO (variantes YOLO11n y YOLO26n, escala nano); una variante con atencion C2PSA en el cuello y otra con cabeza P2 adicional |
| Parametros totales | Aproximadamente 2,6 millones |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada 640 u 800 px |
| Tipos de cuantizacion | No disponible de forma explicita; se distribuyen pesos PyTorch (.pt) y exportaciones ONNX en float32 |
| Idiomas soportados | No disponible (modelo de vision, sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt` y ONNX (opset 17, exportado con Ultralytics 8.4.244, NMS integrada) |
| Tarea | Deteccion de objetos (pipeline `object-detection`) |
| Clases | 4: D00 fisura longitudinal, D10 fisura transversal, D20 piel de cocodrilo, D40 bache |
| Entrada ONNX | `images` float32 `[1, 3, S, S]`, RGB 0-1, letterbox con gris 114 |
| Salida ONNX | `[1, 1000, 6]` con `x1, y1, x2, y2, score, class` en pixeles letterbox, score >= 0,05 |
| Tamano del repositorio | 0,1 GB |
| Fecha de publicacion | 20 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo es una red detectora de una sola etapa de la familia Ultralytics YOLO en su escala nano, con backbone y cuello convolucionales y cabeza de deteccion densa. Se publican cinco checkpoints: `yolo11n_800.pt` (seleccionado por validacion y evaluado una unica vez en test), `yolo26n_800.pt` y `yolo26n_640.pt` (seguimiento posterior, solo validacion), `yolo11n_attention_640.pt` (ablacion con atencion C2PSA en el cuello) y `yolo11n_p2_attention_800.pt` (ablacion con cabeza P2 y atencion, 800 px). Todas las ejecuciones comparten protocolo: preentrenamiento en COCO, 50 epocas, semilla 0, GPU Kaggle Tesla T4 y el mismo esquema de aumento de datos; se conserva la epoca con mejor mAP@0.5 de validacion.

El entrenamiento usa la release oficial RDD2022 (CRDDC2022) excluyendo China_Drone, con 35.984 imagenes, 51.938 cajas y seis paises. La particion es agrupada 70/15/15 (25.355 / 5.163 / 5.018 imagenes) con comprobaciones de fuga mediante MD5 y hash perceptual. La seleccion de modelo y del umbral de confianza se hicieron solo sobre validacion, y el split de test se uso una sola vez. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; no aplica al tratarse de deteccion.

## Capacidades

- Deteccion de cuatro clases de dano en carretera (D00, D10, D20 y D40) en imagenes de tipo dashcam.
- Inferencia en CPU y navegador mediante las exportaciones ONNX con NMS integrada, sin dependencia de PyTorch.
- Evaluacion con entrada a 640 u 800 px, resizable segun el compromiso latencia/precision.
- Ejecucion en GPU de gama media-baja: 9,9 ms por imagen en una Tesla T4 (el modelo seleccionado, `yolo11n_800.pt`).
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`), incluida la carga desde el Hub mediante `hf_hub_download`.
- Latencia en navegador con ONNX Runtime Web 1.31.1 (WebAssembly, 1 hilo, Chrome sobre Apple Silicon, mediana de ejecuciones en caliente sobre 6 imagenes): ~230 ms para 800 px con `yolo11n_800.onnx`, ~200 ms para `yolo26n_800.onnx` y ~125 ms para `yolo26n_640.onnx`.
- No dispone de capacidades de texto, razonamiento, generacion de codigo, tool calling, agentes ni multimodalidad de lenguaje: es exclusivamente un detector de imagenes.

## Casos de uso

- Inventario automatizado de carreteras: procesar lotes de imagenes de camaras de salpicadero para contar y georreferenciar fisuras y baches. La ventana de 800 px y las ~2,6 M de parametros permiten procesar miles de imagenes por hora en una sola GPU.
- Priorizacion de mantenimiento municipal: clasificar incidencias por tipo (D00, D10, D20, D40) y usar la clase D40 (bache) como criterio de actuacion urgente, con un umbral de confianza ajustado sobre el split de validacion.
- Demo o aplicacion web en el navegador: usar `yolo26n_640.onnx`, con ~125 ms por imagen en WebAssembly y una sola hebra, para inspeccion visual en cliente sin servidor de inferencia.
- Despliegue en vehiculo o dispositivo embebido: la escala nano, los 9,9 ms por imagen en T4 y la existencia de ONNX permiten inferencia en tiempo real sobre secuencias de video a bordo o en unidades de borde.
- Analisis de calidad de firmes en estudios comparativos: usar los pesos como linea base reproducible frente a otros detectores, gracias al protocolo publicado (particion agrupada, controles de fuga, evaluacion unica en test).
- Triaje en plataformas de reporte ciudadano: filtrar y etiquetar fotos subidas por usuarios antes de revision humana, con la confianza ajustada para reducir falsos positivos.
- Monitorizacion de flotas con camaras: detectar degradacion progresiva de la misma via comparando detecciones entre pasadas, siempre que el dominio de imagen se parezca al de RDD2022.

## Benchmarks y rendimiento

Resultados publicados en la model card (mAP@0.5). El test se evaluo una sola vez con confianza 0,05; el resto de cifras son de validacion.

| Archivo | Modelo | Entrada | Val mAP@0.5 | Test mAP@0.5 |
|---|---|---:|---:|---:|
| `yolo11n_800.pt` | YOLO11n | 800 | 0,534 | 0,530 |
| `yolo26n_800.pt` | YOLO26n | 800 | 0,562 | No disponible |
| `yolo26n_640.pt` | YOLO26n | 640 | 0,536 | No disponible |
| `yolo11n_attention_640.pt` | YOLO11n + atencion C2PSA | 640 | 0,501 | No disponible |
| `yolo11n_p2_attention_800.pt` | YOLO11n + cabeza P2 + atencion | 800 | 0,479 | No disponible |

Rendimiento por clase: el AP@0,5 de test para baches (D40) se situa en 0,415, identificado por el autor como la clase mas debil. No se publican cifras por clase para el resto de categorias.

| Métrica adicional | Valor |
|---|---|
| Latencia YOLO11n a 800 px, Tesla T4 | 9,9 ms por imagen |
| Latencia en navegador, `yolo11n_800.onnx` | ~230 ms |
| Latencia en navegador, `yolo26n_800.onnx` | ~200 ms |
| Latencia en navegador, `yolo26n_640.onnx` | ~125 ms |

No se han publicado resultados de MMLU, HumanEval ni GSM8K por no ser aplicables a un modelo de deteccion.

## Requisitos de hardware

- VRAM: no se publica una cifra explicita. Con ~2,6 M de parametros en float32, el peso de los parametros es de aproximadamente 10 MB, por lo que la memoria dominante es la de las activaciones a 640-800 px; la ejecucion de entrenamiento se realizo en una Tesla T4 (16 GB) y la inferencia cabe holgadamente en cualquier GPU con 4 GB o en CPU.
- GPU recomendadas: Tesla T4 (referencia medida, 9,9 ms/imagen), cualquier GPU NVIDIA moderna o Apple Silicon; no requiere A100 ni H100.
- GPU de consumo: si, cabe en RTX 3050, RTX 4060, RTX 4090 o integradas con al menos ~2-4 GB libres, aunque no se han publicado mediciones en esas tarjetas.
- Despliegue: Ultralytics (PyTorch), ONNX Runtime (CPU y navegador con ONNX Runtime Web 1.31.1), y en general cualquier backend compatible con ONNX opset 17. No se documentan exportaciones a TensorRT, OpenVINO, TFLite, GGUF ni soporte de vLLM/Ollama/TGI (no aplican a un detector).
- Latencia y throughput: 9,9 ms por imagen en T4 (YOLO11n, 800 px); 125-230 ms por imagen en navegador segun el checkpoint y la resolucion de entrada.

## Comparativa con modelos similares

| Modelo | Tarea y clases | Parametros | Resolucion de entrada | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `road-damage-yolo`, `yolo11n_800.pt` | Dano en carretera, 4 clases | ~2,6 M | 800 | 0,530 (test) | AGPL-3.0 | Hugging Face, ONNX |
| `road-damage-yolo`, `yolo26n_800.pt` | Dano en carretera, 4 clases | ~2,6 M | 800 | 0,562 (val) | AGPL-3.0 | Hugging Face, ONNX |
| YOLO11n preentrenado en COCO | Deteccion generica, 80 clases | ~2,6 M | 640 | No disponible en la informacion | AGPL-3.0 | Ultralytics |
| Otros detectores de RDD2022 | Dano en carretera, 4 clases | No disponible | No disponible | No disponible | Variable | No disponible |

No se han publicado en la informacion disponible resultados de modelos externos sobre el mismo split, por lo que no es posible una comparacion numerica frente a terceros. La comparacion relevante es interna: `yolo26n_800.pt` mejora en 0,028 mAP@0.5 de validacion sobre `yolo11n_800.pt` (0,562 frente a 0,534), y las dos ablaciones con atencion (0,501 y 0,479) rinden por debajo de las configuraciones base.

## Limitaciones y advertencias

- Entrenamiento con una unica semilla (seed 0): no hay estimacion de varianza ni intervalos de confianza.
- No se realizo evaluacion dejando paises fuera del entrenamiento (country-held-out), por lo que el rendimiento en paises no representados en RDD2022 es incierto.
- Los baches (D40) son la clase mas debil, con un AP@0,5 de 0,415 en test.
- El autor indica explicitamente que el modelo no esta validado para despliegue y que se espera menor precision en imagenes alejadas de las vistas dashcam de carretera.
- El umbral de confianza usado en la evaluation de test fue 0,05; en produccion con `conf=0.25` el balance precision/recall sera distinto al de las cifras publicadas.
- La licencia AGPL-3.0 de Ultralytics es copyleft y afecta a la distribucion de productos derivados; para uso comercial en software propietario puede requerir licencia comercial de Ultralytics. Los datos RDD2022 se distribuyen bajo CC BY 4.0, por lo que exigen atribucion (Arya et al.).
- No hay datos de sesgo documentados ni evaluacion de robustez ante condiciones de iluminacion, lluvia, oclusion o camaras distintas de las de RDD2022.
- Las latencias en navegador medidas dependen del hardware y del navegador usados (Chrome sobre Apple Silicon, WebAssembly a una hebra) y pueden variar considerablemente.
- No es un modelo de lenguaje: no dispone de capacidades de texto, tool calling ni agentes, pese a que parte de la informacion del repositorio incluya etiquetas genericas del Hub.

## Enlaces

- Hugging Face: https://huggingface.co/SawantTej/road-damage-yolo
- Demo en Spaces: https://huggingface.co/spaces/SawantTej/road-damage-detection
- Codigo y resultados: https://github.com/SawantTej2912/road_damage_detection
- Ultralytics: https://github.com/ultralytics/ultralytics
- Dataset RDD2022 (Figshare): https://doi.org/10.6084/m9.figshare.21431547
