# pamm-project/pamm-franka-simulation-pi0.5

## Resumen

PAMM Franka Simulation · π0.5 es un conjunto de cinco políticas de vision-language-action (VLA) obtenidas por ajuste fino del modelo base `pi05_base` de Physical Intelligence. Lo desarrolla el grupo HCPLab-SYSU en el marco del trabajo *How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation* (arXiv:2612.02116). El modelo resuelve el problema de controlar un robot móvil Franka en el simulador RoboCasa ejecutando tareas de ordenación del hogar ("tidy the kitchen") mientras respeta distintas preferencias de proceso, es decir, distintas formas de hacer la tarea.

Cada política recibe la instrucción de la tarea, dos imágenes RGB (frontal y de muñeca) y un vector de estado propioceptivo de 20 dimensiones, y predice diez acciones consecutivas de 12 dimensiones en el simulador. Hay cuatro políticas que aprenden una preferencia individual (funcional, categórica, codiciosa y de seguridad) y una quinta mezclada que aprende de las cuatro simultáneamente. El interés actual reside en que permite estudiar cómo la imitación captura preferencias de comportamiento, no solo el éxito de la tarea, algo poco explorado en modelos VLA de manipulación móvil.

El modelo se distribuye como checkpoints de inferencia OpenPI con árbol de parámetros Orbax/OCDBT, en JAX, con un tamaño de repositorio de 62,2 GB. Es relevante para investigación en robótica de imitación y para reproducir los experimentos del paper, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de π0.5 de Physical Intelligence; árbol de parámetros Orbax/OCDBT en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Presupuesto de 200 tokens para instrucción de tarea y estado del robot discretizado |
| Tipos de cuantizacion | no disponible (checkpoints en precisión nativa Orbax; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | en |
| Licencia | gemma (términos Gemma heredados del modelo base) |
| Formato de pesos | Orbax/OCDBT (`params/` por cada checkpoint) con `norm_stats.json` en `assets/mmbh/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es π0.5, un modelo vision-language-action de Physical Intelligence que combina un backbone de visión-lenguaje con una cabeza de acciones y que en este caso se emplea para manipulación móvil. El ajuste fino se realizó por clonación de comportamiento (behavior cloning) sobre los pesos nativos `pi05_base` de Physical Intelligence, sin RLHF ni DPO documentados. Cada política se entrenó durante 30.000 actualizaciones con tamaño de lote global 80, con un calentamiento de la tasa de aprendizaje hasta 2,5 × 10⁻⁵ durante las primeras 1.000 actualizaciones y un decaimiento coseno hasta 2,5 × 10⁻⁶; el checkpoint publicado corresponde al paso 29.999.

La entrada del modelo es multimodal: instrucción textual de la tarea, imagen frontal, imagen de muñeca y estado propioceptivo de 20 dimensiones. La salida es un horizonte de acción de diez pasos con vectores de 12 dimensiones. Las cinco variantes (F, C, G, S y MIX) se entrenaron con demostraciones que encarnan preferencias de proceso distintas: agrupar objetos por uso complementario (F), agrupar por categoría semántica antes de guardar (C), priorizar objetos accesibles y minimizar desplazamientos y reagarres (G), atender riesgos pronto y mantener objetos en posiciones intermedias seguras (S), y una mezcla balanceada de las cuatro anteriores (MIX). Cada directorio es un checkpoint de inferencia OpenPI independiente con su propia normalización de estadísticas.

## Capacidades

- Control de robot móvil Franka en el simulador RoboCasa a partir de instrucciones en lenguaje natural.
- Generación de acciones continuas de 12 dimensiones con horizonte de 10 pasos por consulta.
- Fusión de percepción visual (imagen frontal y de muñeca) con estado propioceptivo de 20 dimensiones.
- Ejecución de tareas de ordenación doméstica ("tidy the kitchen") con distintas preferencias de proceso.
- Aprendizaje y reproducción de preferencias de comportamiento: funcional, categórica, codiciosa y de seguridad.
- Política mixta capaz de operar bajo una preferencia por escena con muestreo balanceado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del horizonte de acción de 10 pasos.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: no se documentan modo thinking, visión general, audio ni decodificación especulativa.

## Casos de uso

- Investigación en preferencias de comportamiento: comparar las políticas F, C, G y S frente a la mixta MIX para estudiar si la clonación de comportamiento preserva preferencias de proceso y no solo el éxito de la tarea. El conjunto de cinco checkpoints está diseñado exactamente para este análisis.
- Reproducción de experimentos del paper PAMM: cargar cada checkpoint en el entorno OpenPI JAX y ejecutar rollouts en RoboCasa con las mismas condiciones de entrenamiento (paso 29.999, lote 80) para validar los resultados publicados.
- Evaluación de robustez de políticas VLA: alimentar observaciones del simulador con variaciones de iluminación, posiciones de objetos o instrucciones para medir la degradación de cada preferencia.
- Estudio de seguridad en manipulación: usar la política S (Safety) como referencia de comportamiento conservador y comparar sus decisiones de colocación intermedia frente a las demás variantes.
- Benchmark de eficiencia en manipulación móvil: emplear la política G (Greedy) para medir métricas de desplazamiento, número de reagarres y tiempo de ejecución en tareas de ordenación.
- Base para ajuste fino posterior: partir de cualquiera de los cinco checkpoints como inicialización para nuevas tareas de manipulación móvil en Franka, aprovechando que cada directorio es un checkpoint OpenPI autónomo con su `norm_stats.json`.
- Docencia y divulgación en robótica de imitación: usar el ejemplo de carga (`pamm_policy.py` con observación de ceros) para verificar la interfaz y explicar el flujo observación-acción de un VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 62,2 GB e incluye cinco checkpoints completos, por lo que cada checkpoint individual requiere una fracción de ese tamaño que no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; el stack es JAX/OpenPI, por lo que se espera compatibilidad con GPUs NVIDIA con soporte CUDA, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: entorno OpenPI JAX (repositorio de Physical Intelligence, commit 215abfb), con carga mediante `pamm_policy.load_policy` y descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAMM Franka Simulation · π0.5 | VLA ajustado para RoboCasa/Franka | no disponible | 200 tokens (instrucción + estado) | gemma | Hugging Face, 0 descargas |
| π0.5 base (Physical Intelligence) | VLA base | no disponible | no disponible | no disponible en esta ficha | Checkpoints OpenPI públicos |
| Políticas VLA de manipulación móvil comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el propio paper PAMM evalúa las cinco variantes entre sí, pero esos resultados no se incluyen en la model card.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para el simulador RoboCasa con un robot Franka móvil; no se documenta transferencia a hardware real.
- Solo soporta inglés; las instrucciones en otros idiomas no están cubiertas.
- El horizonte de acción es de 10 pasos y el presupuesto de contexto es de 200 tokens, lo que limita tareas de largo horizonte sin replanificación externa.
- No se documentan datos sobre sesgos, alucinación o robustez fuera de la distribución de entrenamiento.
- La licencia es Gemma, heredada del modelo base; es necesario revisar `LICENSE_GEMMA.txt` para confirmar las restricciones de uso comercial antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El acceso al repositorio requiere autenticación con una cuenta de Hugging Face con permisos, según las instrucciones de carga.
- No se documentan variantes cuantizadas, por lo que el despliegue en hardware limitado no está soportado de forma nativa.
- El ejemplo de la model card usa una observación de ceros únicamente para verificar la interfaz; no constituye una validación funcional de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pamm-project/pamm-franka-simulation-pi0.5
- Paper PAMM (arXiv:2612.02116): https://arxiv.org/abs/2612.02116
- Versión HTML del paper: https://arxiv.org/html/2612.02116v1
- Página del proyecto PAMM: https://hcplab-sysu.github.io/PAMM/
- Código PAMM en GitHub: https://github.com/HCPLab-SYSU/PAMM
- Paper π0.5 (arXiv:2504.16054): https://arxiv.org/abs/2504.16054
- Checkpoints base OpenPI: https://github.com/Physical-Intelligence/openpi#model-checkpoints
- Instalación del entorno OpenPI JAX: https://github.com/Physical-Intelligence/openpi/tree/215abfb217dbac7d5f1273282331b9b1866c0479#installation
- Términos Gemma: ./LICENSE_GEMMA.txt (en el repositorio del modelo)
