# tc-huang-mahjong/fineart_vla_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_b32

## Resumen

FineART-VLA es un modelo de vision-lenguaje-acción (VLA) para robótica, resultado del ajuste fino de lerobot/pi05_base mediante la librería LeRobot v0.7.0. Lo desarrolla el usuario tc-huang-mahjong en el contexto de un proyecto de investigación sobre mahjong robótico (repositorio mahjong-lab), y está entrenado sobre el dataset de simulación mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5, generado con Isaac Lab y orientado al robot SO-101. El modelo resuelve la tarea de manipular fichas de mahjong en un entorno simulado, con predicción de subtareas.

El modelo hereda la arquitectura pi0.5, construida sobre PaliGemma: un modelo de visión-lenguaje con un experto de acción añadido, que combina el backbone Gemma con un codificador de visión y un cabezal de políticas que genera acciones continuas. La innovación principal de esta variante FineART-VLA es el entrenamiento con anotaciones de subtarea: las acciones siguen un prompt de subtarea que el modelo también puede predecir a partir de la tarea global, lo que habilita razonamiento multi-paso a nivel de política.

Es relevante como ejemplo de ajuste fino de un VLA open source para una tarea concreta de manipulación, con pipeline reproducible (scripts de entrenamiento, dataset y checkpoints por paso publicados). No obstante, se trata de un modelo muy especializado, de nicho, con cero descargas y una única interacción, y con licencia Gemma que impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (VLA basado en PaliGemma: backbone Gemma + codificador de visión + experto de acción), con predicción de subtareas (FineART-VLA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (tokenizer_max_length=80 en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en float32 con autocast bf16) |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use, con Gemma Prohibited Use Policy) |
| Formato de pesos | no disponible (pesos y estado del optimizador en float32; checkpoints por paso en ramas step-<step>) |

## Arquitectura y entrenamiento

FineART-VLA parte de lerobot/pi05_base (revisión main) y se ajusta con LeRobot v0.7.0. La arquitectura subyacente pi0.5 se apoya en PaliGemma: un backbone de lenguaje Gemma combinado con un codificador de visión y un experto de acción que produce comandos motores continuos. La variante FineART-VLA añade predicción de subtareas: el modelo recibe un prompt de subtarea y genera acciones coherentes con ella, y además puede predecir la subtarea a partir de la tarea global, lo que permite descomponer la manipulación en pasos.

El entrenamiento se realizó con lerobot-train usando precisión mixta bf16, optimizador fused, gradient checkpointing y compilación del modelo. Se entrenaron 5000 pasos con batch size 32, scheduler con 500 pasos de warmup y decaimiento a 5000 pasos, guardando checkpoints cada 1250 pasos y evaluando cada 500 pasos con hasta 1024 muestras. No se congeló el codificador de visión ni se entrenó solo el experto (train_expert_only=false, freeze_vision_encoder=false). El preprocesador no recorta las cámaras y muestra observation.images.front_cam como dos vistas solapadas (front_cam y front_cam_right), cada una de 224 x 224, mediante src/models/split_camera.py. El dataset incluye anotaciones de subtarea generadas por src/data/subtask_annotations.py. Los pesos y el estado del optimizador están en float32 con autocast bf16.

## Capacidades

- Generación de acciones robóticas continuas para manipulación de fichas de mahjong en simulación con el robot SO-101.
- Predicción de subtareas: puede inferir la subtarea a partir de la tarea global y ejecutar acciones condicionadas por ese prompt.
- Razonamiento multi-paso a nivel de política, gracias a la descomposición en subtareas.
- Procesamiento de visión con dos vistas solapadas de 224 x 224 (front_cam y front_cam_right).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No se documentan capacidades de tool calling, function calling, agentes generales, multilingüismo ni modo thinking.

## Casos de uso

- Manipulación de fichas de mahjong en simulación: el modelo ejecuta políticas de agarre y colocación de fichas sobre un rack, adecuado para experimentar con tareas de precisión en Isaac Lab.
- Investigación en VLAs con predicción de subtareas: sirve como referencia reproducible para estudiar cómo el condicionamiento por subtarea mejora la descomposición de tareas largas.
- Benchmark de ajuste fino de pi0.5: permite comparar hiperparámetros (batch size, pasos, congelación del codificador de visión) sobre un dataset concreto y checkpoints intermedios publicados.
- Desarrollo de pipelines LeRobot: el modelo se puede cargar con la librería lerobot y usarse como punto de partida para nuevos ajustes sobre otros datasets de manipulación.
- Evaluación de robustez en simulación: el dataset incluye variaciones (detour, vary, off5) que permiten medir la generalización del modelo ante cambios en la disposición de las fichas.
- Docencia y divulgación: ejemplo completo de extremo a extremo (dataset, script de entrenamiento, checkpoints y model card) para explicar el ciclo de vida de un VLA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un VLA basado en PaliGemma con pesos en float32, se requiere una GPU con memoria suficiente para el backbone y el experto de acción; no se especifica la cifra.
- GPU recomendadas: no disponible. Por el tipo de modelo (VLA de investigación), se sugiere una GPU de datacenter (A100, H100) para entrenamiento, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas robóticas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FineART-VLA (este modelo) | no disponible | no disponible | Manipulación de mahjong en simulación (SO-101) | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base generalista | no disponible | Hugging Face (modelo base) |
| Otros VLA open source (p. ej. OpenVLA, RT-2) | no disponible | no disponible | Manipulación robótica general | no disponible | no disponible |

No se dispone de datos de rendimiento comparables en la información proporcionada; la comparativa se limita a la relación de dependencia con pi05_base.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado exclusivamente para una tarea de mahjong en simulación; no es un modelo de propósito general.
- Sesgos conocidos: no documentados, pero el dataset de simulación puede introducir sesgos de dominio (disposición de fichas, iluminación, cámara) que no generalizan al mundo real.
- Riesgo de alucinación: en VLAs se manifiesta como acciones incoherentes o predicciones de subtarea erróneas; no hay evaluación publicada que lo cuantifique.
- Limitaciones de contexto e idioma: no se documentan idiomas soportados; el tokenizer_max_length de 80 limita la longitud de los prompts.
- Restricciones de licencia: sujeto a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; el uso comercial está condicionado por dichos términos. Los frames de entrenamiento usan imágenes de Mahjong_eg_TW.jpg (CC BY-SA 4.0) y no implican endorsement del autor original.
- Caveat para producción: cero descargas y una única interacción sugieren un modelo experimental; no hay evidencia de robustez fuera del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc-huang-mahjong/fineart_vla_mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5_split_b32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: tc-huang-mahjong/mahjong_v1_stand_rack07_twos_ovphysx_detour_vary_off5 (en Hugging Face)
- Código del proyecto: https://github.com/tc-huang/mahjong-lab/tree/e54707587ebce1f3b5edad1497ab6bfe7dad4ccd
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Imagen de referencia de fichas: https://commons.wikimedia.org/wiki/File:Mahjong_eg_TW.jpg
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
