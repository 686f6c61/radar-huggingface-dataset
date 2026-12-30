# wangchong123321/HARP-Math-Qwen3-8B-DPO-Random

## Resumen

HARP-Math-Qwen3-8B-DPO-Random es un ajuste fino derivado de `Qwen/Qwen3-8B-Base`, publicado por el usuario wangchong123321 dentro del proyecto HARP-Math. El modelo está especializado en una tarea muy concreta: la generación de problemas de matemáticas de bachillerato chino bajo cuatro restricciones simultáneas (punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH), con salida estructurada en enunciado, desarrollo y respuesta.

El entrenamiento sigue una cadena de dos etapas: primero un ajuste supervisado (SFT) sobre 25.021 ejemplos y después un DPO con 1.500 pares de preferencia. La particularidad de esta variante es que la construcción de los pares es aleatoria (se toman dos de cinco candidatos generados para una misma condición y se decide al azar cuál es el elegido y cuál el rechazado), por lo que funciona como línea base de ablación frente a la variante principal del proyecto, que usa emparejamiento mediante revisión agéntica.

Con 8.190.735.360 parámetros y pesos fusionados en bf16, el modelo se carga directamente con `transformers` sin necesidad de aplicar adaptadores. Su relevancia práctica es acotada: sirve para investigar el efecto del emparejamiento en DPO y para tareas de generación de ítems matemáticos en chino, no como modelo generalista de razonamiento matemático ni de resolución de problemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, derivado de Qwen/Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el entrenamiento DPO uso LoRA r16 con cuantizacion 4-bit NF4) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, fusionados) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B-Base`, un transformer decoder-only denso de 8,19 mil millones de parámetros. Sobre esa base se aplica un ajuste supervisado con 25.021 ejemplos del proyecto HARP-Math y, a continuación, un DPO con 1.500 pares de preferencia generados bajo 1.500 condiciones idénticas a las de la variante principal. La configuración DPO es compartida con el método principal: LoRA de rango 16, cuantización 4-bit NF4, beta = 0,1 y una sola época.

La única diferencia respecto a la variante principal es el criterio de construcción de pares: aquí se seleccionan al azar dos de los cinco candidatos disponibles para cada condición y se asigna aleatoriamente el rol de elegido y rechazado. Las puntuaciones de los cinco candidatos en siete dimensiones, que provienen de un juez denominado GPT-6.1 Sol, están publicadas en el repositorio de datos. Este diseño convierte el modelo en un control experimental: cualquier ganancia observada frente a un SFT puro atribuible a la señal de preferencia queda contaminada por ruido de etiqueta deliberado, y permite medir cuánto aporta el emparejamiento inteligente frente al aleatorio. Los adaptadores LoRA se han fusionado en los pesos finales en bf16.

## Capacidades

- Generación de texto en chino orientada a la creación de problemas de matemáticas de bachillerato.
- Generación condicionada por cuatro restricciones simultáneas: punto de conocimiento, nivel de dificultad, competencia matemática y categoría de tarea MATH.
- Salida estructurada con tres secciones (enunciado, desarrollo y respuesta) y cierre con el marcador literal `【命题结束】`.
- Conversación con plantilla de chat Qwen; ajustes recomendados de muestreo: temperature 0,8 y max_new_tokens 4096.
- No está entrenado como resolvedor general de matemáticas: la tarea objetivo es la formulación de problemas, no su resolución.
- Soporte de tool calling, function calling y modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Generación de bancos de ejercicios para preparación de exámenes de acceso a la universidad en China: el modelo produce ítems etiquetados por dificultad y competencia, lo que permite filtrar y balancear un banco por categorías sin anotación manual posterior.
- Investigación sobre DPO y calidad de pares de preferencia: al ser un control con emparejamiento aleatorio, sirve como referencia cuantitativa para medir el efecto de estrategias de emparejamiento más sofisticadas en la misma base y con el mismo presupuesto de datos.
- Evaluación de jueces automáticos: los datos asociados incluyen puntuaciones de siete dimensiones de un juez externo, de modo que el modelo permite estudiar la correlación entre esas puntuaciones y el comportamiento downstream tras el DPO.
- Aumento de datos para ajuste supervisado: los problemas generados con formato consistente pueden alimentar pipelines de destilación o de entrenamiento de modelos más pequeños dedicados a matemáticas en chino.
- Construcción de conjuntos de evaluación controlados: al fijar punto de conocimiento y dificultad como condiciones de entrada, se pueden generar ítems paralelos para pruebas de robustez o de evaluación adaptativa.
- Prototipado de asistentes docentes en chino: un profesor puede solicitar ejercicios ajustando el nivel y la competencia objetivo, y obtener el desarrollo y la respuesta junto al enunciado.
- Filtrado y limpieza de corpus educativos: el modelo puede usarse como generador de referencia para comparar y detectar ítems mal etiquetados en conjuntos existentes por punto de conocimiento o dificultad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: con 8,19 mil millones de parámetros, los pesos ocupan aproximadamente 16,4 GB, más la caché KV; se recomienda al menos 24 GB de VRAM para ejecución holgada.
- Cuantización a 8 bits: en torno a 9 GB de VRAM; a 4 bits, en torno a 5-6 GB, aunque el autor ha publicado únicamente los pesos en bf16 y no facilita cuantizaciones listas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para servicio; RTX 4090 (24 GB) para bf16 en una sola tarjeta.
- GPU de consumo: cabe en RTX 4090 en bf16 y en tarjetas de 12-16 GB si se aplica cuantización a 4 u 8 bits mediante herramientas externas.
- Despliegue: `transformers` (soporte nativo, `torch_dtype="bfloat16"` y `device_map="auto"`), text-generation-inference por compatibilidad declarada; vLLM, llama.cpp o Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. En la model card no se publican mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Observaciones |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-DPO-Random | 8,19 B | No disponible | Generacion de problemas de matematicas en chino (DPO aleatorio) | Apache 2.0 | Metadatos publicados: 97 descargas, 0 likes |
| Qwen3-8B-Base | 8,19 B | No disponible en la fuente | Modelo base generalista | Apache 2.0 | Punto de partida del ajuste; sin especializacion en generacion de problemas |
| HARP-Math SFT (variante intermedia) | 8,19 B | No disponible | Generacion de problemas de matematicas en chino | No disponible | Estado previo al DPO; referencia natural para medir el efecto del emparejamiento |
| HARP-Math, metodo principal con emparejamiento agentico | 8,19 B | No disponible | Generacion de problemas de matematicas en chino (DPO con pares seleccionados) | No disponible | La comparacion directa que motiva esta variante aleatoria |

La comparación cuantitativa de rendimiento entre estas variantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un control experimental con emparejamiento de preferencias aleatorio: la señal de DPO contiene ruido por diseño, por lo que no debe esperarse que supere sistemáticamente a la variante SFT.
- Ámbito restringido a matemáticas de bachillerato chino con cuatro condiciones de entrada; fuera de ese dominio su comportamiento no está caracterizado.
- No es un modelo de resolución de problemas matemáticos, aunque la salida incluya un desarrollo y una respuesta.
- Idioma: únicamente chino según los metadatos; no hay evaluación publicada en castellano ni en otros idiomas.
- Las preferencias se derivaron de un juez automático (GPT-6.1 Sol) con siete dimensiones, por lo que existe ruido de juicio heredado que no puede eliminarse con este diseño.
- Riesgo de alucinación en contenido matemático: no se han publicado evaluaciones de exactitud de enunciados ni de coherencia del desarrollo.
- Licencia Apache 2.0 permite uso comercial del modelo, pero la model card no documenta restricciones adicionales ni procedencia de los datos de entrenamiento más allá del recuento de pares.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con entradas largas.
- Repositorio reciente (creado el 8 de diciembre de 2026) y con adopción baja (97 descargas, 0 likes); sin comunidad que haya validado su funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-DPO-Random
- Dataset asociado (1.500 pares de preferencia y puntuaciones en siete dimensiones de cinco candidatos): https://huggingface.co/datasets/wangchong123321/HARP-Math-DPO-1500
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
