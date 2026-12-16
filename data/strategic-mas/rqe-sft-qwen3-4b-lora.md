# strategic-mas/rqe-sft-qwen3-4b-lora

## Resumen

rqe-sft-qwen3-4b-lora es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3-4B, publicado por strategic-mas. Su tarea es muy específica: calcular el equilibrio de respuesta cuántica con aversión al riesgo (risk-averse quantal response equilibrium, RQE) de juegos de N jugadores descritos en texto, con tablas de pagos en palabras, de 2 a 6 jugadores y 2 a 5 opciones, incluyendo juegos de suma por pares. El modelo escribe la traza de iteración del solver (una línea cada 25 pasos con su propia estrategia, la de cada rival y su conjetura pesimista sobre cada rival) y termina con una línea del tipo `Final: A p, B q, ...`.

El adaptador se entrenó con 128.000 problemas de 9 clases de juego (adoption de 3, 4 y 5 opciones, consensus de 3, 4 y 5, hawk-dove, matching pennies y stag hunt), con parámetros de aversión al riesgo tau y ruido de decisión eps por problema sujetos a la condición de N jugadores tau * eps >= N - 1 de Mazumdar et al. (2024). Las etiquetas provienen del algoritmo de gradiente RQE de los autores en su forma por oponente, con un gap exacto menor que 0,05 para cada jugador.

Es relevante ahora porque demuestra que un modelo de 4.000 millones de parámetros con un LoRA de rango 32 puede resolver un problema de teoría de juegos numéricamente exigente con trazas explícitas, alcanzando un 91,3% de acierto global en el examen de 2.414 ítems en el paso 5.000, frente al 5,2% de Qwen3-30B-A3B sin entrenar. Es un artefacto de investigación, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r = 32, alpha = 64 |
| Parametros activos | no disponible |
| Longitud de contexto | 12.288 tokens (longitud máxima de entrenamiento, sin truncar filas) |
| Tipos de cuantizacion | no disponible (adaptador en safetensors; el modelo base admite las cuantizaciones de Qwen3-4B) |
| Idiomas soportados | no disponible (la tarea es en inglés por la descripción de los juegos) |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA); compatible con fusión en bf16 sobre Qwen3-4B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros, mediante LoRA con rango 32, alpha 64 y dropout 0,05 en todas las capas lineales. El entrenamiento usa AdamW con learning rate 1e-4, 400 pasos de warm-up seguidos de decaimiento coseno hasta 0, batch de 16 (8 GPU x 2 filas) y 8.000 pasos, equivalentes a una pasada completa sobre los datos. Se ejecutó en 8 x NVIDIA L40S durante 17,3 horas (7,8 s/paso). Los hiperparámetros exactos están en `training_config.json` dentro del repositorio.

Los datos de entrenamiento son 128.000 problemas generados en 9 clases de juego, con tau y eps muestreados por problema bajo la condición tau * eps >= N - 1, y etiquetas producidas por el algoritmo de gradiente RQE en su forma por oponente. La innovación técnica no está en la arquitectura sino en el formato de salida: el modelo emite una traza de iteración del solver cada 25 pasos, lo que actúa como razonamiento intermedio verificable, y cierra con la estrategia final por jugador. El examen de evaluación exige que el gap exacto de RQE de cada asiento sea menor que 0,05 frente a las respuestas de los demás asientos, con la regla de suma corregida (las probabilidades deben sumar 1 con tolerancia de 0,002 y margen de 1e-9 en coma flotante).

## Capacidades

- Cálculo de equilibrios RQE de juegos de N jugadores descritos en texto, con tablas de pagos en palabras, para 2 a 6 jugadores y 2 a 5 opciones, incluyendo juegos de suma por pares.
- Generación de trazas de iteración del solver (estrategia propia, estrategia de cada rival y conjetura pesimista sobre cada rival, una línea cada 25 pasos).
- Salida final estructurada del tipo `Final: A p, B q, ...` con las probabilidades de cada jugador.
- Generalización a tamaños de juego no vistos: 7 a 10 jugadores, con hasta 99,5% de acierto en el paso 1.000 y 91,2% en el paso 8.000.
- Generalización parcial a tipos de juego no vistos (55,4% a 68,2% según el paso).
- Capacidades generales residuales del modelo base medidas en el paso 3.000: GPQA 27,3%, GSM8K 88,6%, LiveCodeBench 31,1%, MATH-500 70,0%, MMLU 68,4%.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en teoría de juegos computacional: el modelo sirve como solver aproximado de RQE para experimentos donde se necesita una línea base rápida frente a un solver de gradiente iterativo, con la ventaja de que la traza de iteración permite inspeccionar la convergencia.
- Generación de datos sintéticos para entrenar otros modelos: las trazas de solver y las estrategias finales pueden usarse como etiquetas de razonamiento intermedio para destilar capacidades estratégicas en modelos más pequeños.
- Evaluación de modelos estratégicos: el examen de 2.414 ítems con gap exacto menor que 0,05 es un banco de pruebas reproducible para comparar si un modelo razona estratégicamente o solo aplica una regla de aversión al riesgo individual.
- Análisis de mecanismos de subasta y adopción: los juegos de tipo adoption y consensus modelan decisiones de coordinación con múltiples opciones, aplicables a estudios de adopción de estándares o protocolos.
- Simulación de negociación multiagente en entornos de laboratorio: con 2 a 6 jugadores y hasta 5 opciones, el modelo puede generar estrategias de equilibrio para matrices de pagos pequeñas en prototipos de simulación.
- Docencia y verificación de soluciones: la salida estructurada `Final: A p, B q, ...` permite corregir automáticamente ejercicios de equilibrio en cursos de teoría de juegos, comparando el gap exacto contra la solución de referencia.
- Estudio de robustez a escala: la evaluación en 7 a 10 jugadores (tamaño no visto) permite medir cómo degrada el razonamiento estratégico al crecer el número de asientos, un caso de uso directo en investigación sobre escalabilidad de equilibrios.

## Benchmarks y rendimiento

Evaluación sobre 2.414 ítems de examen; un ítem se aprueba cuando el gap exacto de RQE de cada asiento es menor que 0,05 frente a las respuestas de los demás asientos, con la regla de suma corregida.

| Paso SFT | Todos los ítems | Juegos entrenados 2-6 jugadores | Juegos entrenados 4-5 opciones | 7-10 jugadores (tamaño no visto) | Tipos de juego no vistos |
|---|---|---|---|---|---|
| 1.000 | 85,3% | 93,4% | 87,1% | 99,5% | 55,4% |
| 2.000 | 88,6% | 98,4% | 97,7% | 95,0% | 59,4% |
| 3.000 | 90,0% | 99,2% | 95,3% | 99,2% | 67,0% |
| 5.000 | 91,3% | 99,6% | 99,3% | 96,0% | 68,2% |
| 8.000 | 89,9% | 99,6% | 99,3% | 91,2% | 67,4% |

Líneas base en los mismos ítems: Qwen3-30B-A3B sin entrenar, 5,2%; respuesta uniforme, 40,2%. Capacidad general del paso 3.000: GPQA 27,3%, GSM8K 88,6%, LiveCodeBench 31,1%, MATH-500 70,0%, MMLU 68,4%. Los pasos recomendados por el autor son el 3.000 (mejor en tamaños no vistos) y el 5.000 (mejor global).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa una fracción pequeña del repositorio de 2,1 GB; el modelo base Qwen3-4B en bf16 requiere aproximadamente 8-9 GB de VRAM, y en cuantización de 4 bits alrededor de 2,5-3 GB. No se publican cifras oficiales de VRAM.
- GPU recomendadas: el entrenamiento se realizó en 8 x NVIDIA L40S durante 17,3 horas. Para inferencia, cualquier GPU con 8 GB o más de VRAM en bf16, o con 4 GB en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4080 o RTX 4090 con el modelo base en bf16 o cuantizado; en GPUs de 8 GB conviene cuantizar.
- Opciones de despliegue: el adaptador se carga con `PeftModel.from_pretrained(AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-4B"), "strategic-mas/rqe-sft-qwen3-4b-lora", subfolder="step-3000")` y puede fusionarse en pesos bf16. No se documentan configuraciones específicas para vLLM, llama.cpp, Ollama o TGI; al ser un LoRA sobre Qwen3-4B, son aplicables las rutas de despliegue del modelo base, pero no están verificadas en la información disponible.
- Latencia y throughput: no disponible. Solo se conoce el tiempo de entrenamiento (7,8 s/paso en 8 x L40S).

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible. Como referencia interna del propio autor, el examen incluye dos líneas base: Qwen3-30B-A3B sin entrenar (5,2%) y la respuesta uniforme (40,2%), frente al 91,3% del paso 5.000. No se dispone de datos de otros adaptadores o modelos especializados en RQE.

| Modelo | Parametros | Contexto | Rendimiento en el examen RQE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rqe-sft-qwen3-4b-lora (paso 5.000) | 4B + LoRA r=32 | 12.288 tokens | 91,3% global | MIT | Hugging Face |
| Qwen3-30B-A3B sin entrenar | 30B (MoE) | no disponible | 5,2% | no disponible | Hugging Face |
| Respuesta uniforme (línea base) | no aplica | no aplica | 40,2% | no aplica | no aplica |

## Limitaciones y advertencias

- Los tipos de juego no vistos solo alcanzan entre el 55% y el 68% de acierto, lo que indica una generalización limitada fuera de las 9 clases de entrenamiento.
- El propio autor advierte que, en la distribución actual de juegos y parámetros, una regla no estratégica (respuesta con aversión al riesgo frente a oponentes uniformemente aleatorios) también aprueba el 99,9% del examen; por tanto, el examen todavía no separa la aversión al riesgo estratégica de la aversión al riesgo de un solo agente.
- El rendimiento en capacidad general es modesto: GPQA 27,3%, LiveCodeBench 31,1%, MMLU 68,4% en el paso 3.000. No es un modelo apto para tareas generales de razonamiento, código o conocimiento.
- El paso 8.000 empeora respecto al 5.000 en el global (89,9% frente a 91,3%) y en tamaños no vistos (91,2% frente a 96,0%), lo que sugiere sobreajuste tras la primera pasada sobre los datos.
- La salida depende de un formato estricto (`Final: A p, B q, ...`) y de la regla de suma con tolerancia de 0,002; desviaciones de formato pueden invalidar la evaluación.
- El modelo está entrenado para juegos de 2 a 6 jugadores y 2 a 5 opciones; fuera de ese rango el comportamiento no está garantizado.
- Es un artefacto de investigación sin garantía; el código del entorno se anunció como "to be released with the environment repository" y no consta publicado.
- No se documentan sesgos conocidos ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- La licencia MIT permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/strategic-mas/rqe-sft-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Referencia citada en la model card: Mazumdar et al. 2024 (condición de N jugadores tau * eps >= N - 1); no se proporciona URL en la información disponible.
- Repositorio de código del entorno: anunciado como "to be released", sin URL disponible.
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
