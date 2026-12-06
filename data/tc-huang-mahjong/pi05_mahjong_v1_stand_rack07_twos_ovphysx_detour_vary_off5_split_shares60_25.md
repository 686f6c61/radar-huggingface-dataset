# tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares60_25

## Resumen

`pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares60_25` es un ajuste fino del modelo de robotica `lerobot/pi05_base` (familia pi0.5, construida sobre PaliGemma) realizado por el usuario `tc-huang-mahjong`. El modelo esta especializado en una tarea concreta de manipulacion de fichas de mahjong en un entorno simulado con Isaac Lab, y se entrena sobre el dataset `mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5`. No es un modelo de lenguaje general: es una politica visuomotora (vision-language-action) para un brazo robotico SO-101 en simulacion.

El modelo parte de la base pi0.5 de LeRobot, una politica VLA que combina un codificador visual PaliGemma con un decodificador de acciones, y se ha reentrenado con LeRobot v0.7.0 durante 5.750 pasos con batch de 12, precision mixta bf16 y pesos en float32. El nombre codifica la configuracion experimental: rack07, variante de detour, offsets variados, y un split de camaras con proporciones 60/25 (dos vistas superpuestas de 224x224).

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye el commit de codigo y los argumentos exactos de entrenamiento) para estudiar el ajuste fino de politicas VLA en tareas de manipulacion de fichas. No esta pensado para uso general ni para produccion fuera del entorno simulado para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5) sobre PaliGemma; politica de robotica |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en float32 con autocast bf16 durante entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, no de lenguaje) |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (formato LeRobot; no se especifica en la model card) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/pi05_base`, una politica pi0.5 que hereda de PaliGemma: un codificador visual y un modelo de lenguaje Gemma adaptados para producir acciones motoras a partir de observaciones visuales. El preprocesador no recorta las camaras; en su lugar, la observacion `observation.images.front_cam` se presenta como dos vistas superpuestas, `front_cam` y `front_cam_right`, cada una de 224x224 y con recortes cuadrados (segun `src/models/split_camera.py`).

El entrenamiento se realizo con LeRobot v0.7.0 sobre el dataset `mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5`, con 5.750 pasos, batch de 12, 8 workers, `freeze_vision_encoder=false`, `gradient_checkpointing=false`, `compile_model=true` y `scheduler_decay_steps=5750`. Los pesos y el estado del optimizador estan en float32 con autocast bf16. El repositorio `main` contiene el ultimo checkpoint y las ramas `step-<step>` guardan cada checkpoint intermedio (cada 1.500 pasos). El codigo de entrenamiento esta fijado al commit `3095825ea9328202658be8be55ee060ff113d2c3` del repositorio `tc-huang/mahjong-lab`.

## Capacidades

- Control visuomotor de un brazo robotico SO-101 en simulacion Isaac Lab para manipular fichas de mahjong.
- Percepcion visual mediante dos vistas de camara superpuestas (`front_cam` y `front_cam_right`) de 224x224.
- Ejecucion de una politica de accion condicionada por observaciones visuales, especializada en la tarea del dataset de entrenamiento (rack07, variante detour, offsets variados).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues; es un modelo de robotica, no un LLM de proposito general.
- No se documenta modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion en politicas VLA: servir como punto de partida reproducible para estudiar el efecto del ajuste fino de pi0.5 sobre tareas de manipulacion de fichas, gracias a los argumentos de entrenamiento y el commit de codigo publicados.
- Reproduccion de experimentos: el repositorio incluye la configuracion exacta (`lerobot-train` con `policy.type=pi05`, `pretrained_path`, `batch_size`, `steps`), lo que permite replicar o variar el entrenamiento en Isaac Lab.
- Evaluacion de preprocesado de camaras: el split 60/25 de `front_cam` en dos vistas superpuestas permite comparar estrategias de representacion visual en politicas de robotica.
- Benchmark interno de manipulacion: comparar checkpoints intermedios (ramas `step-<step>`) para analizar la evolucion del aprendizaje a lo largo de los 5.750 pasos.
- Simulacion de tareas de clasificacion y colocacion de fichas: el modelo esta entrenado para la tarea concreta del dataset (rack07, detour), util para validar pipelines de simulacion a real en laboratorio.
- Docencia y divulgacion: ejemplo didactico de como se ajusta una politica pi0.5 con LeRobot sobre un dataset propio y se publica en Hugging Face con trazabilidad completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parametros totales ni cuantizaciones).
- GPU recomendadas: no disponible; el entrenamiento uso `accelerator.mixed_precision=bf16`, `optimizer.fused=true` y `compile_model=true`, lo que sugiere GPU con soporte bf16 (familia Ampere o superior), pero no se detalla el modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (libreria indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares60_25 | no disponible | no disponible | Politica VLA para mahjong en simulacion | Gemma | Hugging Face (0 descargas) |
| lerobot/pi05_base | no disponible | no disponible | Politica VLA base (PaliGemma) | Gemma | Hugging Face |
| Otros ajustes de pi0.5 en LeRobot | no disponible | no disponible | Politicas VLA especializadas | Gemma | Hugging Face |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- Es un modelo de robotica especializado en una unica tarea simulada; no es un modelo de lenguaje y no debe usarse para generacion de texto ni tareas generales.
- El dominio esta restringido a la tarea del dataset `mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5` (rack07, variante detour, offsets variados); el rendimiento fuera de ese entorno no esta documentado.
- Entrenado en simulacion Isaac Lab; la transferencia a un robot fisico SO-101 no esta validada en la informacion disponible.
- Licencia Gemma: sujeto a los Gemma Terms of Use y la Gemma Prohibited Use Policy; los pesos son modificados respecto al modelo base por ajuste fino. Revisar restricciones para uso comercial.
- Las imagenes de fichas de mahjong del dataset derivan de `Mahjong_eg_TW.jpg` de Cangjie6 (CC BY-SA 4.0); no se implica endorsement del autor original.
- Riesgo de alucinacion y sesgos: no evaluado ni documentado; al ser una politica de accion, el riesgo se manifiesta como comportamientos erroneos en el robot, no como texto inventado.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de validacion por terceros.
- No se documentan limitaciones de contexto ni de idioma porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares60_25
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/tc-huang-mahjong/mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5
- Codigo de entrenamiento (commit): https://github.com/tc-huang/mahjong-lab/tree/3095825ea9328202658be8be55ee060ff113d2c3
- Imagen de fichas de mahjong (CC BY-SA 4.0): https://commons.wikimedia.org/wiki/File:Mahjong_eg_TW.jpg
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
