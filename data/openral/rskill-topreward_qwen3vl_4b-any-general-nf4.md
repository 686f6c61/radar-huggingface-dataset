# OpenRAL/rskill-topreward_qwen3vl_4b-any-general-nf4

## Resumen

rskill-topreward_qwen3vl_4b-any-general-nf4 es un modelo de recompensa (reward model) para robótica empaquetado como rSkill dentro del ecosistema OpenRAL, construido sobre el VLM Qwen3-VL-4B-Instruct de Alibaba. Implementa el método TOPReward (arXiv 2602.19313), que utiliza las probabilidades de token de un VLM genérico como señal de recompensa zero-shot: dado un vídeo de rollout y una instrucción de tarea, calcula log P("True") como indicador de éxito y deriva una curva de progreso por fotograma en el rango [0, 1].

El modelo resuelve un problema concreto en aprendizaje robótico: un VLA (vision-language-action) genera acciones pero no sabe si ha terminado la tarea o si está atascado. TOPReward cubre ese hueco sin necesidad de entrenar una cabeza de recompensa ni etiquetas por tarea, funcionando de forma agnóstica al embodiment. Se ejecuta en paralelo a la política VLA y su salida es únicamente consultiva: nunca acciona motores ni bloquea el control.

La variante publicada aquí es una cuantización NF4 (4 bits, bitsandbytes con doble cuantización y cómputo en bf16) del checkpoint original, con 4.437.815.808 parámetros totales y un repositorio de 2,9 GB. Está pensada para reducir los requisitos de VRAM del backbone Qwen3-VL-4B, que en bf16 necesita del orden de 9 GB y en NF4 baja el pico a unos 3,13 GB según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) Qwen3-VL, envuelto por `lerobot.rewards.topreward.TOPRewardModel` |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 4 bits (bitsandbytes, doble cuantizacion, computo bf16); el checkpoint upstream se distribuye en bf16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 (metodo upstream TOPReward: MIT; pesos Qwen3-VL-4B-Instruct: Apache-2.0) |
| Formato de pesos | safetensors (checkpoint pre-cuantizado NF4) |

## Arquitectura y entrenamiento

El modelo no entrena pesos nuevos: es un VLM Qwen3-VL-4B-Instruct congelado, usado zero-shot como extractor de señal de recompensa. TOPReward construye un prompt que incluye el vídeo del rollout y la instrucción de la tarea, enmascara las etiquetas de todos los tokens salvo el final y devuelve log P("True" | vídeo, instrucción) como escalar a nivel de clip. La curva de progreso por fotograma se obtiene mediante el barrido de prefijos de lerobot (`compute_rabc_weights`): se puntúan prefijos crecientes `frames[0:k]` en varias longitudes de ancla, se normalizan los log-probabilidades con min-max por episodio y se interpola a un valor por fotograma.

La innovación técnica reside en usar las probabilidades de token de un VLM general como recompensa oculta, sin cabeza de recompensa entrenada ni etiquetas por tarea, lo que permite transferencia entre embodiments y tareas. La variante NF4 añade cuantización de 4 bits con doble cuantización y cómputo en bf16, cargable directamente por el `TOPRewardModel` de lerobot desde su `config.json`. Es compatible con transformers 5.x sin necesidad de fijar una versión anterior.

## Capacidades

- Estimación de progreso de tarea por fotograma, normalizada en [0, 1], a partir de vídeo RGB y una instrucción textual.
- Detección de éxito de tarea a nivel de clip mediante log P("True").
- Recompensa zero-shot: no requiere entrenamiento ni etiquetas específicas de tarea.
- Funcionamiento agnóstico al embodiment (robots de mesa, cocina, interiores, manipulación).
- Monitorización en paralelo a una política VLA, consultada bajo demanda por el Reasoner.
- Salida exclusivamente consultiva: no acciona ni bloquea motores.
- Soporte de entrada de ventana RGB rodante `(T, 3, H, W)` y salida `(T,)` float.
- Idioma de trabajo: inglés (instrucciones de tarea en inglés).

## Casos de uso

- Detección de éxito en manipulación de mesa: el modelo puntúa el rollout de un VLA y permite al Reasoner decidir si la tarea (por ejemplo, "coge el zumo de naranja y ponlo en la cesta") está completada, sin detector de éxito escrito a mano.
- Replanificación ante atasco: al recibir una curva de progreso plana, el sistema puede disparar la escalera de replanificación antes de agotar el tiempo de episodio.
- Evaluación automática de políticas VLA: sirve como métrica de progreso por episodio en experimentos de investigación, sustituyendo anotaciones manuales de éxito.
- Filtrado de datos de demostración: descarta trayectorias con progreso bajo o incoherente antes de incorporarlas a un dataset de entrenamiento.
- Monitorización en tiempo real en robots de bajo presupuesto: con un pico de 3,13 GB en NF4 cabe en una GPU de portátil de 8 GB (RTX 4070 Laptop) y puede correr junto al VLA.
- Entornos de cocina e interiores: la naturaleza agnóstica al embodiment permite reutilizar el mismo monitor de recompensa en distintas plataformas robóticas sin reentrenar.
- Recompensa para aprendizaje por refuerzo o selección de rollouts: la señal de progreso puede alimentar pipelines de filtrado o ranking de trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una demostración cualitativa sobre el episodio 0 de LIBERO `libero_object` (tarea "pick up the orange juice and place it in the basket") con progreso 0,07 al inicio, 0,52 a mitad de alcance y 0,86 con el objeto colocado, y un pico de VRAM de 3,13 GB en una RTX 4070 Laptop de 8 GB.

## Requisitos de hardware

- VRAM estimada: unos 9 GB en bf16 (dato `min_vram_gb` de la model card); pico de 3,13 GB con la variante NF4 según la demostración en RTX 4070 Laptop.
- GPU recomendadas: A100, H100 o RTX 4090 para bf16 con margen; RTX 4070 Laptop (8 GB) suficiente para la variante NF4.
- Cabe en GPU de consumo: sí, la variante NF4 en GPUs de 8 GB o más; la versión bf16 requiere GPUs de gama alta o profesional.
- Opciones de despliegue: runtime OpenRAL (PyTorch) con lerobot 0.6.0; el backbone es compatible con transformers 5.x. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia: 3.000 ms por consulta según el campo `latency_ms` de la model card.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rskill-topreward_qwen3vl_4b-any-general-nf4 | 4.437.815.808 | no disponible | Recompensa zero-shot sobre VLM (NF4) | apache-2.0 | Hugging Face (OpenRAL) |
| Qwen/Qwen3-VL-4B-Instruct | ~4B | no disponible | VLM general instruct | apache-2.0 | Hugging Face |
| TOPReward original (lerobot) | depende del backbone | no disponible | Recompensa zero-shot (método) | MIT (método) | Repositorio lerobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Escala no calibrada: el progreso se normaliza con min-max por episodio, por lo que no constituye un umbral de éxito calibrado entre tareas.
- Modelo zero-shot sin ajuste fino: puede fallar en tareas o dominios visuales muy alejados de los datos de preentrenamiento de Qwen3-VL.
- Solo inglés: las instrucciones de tarea deben formularse en inglés.
- Riesgo de alucinación del VLM subyacente: la señal log P("True") puede ser poco fiable en escenarios ambiguos u oclusiones.
- La variante NF4 requiere OpenRAL Pro: el runtime open source solo carga fp32, fp16 y bf16; los formatos cuantizados (int8, fp8, int4/NF4, nvfp4) necesitan la licencia Pro (ADR-0123).
- Salida consultiva: no debe usarse como única barrera de seguridad ni para accionar motores directamente.
- Latencia de 3 s por consulta: limita su uso a monitorización bajo demanda, no a control en bucle cerrado de alta frecuencia.
- Licencia Apache-2.0 en el empaquetado, pero conviene verificar las condiciones del método upstream (MIT) y de los pesos base de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/OpenRAL/rskill-topreward_qwen3vl_4b-any-general-nf4
- Paper TOPReward: https://arxiv.org/abs/2602.19313
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio lerobot (implementación `TOPRewardModel`): no disponible en la información proporcionada
- Demostración en vídeo: `media/progress.mp4` dentro del repositorio del modelo
