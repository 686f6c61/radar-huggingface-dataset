# pamm-project/pamm-g1d-realworld-pi0.5

## Resumen

PAMM Unitree G1D · Real-world π0.5 policies es un conjunto de cuatro políticas de vision-language-action (VLA) publicadas por el grupo pamm-project (HCPLab-SYSU) para el manipulador móvil Unitree G1D. Cada política es un fine-tuning mediante behavior cloning del modelo base `pi05_base` de Physical Intelligence, entrenado sobre 400 demostraciones de teleoperación con VR para una tarea de ordenación de espacios de trabajo. Las cuatro variantes corresponden a cuatro preferencias de comportamiento distintas (funcional, categórica, codiciosa y de seguridad) y constituyen el material experimental del artículo *How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation* (arXiv:2612.02116).

El modelo no es un LLM de propósito general, sino un controlador robótico de extremo a extremo que consume dos imágenes RGB, un vector de estado de 11 dimensiones y una instrucción textual, y produce 30 acciones consecutivas de 10 dimensiones (7 articulaciones del brazo izquierdo, pinza, y velocidades de base frontal y de guiñada). Está pensado para ejecutarse a 30 Hz nominales, reconsultando la política tras los primeros 10 pasos de cada predicción.

La relevancia es doble: por un lado, demuestra la aplicación de π0.5 a manipulación móvil real con alineación de preferencias; por otro, publica los pesos nativos en formato Orbax/OCDBT bajo licencia Gemma, lo que permite reproducir los experimentos y comparar políticas con distintos sesgos de comportamiento sobre el mismo hardware.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5, derivada de Physical Intelligence) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos en precisión de entrenamiento Orbax/OCDBT) |
| Idiomas soportados | en (instrucciones en inglés) |
| Licencia | Gemma |
| Formato de pesos | Orbax/OCDBT (nativo OpenPI), con `norm_stats.json` por variante |

## Arquitectura y entrenamiento

Las cuatro políticas son fine-tunings por behavior cloning de `pi05_base`, el checkpoint nativo de π0.5 de Physical Intelligence. π0.5 es un modelo VLA que combina un backbone de visión-lenguaje con una cabeza de acciones; la model card no detalla la arquitectura interna ni el número de parámetros. Cada variante se entrena por separado para una preferencia concreta, partiendo del mismo modelo base y de las mismas 400 demostraciones de teleoperación VR recogidas en el entorno real de la tarea de ordenación.

El conjunto de entrenamiento cubre una única tarea ("tidy the tables and cabinets") sobre el Unitree G1D, con observaciones de cámara frontal y de muñeca izquierda, estado de 11 dimensiones y prompt textual. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO; el paradigma es imitación supervisada. Los checkpoints publicados son el guardado final en el paso `29999` para las cuatro variantes.

## Capacidades

- Generación de acciones de manipulación móvil: 30 pasos consecutivos de 10 dimensiones (7 articulaciones del brazo izquierdo, pinza, velocidad frontal y de guiñada de la base).
- Percepción visual multimodal: procesa dos cámaras RGB (frontal y muñeca izquierda) a resolución de entrada 224×224.
- Condicionamiento por instrucción en lenguaje natural (por defecto, "tidy the tables and cabinets").
- Cuatro estilos de comportamiento alineados con preferencias: funcional (agrupa objetos de uso complementario), categórico (agrupa por categoría), codicioso (prioriza agarres eficientes) y de seguridad (prioriza objetos designados como peligrosos).
- Control a 30 Hz nominales con reconsulta de la política tras los primeros 10 pasos de cada predicción.
- No se documenta soporte de tool calling, agentes multi-paso, thinking mode, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en alineación de preferencias en robótica: comparar las cuatro variantes sobre el mismo entorno y hardware permite medir cómo cambia el comportamiento ante distintas definiciones de "tarea bien hecha", tal como plantea el artículo.
- Reproducción de experimentos reales: cargar los checkpoints con `pamm_policy.py` y el entorno OpenPI JAX permite repetir las evaluaciones del paper sin reentrenar.
- Benchmark de políticas VLA en manipulación móvil: usar las cuatro políticas como línea base frente a nuevos fine-tunings sobre Unitree G1D.
- Estudio de sesgos de comportamiento: analizar cómo la preferencia "greedy" frente a "safety" altera la selección y el orden de agarres en escenarios con objetos peligrosos.
- Docencia y divulgación en robótica de imitación: el ejemplo mínimo de inferencia offline con observaciones sintéticas sirve para ilustrar el pipeline completo (observación, prompt, predicción de acciones).
- Integración en pilas de control reales: desplegar una de las políticas como controlador de alto nivel del G1D, enviando las acciones de brazo, pinza y base a los controladores de bajo nivel.
- Evaluación de robustez perceptual: probar la política con cámaras y calibraciones distintas a las del dataset para medir degradación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo (arXiv:2612.02116) y a la página del proyecto para los resultados de los experimentos reales, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni métricas de éxito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 49,8 GB, lo que da una idea del orden de magnitud de los pesos, pero la model card no especifica requisitos.
- GPU recomendadas: no disponible en la información proporcionada; el stack es OpenPI JAX, por lo que se espera compatibilidad con GPUs NVIDIA con soporte CUDA/JAX.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: entorno OpenPI JAX (instalación documentada en el repositorio de Physical Intelligence), descarga vía `hf download` y carga con `pamm_policy.load_policy`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la evaluación publicada ejecuta hasta 10 pasos de cada predicción a 30 Hz nominales antes de reconsultar la política; no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|
| PAMM G1D π0.5 (este) | VLA fine-tuned, 4 variantes | 2 imágenes RGB + estado 11D + prompt; 30 acciones de salida | Gemma | Pesos en HF (Orbax/OCDBT) |
| π0.5 base (Physical Intelligence) | VLA base | no disponible en esta ficha | no disponible | Checkpoint `pi05_base` referenciado |
| Otras políticas VLA open source | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Entrenado para una única tarea ("tidy the tables and cabinets") y un único robot (Unitree G1D); no es un modelo generalista.
- Solo controla el brazo izquierdo; la altura del torso se observa pero se mantiene fija.
- Instrucciones únicamente en inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación de acciones: como política de imitación, puede producir trayectorias no válidas fuera de la distribución de las 400 demostraciones.
- Sesgos de preferencia deliberados: cada variante incorpora un sesgo de comportamiento (funcional, categórico, codicioso, seguridad) que puede no ser deseable en otros contextos.
- Licencia Gemma: el uso comercial y la redistribución están sujetos a los términos de Gemma, que deben revisarse antes de producción.
- Sin métricas de éxito publicadas en la model card; la validación requiere consultar el artículo y la página del proyecto.
- Requisitos de hardware no documentados; el tamaño del repo (49,8 GB) sugiere que la inferencia no es trivial en equipos modestos.
- Fecha de creación del repositorio (2026-12-08) y referencias a arXiv:2612.02116: verificar la vigencia y disponibilidad de los enlaces antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pamm-project/pamm-g1d-realworld-pi0.5
- Artículo PAMM: https://arxiv.org/abs/2612.02116
- Versión HTML del artículo (experimento real): https://arxiv.org/html/2612.02116v1#S10
- Página del proyecto: https://hcplab-sysu.github.io/PAMM/
- Código: https://github.com/HCPLab-SYSU/PAMM
- Artículo π0.5: https://arxiv.org/abs/2504.16054
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479#installation
- Términos de licencia Gemma: incluidos en el repositorio como `LICENSE_GEMMA.txt`
