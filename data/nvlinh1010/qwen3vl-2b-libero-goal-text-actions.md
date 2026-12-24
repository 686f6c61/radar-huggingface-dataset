# nvlinh1010/qwen3vl-2b-libero-goal-text-actions

## Resumen
`nvlinh1010/qwen3vl-2b-libero-goal-text-actions` es un checkpoint de investigación publicado por el usuario nvlinh1010, consistente en un ajuste fino del modelo multimodal Qwen/Qwen3-VL-2B-Instruct sobre el conjunto de manipulación robótica LIBERO-Goal de la familia LIBERO. El autor indica que las acciones se expresan como texto plano y que el entrenamiento se realizó durante 10 épocas con semilla 0 y únicamente con instrucciones en inglés. El resultado es un modelo de 2B parámetros orientado a robótica (pipeline `robotics`) que produce salidas de acciones textuales condicionadas por instrucción y observación.

Con apenas 4,9 GB de tamaño de repositorio y un pipeline dedicado a robótica, el modelo resulta relevante principalmente como ejemplo práctico de reconversión de un VLM instructivo generalista en un generador de acciones de bajo nivel mediante texto, una tendencia creciente dentro de la robótica de código abierto para evitar cabeceras de acción específicas del robot. La licencia Apache 2.0 y lainferencia desde el modelo base Qwen3-VL-2B-Instruct facilitan su reutilización y comparación.

No obstante, se trata de un checkpoint sin evaluar, con 0 descargas y 0 reacciones en el momento de la ficha, por lo que no debe considerarse listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen/Qwen3-VL-2B-Instruct (modelo multimodal basado en transformer, herencia de la arquitectura Qwen3-VL) |
| Parametros totales | 2B (aprox., heredados del modelo base) |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones en el repositorio) |
| Idiomas soportados | Instrucciones solo en inglés |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (heredado de Qwen3-VL-2B-Instruct; el repo ocupa 4,9 GB, compatible con formatos habituales de safetensors) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-VL-2B-Instruct, un vision-language model de 2B parámetros de la familia Qwen3-VL. El ajuste fino se realizó sobre el benchmark LIBERO-Goal de manipulación robótica, reescribiendo las trayectorias de acción como cadenas de texto y entrenando durante 10 épocas con semilla 0. El autor indica que las instrucciones son exclusivamente en inglés y que se trata de un checkpoint de investigación aún no evaluado.

No se detallan en la información disponible ni el volumen de tokens de entrenamiento, ni la composición exacta del dataset (LIBERO-Goal incluye tareas de manipulación con metas específicas), ni si se aplicó RLHF/DPO u otras técnicas de alineación como SFT puro. Tampoco se documentan innovaciones técnicas adicionales más allá del propio enfoque de serialización de acciones en texto. Dado que la rama base Qwen3-VL incorpora mecánicas de razonamiento multimodal, es plausible que las capacidades subyacentes del modelo base se preserven parcialmente, pero esto no está verificado por el autor.

## Capacidades
- Generación de acciones robóticas como texto plano condicionadas por una instrucción en inglés y una observación (pipeline `robotics` en Hugging Face).
- Hereda del modelo base Qwen3-VL-2B-Instruct las capacidades de visión y lenguaje propias de un VLM de 2B parámetros, aunque no han sido verificadas en este checkpoint.
- Ajustado específicamente para tareas del benchmark LIBERO-Goal.
- No se documenta soporte de tool calling, agentes o modos de razonamiento especiales.
- No se documenta capacidad multilingüe: instrucciones solo en inglés.
- No se documenta soporte de audio ni salidas estructuradas.

## Casos de uso
- Investigación académica en robótica: sirve como línea base para estudiar la serialización de acciones como texto en VLM de tamaño pequeño (2B) frente a cabeceras discretas de acción o políticas de difusión.
- Reproducción de experimentos de LIBERO-Goal: útil para validar la influencia de la formulación textual de acciones sobre el rendimiento en tareas como cerrar un cajón o girar un pomo, dado que el autor publica la configuración de entrenamiento (10 épocas, semilla 0).
- Prototipado de interfaces "instrucción-vía-texto" en simuladores: el modelo puede integrarse en simuladores tipo MuJoCo (usados por LIBERO) para generar secuencias de acciones legibles y auditables, evitando dependencias de formatos binarios de acción.
- Evaluación de modelos VLM pequeños en dominios físicos: permite comparar Qwen3-VL-2B ajustado con alternativas como octo, OpenVLA o RT-2-X sobre el mismo conjunto de tareas.
- Punto de partida para ajustes en otros subconjuntos de LIBERO (Goal, Spatial, Object, Long): al compartir base con Qwen3-VL-2B-Instruct, se puede reutilizar la pipeline de fine-tuning sobre nuevos datasets con el mismo esquema.
- Estudio de transferencia de VLM generalistas a control de bajo nivel: se puede analizar qué porcentaje del comportamiento de manipulación proviene del modelo base y qué corresponde al ajuste fino sobre 10 épocas de LIBERO-Goal.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor describe explícitamente el checkpoint como "not evaluated yet" (sin evaluar), por lo que no hay métricas de éxito en LIBERO-Goal ni resultados de benchmarks generales como MMLU o HumanEval.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4-5 GB en FP16 para un modelo de 2B parámetros; en cuantización 4-bit (si estuviera disponible) alrededor de 1,5-2 GB.
- GPU recomendadas: GPU de consumo con al menos 8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB) para FP16; RTX 4090, A6000, A100 o H100 para procesamiento por lotes o evaluación intensiva.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más para FP16; en GPUs con 4-6 GB sería necesario recurrir a cuantización (no documentada en el repo).
- Opciones de despliegue: Hugging Face `transformers` (vía `AutoModelForVision2Seq` o clases equivalentes de Qwen3-VL); vLLM y llama.cpp si el checkpoint es compatible con esos backends (no documentado); para robótica, uso típico como política en un bucle de simulación.
- Latencia y throughput estimados: no disponibles. En un modelo de 2B en GPU de consumo típica se esperan latencias del orden de decenas de milisegundos por inferencia en FP16, pero este dato no está publicado para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvlinh1010/qwen3vl-2b-libero-goal-text-actions | ~2B | No disponible | Sin evaluar | Apache 2.0 | Repo HF (0 descargas) |
| Qwen/Qwen3-VL-2B-Instruct (base) | ~2B | No disponible en la búsqueda | No aplica (modelo generalista) | Apache 2.0 (habitual en Qwen) | Repo HF público |
| OpenVLA-7B | ~7B | No disponible | Datos publicados por el propio proyecto (referencia) | Comunitaria (Llama) | Repo HF |
| Octo (base y small) | ~27M-93M | No disponible | Datos publicados por el proyecto | Apache 2.0 | Repo HF / GitHub |

Nota: las filas de OpenVLA y Octo se incluyen como categorías de política robótica comparable; no se dispone de sus resultados verificados en LIBERO-Goal dentro de la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias
- Checkpoint de investigación sin evaluar: el autor no ha publicado métricas ni ha verificado el rendimiento en LIBERO-Goal, por lo que no hay evidencia de que la política de acción funcione correctamente.
- Restringido a instrucciones en inglés: no hay soporte documentado para otros idiomas.
- Dominio muy específico: ajustado sobre LIBERO-Goal y no validado fuera de ese conjunto, lo que limita su transferencia a tareas de manipulación distintas.
- Rendimiento en producción no garantizado: no debe desplegarse en robots reales sin evaluación exhaustiva adicional.
- No se documentan sesgos ni el riesgo de alucinación de los VLM, pero es esperable que persistan los del modelo base Qwen3-VL-2B-Instruct al no haberse aplicado técnicas explícitas de mitigación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-2B-Instruct podría tener condiciones adicionales (consultar la licencia del modelo base antes de su explotación).
- No hay evidencia de cuantizaciones oficiales publicadas; usar cuantizaciones no documentadas puede degradar el rendimiento de una política de acción ya de por sí no evaluada.
- Repo con 0 descargas y 0 likes: sin validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/nvlinh1010/qwen3vl-2b-libero-goal-text-actions
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- LIBERO (benchmark de manipulación robótica): https://libero-project.github.io/ (referencia general del benchmark)
