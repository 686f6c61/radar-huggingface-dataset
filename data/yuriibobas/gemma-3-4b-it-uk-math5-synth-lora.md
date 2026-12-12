# yuriibobas/gemma-3-4b-it-uk-math5-synth-lora

## Resumen

El modelo `gemma-3-4b-it-uk-math5-synth-lora` es un adaptador LoRA desarrollado por el usuario yuriibobas sobre el modelo base `google/gemma-3-4b-it`. Su propósito es resolver problemas de matemáticas de quinto de primaria en ucraniano, un nicho muy concreto que el modelo base no cubre con precisión suficiente. El adaptador se entrenó con una combinación de datos reales y sintéticos generados automáticamente, empleando destilación desde el modelo profesor Qwen3-4B para filtrar soluciones correctas.

El proyecto se enmarca en el contexto del curso UCU AI 2026 (tarea 4) y constituye un experimento bonus sobre el uso de datos sintéticos para mejorar la precisión en tareas matemáticas de dominio específico. No es un modelo autónomo, sino un adaptador PEFT que requiere cargar el modelo base Gemma 3 de 4.000 millones de parámetros y aplicar los pesos LoRA encima. El repositorio ocupa 0,2 GB, lo que corresponde únicamente a los pesos del adaptador.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de ajuste fino eficiente con QLoRA y Unsloth sobre hardware de consumo (una única GPU T4); por otro lado, muestra una metodología reproducible para generar datos sintéticos y validar su impacto frente a entrenar solo con datos reales. La licencia Gemma del modelo base condiciona cualquier uso derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base google/gemma-3-4b-it) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso max length 1024 |
| Tipos de cuantizacion | Entrenado con QLoRA (base en 4 bits); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Ucraniano (uk); el modelo base soporta multilingue |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre la arquitectura transformer decoder-only de Gemma 3, en su variante de 4.000 millones de parámetros con instrucciones (it). El ajuste se realizó con QLoRA, es decir, el modelo base se cuantizó a 4 bits y se entrenaron matrices de bajo rango con r=16 y alpha=32. El entrenamiento empleó Unsloth y el SFTTrainer de TRL, con la función de pérdida calculada únicamente sobre la respuesta, 2 épocas, tasa de aprendizaje 0,0002, batch efectivo de 8 y longitud máxima de 1024 tokens. Todo el proceso se completó en una única GPU T4 en 79,4 minutos, con una pérdida final de 0,106.

Los datos de entrenamiento combinan 2.219 problemas reales (del dataset Kmit Math 5, licencia CC BY 4.0, excluyendo las 400 muestras de validación) y 3.430 problemas sintéticos generados con scripts de Python propios que cubren 29 habilidades distintas. Tanto los problemas reales como los sintéticos se resolvieron con el modelo profesor Qwen3-4B, y solo se conservaron aquellos cuya respuesta coincidía con la referencia o con la respuesta exacta del generador. Se emplearon dos formatos de respuesta: cadena de pensamiento en ucraniano terminada en `Відповідь: <число>` y un programa de Python que almacena la variable `answer`. Esta doble formulación permite evaluar estrategias de razonamiento tipo CoT y tipo PoT (program-of-thought).

## Capacidades

- Resolución de problemas matemáticos de quinto de primaria redactados en ucraniano, con respuesta numérica final.
- Generación de cadenas de pensamiento (CoT) en ucraniano que concluyen con el formato `Відповідь: <número>`.
- Generación de programas de Python que calculan y almacenan la respuesta en una variable `answer` (estrategia PoT).
- Razonamiento aritmético multi-paso dentro del dominio de problemas escolares.
- Soporte de conversación multi-turno heredado del modelo base Gemma 3.
- Capacidades multilingües del modelo base, aunque el ajuste está orientado exclusivamente al ucraniano.
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información proporcionada.

## Casos de uso

- Tutoría automática de matemáticas en ucraniano: el adaptador permite a una aplicación educativa resolver problemas de quinto de primaria y mostrar el razonamiento paso a paso en ucraniano, con una precisión validada del 97-98 % en el conjunto de validación de 400 problemas.
- Generación de soluciones verificables: la variante PoT produce código Python ejecutable que calcula la respuesta, lo que permite validar automáticamente cada solución antes de mostrarla al usuario.
- Evaluación y corrección de deberes: integrado en un pipeline que recibe el enunciado y la respuesta del alumno, el modelo puede generar la solución de referencia y comparar el resultado numérico.
- Creación de material didáctico: el modelo puede generar variantes de problemas y sus soluciones para profesores que necesiten ampliar bancos de ejercicios, aprovechando el formato CoT en ucraniano.
- Investigación en generación de datos sintéticos: sirve como caso de estudio reproducible para medir el impacto de datos sintéticos frente a datos reales en tareas matemáticas de dominio específico, con resultados comparativos publicados en la model card.
- Despliegue en hardware de consumo: al ser un adaptador LoRA sobre un modelo de 4.000 millones de parámetros, puede servirse en una GPU T4 o similar, lo que facilita prototipos educativos de bajo coste.
- Filtrado y verificación de soluciones: la doble formulación (CoT y PoT) permite usar la respuesta del programa Python como mecanismo de consenso para descartar cadenas de razonamiento inconsistentes.

## Benchmarks y rendimiento

La model card proporciona precisión de validación sobre 400 problemas del dataset Kmit Math 5:

| Estrategia | Modelo base | Solo datos reales | Real + sintetico (este adaptador) |
|---|---|---|---|
| `cot` | 83,0 % | 98,8 % | 97,2 % |
| `pot_v2` | 91,5 % | 98,2 % | 98,5 % |
| `pot_v2+cot` | 92,2 % | 98,2 % | 98,5 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB; el modelo base Gemma 3 de 4.000 millones de parámetros requiere memoria adicional.
- Entrenamiento validado en una única GPU T4 (16 GB) con QLoRA a 4 bits, en 79,4 minutos y 2 épocas.
- Inferencia en FP16: se estiman alrededor de 8-9 GB de VRAM para el modelo base de 4.000 millones de parámetros, más el adaptador.
- Inferencia en 4 bits: cabe en GPUs de consumo con 6-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 2070.
- GPUs recomendadas para producción: A100, H100 o L40S para mayor throughput; RTX 4090 para desarrollo.
- Opciones de despliegue: PEFT con Transformers, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusionan los pesos y se convierten a GGUF, y TGI.
- No se dispone de datos de latencia ni throughput medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-it-uk-math5-synth-lora | 4.000 M (base) + LoRA | No disponible | Ajuste fino matemático en ucraniano | Gemma | Hugging Face |
| google/gemma-3-4b-it | 4.000 M | No disponible en esta ficha | Modelo base multilingüe de propósito general | Gemma | Hugging Face |
| Qwen/Qwen3-4B | 4.000 M | No disponible en esta ficha | Modelo generalista usado como profesor | Apache 2.0 (según modelo) | Hugging Face |

La comparación directa con alternativas ajustadas al mismo dominio no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en problemas de matemáticas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no está evaluado.
- Los datos sintéticos no superaron a los datos reales en la estrategia CoT (97,2 % frente a 98,8 %), lo que sugiere que la ampliación sintética puede introducir ligeras regresiones en algunas estrategias.
- Riesgo de alucinación inherente al modelo base Gemma 3, especialmente en problemas fuera de la distribución de entrenamiento.
- El modelo puede producir cadenas de razonamiento plausibles pero con errores aritméticos; se recomienda validar la respuesta final, por ejemplo con la variante PoT.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos antes de un despliegue en producción.
- El repositorio no presenta descargas ni likes, lo que indica que no ha sido validado por la comunidad.
- No se documentan sesgos específicos, pero el modelo base Gemma 3 puede presentar sesgos lingüísticos y culturales heredados.
- El adaptador requiere cargar el modelo base completo, por lo que no es un artefacto autónomo.

## Enlaces

- [Hugging Face: yuriibobas/gemma-3-4b-it-uk-math5-synth-lora](https://huggingface.co/yuriibobas/gemma-3-4b-it-uk-math5-synth-lora)
- [Modelo base: google/gemma-3-4b-it](https://huggingface.co/google/gemma-3-4b-it)
- [Modelo profesor: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- Dataset Kmit Math 5 (CC BY 4.0): no disponible el enlace directo en la información proporcionada.
