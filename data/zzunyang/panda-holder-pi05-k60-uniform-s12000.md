# zzunyang/panda-holder-pi05-k60-uniform-s12000

## Resumen

panda-holder-pi05-k60-uniform-s12000 es un checkpoint de investigación publicado por el usuario zzunyang en Hugging Face, consistente en adaptadores LoRA entrenados sobre el modelo base pi0.5 LIBERO para una tarea concreta de robótica: recoger y colocar un soporte de batería (Battery Holder Pick and Place) con un brazo Franka Panda. No es un modelo fundacional independiente, sino un ajuste fino de bajo rango (LoRA, rango y alpha 32/32) que debe combinarse con el modelo pi0.5 LIBERO original y el cargador de XenoArm para poder ejecutarse.

El modelo pertenece a la categoría vision-language-action (VLA), es decir, recibe observaciones visuales y de estado del robot y produce comandos motores. El repositorio ocupa únicamente 0,2 GB, coherente con un conjunto de pesos LoRA en lugar de un modelo completo. Se entrenó durante 12.000 pasos con un tamaño de lote de 32 y una pérdida final de 0,00545525, sobre un conjunto de 60 demostraciones (10 originales y 50 generadas con MimicGen) que suman 35.169 fotogramas.

Su relevancia es limitada y estrictamente de investigación: el propio autor lo describe como un checkpoint de desarrollo y no como un "teacher" final, con una tasa de éxito del 38,33% (23 de 60 ensayos) en simulación con Robosuite y MuJoCo. No dispone de licencia declarada ni de datos de idiomas, y su uso en producción no está respaldado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 LIBERO, con adaptadores LoRA (rango/alpha 32/32) |
| Parametros totales | No disponible (el repositorio contiene solo pesos LoRA, 0,2 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin interfaz de lenguaje natural documentada) |
| Licencia | No disponible |
| Formato de pesos | Pesos LoRA para PyTorch (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El checkpoint se construye sobre pi0.5 LIBERO, un modelo de visión-lenguaje-acción, y añade adaptadores LoRA de rango 32 y alpha 32. El entrenamiento se realizó con un tamaño de lote de 32 durante 12.000 pasos, con muestreo uniforme (uniform) y semilla 777, alcanzando una pérdida final de 0,00545525. El conjunto de datos consta de 60 demostraciones y 35.169 fotogramas: 10 demostraciones originales y 50 adicionales generadas mediante MimicGen, una técnica de aumento de datos que sintetiza trayectorias a partir de demostraciones humanas.

La tarea objetivo es Battery Holder Pick and Place con un robot Franka Panda. La observación incluye RGB externo, RGB de muñeca y un estado de 8 dimensiones; la acción es un bloque canónico de 10 x 7, con traslación en metros, rotación en radianes, pinza con valores 0 = abierta y 1 = cerrada, y espacio de acción ee_delta_si. El horizonte de acción es de 10 y la frecuencia de control de 20 Hz. No se documenta el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones motoras para manipulación robótica en el espacio de acción ee_delta_si (bloque de 10 x 7).
- Percepción visual multimodal: consume RGB externo y RGB de muñeca junto con estado proprioceptivo de 8 dimensiones.
- Ejecución de una tarea específica de pick and place (Battery Holder) sobre Franka Panda.
- Control a 20 Hz con horizonte de acción de 10 pasos.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas ni tool calling documentadas.
- No se documenta soporte de agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en manipulación robótica: el checkpoint sirve como punto de partida para experimentos de ajuste fino con LoRA sobre pi0.5 LIBERO en tareas de pick and place, permitiendo comparar configuraciones de rango, semilla y muestreo.
- Aumento de datos con MimicGen: el modelo puede emplearse para validar la calidad de demostraciones sintéticas (50 de las 60) frente a las 10 originales, midiendo su impacto en la tasa de éxito.
- Evaluación en simulación con Robosuite y MuJoCo: útil para reproducir los 60 ensayos de dev20 con semillas de ruido 777, 778 y 779 y analizar la robustez frente a perturbaciones.
- Línea base de referencia (baseline) para XenoArm WP1 Teacher: permite comparar futuros checkpoints contra el 38,33% de éxito registrado en este desarrollo.
- Estudio de adaptación de subconjuntos de bajo rango: al ser pesos LoRA de 0,2 GB, se puede analizar el coste/beneficio de ajustar solo adaptadores frente a un ajuste completo del modelo base.
- Integración en pipelines de investigación reproducibles: el repositorio incluye estadísticas de normalización y un directorio de handoff (experiments/wp1_holder_k60/), lo que facilita reproducir el entrenamiento y la inferencia en otra máquina ajustando las rutas locales de xenoarm_run.json.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Entorno de evaluacion | Robosuite / MuJoCo |
| Ensayos (dev20, repeticiones) | 60 |
| Semillas de ruido | 777, 778, 779 |
| Tasa de exito | 23/60 (38,33%) |
| Horizonte de accion | 10 |
| Frecuencia de control | 20 Hz |
| Perdida final de entrenamiento | 0,00545525 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de pesos LoRA, el requisito real vendrá determinado por el modelo base pi0.5 LIBERO, que no se especifica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; la inferencia requiere el modelo base pi0.5 LIBERO en PyTorch, el cargador LoRA de XenoArm y las estadísticas de normalización incluidas.
- Latencia y throughput: no disponibles; el control se ejecuta a 20 Hz con horizonte de acción de 10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| panda-holder-pi05-k60-uniform-s12000 | No disponible (LoRA, 0,2 GB) | No disponible | 38,33% exito en 60 ensayos (Robosuite/MuJoCo) | No disponible | Hugging Face |
| pi0.5 LIBERO (base) | No disponible | No disponible | No disponible | No disponible | Referenciado como base |
| Alternativas VLA comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con otros modelos VLA.

## Limitaciones y advertencias

- Checkpoint de desarrollo: el autor indica explícitamente que no es un "teacher" final.
- Rendimiento limitado: 38,33% de éxito (23/60) en simulación, insuficiente para uso en producción.
- Compatibilidad con Isaac Sim no establecida.
- Rendimiento en test independiente no establecido.
- El repositorio contiene solo pesos LoRA, no el modelo base pretrained completo; requiere pi0.5 LIBERO, el cargador de XenoArm y las estadísticas de normalización.
- Las rutas locales en xenoarm_run.json pueden necesitar ajuste en otra máquina.
- Licencia no disponible: no se aclaran restricciones de uso comercial.
- Sesgos conocidos y riesgo de alucinación: no documentados; al ser un modelo de acción robótica, el riesgo se traduce en acciones incorrectas en el espacio ee_delta_si.
- Sin datos de idiomas ni de contexto; no apto para tareas de lenguaje natural.
- Cero descargas y cero likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zzunyang/panda-holder-pi05-k60-uniform-s12000
- Código XenoArm: https://github.com/infonet-gist/XenoArm
