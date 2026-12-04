# nvlinh1010/starvla-qwen3vl-2b-libero-goal-vi

## Resumen

StarVLA Qwen3-VL-2B (OFT) es un modelo de visión-lenguaje-acción (VLA) para robótica, obtenido mediante fine-tuning completo del modelo base Qwen/Qwen3-VL-2B-Instruct con una cabeza de acción OFT (Optimization-based Fine-Tuning) sobre el conjunto de tareas LIBERO-Goal. Lo desarrolla el usuario nvlinh1010 en el contexto de StarVLA, un framework de investigación que adapta modelos de visión-lenguaje a la generación de acciones motoras. El modelo resuelve el problema de controlar un brazo robótico a partir de instrucciones en lenguaje natural, produciendo trayectorias de acción a partir de observaciones visuales.

Su relevancia principal reside en el soporte multilingüe: aunque el entrenamiento parte de instrucciones en inglés, se ha aumentado con instrucciones en vietnamita (con y sin diacríticos, y con errores tipográficos), lo que eleva la tasa de éxito en ese idioma del 25 % al 98 % en LIBERO-Goal, manteniendo el 97 % en inglés. El checkpoint ocupa unos 5 GB e incluye el modelo de 2 000 millones de parámetros más la cabeza de acción, y requiere el código de StarVLA y la configuración del modelo base para cargarse.

Se trata de un modelo de nicho orientado a investigación en robótica y a experimentación con instrucciones multilingües, no a despliegue general de propósito. La licencia Apache 2.0 facilita su reutilización, aunque el alcance funcional está limitado a las diez tareas de LIBERO-Goal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): Qwen3-VL-2B-Instruct + cabeza de acción OFT |
| Parametros totales | 2 000 millones (modelo base) mas cabeza de acción (no disponible el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en pytorch_model.pt, sin versiones GGUF publicadas) |
| Idiomas soportados | vi, en |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint StarVLA de ~5 GB) |

## Arquitectura y entrenamiento

El modelo combina el backbone de visión-lenguaje Qwen3-VL-2B-Instruct con una cabeza de acción OFT que transforma las representaciones del modelo en comandos motores. El fine-tuning es completo (full fine-tune) sobre el modelo StarVLA QwenOFT, no un ajuste de adaptadores. El entrenamiento se realizó sobre LIBERO-Goal, un benchmark de manipulación robótica con diez tareas de objetivo, usando instrucciones en inglés junto con un aumento de datos en vietnamita que incluye variantes con diacríticos, sin diacríticos y con errores tipográficos, con semilla 0.

La innovación principal es el aumento multilingüe de instrucciones, que permite al modelo interpretar comandos en vietnamita con una degradación mínima del rendimiento respecto al inglés. Las frases de test son paráfrasis cercanas a las de entrenamiento, no instrucciones completamente nuevas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de acciones motoras a partir de observaciones visuales e instrucciones de texto en un entorno de manipulación robótica.
- Comprensión de instrucciones en inglés y vietnamita, incluyendo variantes sin diacríticos y con errores tipográficos.
- Ejecución de las diez tareas definidas en LIBERO-Goal.
- Procesamiento de entrada visual y textual combinada (visión-lenguaje) heredado de Qwen3-VL-2B-Instruct.
- No dispone de soporte documentado de tool calling, function calling ni razonamiento multi-paso en el contexto robótico.
- No se documentan capacidades de audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación robótica: permite evaluar el efecto del aumento de datos multilingües en políticas VLA sobre el benchmark LIBERO-Goal, sirviendo como referencia reproducible con semilla fija.
- Control de brazo robótico por voz o texto en vietnamita: el modelo interpreta comandos con o sin diacríticos, útil para operadores que escriben de forma informal o con teclados sin acentos.
- Evaluación comparativa de robustez lingüística: sirve para medir la caída de rendimiento ante instrucciones vacías (10 %) frente a instrucciones válidas, informando sobre la sensibilidad del modelo a entradas degeneradas.
- Reproducción de experimentos StarVLA: el checkpoint incluye config.yaml y dataset_statistics.json, lo que facilita repetir el pipeline de entrenamiento y comparar variantes.
- Prototipado de interfaces humano-robot en entornos académicos: con el notebook de demostración en molab se puede probar el modelo sin infraestructura propia.
- Estudio de transferencia de idioma en políticas motoras: el modelo demuestra que el aumento de datos en un idioma de bajos recursos puede igualar el rendimiento del inglés (98 % frente a 97 %) sin degradación apreciable.

## Benchmarks y rendimiento

Resultados de tasa de éxito en LIBERO-Goal (n = 100), según la model card:

| Condición de instrucción | Modelo solo inglés | Este modelo |
|---|---|---|
| Inglés | 97 | 97 |
| Vietnamita (Google) | 25 | 98 |
| Vietnamita estilo usuario | 26 | 98 |
| Sin diacríticos | 12 | 86 |
| Con errores tipográficos | 21 | 94 |
| Sin diacríticos + errores tipográficos | 10 | 90 |
| Instrucción vacía | 11 | 10 |

No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~5 GB en precisión completa; se estima un mínimo de 6-8 GB de VRAM para cargar el modelo, aunque no se especifica oficialmente.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPUs de consumo como RTX 3090 o RTX 4090 (24 GB), así como en A100 o H100.
- Cabe en GPU de consumo: probablemente sí, en modelos con 8 GB o más de VRAM, aunque no está confirmado.
- Opciones de despliegue: requiere el código de StarVLA y la configuración de Qwen/Qwen3-VL-2B-Instruct; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LIBERO-Goal (inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (StarVLA Qwen3-VL-2B OFT) | 2 000 M + cabeza | no disponible | 97 % | Apache 2.0 | Hugging Face |
| Modelo solo inglés (referencia de la model card) | 2 000 M + cabeza | no disponible | 97 % | no disponible | no disponible |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2 000 M | no disponible | no aplica (no es VLA) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos VLA comparables (OpenVLA, RT-2, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo conoce las diez tareas de LIBERO-Goal; no generaliza a otras tareas robóticas ni a entornos distintos.
- Las frases de test son paráfrasis cercanas a las de entrenamiento, por lo que el rendimiento en instrucciones genuinamente nuevas no está validado.
- Ante instrucciones vacías el rendimiento cae al 10 %, lo que indica que no maneja bien entradas degeneradas.
- El rendimiento en vietnamita sin diacríticos (86 %) y con errores tipográficos (94 %) es inferior al de instrucciones bien formadas (98 %).
- Riesgo de alucinación de acciones no validado; no se documentan evaluaciones de seguridad.
- Requiere el código de StarVLA y la configuración del modelo base para cargarse, lo que añade complejidad de despliegue.
- No se documentan sesgos específicos, pero al derivar de Qwen3-VL puede heredar los del modelo base.
- Uso comercial permitido por Apache 2.0, aunque el alcance práctico está limitado a investigación en robótica.

## Enlaces

- Hugging Face: https://huggingface.co/nvlinh1010/starvla-qwen3vl-2b-libero-goal-vi
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Notebook de demostración (molab): https://github.com/nguyenvanlinh3505/robotics-thesis/tree/demo/standalone
