# qualiadev/robotwin-stack-bowls-three-pi05-flow-h32

## Resumen

El modelo `qualiadev/robotwin-stack-bowls-three-pi05-flow-h32` es un ajuste fino de pi0.5 (pi05), un modelo vision-language-action (VLA) desarrollado originalmente por Physical Intelligence y distribuido como base por LeRobot. Lo publica el usuario qualiadev como artefacto de investigación para evaluar políticas en el simulador RoboTwin 2.0. No es un modelo de lenguaje general: es un controlador robótico que, dadas tres vistas de cámara (base y dos muñecas) y una instrucción en lenguaje natural, emite acciones en el espacio de articulaciones para un brazo aloha-agilex.

El ajuste se ha realizado sobre 50 demostraciones expertas de la tarea `stack_bowls_three` (apilar tres cuencos) en escenas limpias no aleatorizadas. El checkpoint final corresponde al paso 9999 y emplea acciones delta en espacio de articulaciones. El repositorio ocupa 117,9 GB, lo que incluye pesos en safetensors y material auxiliar (imágenes de ejemplo).

Su relevancia es acotada pero clara: sirve como referencia reproducible para comparar políticas de investigación en RoboTwin y para estudiar el comportamiento de pi0.5 en tareas de manipulación de contacto rico con prompts muy restringidos. No está pensado para despliegue en hardware real ni para uso general fuera del simulador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5 / pi05), transformer multimodal con cabeza de acciones flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (condicionado a un conjunto cerrado de prompts en ingles) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | safetensors (libreria openpi) |
| Espacio de acciones | delta en espacio de articulaciones (joint-space) |
| Embotamiento (embodiment) | aloha_agilex, simulacion |
| Camaras | base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb |
| Checkpoint | paso 9999 |
| Tamano del repo | 117,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA de tipo pi0.5 que combina un codificador visual multi-cámara con un backbone de lenguaje y una cabeza generativa de acciones basada en flow matching. La variante aquí publicada es "flow-only", es decir, se entrena únicamente la cabeza de flujo de acciones sin el componente autoregresivo de alto nivel que pi0.5 puede incorporar en otras configuraciones. Las acciones se emiten como deltas en el espacio de articulaciones del robot aloha-agilex.

El ajuste fino se realizó sobre el dataset `qualiadev/robotwin2-stack-bowls-three-clean50-subtasks`, con 50 demostraciones expertas de la tarea `stack_bowls_three` en el simulador RoboTwin 2.0, en configuración `demo_clean` (escenas no aleatorizadas). Cada frame del dataset va asociado a uno de los 21 prompts listados en la model card; el servidor de inferencia rechaza cualquier prompt que no esté en ese conjunto. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de las 50 demostraciones, ni si hubo RLHF o DPO (en un VLA de este tipo no es el mecanismo habitual).

## Capacidades

- Generación de acciones de control en espacio de articulaciones para un brazo aloha-agilex a partir de tres vistas de cámara y un prompt de texto.
- Condicionamiento por lenguaje natural limitado a un conjunto cerrado de 21 prompts (uno por frame del dataset original); no acepta instrucciones libres.
- Percepción visual multi-cámara: vista base más dos muñecas, en el orden de slots `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`.
- Ejecución de una única tarea de manipulación: apilar tres cuencos (`stack_bowls_three`).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes de lenguaje; la "planificación" está implícita en la política.
- No hay capacidades multilingües declaradas; los prompts están en inglés.
- No hay modo thinking, visión general, audio ni otras modalidades fuera de las cámaras del robot.

## Casos de uso

- Evaluación comparativa de políticas en RoboTwin 2.0: usar este checkpoint como línea base reproducible para la tarea `stack_bowls_three` en `demo_clean`, comparando métricas de éxito con otras políticas de investigación bajo el mismo conjunto de prompts.
- Estudio de ajuste fino con pocos datos: analizar cuánto aprende pi0.5 con solo 50 demostraciones en una tarea de contacto rico, midiendo la brecha entre entrenamiento y generalización dentro del simulador.
- Análisis de sensibilidad a prompts: dado que el servidor rechaza prompts fuera del conjunto, sirve para estudiar cómo varía la política según la formulación exacta de la instrucción (las 21 variantes cubren descripciones distintas del mismo objetivo).
- Depuración de pipelines openpi: validar la integración de servidores de inferencia openpi con clientes RoboTwin, comprobando el contrato de prompts y el formato de observaciones (tres cámaras en orden de slots).
- Investigación en flow matching para control: inspeccionar el comportamiento de una cabeza de acciones flow-only frente a variantes con componente autoregresivo en la misma tarea.
- Reproducibilidad de experimentos: al estar el dataset y el checkpoint publicados, permite replicar el entrenamiento y verificar la curva hasta el paso 9999.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (117,9 GB) incluye material auxiliar y no permite derivar directamente los parámetros del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible; sin conocer el número de parámetros no puede determinarse.
- Opciones de despliegue: servidor de inferencia de la librería `openpi` (el modelo declara `library_name: openpi`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un VLA de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualiadev/robotwin-stack-bowls-three-pi05-flow-h32 | VLA pi0.5 fine-tune | stack_bowls_three (sim) | 50 demos RoboTwin 2.0 | other | Hugging Face |
| lerobot/pi05_base | VLA pi0.5 base | propósito general | no disponible | no disponible | Hugging Face |
| Otras políticas RoboTwin | no disponible | stack_bowls_three | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas en la misma tarea dentro de la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Solo simulación: entrenado y evaluado exclusivamente en RoboTwin 2.0; no debe desplegarse en hardware real.
- Una única tarea: únicamente `stack_bowls_three`; no generaliza a otras manipulaciones.
- Escenas limpias: el dataset es `demo_clean` (sin aleatorización), por lo que el rendimiento en escenas con variaciones probablemente se degrade.
- Conjunto cerrado de prompts: el servidor rechaza cualquier instrucción que no sea una de las 21 listadas; no admite lenguaje libre.
- Pocos datos: 50 demostraciones expertas limitan la robustez y la cobertura de estados.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse al autor antes de cualquier uso más allá de investigación.
- Riesgo de sobreajuste a la configuración de cámaras y al embodiment aloha-agilex concreto.
- Sin datos publicados de benchmarks, parámetros ni requisitos de hardware, lo que dificulta evaluar su idoneidad sin ejecutarlo.
- El repositorio es grande (117,9 GB); conviene verificar el espacio y el ancho de banda antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/qualiadev/robotwin-stack-bowls-three-pi05-flow-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robotwin2-stack-bowls-three-clean50-subtasks
