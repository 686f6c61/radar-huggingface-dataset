# PruthviGeedh/lerobot-act-yolo26n-aloha-transfer

## Resumen

`PruthviGeedh/lerobot-act-yolo26n-aloha-transfer` es una política de imitación para robótica que sustituye el backbone ResNet18 del algoritmo ACT (Action Chunking with Transformers) de LeRobot por el backbone y el neck preentrenados de YOLO26n (Ultralytics). El autor es PruthviGeedh y el proyecto es independiente, sin afiliación con Hugging Face, LeRobot, Ultralytics ni Tony Zhao. Resuelve la tarea de transferencia de un cubo entre dos brazos en simulación ALOHA, con una única cámara RGB como entrada.

El interés radica en comparar si un backbone de detección preentrenado en COCO aporta ventajas frente a un ResNet18 en una tarea de manipulación con aprendizaje por imitación. El resultado es negativo en rendimiento absoluto: 67,4 % de éxito frente al 83,0 % del ACT publicado por LeRobot, aunque el modelo es compacto (42,6 M de parámetros totales) y entrena en 6,7 h sobre `mps`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación ACT (Transformer con codificador visual); codificador YOLO26n (backbone + neck) sustituyendo a ResNet18 |
| Parametros totales | 42,6 M (de los cuales 2,3 M corresponden al codificador YOLO26n preentrenado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada: 1 imagen RGB de 480 x 640 y 14 posiciones articulares) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidad de texto) |
| Licencia | AGPL-3.0 (heredada de Ultralytics) |
| Formato de pesos | checkpoints de PyTorch (`library_name: pytorch`); repositorio de 0,7 GB |

## Arquitectura y entrenamiento

La política parte del ACT sin modificar de LeRobot 0.4.4 y reemplaza su ResNet18 por el backbone y el neck preentrenados de `yolo26n.pt` (2,3 M de parámetros, pesos COCO de Ultralytics). La entrada es una imagen RGB de 480 x 640 junto con 14 posiciones articulares; la salida son los siguientes 100 objetivos de posición articular para ambos brazos, es decir, un chunk de acciones. El modelo completo suma 42,6 M de parámetros.

El entrenamiento se realizó sobre el dataset `lerobot/aloha_sim_transfer_cube_human` (50 demostraciones humanas, licencia MIT) durante 80.000 pasos, con batch 8, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000, en 6,7 h sobre `mps`. No se menciona RLHF, DPO ni ajuste por preferencias, algo esperable en una política de imitación. La innovación técnica es exclusivamente el cambio de codificador visual; el resto del pipeline ACT es el estándar.

## Capacidades

- Generación de trayectorias de acción: produce 100 objetivos de posición articular por inferencia para los dos brazos.
- Manipulación bimanual en simulación: tarea de transferencia de un cubo entre brazos en ALOHA simulado.
- Percepción visual monocámara: consume una imagen RGB de 480 x 640 por paso.
- Aprendizaje por imitación a partir de demostraciones humanas (50 episodios).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- Checkpoints intermedios disponibles en `checkpoints/` (pasos 20.000, 40.000 y 60.000) para seguimiento del entrenamiento.

## Casos de uso

- Investigación comparativa de codificadores visuales en aprendizaje por imitación: sirve como punto de referencia para medir si un backbone de detección preentrenado en COCO es competitivo frente a ResNet18 en una tarea de manipulación concreta, con protocolo de evaluación reproducible mediante `./run.sh lerobot-benchmark`.
- Reproducción de experimentos con presupuesto reducido: el entrenamiento de 6,7 h en `mps` permite repetir el experimento en un equipo Apple Silicon sin GPU dedicada, útil para validar variantes del codificador o del conjunto de datos.
- Base para experimentos de transferencia de backbone en robótica: al aislar el cambio de codificador sobre una política ACT estándar, permite estudiar el efecto de distintos backbones (DETR, ViT, EfficientNet) manteniendo el resto del pipeline constante.
- Evaluación de robustez frente a fallos en simulación: la tabla de resultados por checkpoint (52,0 % a 20.000 pasos, 66,0 % a 40.000, 70,0 % a 60.000, 72,0 % a 80.000) sirve para analizar la curva de aprendizaje y los modos de fallo en episodios de transferencia de cubo.
- Docencia y divulgación en robótica: caso práctico de que sustituir un componente en una política de imitación no garantiza mejores resultados, con datos explícitos y comparables.
- Referencia de integración con LeRobot: muestra cómo empaquetar una política ACT modificada y evaluarla con los scripts de benchmark oficiales de LeRobot.

## Benchmarks y rendimiento

Evaluación en 500 episodios de test, mismas posiciones iniciales que la referencia de LeRobot:

| Modelo | Éxito | Intervalo de confianza al 95 % |
|---|---|---|
| Este modelo (ACT + YOLO26n) | 337/500 (67,4 %) | 63 % a 71 % |
| ACT publicado por LeRobot | 415/500 (83,0 %) | 79 % a 86 % |

Progreso durante el entrenamiento (50 episodios de test):

| Pasos de entrenamiento | Éxito | Intervalo de confianza al 95 % |
|---|---|---|
| 20.000 | 26/50 (52,0 %) | 39 % a 65 % |
| 40.000 | 33/50 (66,0 %) | 52 % a 78 % |
| 60.000 | 35/50 (70,0 %) | 56 % a 81 % |
| 80.000 | 36/50 (72,0 %) | 58 % a 83 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 42,6 M de parámetros en precisión completa serían aproximadamente 170 MB de pesos más activaciones de una imagen de 480 x 640 y una ventana de chunk de 100 acciones.
- GPU recomendadas: no disponible; el autor entrenó sobre `mps` (Apple Silicon), lo que indica que la carga es asumible en hardware de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 1–2 GB de VRAM, dado el tamaño del modelo.
- Opciones de despliegue: scripts propios del repositorio `pgeedh/yolo-act` (`./run.sh lerobot-setup`, `./run.sh lerobot-benchmark`), con LeRobot y el simulador de ALOHA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea / datos | Éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ACT + YOLO26n) | 42,6 M (2,3 M en codificador) | ALOHA sim, transferencia de cubo, 50 demos | 67,4 % (337/500) | AGPL-3.0 | Hugging Face, código en GitHub |
| `lerobot/act_aloha_sim_transfer_cube_human` | no disponible en la información | ALOHA sim, transferencia de cubo | 83,0 % (415/500) | no disponible en la información | Hugging Face |
| Otros modelos comparados en el repositorio del autor | no disponible | Mismo escenario | Ver figura de resultados (cinco modelos) | no disponible | Repositorio `pgeedh/yolo-act` |

La comparación con mayor soporte empírico es la anterior: mismo dataset, mismas posiciones iniciales y misma métrica, con una diferencia de 15,6 puntos porcentuales a favor del ACT original.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real.
- Una única tarea y una única semilla de entrenamiento (seed 1000), lo que limita la generalización de las conclusiones.
- Rendimiento notablemente inferior al ACT base publicado por LeRobot (67,4 % frente a 83,0 %), con intervalos de confianza no solapados.
- Los vídeos incluidos muestran los dos primeros episodios de test de cada checkpoint, no una selección de episodios exitosos.
- Licencia AGPL-3.0 heredada de Ultralytics: impone obligaciones copyleft sobre el código derivado y puede ser problemática para uso comercial cerrado.
- El dataset de demostraciones (`lerobot/aloha_sim_transfer_cube_human`) es de licencia MIT, pero el modelo combinado queda bajo AGPL-3.0 por la inclusión de los pesos y el código de Ultralytics.
- Sin información sobre sesgos, idiomas ni alucinación: son categorías no aplicables a una política de control robótico, si bien los fallos de manipulación se manifiestan como episodios no completados.
- Proyecto independiente, sin soporte de los equipos de LeRobot, Ultralytics o del paper ACT; el mantenimiento no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PruthviGeedh/lerobot-act-yolo26n-aloha-transfer
- Código, comparativas y registro completo del experimento: https://github.com/pgeedh/yolo-act
- Modelo ACT de referencia de LeRobot: https://huggingface.co/lerobot/act_aloha_sim_transfer_cube_human
- Dataset de demostraciones: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
- Repositorio de Ultralytics (YOLO, pesos COCO): https://github.com/ultralytics/ultralytics
- Repositorio de ACT (método): https://github.com/tonyzhaozh/act
- Repositorio de LeRobot (datos y simulador): https://github.com/huggingface/lerobot
