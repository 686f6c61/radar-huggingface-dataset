# tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_from25k

## Resumen

pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_from25k es un modelo de politica robotica (vision-language-action, VLA) obtenido por ajuste fino de pi0.5 sobre el conjunto de datos de simulacion de mahjong `mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5`. Lo desarrolla el usuario tc-huang-mahjong dentro de su proyecto mahjong-lab, y esta pensado para controlar un brazo robotico SO-101 en tareas de manipulacion de fichas de mahjong en entornos simulados con Isaac Lab. El modelo parte de un checkpoint intermedio del mismo autor (`..._split_shares40_30`, revision `step-025000`) y se entrena con LeRobot v0.7.0 durante 15000 pasos.

La relevancia de esta ficha es acotada: se trata de un experimento de investigacion reproducible, no de un modelo de proposito general. Su interes esta en documentar el flujo completo de ajuste fino de pi0.5 con LeRobot sobre datos de simulacion, incluyendo la configuracion exacta de entrenamiento (precision bf16 con autocast, pesos y estado del optimizador en float32, batch de 12, learning rate 1e-5 con decaimiento a 2.5e-6).

Arquitectura, numero de parametros y longitud de contexto no se detallan en la informacion disponible; el modelo hereda la arquitectura pi0.5 (basada en PaliGemma) del checkpoint base, pero no se aportan cifras concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action sobre PaliGemma), inferida del tipo de politica `pi05` de LeRobot |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | no disponible (checkpoints de LeRobot; pesos en float32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de pi0.5, una politica VLA que combina un codificador visual y un modelo de lenguaje para producir acciones roboticas. El preprocesador divide la imagen `observation.images.front_cam` en dos vistas solapadas de 224 x 224 (`front_cam` y `front_cam_right`), sin recorte de camaras. El entrenamiento se realizo con LeRobot v0.7.0 sobre el dataset de simulacion indicado, con `freeze_vision_encoder=false`, `compile_model=true` (modo default), gradient checkpointing desactivado y mixed precision bf16 con autocast; los pesos y el estado del optimizador se mantienen en float32.

La configuracion de entrenamiento incluye batch de 12, 15000 pasos, learning rate inicial 1e-5, warmup de 1000 pasos y decaimiento hasta 2.5e-6 en 15000 pasos, semilla 1000, split de evaluacion del 10 % y hasta 1024 muestras de evaluacion cada 1000 pasos. El modelo base es el checkpoint `step-025000` de `pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_30`. No se documentan el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Control robotico de manipulacion de fichas de mahjong en simulacion (brazo SO-101).
- Percepcion visual a partir de dos vistas de camara solapadas de 224 x 224.
- Generacion de acciones motoras condicionadas por observacion visual (politica VLA).
- Ejecucion en entornos simulados con Isaac Lab.
- Integracion con el ecosistema LeRobot (entrenamiento, evaluacion y despliegue).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingue, thinking mode, vision general ni audio.

## Casos de uso

- Investigacion en manipulacion robotica simulada: sirve como punto de partida reproducible para estudiar el ajuste fino de pi0.5 sobre tareas de mahjong con LeRobot, gracias a la configuracion de entrenamiento documentada.
- Benchmark de politicas VLA en simulacion: permite comparar el efecto de distintos checkpoints base (`..._split_shares40_30`) y configuraciones de entrenamiento sobre la misma tarea.
- Generacion de datos sinteticos de demostracion: el modelo puede ejecutar la tarea en Isaac Lab para producir trayectorias adicionales que alimenten nuevos ciclos de entrenamiento.
- Estudio de robustez ante variaciones visuales: las dos vistas solapadas y las variaciones del dataset (`vary_off5`, `detour`) permiten analizar como afectan los cambios de punto de vista a la politica.
- Reproduccion de experimentos: la semilla fija, el commit de codigo y los argumentos exactos de `lerobot-train` permiten replicar el entrenamiento en otros entornos.
- Transferencia a robot real (exploratoria): como politica entrenada en simulacion sobre SO-101, puede servir de base para estudiar el gap sim-a-real en tareas de manipulacion fina, aunque no hay evidencia publicada de ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican parametros ni cuantizaciones).
- GPU recomendadas: no disponible; el entrenamiento uso mixed precision bf16 y `compile_model=true`, lo que sugiere GPUs con soporte bf16 (por ejemplo, familia Ampere o superior), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pi05_mahjong_v1_..._from25k (este modelo) | no disponible | no disponible | gemma | Hugging Face, 0 descargas |
| pi05_mahjong_v1_..._split_shares40_30 (modelo base) | no disponible | no disponible | gemma | Hugging Face |
| pi0.5 base (referencia upstream) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: 0 descargas y 0 likes en Hugging Face; no hay evidencia de validacion externa.
- Entrenado exclusivamente en simulacion (Isaac Lab); el rendimiento en robot real no esta documentado.
- Tarea muy especifica (manipulacion de fichas de mahjong con SO-101); no es un modelo de proposito general.
- Licencia Gemma: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; revisar restricciones de uso comercial antes de cualquier despliegue.
- Los pesos derivan de un modelo base ajustado; el autor indica que estan modificados respecto al original por el ajuste fino.
- Las imagenes de entrenamiento usan fichas adaptadas de una obra CC BY-SA 4.0 (Cangjie6, Wikimedia Commons), lo que puede imponer obligaciones de atribucion sobre los datos derivados.
- Riesgo de sobreajuste al dataset y a la configuracion de camaras concreta (dos vistas solapadas, sin recorte).
- No se documentan sesgos, tasas de alucinacion ni cobertura idiomatica; no aplica un analisis de sesgo de texto convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_from25k
- Modelo base: https://huggingface.co/tc-huang-mahjong/pi05_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_shares40_30
- Codigo de entrenamiento (commit): https://github.com/tc-huang/mahjong-lab/tree/e7766d26b1af0f2fb99e8f0ebac47fbe36dbcaa7
- Dataset: https://huggingface.co/datasets/tc-huang-mahjong/mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Imagen de fichas de mahjong (Cangjie6, CC BY-SA 4.0): https://commons.wikimedia.org/wiki/File:Mahjong_eg_TW.jpg
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
