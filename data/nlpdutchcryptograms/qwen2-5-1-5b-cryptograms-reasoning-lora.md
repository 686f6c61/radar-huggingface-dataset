# NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora

## Resumen

`qwen2.5-1.5b-cryptograms-reasoning-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el grupo NLPDutchCryptograms en el marco de un proyecto de curso de PLN en la KU Leuven (2026-2027). El adaptador está entrenado para resolver pistas de criptogramas neerlandeses (cryptogrammen): dado un enunciado y su enumeración, el modelo produce un razonamiento breve en cuatro pasos fijos (link directo, juego de palabras, construcción y control) y termina con una línea `Antwoord:` seguida de la solución.

El objetivo del estudio no es tanto resolver criptogramas como responder a una pregunta metodológica: si incluir pasos de razonamiento en los datos de entrenamiento mejora la capacidad de un LLM para resolver este tipo de pistas. Para aislar el efecto, cada modelo base se ajusta dos veces con los mismos datos, prompt, hiperparámetros y semilla: una vez con el formato pista → respuesta y otra con pista → razonamiento → respuesta. La única diferencia es el razonamiento en el texto objetivo.

El resultado es negativo: en el conjunto de test de 100 pistas, este adaptador obtiene 0 % de exact match con decodificación greedy y 3 % de pass@20, frente al 0 % y 2 % del modelo base sin ajustar. Es decir, el adaptador reproduce el formato de razonamiento entrenado, pero a este tamaño (1.5B) ni el fine-tuning ni el razonamiento añadido permiten resolver criptogramas. El valor del artefacto es, por tanto, experimental y reproducible, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (modelo base); el adaptador LoRA ocupa 0.1 GB en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parámetros. No se especifica en la model card el rango del adaptador, los módulos objetivo ni los hiperparámetros concretos más allá de que se usaron los mismos en todas las variantes del estudio. El entrenamiento se realizó sobre el dataset NLPDutchCryptograms/DutchCryptograms-Reasoning, con el formato de prompt fijo: un mensaje de sistema en neerlandés que describe la tarea, seguido de la pista con su enumeración y la instrucción de terminar con una línea `Antwoord: <oplossing>`.

La innovación metodológica del trabajo es el diseño controlado: para cada modelo base (Qwen2.5-1.5B, 3B y 14B-Instruct, más una variante del 14B con learning rate 1e-4) se entrena un adaptador pista → respuesta y otro pista → razonamiento → respuesta con idénticos datos, prompt, hiperparámetros y semilla. El razonamiento objetivo sigue cuatro pasos fijos: "Directe link", "Woordspel", "Constructie" y "Controle". No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto en neerlandés con formato de razonamiento estructurado en cuatro pasos fijos seguido de una línea `Antwoord:`.
- Resolución de pistas de criptogramas neerlandeses (objetivo declarado), con rendimiento prácticamente nulo según los benchmarks del autor.
- Reproducción fiable del formato de salida entrenado (el autor indica que las salidas siguen el formato de razonamiento aprendido).
- Herencia de las capacidades generales del modelo base Qwen2.5-1.5B-Instruct (generación, comprensión lectora básica, multilingüismo del base), aunque el adaptador está especializado y no se documentan evaluaciones de esas capacidades tras el fine-tuning.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la model card.
- No se documenta modo thinking explícito más allá del formato de razonamiento de cuatro pasos entrenado.

## Casos de uso

- Reproducción de experimentos de investigación: el adaptador sirve para replicar el estudio sobre si el razonamiento en los datos de entrenamiento mejora la resolución de criptogramas, comparándolo con el adaptador pista → respuesta del mismo autor y con el modelo base.
- Estudio de formato de salida: útil para analizar si un modelo de 1.5B puede aprender a producir una estructura de razonamiento fija en neerlandés aunque no resuelva la tarea, comparando la tasa de seguimiento de formato entre variantes.
- Línea base negativa en evaluación de razonamiento: sirve como referencia de "razonamiento superficial" (cadena de pasos sin mejora en exact match) en trabajos sobre chain-of-thought y fine-tuning.
- Generación de datos sintéticos de razonamiento en neerlandés: el modelo produce trazas de razonamiento con la estructura entrenada que pueden usarse como material de análisis cualitativo, no como respuestas correctas.
- Docencia en PLN: ejemplo práctico de fine-tuning con PEFT sobre un modelo pequeño para ilustrar límites de escala en tareas que requieren conocimiento léxico y cultural específico.
- Evaluación de adaptadores LoRA en pipelines de Hugging Face: el adaptador, de 0.1 GB, permite probar flujos de carga con `peft` y `transformers` en entornos con recursos limitados.
- No se recomienda su uso en producción para resolver criptogramas reales: los resultados del autor (0 % exact match greedy, 3 % pass@20) no lo justifican.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index y model card), conjunto de test de 100 pistas no usadas en entrenamiento ni en selección del checkpoint. Intervalos entre corchetes: bootstrap percentil al 95 %.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-1.5B-Instruct sin fine-tuning | 0.0 [0.0, 0.0] | 7.0 | 2.0 [0.0, 5.0] |
| LoRA pista → respuesta | 1.0 [0.0, 3.0] | 13.0 | 1.0 [0.0, 3.0] |
| LoRA pista → razonamiento → respuesta (este adaptador) | 0.0 [0.0, 0.0] | 5.0 | 3.0 [0.0, 7.0] |

| Diferencia pareada (puntos porcentuales) | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +0.0 [+0.0, +0.0] | +1.0 [−2.0, +4.0] |
| Adaptador con razonamiento − adaptador pista → respuesta | −1.0 [−3.0, +0.0] | +2.0 [−2.0, +6.0] |

En validación (50 pistas, usadas para elegir checkpoint), aciertos con greedy: modelo base 0/50, pista → respuesta 0/50, pista → razonamiento → respuesta 0/50. El autor advierte que un intervalo [0.0, 0.0] no implica tasa cero real: con 100 pistas, 0 aciertos es compatible con una tasa de hasta el 3.6 % (cota superior binomial exacta al 95 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un coste mínimo (0.1 GB) sobre el modelo base de 1.5B. En fp16, el modelo base requiere aproximadamente 3 GB de VRAM; en cuantización de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1.5 GB (estimaciones estándar para un modelo de 1.5B, no declaradas en la model card).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, con holgura, incluso en configuraciones modestas.
- Opciones de despliegue: el autor probó `transformers` 5.20.2 y `peft` 0.21.3 con `torch` y `accelerate`. Al ser un adaptador PEFT, puede cargarse con `PeftModel` sobre el base; también es convertible a GGUF para llama.cpp u Ollama, aunque no se documenta ese flujo en la model card. vLLM y TGI admiten adaptadores LoRA, pero no se han publicado pruebas para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact match (criptogramas NL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B + LoRA razonamiento) | 1.5B | No disponible | 0.0 % greedy; 3.0 % pass@20 | CC BY-SA 4.0 | Hugging Face |
| qwen2.5-1.5b-cryptograms-answer-lora (mismo autor) | 1.5B | No disponible | 1.0 % greedy; 1.0 % pass@20 | CC BY-SA 4.0 (según repo del autor) | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible | 0.0 % greedy; 2.0 % pass@20 | Apache 2.0 (modelo base) | Hugging Face |
| qwen2.5-3b-cryptograms-reasoning-lora (mismo autor) | 3B | No disponible | No disponible en la información proporcionada | CC BY-SA 4.0 (según repo del autor) | Hugging Face |

La comparación relevante es interna al estudio: para el mismo modelo base, el adaptador con razonamiento no supera al adaptador pista → respuesta en exact match (−1.0 puntos) y la diferencia en pass@20 no es concluyente (+2.0 con intervalo que cruza cero). El autor señala que, para ninguno de los modelos base evaluados, añadir razonamiento mejoró el exact match en test.

## Limitaciones y advertencias

- Rendimiento nulo en la tarea objetivo: 0 % de exact match con greedy y 3 % de pass@20 en 100 pistas de test; el autor concluye que a este tamaño el fine-tuning no resuelve criptogramas.
- El adaptador reproduce el formato de razonamiento entrenado, lo que puede dar una falsa impresión de competencia: las trazas de razonamiento no correlacionan con respuestas correctas.
- Sesgos: no documentados en la model card; al heredar el modelo base, puede reproducir sesgos del corpus de Qwen2.5 y del dataset de criptogramas neerlandeses, de composición no detallada.
- Riesgo de alucinación: alto en la tarea objetivo, ya que el modelo genera respuestas plausibles pero incorrectas con formato seguro.
- Limitaciones de idioma: entrenado y evaluado solo en neerlandés; no se documenta comportamiento en otros idiomas tras el fine-tuning.
- Restricciones de licencia: CC BY-SA 4.0 implica atribución y compartir igual; para uso comercial conviene revisar además la licencia del modelo base (Apache 2.0) y las condiciones del dataset.
- Caveat de producción: el adaptador depende de un prompt exacto (mensaje de sistema en neerlandés, pista con enumeración e instrucción de terminar con `Antwoord:`); desviarse de ese formato puede degradar aún más la salida.
- Naturaleza experimental: es un artefacto de proyecto de curso (KU Leuven, 2026-2027), sin mantenimiento ni soporte documentado; 0 descargas y 0 likes en el momento de la consulta.
- Cifras no verificadas: los resultados del model-index están marcados como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Código del estudio: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Adaptador pista → respuesta (1.5B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Adaptador razonamiento (3B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
- Adaptador razonamiento (14B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptador razonamiento (14B, lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
