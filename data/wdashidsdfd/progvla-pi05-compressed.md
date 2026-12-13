# wdashidsdfd/progvla-pi05-compressed

## Resumen

Prog-pi0.5 es un conjunto de pesos comprimidos y adaptados para el modelo de visión-lenguaje-acción (VLA) pi0.5, publicado por el usuario wdashidsdfd bajo licencia Apache 2.0. Parte del checkpoint oficial `lerobot/pi05_libero_finetuned` y aplica compresión física real (recorte de dimensiones de tensor y de capas, sin máscaras de ceros) junto con un mecanismo de aprendizaje continuo para adquirir nuevas habilidades sin olvidar las anteriores. El resultado son dos variantes comprimidas —Bal12-K4 y Ultra10-K3-v2— más un adaptador de 89 habilidades sobre LIBERO-90.

El modelo resuelve el problema de desplegar políticas robóticas VLA en hardware con recursos limitados: reduce los parámetros activos de 2.826,79 M a 922,93 M (Bal12-K4) o a 593,28 M (Ultra10-K3-v2), manteniendo una tasa de éxito en LIBERO del 95,00 % y del 91,75 % respectivamente frente al 95,75 % del original. La aceleración medida en `torch.compile` alcanza 3,28× y 4,90×, con picos de memoria de 4,69 GB y 3,86 GB frente a 10,27 GB del modelo base.

La relevancia actual reside en la combinación de compresión estructural verificada en simulación cerrada MuJoCo/LIBERO y un esquema de aprendizaje continuo Task-ID-Free sin replay que logra una tasa de éxito del 77,08 % en 89 nuevas tareas con un BWT de +0,45 % y una retención del 97,5 % de la base original. El repositorio está vacío en cuanto a tamaño reportado (0.0 GB) pese a que la model card describe descargas de 4,2 a 8,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5: vision encoder SigLIP + transformer conjunto (joint) con atención multi-cabeza, MLP KKT y muestreo ODE |
| Parametros totales | Bal12-K4: 922,93 M activos; Ultra10-K3-v2: 593,28 M activos; base oficial: 2.826,79 M |
| Parametros activos | no disponible (no es MoE; se reportan parámetros activos por variante) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors en bfloat16 según requisitos de entorno) |
| Idiomas soportados | no disponible (modelo de robótica; el tokenizer es google/paligemma-3b-pt-224) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (+ JSON de manifiesto para el adaptador continuo) |

## Arquitectura y entrenamiento

La arquitectura hereda la de pi0.5: un codificador visual SigLIP (27 capas en el original) acoplado a un transformer conjunto de 18 capas con 8 cabezas de atención y un muestreador ODE de 10 pasos. La compresión aplicada es física y estructural: Bal12-K4 recorta a SigLIP 18 capas, joint 12 capas, 6 cabezas y ODE de 4 pasos, mientras que Ultra10-K3-v2 baja a SigLIP 14 capas, joint 10 capas, 4 cabezas y ODE de 3 pasos. Ambas variantes incorporan un MLP KKT. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de la evaluación en LIBERO.

La segunda línea de trabajo es el adaptador `prog_pi05_bal12_libero89`, un módulo de aprendizaje continuo ligero montado sobre el base Bal12-K4 congelado. Incluye claves de enrutamiento WSP Base-Nullspace de 4096 dimensiones, corrección de velocidad mediante Cholesky recursivo de C_t y un `SlotModularLinear` de 100 ranuras ortogonales. La inferencia es estrictamente Task-ID-Free y sin replay, es decir, no requiere identificar la tarea en tiempo de ejecución ni almacenar episodios previos. La evaluación se realizó en simulación cerrada MuJoCo/LIBERO con medición de latencia mediante `torch.cuda.Event` sobre una RTX PRO 5000.

## Capacidades

- Control robótico viso-motor: genera acciones a partir de observaciones visuales en entornos LIBERO (spatial, object, goal y libero_10).
- Razonamiento de política multi-paso mediante el muestreador ODE (4 pasos en Bal12-K4, 3 en Ultra10-K3-v2).
- Aprendizaje continuo de nuevas habilidades sin olvido catastrófico: el adaptador añade 89 tareas nuevas con retención del 97,5 % de la base.
- Enrutamiento automático de tareas sin Task-ID explícito en inferencia.
- Compatibilidad de interfaz con `lerobot` PI05Policy (`preprocess` / `select_action` / `postprocess`).
- Soporte de compilación con `torch.compile` para reducir latencia.
- No se documentan capacidades de tool calling, agentes de texto, visión general, audio ni multilingüismo textual.

## Casos de uso

- Despliegue de políticas VLA en GPUs de gama media: Bal12-K4 con 4,69 GB de pico permite ejecutar control a 70,36 Hz con `torch.compile` en hardware que no admite el modelo original de 10,27 GB.
- Control de robots de bajo coste con requisitos de alta frecuencia: Ultra10-K3-v2 alcanza 105,00 Hz compilado, adecuado para lazos de control que exigen >100 Hz.
- Aprendizaje de nuevas tareas sin reentrenamiento completo: el adaptador `prog_pi05_bal12_libero89` permite añadir habilidades LIBERO-90 manteniendo la base, útil en entornos donde el robot debe adquirir tareas nuevas de forma incremental.
- Investigación en compresión de modelos VLA: las variantes sirven como referencia reproducible de recorte estructural con validación en simulación cerrada.
- Evaluación de olvido catastrófico: el adaptador y sus métricas de BWT (+0,45 %) permiten comparar estrategias de aprendizaje continuo sin replay.
- Prototipado en robótica con MuJoCo/LIBERO: los scripts de evaluación permiten validar tasas de éxito en 8 tareas representativas en 3–5 minutos.
- Integración en pipelines de `lerobot` existentes: la interfaz es compatible con PI05Policy, lo que facilita sustituir el modelo base por una variante comprimida sin reescribir el código de inferencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en LIBERO (40 tareas × 10 episodios = 400 rollouts, RTX PRO 5000):

| Modelo | Estructura | Parametros activos | SR (40 tareas) | Latencia eager | Latencia compilada | VRAM pico |
|---|---|---|---|---|---|---|
| pi0.5 oficial | SigLIP 27L · Joint 18L · 8H · ODE 10 | 2.826,79 M | 95,75 % (383/400) | 107,41 ms (9,31 Hz) | 46,67 ms (21,43 Hz) | 10,27 GB |
| Bal12-K4 | SigLIP 18L · Joint 12L · 6H · ODE 4 | 922,93 M (−67,4 %) | 95,00 % (380/400) | 33,63 ms (29,74 Hz, 3,19×) | 14,21 ms (70,36 Hz, 3,28×) | 4,69 GB (−54,3 %) |
| Ultra10-K3-v2 | SigLIP 14L · Joint 10L · 4H · ODE 3 | 593,28 M (−79,0 %) | 91,75 % (367/400) | 22,82 ms (43,82 Hz, 4,71×) | 9,52 ms (105,00 Hz, 4,90×) | 3,86 GB (−62,4 %) |

Aprendizaje continuo (89 nuevas habilidades LIBERO-90, 445 episodios):

| Modelo / metodo | SR nuevas tareas | BWT | Retencion base-40 | Latencia compilada / VRAM |
|---|---|---|---|---|
| pi0.5 oficial (zero-shot) | 29,44 % (131/445) | — | 85,0 % | 46,67 ms / 10,27 GB |
| Bal12-K4 + LoRA secuencial sin replay | 4,27 % (19/445) | −69,09 % | 0,0 % | ~14,2 ms / 4,69 GB |
| Bal12-K4 + prog_pi05_bal12_libero89 | 77,08 % (343/445) | +0,45 % | 97,5 % | 16,20 ms (61,74 Hz) / 5,03 GB |

## Requisitos de hardware

- VRAM estimada: 4,69 GB (Bal12-K4), 3,86 GB (Ultra10-K3-v2), 5,03 GB con adaptador continuo montado.
- GPU recomendadas: RTX PRO 5000 (usada en las mediciones del autor); cualquier GPU con ≥6 GB de VRAM y soporte bfloat16 debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, las variantes comprimidas caben en tarjetas de 8 GB o superiores; el modelo original de 10,27 GB requiere más margen.
- Opciones de despliegue: `lerobot >= 0.7.1` con PyTorch >= 2.5; `torch.compile` para aceleración; `safetensors` para carga de pesos. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (orientados a LLM de texto).
- Latencia y throughput: 14,21 ms / 70,36 Hz (Bal12-K4 compilado), 9,52 ms / 105,00 Hz (Ultra10-K3-v2 compilado), 16,20 ms / 61,74 Hz (con adaptador continuo).
- Para evaluación en simulación cerrada se requiere `hf-libero` o `libero`, `robosuite==1.4.0`, `mujoco` y `MUJOCO_GL=egl`.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | SR LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0.5 oficial (`lerobot/pi05_libero_finetuned`) | 2.826,79 M | no disponible | 95,75 % (40 tareas) | no disponible en la informacion | Hugging Face (lerobot) |
| Prog-pi0.5 Bal12-K4 | 922,93 M | no disponible | 95,00 % (40 tareas) | Apache 2.0 | Hugging Face (este repo) |
| Prog-pi0.5 Ultra10-K3-v2 | 593,28 M | no disponible | 91,75 % (40 tareas) | Apache 2.0 | Hugging Face (este repo) |
| Bal12-K4 + LoRA secuencial | 922,93 M | no disponible | 4,27 % en 89 tareas nuevas | Apache 2.0 | Referencia interna del autor |

No se dispone de datos de otros modelos VLA comparables (p. ej. OpenVLA, RT-2) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio reporta un tamaño de 0.0 GB, incoherente con las descargas descritas de 4,2–8,0 GB; conviene verificar la integridad de los artefactos antes de usarlos en producción.
- No se han publicado resultados de benchmarks fuera del entorno LIBERO; la generalización a otros dominios robóticos no está validada.
- El adaptador continuo se ha evaluado solo sobre LIBERO-90 y con el base Bal12-K4 congelado; no se documenta su comportamiento con otras bases o suites.
- El modelo es específico de robótica: no ofrece generación de texto, código, matemáticas, visión general ni capacidades multilingües.
- No se detallan sesgos, composición del dataset de entrenamiento ni evaluación de alucinación; no es posible valorar riesgos de sesgo con la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base original (`lerobot/pi05_libero_finetuned`) puede tener condiciones propias no reflejadas en este repositorio.
- Las latencias reportadas se midieron en una RTX PRO 5000; el rendimiento en otras GPU puede diferir.
- La evaluación se realizó en simulación (MuJoCo/LIBERO), no en robots físicos; el gap sim-to-real no está cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wdashidsdfd/progvla-pi05-compressed
- Modelo base oficial: https://huggingface.co/lerobot/pi05_libero_finetuned
- Tokenizer referenciado: https://huggingface.co/google/paligemma-3b-pt-224
- Librería lerobot: https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
