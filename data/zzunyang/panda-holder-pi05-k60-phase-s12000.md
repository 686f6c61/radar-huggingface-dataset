# zzunyang/panda-holder-pi05-k60-phase-s12000

## Resumen

panda-holder-pi05-k60-phase-s12000 es un checkpoint de investigacion de tipo vision-language-action (VLA) publicado por el usuario zzunyang. Se trata de un adaptador LoRA de rango 32 entrenado sobre el modelo base pi0.5 LIBERO para una tarea concreta de robotica: la recogida y colocacion (pick and place) de un soporte de bateria con un brazo Franka Panda. Forma parte del proyecto XenoArm WP1 Teacher, un esfuerzo de investigacion para entrenar politicas de manipulacion con datos aumentados mediante MimicGen.

El checkpoint se entrena con 60 demostraciones (35 169 fotogramas): 10 originales y 50 generadas por MimicGen, con muestreo phase-aware en proporcion 50:25:25, batch size 32 y 12 000 pasos de entrenamiento con semilla 777. El resultado final de perdida es 0,00569189. El repositorio pesa 0,2 GB y contiene unicamente los pesos LoRA, no el modelo base pretrainado.

Su relevancia es limitada fuera del contexto de investigacion: se trata de un checkpoint de desarrollo, no de un teacher final, con una tasa de exito del 23,33 % (14/60) en evaluacion en simulador Robosuite/MuJoCo. No obstante, documenta una receta reproducible de fine-tuning LoRA sobre pi0.5 para tareas de manipulacion con pocas demostraciones reales y datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 LIBERO con adaptadores LoRA |
| Parametros totales | No disponible (solo se distribuyen pesos LoRA, no el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Pesos LoRA en PyTorch (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (rango 32, alpha 32) sobre el modelo base pi0.5 LIBERO, una arquitectura vision-language-action disenada para convertir observaciones visuales y estado del robot en acciones de control. La observacion incluye RGB externo, RGB de muneca y un vector de estado de 8 dimensiones. La salida es un chunk de acciones canonico de 10 x 7, con traslacion en metros, rotacion en radianes, gripper 0=abierto / 1=cerrado y espacio de accion ee_delta_si.

El entrenamiento usa 60 demostraciones (35 169 fotogramas): 10 originales y 50 generadas con MimicGen. Se aplica muestreo phase-aware con proporcion 50:25:25, batch size 32, 12 000 pasos y semilla 777, alcanzando una perdida final de 0,00569189. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El horizonte de accion es 10 y la frecuencia de control es de 20 Hz.

## Capacidades

- Generacion de acciones de manipulacion robotica en espacio de efector final (ee_delta_si) a partir de observaciones visuales y estado del robot.
- Procesamiento multimodal de vision (RGB externo y RGB de muneca) y estado numerico de 8 dimensiones.
- Control de pinza binario (abierto/cerrado).
- Ejecucion de la tarea especifica de pick and place de un soporte de bateria con Franka Panda.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, multilingue, thinking mode, audio ni vision generativa general.

## Casos de uso

- Investigacion en aprendizaje por imitacion: el checkpoint sirve como referencia reproducible para estudiar el efecto de datos aumentados con MimicGen sobre un adaptador LoRA de pi0.5 en una tarea de pick and place.
- Punto de partida para fine-tuning adicional: al ser un LoRA de rango 32 sobre pi0.5 LIBERO, puede reutilizarse como inicializacion para nuevas tareas de manipulacion con Franka Panda.
- Evaluacion de recetas phase-aware: el muestreo 50:25:25 y la configuracion de entrenamiento documentada permiten comparar estrategias de muestreo en tareas de robotica con pocas demostraciones.
- Banco de pruebas en simulacion: utilizable en Robosuite/MuJoCo para validar pipelines de inferencia VLA (observacion RGB + estado, chunk de 10 acciones a 20 Hz).
- Estudio de robustez al ruido: la evaluacion con semillas de ruido 777, 778 y 779 permite analizar la sensibilidad del adaptador a perturbaciones.
- Referencia para integracion con loaders LoRA de XenoArm: el repositorio incluye estadisticas de normalizacion y un loader especifico, util para validar el flujo de inferencia del proyecto.
- Docencia y formacion: ejemplo practico de fine-tuning LoRA sobre un VLA para tareas de manipulacion con datos reales y sinteticos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entorno de evaluacion | Robosuite / MuJoCo |
| Ensayos (Dev20, repetidos) | 60 |
| Semillas de ruido | 777, 778, 779 |
| Tasa de exito | 14/60 (23,33 %) |
| Horizonte de accion | 10 |
| Frecuencia de control | 20 Hz |
| Perdida final de entrenamiento | 0,00569189 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo solo contiene pesos LoRA (0,2 GB); la VRAM real depende del modelo base pi0.5 LIBERO, cuyo tamano no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia en PyTorch con el modelo base pi0.5 LIBERO y el loader LoRA de XenoArm; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de robotica).
- Latencia y throughput: no disponibles; la frecuencia de control de la evaluacion es de 20 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| panda-holder-pi05-k60-phase-s12000 | No disponible (solo LoRA) | No disponible | 23,33 % exito (14/60) en tarea pick and place | No disponible | Hugging Face (repo 0,2 GB) |
| pi0.5 LIBERO (base) | No disponible | No disponible | No disponible | No disponible | Modelo base referenciado por el autor |
| Alternativas VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de desarrollo, no un teacher final; el propio autor lo advierte.
- Tasa de exito baja en evaluacion: 23,33 % (14/60), insuficiente para uso en produccion.
- No se ha establecido la compatibilidad con Isaac Sim ni el rendimiento en pruebas independientes.
- El repositorio contiene unicamente pesos LoRA; requiere el modelo base pi0.5 LIBERO y el loader de XenoArm, ademas de las estadisticas de normalizacion incluidas.
- Las rutas locales en xenoarm_run.json pueden requerir ajuste en otra maquina.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponibles; el modelo no es de texto general.
- Especifico de una unica tarea (Battery Holder Pick and Place) y un unico robot (Franka Panda); no se documenta generalizacion a otras tareas.

## Enlaces

- Hugging Face: https://huggingface.co/zzunyang/panda-holder-pi05-k60-phase-s12000
- Repositorio de codigo XenoArm: https://github.com/infonet-gist/XenoArm
- Directorio de handoff: experiments/wp1_holder_k60/ (dentro del repo XenoArm)
