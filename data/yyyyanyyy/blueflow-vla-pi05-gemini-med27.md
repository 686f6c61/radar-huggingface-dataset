# YYYyanYYY/blueflow-vla-pi05-gemini-med27

## Resumen

blueflow-vla-pi05-gemini-med27 es un checkpoint de política vision-language-action (VLA) derivado de la arquitectura OpenPI π0.5 de Physical Intelligence, publicado por el usuario YYYyanYYY. Está especializado en una única tarea de manipulación robótica: el agarre estacionario de una botella de té verde con el brazo derecho de un robot humanoide Unitree G1, siempre bajo el prompt fijo "Pick up the green tea bottle.". No es un modelo de propósito general, sino un artefacto de imitación entrenado para un contrato de entrada/salida concreto.

El modelo emplea la arquitectura π0.5 con adaptadores LoRA de rango 32 y el contrato de datos `unitree_g1_rgb_delta_30hz_v1`, compartido con el checkpoint base Kaizhen111/blueflow-vla-pi05-20261129. Recibe dos imágenes RGB sincronizadas de 300x400 píxeles (cámara de cabeza y muñeca derecha) y un estado de 8 dimensiones, y emite chunks de 30 acciones a 30 Hz (siete articulaciones absolutas del brazo derecho más comando binario de pinza).

Su relevancia es acotada pero práctica: documenta una variante de "peak fresh30" que alcanza un 90,0% (27/30) en evaluación por proyección en simulación MuJoCo con dominios aleatorizados, sin vuelcos en 30 escenas. El repositorio ocupa 8,7 GB y la licencia es Gemma Terms of Use, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPI π0.5 (vision-language-action) con LoRA de rango 32 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | gemma (Gemma Terms of Use, sección 3.2) |
| Formato de pesos | safetensors / bundle OpenPI con `deployment.yaml`, `norm_stats` y `SHA256SUMS` (repo de 8,7 GB) |

## Arquitectura y entrenamiento

El checkpoint reutiliza la arquitectura OpenPI π0.5, un modelo vision-language-action que combina un backbone de visión-lenguaje con un cabezal de generación de acciones. Sobre esa base se aplican parámetros LoRA de rango 32, lo que permite adaptar el modelo a la tarea concreta sin reentrenar todos los pesos. El pipeline declarado es `robotics` y la técnica de entrenamiento es imitation learning, con estadísticas de normalización propias y el contrato de entrada/salida `unitree_g1_rgb_delta_30hz_v1`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La evaluación documentada se realiza en simulación MuJoCo en bucle cerrado, con criterios de grading `b61e778` (agarre sostenido sin soporte durante los últimos 1,4 s, elevación superior a 5 cm, penetración en estante menor o igual a 2,5 mm y excursión de agarre menor o igual a 15 mm). El tokenizador requerido es `big_vision/paligemma_tokenizer.model` del repositorio RLinf/openpi_tokenizer.

## Capacidades

- Generación de acciones de manipulación robótica: produce chunks de 30x8 a 30 Hz (siete articulaciones absolutas del brazo derecho en radianes más comando binario de pinza).
- Percepción visual multimodal: consume dos cámaras RGB sincronizadas de 300x400 (`head_down` y `right_wrist_rgb`).
- Condicionamiento por prompt de lenguaje: soporta un prompt fijo de instrucción ("Pick up the green tea bottle.").
- Aprendizaje por imitación: política entrenada para replicar demostraciones, no para razonamiento general.
- Tarea única: agarre estacionario de botella; no cubre navegación, manipulación bimanual ni otras tareas.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades de audio.
- Capacidades multilingües: no; el modelo declara únicamente inglés.

## Casos de uso

- Investigación en manipulación con humanoides: sirve como referencia reproducible para evaluar políticas de agarre en Unitree G1 dentro de MuJoCo con criterios de grading explícitos.
- Benchmark de VLA en simulación: permite comparar variantes de π0.5 (por ejemplo, frente al checkpoint base Kaizhen111) bajo el mismo contrato de datos y las mismas 30 escenas aleatorizadas.
- Prueba de concepto de sim2real: el pipeline RLinf con rama `sim2real/unitree-g1` y el smoke test incluido facilitan validar el despliegue antes de trasladar la política a hardware.
- Estudio de adaptación con LoRA: al usar LoRA de rango 32 sobre π0.5, es útil para analizar cuánto rendimiento se obtiene adaptando un backbone congelado a una tarea estrecha.
- Evaluación de robustez ante dominios aleatorizados: el conjunto `fresh30` con cero vuelcos en 30 escenas permite medir estabilidad del agarre bajo variaciones de escena.
- Docencia y reproducción de experimentos: el bundle incluye `deployment.yaml`, estadísticas de normalización y sumas SHA256, lo que facilita replicar exactamente la inferencia en un entorno CUDA.

## Benchmarks y rendimiento

| Benchmark | Superados | Tasa | Notas |
|---|---:|---:|---|
| Photo50 (8 escenas clave + holdout) | 8 / 8 | 100,0% | MuJoCo en bucle cerrado, standalone |
| fresh30, evaluación por proyección | 27 / 30 | 90,0% | 0/30 vuelcos |
| fresh30, re-evaluación standalone | 23 / 30 | 76,7% | Repetición en bucle cerrado standalone |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 8,7 GB en disco, pero el consumo en GPU depende del backbone π0.5 completo y del proceso de carga.
- GPU recomendadas: se indica Linux con GPU NVIDIA CUDA; no se detallan modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Compatibilidad con GPU de consumo: no confirmada; el smoke test usa `CUDA_VISIBLE_DEVICES=0` sin especificar el modelo de tarjeta.
- Opciones de despliegue: entorno OpenPI de la revisión fijada de RLinf (`1fc9bc9fa2e04d65eec81c61e707f8862ea07667`), con instalación `bash requirements/install.sh embodied --model openpi --env libero`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| blueflow-vla-pi05-gemini-med27 | π0.5 + LoRA r32 | Agarre de botella en Unitree G1 | no disponible | 90,0% fresh30 (proyección); 76,7% standalone | Gemma | Hugging Face |
| Kaizhen111/blueflow-vla-pi05-20261129 | π0.5 + LoRA r32 | Agarre de botella en Unitree G1 | no disponible | no disponible | Gemma | Hugging Face |
| Physical Intelligence OpenPI π0.5 (base) | π0.5 | VLA generalista | no disponible | no disponible | según modelo base | Repositorio OpenPI |

La comparación con el checkpoint base Kaizhen111 es la más directa, ya que comparte arquitectura, estadísticas de normalización y contrato de entrada/salida. No se dispone de datos de rendimiento de ese checkpoint ni del π0.5 base en la información proporcionada.

## Limitaciones y advertencias

- Tarea extremadamente estrecha: solo agarre estacionario de una botella con el brazo derecho y un prompt fijo; no generaliza a otras instrucciones ni objetos.
- Evaluación exclusivamente en simulación MuJoCo; no hay evidencia de rendimiento en hardware real (sim2real no validado en la información disponible).
- Discrepancia entre métricas: 90,0% en evaluación por proyección frente a 76,7% en re-evaluación standalone, lo que sugiere sensibilidad al protocolo de evaluación.
- Riesgo de sobreajuste a las condiciones de entrenamiento pese a la aleatorización de dominios; el conjunto `fresh30` es limitado (30 escenas).
- Licencia Gemma Terms of Use: restricciones para uso comercial y obligaciones de atribución; es un derivado de OpenPI π0.5 sujeto a la sección 3.2.
- Idioma declarado únicamente inglés; no hay soporte multilingüe.
- Sin datos publicados sobre sesgos, alucinación (en el sentido de generación de texto) ni comportamiento fuera de distribución.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- `inference: false` en los metadatos, aunque la model card incluye un smoke test de inferencia; conviene verificar la coherencia del bundle antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-med27
- Checkpoint base: https://huggingface.co/Kaizhen111/blueflow-vla-pi05-20261129
- Repositorio RLinf (rama sim2real/unitree-g1): https://github.com/BlueFlow-Project/RLinf/tree/1fc9bc9fa2e04d65eec81c61e707f8862ea07667
- Tokenizador OpenPI: https://huggingface.co/RLinf/openpi_tokenizer
- Licencia Gemma: LICENSE_GEMMA.txt (incluido en el repositorio)
- NOTICE: incluido en el repositorio
