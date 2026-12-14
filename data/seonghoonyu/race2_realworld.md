# SeonghoonYu/Race2_realworld

## Resumen

RACE2_realworld es una colección de fine-tunes del modelo visión-lenguaje-acción (VLA) pi0.5, publicada por SeonghoonYu, orientada al control de un brazo robótico AgileX Piper de 6 grados de libertad con pinza. El repositorio contiene un conjunto de checkpoints por tarea (task1 a task4) más un modelo multitarea entrenado sobre las tareas 1-3, y en cada carpeta se ofrecen tres variantes: dos configuraciones base de pi0.5 (horizonte 10 y horizonte 40) y una variante con el mecanismo RACE2, que añade una cabeza de temporización para detectar transiciones en la secuencia de acciones.

El modelo parte de pi0.5 (`pi05_base`, port a PyTorch) y se entrena mediante un fork de openpi sobre datos teleoperados reales a 30 fps, con dos cámaras (vista fija en tercera persona y cámara de muñeca) y estado articular de 7 dimensiones. La innovación principal, RACE2, predice para cada slot de acción su proximidad a un punto de cambio detectado con PELT y usa esa señal para modular localmente el experto de acciones mediante adaRMS inicializado a cero.

Es relevante para investigadores en robótica de manipulación que quieran reproducir o comparar políticas VLA con flow matching sobre hardware asequible (un solo RTX A6000 por ejecución), y para quienes estén interesados en el modelado explícito de transiciones en políticas de imitación. El repositorio es de gran tamaño (865,4 GB) porque incluye tanto los pesos como las demostraciones crudas en formato LeRobot v3.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (VLM + experto de acciones con flow matching); variante RACE2 añade cabeza de temporización y modulación adaRMS |
| Parámetros totales | no disponible (pesos bf16 de 7,2 GB en variantes plain y 9,0 GB en RACE2) |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenables | 28,3M (LoRA r=16 en LM + SigLIP) + 427,9M (experto de acciones) + 2,2M (proyecciones); +117,2M en RACE2 |
| Longitud de contexto | no disponible (horizonte de acción de 10 o 40 pasos según variante) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con config.json y metadata.pt por checkpoint) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de pi0.5, una arquitectura VLA que combina un modelo visión-lenguaje con un experto de acciones entrenado por flow matching. Las observaciones consisten en dos imágenes de 224x224 (cámara de muñeca `cam0` y vista fija en tercera persona `cam1`) más un estado de 7 dimensiones (6 articulaciones en radianes y pinza con 0 = cerrada, 1 = abierta). Las acciones son objetivos articulares absolutos del brazo líder; durante el entrenamiento las 6 articulaciones se normalizan como deltas respecto al primer estado del chunk, mientras que la pinza permanece absoluta, y en inferencia se reconvierten a objetivos absolutos.

El entrenamiento usa LoRA r=16 sobre el LM y SigLIP, con el experto de acciones y las proyecciones entrenados de forma completa. Cada ejecución parte de `pi05_base`, dura 20.000 pasos con batch global 32, AdamW (0,9/0,95, weight decay 1e-10, clip 1,0), 1.000 pasos de warmup y decaimiento coseno de 2,5e-5 a 2,5e-6, en bf16 y sin EMA. La variante RACE2 añade una cabeza de temporización que predice, para cada slot de acción, su cercanía a una transición; las transiciones se obtienen con PELT (coste RBF, penalización 4, tamaño mínimo 5) sobre la secuencia de deltas articulares por frame y pinza, convertidas en un objetivo gaussiano (sigma 1, soporte 3 frames). La misma señal modula localmente el experto de acciones mediante adaRMS inicializado a cero (b = 0 recupera la política sin modular), con una pérdida total de `fm + 0,1 * base_fm + 0,05 * BCE`.

Los datos son demostraciones teleoperadas a 30 fps en formato LeRobot v3.0: 30 episodios por tarea en task1-task3 y 41 episodios en task4 (procedentes de la carpeta `task5`, con 43 episodios fusionados y 20 sesiones originales). El modelo multitarea agrega 90 episodios y 24.576 frames de las tareas 1-3. No hay split de validación: cada ejecución usa todos sus episodios.

## Capacidades

- Generación de acciones robóticas de manipulación: predice secuencias de objetivos articulares absolutos para un brazo AgileX Piper de 6 grados de libertad con pinza.
- Condicionamiento por instrucción en lenguaje natural: cada tarea se invoca con un prompt específico (por ejemplo, "pick up the gray bowl next to the plate and place it on the plate").
- Percepción multimodal: procesa simultáneamente una vista fija en tercera persona y una cámara de muñeca, ambas a 224x224.
- Control por imitación con flow matching: genera chunks de acciones de horizonte 10 o 40 pasos.
- Detección de transiciones (solo variante RACE2): la cabeza de temporización identifica puntos de cambio en la secuencia de acciones y modula la política en consecuencia.
- Multitarea: el checkpoint `multitask` maneja las tareas 1-3 conservando la instrucción propia de cada episodio.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Manipulación pick-and-place en laboratorio: recoger un cuenco gris de distintas ubicaciones (junto a un plato, sobre un armario de plástico, sobre una caja de regalo) y depositarlo en un plato, usando el checkpoint de la tarea correspondiente y el prompt adecuado.
- Apertura de cajones: la tarea 4 (abrir el cajón superior del armario) con 41 episodios y 19.082 frames sirve como base para políticas de manipulación articulada con contacto.
- Evaluación comparativa de políticas VLA: los tres checkpoints por tarea (plain_h10, plain_h40, race2_h40) permiten medir el efecto del horizonte de acción y del módulo RACE2 sobre el mismo conjunto de datos y hardware.
- Investigación en modelado de transiciones: la señal PELT y la cabeza de temporización de RACE2 son un punto de partida para estudiar cómo el modelado explícito de cambios de fase afecta a la estabilidad de la política en robótica.
- Entrenamiento multitarea con instrucciones: el checkpoint `multitask` permite evaluar si una sola política puede discriminar entre instrucciones que comparten objetos pero difieren en la ubicación inicial.
- Reproducción de pipelines openpi: los scripts del fork (`scripts/real_world/`, `scripts/real_world_race2/`) y los datasets crudos permiten reentrenar o extender el modelo con nuevas tareas sobre el mismo brazo.
- Despliegue en un solo GPU: al entrenarse con una RTX A6000 por ejecución, el flujo completo es replicable en infraestructura de laboratorio modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas de entrenamiento en el paso 19.900 (media de los últimos 100 pasos):

| Carpeta | plain_h10 loss | plain_h40 loss | race2_h40 fm / base_fm / BCE / peak±1 / pres |
|---|---|---|---|
| task1 | 0,0033 | 0,0065 | 0,0042 / 0,0049 / 0,141 / 0,56 / 0,84 |
| task2 | 0,0029 | 0,0054 | 0,0037 / 0,0035 / 0,118 / 0,60 / 0,89 |
| task3 | 0,0028 | 0,0052 | 0,0036 / 0,0035 / 0,120 / 0,62 / 0,90 |
| task4 | 0,0052 | 0,0074 | 0,0060 / 0,0045 / 0,140 / 0,50 / 0,72 |
| multitask | 0,0058 | 0,0105 | 0,0074 / 0,0087 / 0,186 / 0,39 / 0,64 |

`fm` es la pérdida de flow matching con modulación, `base_fm` la pasada sin modular, `BCE` la pérdida de la cabeza de temporización, `peak±1` la fracción de chunks con transición cuyo pico predicho cae a un frame de la etiqueta, y `pres` la exactitud de "este chunk contiene una transición". El propio autor advierte que son métricas de entrenamiento, no de sobreajuste, y que la selección de checkpoints debe hacerse por evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos bf16 ocupan 7,2 GB (plain) y 9,0 GB (RACE2), por lo que se necesita al menos esa cantidad más overhead de activaciones y cámaras.
- GPU de entrenamiento: una RTX A6000 por ejecución, con unas 41 horas para 20.000 pasos.
- GPU recomendadas para inferencia: no disponible; por tamaño de pesos, una GPU con 16-24 GB (RTX 4090, A6000) es un punto de partida razonable, aunque no está confirmado en la documentación.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 16 GB o más en bf16, pero no se documenta una prueba concreta.
- Opciones de despliegue: el autor indica servir los checkpoints con el fork de openpi (comando `huggingface-cli download` seguido del servidor de openpi); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| RACE2_realworld (este) | no disponible (7,2-9,0 GB bf16) | horizonte de acción 10 o 40 | Apache 2.0 | Hugging Face, pesos + datos |
| pi0.5 (`pi05_base`) | no disponible | no disponible | no disponible en la información | base de este fine-tune |
| Otras políticas VLA openpi | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con demostraciones de un único brazo AgileX Piper y un conjunto de objetos concreto (cuenco gris, armario de plástico, caja de regalo, plato azul); no generalizará a otros objetos, brazos o entornos sin reentrenamiento.
- Riesgo de alucinación: al ser una política de imitación, puede generar secuencias de acciones plausibles pero incorrectas ante distribuciones de entrada distintas a las de entrenamiento; no hay validación held-out, por lo que el sobreajuste no está medido.
- Limitaciones de contexto e idioma: las instrucciones están en inglés y son específicas de cada tarea; no se documenta soporte multilingüe ni generalización a instrucciones nuevas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base pi0.5 y el código openpi pueden tener sus propias condiciones que conviene revisar.
- Los checkpoints son solo para inferencia: los adaptadores LoRA están fusionados y no se incluyen estados del optimizador ni pesos LoRA separados, por lo que no se puede reanudar el entrenamiento desde ellos.
- Los datos de task4 provienen de la carpeta `task5` y se omiten dos episodios (el 4, sin movimiento, y el 8, de 51 frames); conviene tenerlo en cuenta al reproducir.
- Las métricas reportadas son de entrenamiento y el autor advierte explícitamente que no informan sobre sobreajuste; la selección de checkpoint debe hacerse con evaluación en robot real.
- El repositorio pesa 865,4 GB por incluir datos crudos; la descarga selectiva por carpeta es imprescindible.

## Enlaces

- Hugging Face: https://huggingface.co/SeonghoonYu/Race2_realworld
- openpi (repositorio base): https://github.com/Physical-Intelligence/openpi
