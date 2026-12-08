# robotliu/vibe-repose-uolm-checkpoints

## Resumen

ViBe Repose y UOLM son dos snapshots de pesos de política entrenados con aprendizaje por refuerzo (PPO en FP32) sobre el framework ViBe, orientados a control de robótica humanoide. El autor del repositorio (robotliu) publica los checkpoints resultantes de ejecutar las tareas oficiales de ViBe en AutoDL con 4.096 entornos paralelos, no un modelo de lenguaje. Los pesos se cargan en las tareas ViBe correspondientes mediante el comando `play --agent trained --checkpoint-file`.

El primer checkpoint, `Vibe-Repose-BigCubeFloor-ImgFeat-Ext`, resuelve una tarea de manipulación/reposicionamiento de un cubo grande sobre el suelo; el segundo, `Vibe-Uolm-ImgFeat-Ext`, aborda una tarea de colocación con requisitos simultáneos de posición y orientación sobre distintos objetos. Ambos están pensados para el robot humanoide Unitree G1 y se evalúan con MuJoCo Warp usando las configuraciones de reproducción oficiales y las trayectorias de referencia del propio framework.

La relevancia es acotada: se trata de artefactos de entrenamiento reproducibles para investigación en RL robótico, con 0 descargas y 0 likes en el momento de la consulta, y un tamaño de repositorio de 0,1 GB. No hay información sobre arquitectura de red, número de parámetros ni contexto, por lo que las filas correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL para control robótico; framework ViBe) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license_name: nvidia-open-model-license) |
| Formato de pesos | checkpoints PyTorch `.pt` (`repose/model_14000.pt`, `uolm/model_8000.pt`) más `SHA256SUMS` |

## Arquitectura y entrenamiento

No se detalla la arquitectura de red en la información disponible. Lo que sí se especifica es el procedimiento de entrenamiento: PPO en precisión FP32 sobre 4.096 entornos paralelos, ejecutado en AutoDL a partir de las entradas de tarea oficiales de ViBe. Se indican los commits del código fuente de entrenamiento asociados a cada checkpoint (`917351b318a57e076ffe8a09850a5c97ed454f8f` para Repose y `132c63eb023a81790b5af92aa1e44b90912be09c` para UOLM), lo que permite reproducir el pipeline.

La evaluación se realizó con MuJoCo Warp y las configuraciones de reproducción oficiales, arrancando desde la primera trama de la trayectoria de referencia, con inferencia determinista y desactivando las fuerzas auxiliares de entrenamiento. Para UOLM se probó una trayectoria de referencia oficial por cada tipo de objeto. Los pesos incorporan la base SONIC, sujeta a la NVIDIA Open Model License.

## Capacidades

- Control de política para el robot humanoide Unitree G1 en tareas de manipulación definidas por ViBe.
- Tarea Repose: reposicionamiento de un cubo grande sobre el suelo con criterio de orientación (cara de color especificada hacia arriba).
- Tarea UOLM: colocación de objetos cumpliendo simultáneamente objetivos de posición y de orientación.
- Inferencia determinista reproducible desde trayectorias de referencia oficiales.
- Carga directa en el runner de ViBe mediante `play --agent trained --checkpoint-file <ruta>`.
- Verificación de integridad de pesos mediante `SHA256SUMS`.
- Soporte de tool calling, agentes, multilingüismo, visión o audio: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Reproducción de resultados de RL robótico: cargar `repose/model_14000.pt` en la tarea `Vibe-Repose-BigCubeFloor-ImgFeat-Ext` con el commit de código indicado para replicar la tasa de éxito reportada de 59/78 episodios con la cara de color correcta hacia arriba.
- Evaluación comparativa de políticas: usar ambos checkpoints como línea base frente a nuevas políticas entrenadas en las mismas tareas ViBe, manteniendo las condiciones de evaluación (MuJoCo Warp, inferencia determinista, sin fuerzas auxiliares).
- Estudio de colocación con restricciones de pose: emplear `uolm/model_8000.pt` para analizar el cumplimiento simultáneo de posición y orientación (3/6 episodios correctos) y caracterizar los modos de fallo.
- Depuración de pipelines de entrenamiento PPO a gran escala: los commits de código y los snapshots a 14.000 y 8.000 iteraciones sirven para validar que una réplica del entrenamiento con 4.096 entornos converge de forma comparable.
- Integración en simulación MuJoCo Warp para pruebas de robustez: ejecutar los checkpoints bajo variaciones de la configuración de reproducción oficial para medir sensibilidad al punto de arranque de la trayectoria.
- Verificación de cadena de custodia de artefactos: usar `SHA256SUMS` en pipelines de CI para garantizar que los pesos cargados en experimentos son exactamente los publicados.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados son las tasas de éxito en la reproducción local con MuJoCo Warp:

| Tarea | Checkpoint | Episodios correctos | Criterio |
|---|---|---|---|
| Vibe-Repose-BigCubeFloor-ImgFeat-Ext | `repose/model_14000.pt` | 59/78 | Episodio completado y cara de color especificada hacia arriba |
| Vibe-Uolm-ImgFeat-Ext | `uolm/model_8000.pt` | 3/6 | Episodio completado con posición y orientación simultáneamente correctas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,1 GB, pero no se especifica el tamaño de los pesos ni de la red).
- GPU recomendadas: no disponibles; el entrenamiento se ejecutó en AutoDL con 4.096 entornos en FP32, lo que implica un requisito de cómputo elevado no cuantificado en la información.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runner de ViBe (`play --agent trained --checkpoint-file <ruta>`) sobre MuJoCo Warp; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de RL para Unitree G1 ni métricas comparables que permitan establecer una comparación con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los checkpoints están ligados a commits concretos del código de ViBe; cargarlos con versiones distintas del framework puede invalidar la reproducibilidad.
- Las tasas de éxito reportadas son bajas en UOLM (3/6) y parciales en Repose (59/78), por lo que no deben interpretarse como políticas listas para producción.
- La evaluación se hizo en simulación (MuJoCo Warp) con inferencia determinista y sin fuerzas auxiliares; el comportamiento en hardware real del Unitree G1 no está documentado.
- No hay información sobre sesgos, alucinación o cobertura idiomática porque no es un modelo de lenguaje; esas categorías no aplican.
- La licencia es la NVIDIA Open Model License, no una licencia de código abierto estándar; deben revisarse sus términos antes de cualquier uso comercial. Los pesos incorporan la base SONIC sujeta a dicha licencia.
- El repositorio no incluye documentación sobre la arquitectura de la red, el dataset de entrenamiento ni los hiperparámetros de PPO, lo que limita la reutilización fuera del pipeline oficial.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/robotliu/vibe-repose-uolm-checkpoints
- Licencia (referenciada en el repo): LICENSE (NVIDIA Open Model License)
- Commits de código de entrenamiento citados: `917351b318a57e076ffe8a09850a5c97ed454f8f` (Repose) y `132c63eb023a81790b5af92aa1e44b90912be09c` (UOLM)
- Framework ViBe: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
