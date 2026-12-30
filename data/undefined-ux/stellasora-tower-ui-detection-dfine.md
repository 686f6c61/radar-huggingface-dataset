# undefined-ux/stellasora-tower-ui-detection-dfine

## Resumen

Stella Sora Star Tower UI Detection (D-FINE-N) es un modelo de deteccion de objetos especializado en identificar elementos de interfaz de usuario (UI) en capturas de pantalla del modo Star Tower del juego *Stella Sora*. Lo desarrolla el usuario undefined-ux y se publica bajo licencia Apache 2.0, acompanado de un pipeline completo de entrenamiento, evaluacion y exportacion a ONNX empaquetado en Docker.

El modelo parte de los pesos preentrenados de D-FINE-N sobre COCO y se ajusta fino durante 80 epocas sobre un dataset propio (`undefined-ux/stellasora-tower-ui-detection`) con 8 clases especificas del juego: tarjetas de potencial, tarjetas de nucleo, objetos de tienda (disponibles y agotados), paneles y opciones de evento, boton de refresco y HUD de monedas. Con 3,73 millones de parametros, una entrada de 640x640 y un export ONNX de 14,77 MB, el modelo esta pensado para inferencia ligera incluso en CPU.

Su relevancia radica en que cubre un nicho muy concreto (automatizacion de juegos y analisis de UI) con metricas de validacion muy altas (AP50:95 de 0,995 y F1 de 0,9992 a confianza 0,50) y un rendimiento de 29,1 FPS en CPU con `onnxruntime`, lo que facilita su despliegue en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-N (DETR-based detector con HGNetv2-B0, `return_idx: [2, 3]`) |
| Parametros totales | 3,73 M (3.726.007) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | no disponible (solo se publica ONNX en float32) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`dfine_n_stellasora.onnx`, 14,77 MB), PyTorch checkpoint `best_stg2.pth` (58,04 MB) |
| Resolucion de entrada | 640 x 640, RGB normalizado a [0, 1] |
| Clases (0..7) | `potential_card`, `core_card`, `shop_item`, `shop_item_sold`, `event_panel`, `event_option`, `refresh_btn`, `coin_hud` |
| FLOPs | 7,1226 GFLOPS |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura D-FINE-N, la variante nano de los detectores D-FINE basados en DETR. Utiliza un backbone HGNetv2-B0 con `return_idx: [2, 3]` y un cabezal de deteccion de D-FINE con matching hungaro uno a uno. Se inicializa desde los pesos oficiales de COCO (`dfine_n_coco.pth`) y se ajusta fino durante 80 epocas con `total_batch_size: 16`, deteniendo el entrenamiento en la epoca 65 (`stop_epoch`) para la fase final de convergencia sin aumentos agresivos. El mejor checkpoint es `best_stg2.pth` de la epoca 70.

El dataset de entrenamiento contiene 2.754 imagenes (821 negativas confirmadas, 11.150 cajas) y el de validacion 783 imagenes (283 negativas confirmadas, 2.981 cajas). Las aumentaciones se migraron especificamente desde configuraciones YOLO a operaciones nativas de D-FINE: se desactivan flip horizontal y vertical, rotaciones y perspectivas porque el texto y los iconos son direccionales; se sustituye la distorsion fotometrica por `ColorJitter` con parametros controlados para no alterar el canal rojo de `core_card`; se usa `RandomZoomOut` y un `SafeRandomIoUCrop` ajustado para proteger widgets pequenos (`refresh_btn`, `coin_hud`); y se desactivan mosaic, mixup y copy-paste para preservar la jerarquia de la UI. No se indica uso de RLHF ni DPO, pues no aplica en un modelo de deteccion.

## Capacidades

- Deteccion de objetos en capturas de pantalla de juego con 8 clases especificas del modo Star Tower de *Stella Sora*.
- Salida estructurada con etiquetas, cajas delimitadoras en coordenadas originales, puntuaciones de confianza y hasta 300 detecciones por imagen.
- Inferencia por lotes dinamicos (`N`) en ONNX.
- Ejecucion en CPU via `onnxruntime` con latencia media de 34,42 ms y P95 de 36,95 ms a 4 hilos.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues (es un detector de vision puro).
- Capacidad especial: manejo de imagenes con objetos pequenos de HUD y negativas confirmadas para reducir falsos positivos.

## Casos de uso

- Automatizacion de la interfaz del modo Star Tower: el modelo detecta tarjetas, objetos de tienda y botones de refresco con puntuaciones de confianza, lo que permite a un bot de juego decidir que acciones ejecutar sobre la pantalla en tiempo real.
- Verificacion de estado de la tienda: distinguir entre `shop_item` y `shop_item_sold` permite a un script saber que objetos siguen disponibles sin necesidad de OCR.
- Monitorizacion de HUD y recursos: la deteccion de `coin_hud` y `potential_card` permite rastrear cambios en el inventario o divisa a lo largo de una partida.
- Generacion de datasets etiquetados: la salida del modelo puede usarse para autoetiquetar capturas nuevas antes de una revision humana, acelerando futuras iteraciones de entrenamiento.
- Analisis offline de capturas: la latencia de 29,1 FPS en CPU permite procesar lotes grandes de imagenes historicas sin GPU, por ejemplo para estudiar patrones de eventos o de refresco.
- Integracion en pipelines CI/CD de mods o herramientas de terceros: el formato ONNX y la licencia Apache 2.0 permiten incrustar el detector en herramientas de escritorio o servidores ligeros.
- Pruebas de regresion visual de UI tras cambios de parche: comparar las detecciones del modelo sobre capturas antes y despues de una actualizacion del juego para detectar cambios en botones o paneles.

## Benchmarks y rendimiento

| Metrica | Valor (`best_stg2.pth`, epoca 70) |
|---|---|
| AP50:95 | 0,995026 |
| AP50 | 0,999991 |
| AP75 | 0,996186 |
| APm | 0,996540 |
| APl | 0,995160 |
| AR100 | 0,996978 |
| Validator a conf=0,50 | F1 0,9992, Precision 0,9983, Recall 1,0000 (TP 2981, FP 5, FN 0, Mean IoU 0,988) |
| Latencia CPU `onnxruntime` (4 hilos, 640x640) | Media 34,42 ms, P95 36,95 ms (29,1 FPS) |

El checkpoint de la epoca 59 del Stage 1 obtuvo AP50:95 = 0,995016. No se proporcionan comparaciones con otros modelos en los datos disponibles.

## Requisitos de hardware

- Inferencia solo en CPU viable: `onnxruntime` a 4 hilos logra 29,1 FPS con el modelo ONNX de 14,77 MB.
- El repo pesa 0,1 GB en total, por lo que cabe en cualquier dispositivo con poco espacio en disco.
- GPU: no se especifica requisito minimo; el entrenamiento se realizo en una RTX 4060 Laptop con 8 GB de VRAM, por lo que tarjetas consumer de gama media o superior son suficientes.
- Despliegue: `onnxruntime` (CPU o CUDA), Docker (se ofrece imagen con `pytorch/pytorch:2.16.0-cuda13.5-cudnn9-runtime` para entrenamiento/exportacion). No se mencionan vLLM, llama.cpp ni TGI (no aplican a un detector).
- Por su tamano (3,73 M de parametros), cabe en cualquier GPU consumer, incluso integradas con soporte ONNX.
- Latencia y throughput estimados: ~34 ms por imagen en CPU, equivalente a 29,1 FPS; en GPU no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Stella Sora Tower UI Detection (D-FINE-N) | 3,73 M | 640x640 | Apache 2.0 | Deteccion UI especifica de *Stella Sora* |
| D-FINE-N oficial (COCO) | 3,73 M | 640x640 | Apache 2.0 | Deteccion general de objetos COCO |
| YOLOv8n | ~3,2 M | 640x640 | AGPL-3.0 | Deteccion general de objetos COCO |
| RT-DETR-R18 | ~20 M | 640x640 | Apache 2.0 | Deteccion general tipo DETR |

Las alternativas son detectores generales; solo el modelo publicado esta especializado en las 8 clases de UI de *Stella Sora*. La comparativa en rendimiento especifico no esta disponible en los datos.

## Limitaciones y advertencias

- El dominio es muy estrecho: solo detecta 8 clases de la UI de *Stella Sora* y no funciona como detector general.
- Las metricas de validacion tan altas (AP50:95 de 0,995) pueden reflejar alta similitud entre train y validacion; no se reporta evaluacion en conjuntos externos ni en capturas de otras resoluciones o versiones del juego.
- No hay cuantizacion publicada: solo se distribuye un ONNX en float32.
- No es un modelo de lenguaje: no tiene capacidades de texto, dialogo, tool calling ni agentes.
- Riesgo de alucinacion de detecciones si la UI cambia de diseno tras un parche; las clases estan fijadas y no hay clase "desconocida".
- La ficha no incluye datos sobre sesgos; al ser un modelo de vision especializado, los sesgos se limitarian a variaciones de la UI no cubiertas por el entrenamiento.
- Licencia Apache 2.0: uso comercial permitido con atribucion; verificar el cumplimiento si se redistribuye junto con los pesos derivados de D-FINE (tambien Apache 2.0).

## Enlaces

- Hugging Face: https://huggingface.co/undefined-ux/stellasora-tower-ui-detection-dfine
- Dataset: https://huggingface.co/datasets/undefined-ux/stellasora-tower-ui-detection
- Repositorio D-FINE (base): https://github.com/Peterande/D-FINE
- Paper D-FINE: no disponible en los datos proporcionados
- Blog del autor: no disponible
- Demos: no disponible
