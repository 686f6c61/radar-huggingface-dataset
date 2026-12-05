# qualiadev/robotwin-stack-blocks-three-pi05-subtask-h32

## Resumen

El modelo `qualiadev/robotwin-stack-blocks-three-pi05-subtask-h32` es un ajuste fino (fine-tune) del modelo base `lerobot/pi05_base`, un modelo vision-language-action (VLA) de tipo pi0.5 desarrollado originalmente por Physical Intelligence. Lo publica el usuario `qualiadev` como parte de una infraestructura de investigación para evaluar políticas robóticas en el simulador RoboTwin 2.0. No se trata de un modelo de propósito general, sino de un artefacto de evaluación muy especializado: una política jerárquica que primero genera la descripción del subtarea de la etapa experta y después produce acciones en el espacio articular.

El modelo está entrenado exclusivamente sobre 50 demostraciones del escenario `stack_blocks_three` de RoboTwin 2.0, con el embodiment `aloha_agilex` (dos brazos, cámaras de cabeza y dos muñecas), en el ajuste `demo_clean` (escenas no aleatorizadas). El checkpoint final corresponde al paso 9999. Su relevancia es acotada: sirve como referencia reproducible para comparar políticas de investigación dentro del simulador, no para despliegue en robots reales.

La arquitectura subyacente es la de pi0.5, que combina un modelo de lenguaje/visión preentrenado con un cabezal de acciones y un esquema jerárquico de dos niveles (subtarea experta y acciones). El repositorio ocupa 122,8 GB y se distribuye en formato safetensors bajo la librería `openpi`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (vision-language-action jerárquico, base `lerobot/pi05_base`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en inglés en la model card) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (librería `openpi`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y se ajusta con acciones delta en espacio articular para el robot `aloha_agilex`. La variante es jerárquica: primero genera el subtarea de la etapa experta y después las acciones, según describe la model card. El ajuste se realiza sobre el dataset `qualiadev/robotwin2-stack-blocks-three-clean50-subtasks`, compuesto por 50 demostraciones expertas del escenario `stack_blocks_three` en RoboTwin 2.0, con escenas limpias (sin aleatorización) y tres cámaras en el orden `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset, ni si hubo RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del esquema jerárquico de subtarea y acción y del control en espacio articular con acciones delta. El checkpoint publicado es el paso 9999.

## Capacidades

- Generación de acciones de control en espacio articular para el embodiment `aloha_agilex` (dos brazos) en simulación.
- Generación jerárquica: produce primero la descripción del subtarea experta y después la secuencia de acciones.
- Condicionamiento por prompt de lenguaje: acepta únicamente los prompts listados en la model card (18 variantes del escenario de apilado de tres bloques); el servidor rechaza cualquier otro.
- Percepción multimodal mediante tres cámaras (cabeza y dos muñecas) en el orden de slots del modelo.
- Ejecución de la tarea `stack_blocks_three`: apilar bloques rojo, verde y azul de abajo arriba, con instrucciones que varían el brazo utilizado y la posición central.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Evaluación de referencia en RoboTwin 2.0: sirve como política base contra la que comparar otras políticas de investigación en el escenario `stack_blocks_three`, en el ajuste `demo_clean` y con el embodiment `aloha_agilex`.
- Reproducción de experimentos: al fijar el checkpoint del paso 9999 y los prompts exactos, permite reproducir resultados de apilado de tres bloques en simulación.
- Estudio del esquema jerárquico subtarea-acción: útil para analizar cómo la generación intermedia de subtareas afecta a la ejecución de la política en tareas de manipulación multi-brazo.
- Benchmarking de robustez limitada: al estar entrenado solo con escenas limpias, permite medir la caída de rendimiento al evaluar en variantes aleatorizadas del simulador.
- Análisis de condicionamiento por lenguaje: los 18 prompts con distintas formulaciones (brazo izquierdo/derecho, posición central) permiten estudiar la sensibilidad de la política a la redacción de la instrucción.
- Docencia e investigación en VLA: como ejemplo concreto de fine-tune de pi0.5 sobre un dataset pequeño y controlado para experimentos académicos en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 122,8 GB, lo que sugiere pesos de gran tamaño, pero no se detalla la configuración de memoria necesaria.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es `openpi`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que además no son el cauce habitual para políticas VLA robóticas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qualiadev/robotwin-stack-blocks-three-pi05-subtask-h32` | no disponible | no disponible | VLA jerárquico para `stack_blocks_three` en RoboTwin 2.0 | other | Hugging Face (0 descargas) |
| `lerobot/pi05_base` | no disponible | no disponible | VLA base pi0.5 de propósito general | no disponible | Hugging Face |
| Otras políticas para RoboTwin 2.0 | no disponible | no disponible | Manipulación en simulación | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el modelo no ha sido entrenado ni probado en ningún robot real; la model card advierte explícitamente de no desplegarlo en hardware.
- Tarea única: únicamente cubre `stack_blocks_three` con el embodiment `aloha_agilex` y el ajuste `demo_clean`.
- Dataset muy pequeño: 50 demostraciones expertas con escenas no aleatorizadas, lo que limita la generalización.
- Prompts cerrados: el servidor rechaza cualquier prompt que no sea uno de los 18 listados, lo que restringe su uso a esas formulaciones exactas.
- Licencia `other`: no se detallan los términos exactos; es necesario consultar la licencia del modelo base `lerobot/pi05_base` antes de cualquier uso, especialmente comercial.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser una política de control, el riesgo relevante es la ejecución de acciones incorrectas fuera de la distribución de entrenamiento.
- Idiomas: no se especifican; los prompts documentados están en inglés.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robotwin-stack-blocks-three-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/robotwin2-stack-blocks-three-clean50-subtasks
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
