# tc-huang-mahjong/pi05_mahjong_v1_reach07_twos_ovphysx_perturb_off5_split_full

## Resumen

pi05_mahjong_v1_reach07_twos_ovphysx_perturb_off5_split_full es un ajuste fino (fine-tuning) del modelo de robotica pi0.5 de Physical Intelligence, partiendo de lerobot/pi05_base y entrenado con la libreria LeRobot de Hugging Face. Lo desarrolla el usuario tc-huang-mahjong dentro de un laboratorio personal (mahjong-lab) y esta especializado en una tarea concreta de manipulacion robotica en simulacion: alcanzar y manipular fichas de mahjon con un brazo SO-101 dentro de un entorno Isaac Lab.

El modelo no es un LLM de proposito general, sino una politica vision-lenguaje-accion (VLA) que recibe observaciones visuales de dos camaras frontales superpuestas (front_cam y front_cam_right, 224x224 cada una) y produce acciones motoras. Con 4.143.404.816 parametros y un repositorio de 49,8 GB (que incluye pesos y estado del optimizador en float32), esta pensado para reproducir y depurar un pipeline de entrenamiento, no para desplegarse en produccion general.

Su relevancia es acotada pero util: sirve como ejemplo verificable de como se ajusta pi0.5 sobre un dataset LeRobot propio, con hiperparametros documentados (30.000 pasos, batch de 12, bf16 con autocast, vision encoder sin congelar) y checkpoints por paso en ramas step-<step>. Es material de referencia para investigadores que quieran replicar el flujo de entrenamiento de politicas VLA en simulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (hereda el backbone PaliGemma de Gemma) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de lerobot/pi05_base, una politica VLA de tipo pi0.5 construida sobre PaliGemma, que combina un codificador visual, un modelo de lenguaje Gemma y un cabezal de acciones. El fine-tuning se realizo con LeRobot en el commit principal 38b975c5 y codigo de entrenamiento en el commit 87e4c19ab53b60dad53167d54c880caa9de2cfe6 del repositorio mahjong-lab. Los pesos y el estado del optimizador se guardan en float32 con autocast bf16, y el vision encoder no se congela durante el ajuste (freeze_vision_encoder=false).

El entrenamiento uso el dataset tc-huang-mahjong/mahjong_v1_reach07_twos_ovphysx_perturb_off5 con 30.000 pasos, batch de 12, 8 workers, gradient checkpointing desactivado, optimizador fusionado y un scheduler con decay a 30.000 pasos. El preprocesador no recorta las camaras y presenta observation.images.front_cam como dos vistas solapadas de 224x224 (front_cam y front_cam_right) mediante src/models/split_camera.py. La rama main contiene el ultimo checkpoint y las ramas step-<step> cada guardado intermedio. No se documentan numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de acciones motoras para un brazo robotico SO-101 a partir de observaciones visuales de dos camaras frontales.
- Percepcion visual de fichas de mahjon en un entorno simulado Isaac Lab, con caras de fichas adaptadas de una imagen de Wikimedia (CC BY-SA 4.0).
- Manipulacion de alcanzar y agarrar (reach y twos) en escenarios con perturbacion fisica (perturb_off5) y fisica override (ovphysx).
- Ejecucion de politicas condicionadas por instrucciones en lenguaje natural, heredadas de la arquitectura pi0.5.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingues.
- No se documenta modo de razonamiento explicito (thinking mode) ni capacidades de audio.

## Casos de uso

- Replicacion de experimentos de VLA: sirve como checkpoint de referencia para reproducir el pipeline de entrenamiento descrito en la model card, comparando resultados con los checkpoints intermedios de las ramas step-<step>.
- Depuracion de preprocesado de camaras: el uso de dos vistas solapadas de 224x224 permite estudiar como afecta el split de camara (split_camera.py) al aprendizaje de la politica.
- Evaluacion de robustez ante perturbaciones: el sufijo perturb_off5 indica entrenamiento con perturbacion fisica desactivada en ciertos episodios, util para analizar transferencia sim-a-sim.
- Investigacion en simulacion robotica: integracion en entornos Isaac Lab para probar politicas de manipulacion de objetos pequenos (fichas de mahjon) con el brazo SO-101.
- Estudio de ajuste fino con vision encoder descongelado: permite comparar el impacto de freeze_vision_encoder=false frente a configuraciones congeladas en tareas de percepcion fina.
- Base para nuevos fine-tunings: al estar publicado en LeRobot y safetensors, puede reutilizarse como punto de partida para otras tareas de manipulacion con el mismo robot y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4.143 millones de parametros en float32, los pesos solos ocupan aproximadamente 16,6 GB, por lo que se requiere una GPU con al menos 20-24 GB para inferencia sin cuantizar.
- GPU recomendadas: no disponible; por tamano, encajaria en A100 40 GB, H100 o RTX 4090 (24 GB) para inferencia en precision reducida.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) con bf16, aunque no esta confirmado por el autor.
- Opciones de despliegue: LeRobot (libreria nativa); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que es una politica robotica y no un LLM de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_mahjong_v1_reach07_twos_ovphysx_perturb_off5_split_full | 4.143.404.816 | no disponible | VLA mahjon en simulacion | gemma | Hugging Face, 22 descargas |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA general base | gemma | Hugging Face |
| Otros fine-tunings de pi0.5 en LeRobot | no disponible | no disponible | VLA especificos | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado solo para la tarea de mahjon con SO-101 en Isaac Lab; no generaliza a otras tareas ni robots sin nuevo fine-tuning.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, que imponen restricciones adicionales.
- Pesos en float32: el repositorio de 49,8 GB incluye estado del optimizador, lo que dificulta su despliegue en entornos con almacenamiento limitado.
- Sin datos de benchmarks ni evaluacion cuantitativa publicada: no se puede afirmar su rendimiento real en tareas fuera del dataset de entrenamiento.
- Idiomas no documentados: al ser una politica VLA, la componente de lenguaje hereda el comportamiento de pi05_base, pero no se especifica cobertura linguistica.
- Riesgo de sobreajuste al dataset concreto (reach07, twos, perturb_off5): los resultados pueden no transferirse a variaciones del entorno.
- Las caras de las fichas de mahjon derivan de una imagen CC BY-SA 4.0; el autor declara que no implica endorsement del autor original.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado como sustituto de un LLM de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc-huang-mahjong/pi05_mahjong_v1_reach07_twos_ovphysx_perturb_off5_split_full
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/tc-huang-mahjong/mahjong_v1_reach07_twos_ovphysx_perturb_off5
- Codigo de entrenamiento (commit): https://github.com/tc-huang/mahjong-lab/tree/87e4c19ab53b60dad53167d54c880caa9de2cfe6
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Imagen de fichas de mahjon (CC BY-SA 4.0): https://commons.wikimedia.org/wiki/File:Mahjong_eg_TW.jpg
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
