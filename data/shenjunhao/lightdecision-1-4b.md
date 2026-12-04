# shenjunhao/lightdecision-1-4b

## Resumen

LightDecision-1 4B es un modelo multimodal de decisión probabilística desarrollado por el autor shenjunhao. A diferencia de un modelo generativo convencional, recibe un estado visual o textual, una consulta y un conjunto de opciones redactadas en lenguaje natural, y devuelve una probabilidad para cada opción en un único forward pass. La misma interfaz permite elegir una acción, comparar respuestas o aplicar una rúbrica de evaluación.

El modelo parte de Qwen3.5-4B mediante fine-tuning y se distribuye con licencia MIT, lo que facilita su uso comercial. Su enfoque de "vocabulario abierto" implica que las opciones no están restringidas a un conjunto predefinido de etiquetas, sino que se expresan libremente en lenguaje natural. Esto lo orienta a tareas de agente, entornos interactivos y evaluación automática.

Con 4B parámetros y un repositorio de 9,1 GB en safetensors, está pensado para desplegarse en hardware moderado. Su relevancia actual radica en ofrecer una alternativa pequeña y abierta a los modelos de decisión propietarios, con resultados publicados en benchmarks de interacción visual y entornos encarnados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tuning de Qwen3.5-4B) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye como un fine-tuning de Qwen/Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto. La innovación principal no reside en la arquitectura base, sino en la formulación de la tarea: en lugar de generar texto libre, el modelo puntúa un conjunto de opciones en lenguaje natural y devuelve una distribución de probabilidad sobre ellas en un solo forward pass. Esta formulación de "modelo de decisión de vocabulario abierto" permite reutilizar la misma interfaz para selección de acciones, comparación de respuestas y evaluación con rúbricas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card referencia el paper arXiv:2611.37375, donde presumiblemente se detalla el procedimiento, pero los datos no están incluidos en la información proporcionada.

## Capacidades

- Decisión probabilística sobre conjuntos de opciones en lenguaje natural, devolviendo una probabilidad por opción.
- Procesamiento multimodal imagen-texto: acepta estados visuales además de textuales.
- Selección de acciones en entornos interactivos y de agente.
- Comparación de respuestas y aplicación de rúbricas de evaluación.
- Soporte de vocabulario abierto: las opciones no están limitadas a etiquetas predefinidas.
- Evaluación en entornos encarnados (EmbodiedBench-ALFRED, EmbodiedBench-Habitat).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio especial: no disponible salvo la entrada imagen-texto indicada.

## Casos de uso

- Selección de acciones en agentes autónomos: dado un estado visual del entorno y un conjunto de acciones candidatas, el modelo devuelve la probabilidad de cada una, lo que permite un bucle de decisión con incertidumbre cuantificada.
- Evaluación automática de respuestas: se pueden comparar varias respuestas candidatas a una misma consulta y obtener una puntuación probabilística, útil en pipelines de control de calidad de datos sintéticos.
- Rúbricas de evaluación en producción: el modelo aplica criterios redactados en lenguaje natural sobre pares consulta-respuesta, lo que simplifica la integración de evaluadores automáticos sin entrenamiento adicional.
- Robótica y entornos encarnados: los resultados en EmbodiedBench-ALFRED y Habitat sugieren su uso para decidir la siguiente acción a partir de observaciones visuales en simulación.
- Videojuegos y entornos interactivos: los resultados en GameWorld indican que puede emplearse para seleccionar la siguiente acción en un entorno con progreso medible.
- Moderación y clasificación de contenido con criterios abiertos: las opciones pueden expresar categorías de política en lenguaje natural, y el modelo devuelve la probabilidad de cada una.
- Sistemas de recomendación con justificación probabilística: dado un contexto de usuario y varias opciones de ítem, se obtiene una distribución que puede ordenarse y calibrarse.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; la negrita marca el mejor resultado por fila):

| Benchmark · metrica | LightDecision-1 4B | Qwen3.5-4B | Intern-Decision-4B | H2O-Lightning-4B |
|---|---|---|---|---|
| GameWorld · progress ↑ | **31,18** | 16,32 | 23,41 | 27,36 |
| GameWorld · success rate ↑ | **10,59** | 5,88 | 7,65 | 9,41 |
| EmbodiedBench-ALFRED · success rate ↑ | **13,33** | 0,67 | **13,33** | 9,67 |
| EmbodiedBench-Habitat · success rate ↑ | **38,67** | 5,67 | no disponible en el extracto | no disponible en el extracto |

El extracto de la model card se interrumpe durante la fila de EmbodiedBench-Habitat y no incluye el resto de tablas (posiblemente métricas de Soft Brier, latencia y Decision Index). No se han publicado en la información disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): en torno a 8-9 GB para los pesos, más overhead de activaciones y del codificador visual; se recomienda un mínimo de 12-16 GB.
- Cuantización a 8 bits: aproximadamente 4-5 GB de pesos; cuantización a 4 bits: en torno a 2,5-3 GB, aunque no se confirman formatos GGUF oficiales.
- GPU recomendadas: A100 o H100 para throughput alto; RTX 4090, RTX 3090 o L40S para despliegue en una sola GPU; RTX 4080/4070 Ti Super posible en cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB con cuantización, siempre que el pipeline multimodal lo permita.
- Opciones de despliegue: vLLM o TGI para servir el modelo en safetensors; llama.cpp/Ollama solo si existen conversiones GGUF, que no se confirman en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LightDecision-1 4B | 4B | no disponible | Decisión probabilística multimodal | MIT | Hugging Face |
| Qwen3.5-4B | 4B | no disponible | Modelo base multimodal generativo | no disponible en la información | Hugging Face |
| Intern-Decision-4B | 4B | no disponible | Modelo de decisión | no disponible en la información | no disponible en la información |
| H2O-Lightning-4B | 4B | no disponible | Modelo de decisión | no disponible en la información | no disponible en la información |

LightDecision-1 4B supera a Qwen3.5-4B en todos los benchmarks publicados, lo que indica que el fine-tuning aporta una mejora sustancial en tareas de decisión frente a su base generativa. Frente a Intern-Decision-4B empata en EmbodiedBench-ALFRED y lo supera en GameWorld y Habitat según los datos disponibles.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación: al tratarse de un modelo probabilístico sobre opciones, la calibración de las probabilidades no está verificada en la información disponible; conviene validarla en el dominio de despliegue.
- Longitud de contexto e idiomas soportados no documentados; no se puede garantizar un rendimiento multilingüe ni entradas largas.
- Aunque la licencia MIT permite uso comercial, el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar antes de producción.
- El extracto de benchmarks está incompleto; faltan métricas de calibración (Soft Brier) y latencia que son críticas para decidir su uso en producción.
- No se confirman conversiones GGUF ni soporte en llama.cpp/Ollama, lo que limita el despliegue en entornos de solo CPU o GPU de gama baja.
- El modelo está especializado en decisión sobre opciones; no debe emplearse como generador de texto libre sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/shenjunhao/lightdecision-1-4b
- Paper: https://arxiv.org/abs/2611.37375
- Página del proyecto: https://lightdecision.github.io/
- Repositorio GitHub: https://github.com/LightDecision/lightdecision-1
