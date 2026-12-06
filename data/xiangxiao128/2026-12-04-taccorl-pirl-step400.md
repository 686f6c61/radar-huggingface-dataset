# XiangXiao128/2026-12-04-taccorl-pirl-step400

## Resumen

El modelo `2026-12-04-taccorl-pirl-step400` es un bundle de despliegue incremental para robótica, publicado por XiangXiao128, que contiene el resultado de un entrenamiento de refuerzo (RL) con PPO combinado con SFT (supervised fine-tuning) sobre el modelo base `Demomasterlqx/VTLA-RL-sft-taccorl-task927-firm-30k`. No se trata de un modelo de lenguaje generalista, sino de un conjunto de adaptadores LoRA (para el "action expert") más tensores entrenables adicionales (encoder de marcadores y cross-attention táctil) que se aplican sobre un checkpoint base de tipo pi0.5 (arquitectura VLA, vision-language-action) para controlar un robot en tareas concretas.

El bundle se corresponde con el paso 400 de una ejecución denominada "Nimwork TacCoRL PiRL + SFT auxiliar" del 2026-12-04. El entrenamiento se realizó con 8 GPUs y 128 entornos de entrenamiento, usando dos vistas RGB e historial de marcadores táctiles, sin tokens de estado. El objetivo es el control de un brazo robótico en tareas de manipulación (etiquetadas como "Vitasoy" y "Coca-Cola") con tasas de éxito de entrenamiento en torno al 88-92 %.

Es relevante porque demuestra un flujo de trabajo de RL fino (PPO con recompensa de esfuerzo normalizada) sobre un VLA preentrenado, empaquetado como bundle reproducible con hashes de validación y contratos de reconstrucción. El repositorio ocupa 7,6 GB, aunque el directorio descargable `step_400` es de unos 239 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 con adaptadores LoRA y cross-attention táctil (bundle de adaptadores sobre checkpoint base) |
| Parametros totales | no disponible (el bundle contiene solo adaptadores y tensores entrenables; el total depende del base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos según el asset `pi05_horizon50_...`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantización indicada) |
| Idiomas soportados | no disponible (modelo orientado a control robótico, no a texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores PEFT LoRA + tensores extra entrenables) |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura VLA pi0.5 (vision-language-action) que procesa dos vistas RGB e historial de marcadores táctiles, sin tokens de estado. Sobre el checkpoint base se aplican adaptadores LoRA en el "action expert" (configuración PEFT) y 31 tensores entrenables adicionales correspondientes al encoder de marcadores y a la cross-attention táctil. El bundle incluye estadísticas de normalización emparejadas (`norm_stats.json`), manifiesto y checksums para garantizar la reconstrucción exacta del modelo.

El entrenamiento se realizó en dos etapas: la etapa 1 de 0 a 200 pasos y la etapa 2 reanudada de 200 a 400 con recompensa de esfuerzo normalizada. Se usó PPO con un coeficiente de SFT de 1.0x sobre episodios reales 0..59, con 8 GPUs y 128 entornos de entrenamiento. El dataset asociado es `xiangxin0923/realworld_task927_firm_4x4`. La configuración de despliegue es `pi05_lora_taccorl_cotrain_task820_firm_mixed_no_state`. Se verificó la carga mediante el consumidor real de bundles T2-VLA, validando hashes de base, normalización, checksums y hash del tensor reconstruido contra el export fusionado auditado del paso 400.

## Capacidades

- Control robótico de manipulación (VLA): genera acciones de robot a partir de observaciones visuales (dos vistas RGB) e historial táctil.
- Ejecución de tareas concretas de agarre y manipulación de objetos (etiquetadas Vitasoy y Coca-Cola en el entrenamiento).
- Integración de señal táctil mediante marcadores y cross-attention dedicada.
- Aprendizaje por refuerzo fino (PPO) sobre un VLA preentrenado, con SFT auxiliar.
- Despliegue mediante el cargador de bundles T2-VLA o su opción de servicio `--lora-bundle`.
- No soporta generación de texto, código, matemáticas ni tool calling: es un modelo de acción, no un LLM.
- Capacidades multilingües: no aplicables.

## Casos de uso

- Manipulación robótica en línea de montaje: el bundle permite ejecutar políticas de agarre y colocación sobre un brazo real usando el checkpoint base pi0.5 y los adaptadores entrenados, con normalización emparejada para mantener la coherencia de observaciones y acciones.
- Investigación en RL aplicado a robótica: sirve como referencia reproducible de un pipeline PPO+SFT con dos etapas y recompensa de esfuerzo normalizada, útil para comparar curvas de entrenamiento (SwanLab) y estrategias de reanudación.
- Desarrollo de políticas táctiles: los 31 tensores de encoder de marcadores y cross-attention táctil permiten estudiar cómo la señal táctil mejora el agarre en tareas de contacto.
- Evaluación de bundles incrementales: el manifiesto, checksums y `validation/bundle-step400.json` permiten validar la integridad de la reconstrucción en pipelines de CI para modelos de robótica.
- Prototipado de despliegue con LoRA: al ser un adaptador PEFT, se puede cargar sobre el base con el cargador T2-VLA sin reentrenar el modelo completo, reduciendo coste de iteración.
- Benchmark interno de tareas de picking: las tasas de éxito registradas (Vitasoy 84,29 %, Coca-Cola 92,42 %) sirven como línea base para comparar nuevas variantes de política en el mismo entorno.

## Benchmarks y rendimiento

Los únicos datos publicados son estadísticas de rollouts de entrenamiento (no una evaluación separada):

| Tarea | Éxito bruto final en entrenamiento | Media de las últimas 20 rondas |
|---|---:|---:|
| Vitasoy | 84,29 % | 86,39 % |
| Coca-Cola | 92,42 % | 92,28 % |
| Global | 88,24 % | 89,33 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni una evaluación independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el bundle `step_400` ocupa unos 239 MiB, pero requiere cargar el checkpoint base completo (repo de 7,6 GB), por lo que la VRAM real depende del base pi0.5.
- GPU recomendadas: el entrenamiento usó 8 GPUs (modelo no especificado); para inferencia se recomienda una GPU con suficiente memoria para el checkpoint base completo.
- ¿Cabe en GPU de consumo? No confirmado; depende del tamaño del base y de la cuantización, no documentada.
- Opciones de despliegue: cargador de bundles T2-VLA o su opción `--lora-bundle` con el checkpoint base fijado en la revisión `7adb3fa93025044d400a2f0c234c7a492ef5adfe`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un VLA de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este bundle (step400) | Adaptador LoRA sobre VLA pi0.5 | no disponible | no disponible (horizonte 50) | 88,24 % éxito global en entrenamiento | no disponible | Hugging Face |
| Base `VTLA-RL-sft-taccorl-task927-firm-30k` | VLA pi0.5 (SFT) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Las tasas de éxito son estadísticas de rollouts de entrenamiento; no se realizó una evaluación separada, por lo que pueden estar sobreestimadas.
- El modelo está especializado en dos tareas concretas (Vitasoy y Coca-Cola) y un dataset específico; la generalización a otras tareas no está demostrada.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Depende de una revisión exacta del checkpoint base (`7adb3fa9...`); usar otra revisión puede romper la reconstrucción y la normalización.
- No es un modelo de lenguaje: no debe usarse para generación de texto, razonamiento simbólico ni tool calling.
- Riesgo de sobreajuste al entorno de entrenamiento (128 entornos, 60 episodios reales) y a las condiciones de iluminación y objetos del dataset.
- No hay información sobre sesgos, alucinación (en el sentido de acciones erróneas) ni comportamiento fuera de distribución.

## Enlaces

- Hugging Face: https://huggingface.co/XiangXiao128/2026-12-04-taccorl-pirl-step400
- Modelo base: https://huggingface.co/Demomasterlqx/VTLA-RL-sft-taccorl-task927-firm-30k/tree/7adb3fa93025044d400a2f0c234c7a492ef5adfe/step_30000
- Dataset: https://huggingface.co/datasets/xiangxin0923/realworld_task927_firm_4x4
- Curvas de entrenamiento (SwanLab): https://swanlab.cn/@blackswanwanwan/VTLA-RL/runs/9883553f/chart
