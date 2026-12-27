# PruthviGeedh/yolo-act-aloha-transfer

## Resumen

YOLO-Act es una política robótica de imitación estilo ACT (Action Chunking with Transformers) presentada en un único archivo (`vlam.py`) por PruthviGeedh. Utiliza un codificador de imágenes YOLO (`yolo26n.pt`, 2,3 M de parámetros) preentrenado sobre COCO y lo conecta a un transformer que predice los siguientes 100 comandos articulares para dos brazos robóticos. El modelo completo suma 13,5 M de parámetros.

Resuelve la tarea de transferencia de un cubo entre dos brazos en el simulador ALOHA (MuJoCo) a partir de una sola cámara RGB (192x256) y 14 posiciones articulares como entrada. Es relevante como experimento reproducible de bajo coste: entrenado en 2,5 horas sobre `mps` (Apple Silicon) con 50 demostraciones humanas del dataset `lerobot/aloha_sim_transfer_cube_human`, alcanza un 74,4 % de éxito en 500 episodios de test, frente al 83,0 % reportado por LeRobot para su ACT de referencia.

El interés técnico está en evaluar hasta qué punto un backbone de detección como YOLO sirve como codificador visual en políticas de chunking de acciones, y en ofrecer un pipeline completo (entrenamiento, evaluación y checkpoints intermedios) en un formato compacto y replicable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy tipo ACT: codificador YOLO (`yolo26n.pt`, preentrenado en COCO) + transformer que predice chunk de 100 acciones |
| Parametros totales | 13,5 M (codificador YOLO: 2,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 1 imagen RGB 192x256 + 14 posiciones articulares; horizonte de predicción de 100 pasos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo robótico, sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | Checkpoints PyTorch (repo de 0,2 GB; `vlam.py` + `checkpoints/`) |

## Arquitectura y entrenamiento

La política toma una imagen RGB de 192x256 y 14 posiciones articulares (ambos brazos), extrae características con el codificador YOLO26n preentrenado y las pasa a un transformer que emite los 100 siguientes objetivos de posición articular para los dos brazos. Sigue el esquema de chunking de acciones de ACT (Action Chunking with Transformers), con la particularidad de sustituir el backbone habitual por el encoder de Ultralytics.

El entrenamiento emplea el dataset `lerobot/aloha_sim_transfer_cube_human` (50 demostraciones humanas, licencia MIT), con 100.000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001 (multiplicado por 0,1 en el encoder) con decaimiento coseno y semilla 0. Se completó en 2,5 horas sobre backend `mps`. No se reporta uso de RLHF, DPO ni ajuste fino adicional.

## Capacidades

- Predicción de comandos articulares en bloque (action chunking) de 100 pasos para dos brazos.
- Control robótico bimanual en tarea de transferencia de cubo en simulación ALOHA.
- Codificación visual mediante YOLO26n preentrenado sobre COCO.
- Evaluación reproducible en simulador MuJoCo/LeRobot mediante scripts del repositorio.
- Checkpoints intermedios disponibles (pasos 25.000, 50.000 y 100.000).
- No tiene capacidades de lenguaje, visión generalista, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en políticas de imitación: comparar un backbone de detección (YOLO) frente a backbones de visión generalista o ViT en tareas de manipulación, usando el mismo dataset y protocolo de evaluación.
- Reproducción de la línea base ACT: servir como implementación de una sola página (`vlam.py`) para experimentos docentes o prototipos sobre ALOHA en MuJoCo.
- Pruebas de pipeline LeRobot: validar el flujo de entrenamiento y evaluación con `lerobot/aloha_sim_transfer_cube_human` antes de escalar a tareas reales.
- Benchmark de action chunking: evaluar el efecto del tamaño de horizonte (100 pasos) y de la frecuencia de replanificación sobre la tasa de éxito.
- Desarrollo de modelos compactos en hardware modesto: el modelo (13,5 M parámetros) permite iteración rápida en Apple Silicon o GPUs de consumo.
- Base para transferencia futuro a robot real: el checkpoint sirve de punto de partida para estudiar regularización y dominio, aunque no se ha validado en hardware físico.

## Benchmarks y rendimiento

| Modelo | Éxito en test | Intervalo de confianza 95 % |
|---|---|---|
| YOLO-Act (este modelo) | 372/500 (74,4 %) | 70 % – 78 % |
| LeRobot ACT publicado | 415/500 (83,0 %) | 79 % – 86 % |

Evolución durante el entrenamiento (50 episodios por punto):

| Pasos | Éxito | IC 95 % |
|---|---|---|
| 25.000 | 31/50 (62,0 %) | 48 % – 74 % |
| 50.000 | 30/50 (60,0 %) | 46 % – 72 % |
| 100.000 | 35/50 (70,0 %) | 56 % – 81 % |

La evaluacion de los 500 episodios se realizó con las mismas posiciones iniciales que la referencia de LeRobot, según la model card.

## Requisitos de hardware

- Inferencia: 13,5 M parámetros en PyTorch; el modelo cabe ampliamente en CPU, Apple Silicon (`mps`) o cualquier GPU con más de 1 GB de VRAM.
- Entrenamiento: 2,5 horas sobre `mps` (Apple Silicon) con 100.000 pasos y batch 8; no requiere GPU de datacenter.
- GPU recomendadas: cualquier GPU consumer (RTX 3060 o superior, o Apple M1/M2/M3) es suficiente; A100/H100 no son necesarias.
- Simulación: la evaluación requiere MuJoCo/LeRobot; el coste principal es la simulación física, no la red neuronal.
- Despliegue: `huggingface_hub.snapshot_download` + `VLAMPolicy.from_pretrained` con PyTorch y Ultralytics; scripts `./run.sh setup`, `./run.sh eval` y `benchmark` en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-Act (este modelo) | 13,5 M | ALOHA transfer_cube | 74,4 % (500 ep.) | AGPL-3.0 | Hugging Face + GitHub |
| LeRobot ACT (`lerobot/act_aloha_sim_transfer_cube_human`) | No disponible | ALOHA transfer_cube | 83,0 % (500 ep., reportado) | No indicada en la información | Hugging Face |
| Otros modelos de la comparativa del autor (`figures/results.png`) | No disponible | ALOHA transfer_cube | No disponible (gráfico) | No disponible | En el repo del autor |

## Limitaciones y advertencias

- Solo validado en simulación (MuJoCo/ALOHA); no se ha probado en un robot físico.
- Una única tarea (transfer_cube) y una sola semilla de entrenamiento (seed 0); no hay estudio de varianza entre ejecuciones.
- Resultado inferior a la referencia ACT publicada por LeRobot (74,4 % frente a 83,0 %).
- La licencia AGPL-3.0, heredada de Ultralytics, impone obligaciones copyleft: cualquier uso en productos en red o distribuidos requiere liberar el código correspondiente.
- Los vídeos `preview` muestran solo episodios exitosos; los vídeos por checkpoint muestran los dos primeros episodios de test sin selección.
- No hay información sobre cuantización, latencia ni despliegue alternativo fuera del flujo PyTorch/LeRobot.
- Sensibilidad a posiciones iniciales no cuantificada más allá de la coincidencia con la evaluación de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PruthviGeedh/yolo-act-aloha-transfer
- Repositorio de código: https://github.com/pgeedh/yolo-act
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
- Referencia ACT de LeRobot: https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human
- Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- ACT original: https://github.com/tonyzhaozh/act
- LeRobot: https://github.com/huggingface/lerobot
- Vídeo de éxito: https://huggingface.co/PruthviGeedh/yolo-act-aloha-transfer/resolve/main/videos/preview.mp4
- Vídeo de evaluación: https://huggingface.co/PruthviGeedh/yolo-act-aloha-transfer/resolve/main/videos/eval_rollouts_100000.mp4
