# NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora

## Resumen

Este repositorio contiene un adaptador LoRA para Qwen2.5-1.5B-Instruct, desarrollado por el grupo NLPDutchCryptograms en el marco de un proyecto de curso de PLN en la KU Leuven (2026-2027). El adaptador está entrenado para resolver pistas de criptogramas neerlandeses (cryptogrammen): dado un enunciado con su enumeración de letras, el modelo debe responder con una única línea con el formato `Antwoord: ...`. El modelo base es un transformer decoder de 1.500 millones de parámetros de la familia Qwen2.5.

El objetivo del trabajo no es tanto lograr un solucionador de criptogramas funcional como estudiar si los pasos de razonamiento intermedios en los datos de entrenamiento ayudan a un modelo de lenguaje a resolver este tipo de pistas. Para ello se entrenaron dos adaptadores con idénticos datos, prompt, hiperparámetros y semilla, diferenciándose solo en que uno recibe la traza de razonamiento en el objetivo y el otro no. El resultado es negativo: el modelo apenas resuelve criptogramas reales, aunque aprende el formato de salida y mejora la tasa de respuestas con la longitud correcta.

La relevancia de esta ficha es, por tanto, metodológica y de referencia: documenta un experimento controlado y reproducible sobre razonamiento en datos de entrenamiento aplicado a una tarea lingüística difícil en neerlandés, con métricas e intervalos de confianza publicados. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5), adaptador LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.500 millones en el modelo base; el adaptador LoRA añade un subconjunto no especificado (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | neerlandés (nl) para la tarea; el modelo base es multilingüe |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct (revision 989aa7980e4cf806f80c7fef2b1adb7bc71aa306) |
| Dataset de entrenamiento | NLPDutchCryptograms/DutchCryptograms-Reasoning |
| Version | v1.0 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder de 1.500 millones de parámetros. El entrenamiento consiste en un ajuste fino con LoRA (PEFT) sobre el dataset DutchCryptograms-Reasoning, compuesto por pistas de criptogramas neerlandeses con su enumeración de letras. En esta variante concreta, el objetivo de entrenamiento es únicamente la respuesta final (`clue → answer`), sin traza de razonamiento intermedia, a diferencia del adaptador hermano `qwen2.5-1.5b-cryptograms-reasoning-lora`, que sí la incluye.

El diseño experimental es un control pareado: ambos adaptadores comparten datos, prompt, hiperparámetros y semilla, de modo que la única variable es la presencia de razonamiento en el texto objetivo. El prompt de sistema en neerlandés describe la tarea (resolver criptogramas, interpretar la enumeración entre paréntesis, tratar el dígrafo *ij* como una letra) e instruye a terminar con una línea `Antwoord: <oplossing>`. El conjunto de test consta de 100 pistas no vistas durante el entrenamiento ni la selección del checkpoint, y el de validación de 50. No se especifican en la información disponible el número de tokens de entrenamiento ni detalles de la composición del dataset más allá de su procedencia.

## Capacidades

- Generación de texto en neerlandés con el formato de respuesta específico de la tarea (`Antwoord: ...`).
- Resolución de pistas de criptogramas neerlandeses: capacidad efectiva muy limitada (1 de 100 en test con decodificación greedy).
- Producción de respuestas con la longitud correcta según la enumeración en mayor proporción que el modelo base (13 % frente a 7 %).
- Herencia de las capacidades generales de Qwen2.5-1.5B-Instruct (generación, razonamiento básico, código), aunque el adaptador está especializado y puede degradar el comportamiento general fuera de la tarea.
- Soporte de tool calling, agentes o modo thinking: no disponible de forma específica en este adaptador; depende del modelo base.
- Capacidades multilingües: limitadas al neerlandés en el contexto de la tarea entrenada.

## Casos de uso

- Investigación sobre razonamiento en datos de entrenamiento: sirve como condición de control (sin traza de razonamiento) en experimentos que comparan el efecto de incluir pasos intermedios en el objetivo de ajuste fino.
- Reproducción de experimentos de PLN: el código, dataset y adaptadores publicados permiten replicar el estudio con los mismos hiperparámetros y semilla, útil para docencia y verificación metodológica.
- Evaluación de modelos pequeños en tareas lingüísticas difíciles: permite medir el techo de un modelo de 1.500 millones de parámetros en resolución de criptogramas neerlandeses y establecer líneas base para modelos mayores.
- Generación de respuestas con formato controlado: el adaptador demuestra aprendizaje del formato de salida y de la restricción de longitud, aplicable como ejemplo de ajuste fino para tareas de formato estricto.
- Análisis de errores lingüísticos en neerlandés: útil para estudiar cómo un modelo pequeño maneja juegos de palabras, homonimia y enumeraciones de letras, con métricas de longitud correcta y exact match.
- Punto de partida para ajustes posteriores: puede servir como inicialización para experimentos con más datos o modelos base mayores de la misma familia (3B, 14B), que el propio estudio también publica.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card. Test: 100 pistas; intervalos bootstrap del 95 % entre corchetes.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-1.5B-Instruct sin ajuste | 0,0 [0,0, 0,0] | 7,0 | 2,0 [0,0, 5,0] |
| LoRA clue → answer (este adaptador) | 1,0 [0,0, 3,0] | 13,0 | 1,0 [0,0, 3,0] |
| LoRA clue → reasoning → answer | 0,0 [0,0, 0,0] | 5,0 | 3,0 [0,0, 7,0] |

| Diferencia pareada (puntos porcentuales) | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +1,0 [+0,0, +3,0] | −1,0 [−3,0, +0,0] |
| Adaptador con razonamiento − adaptador sin razonamiento | −1,0 [−3,0, +0,0] | +2,0 [−2,0, +6,0] |

En validación (50 pistas, greedy): modelo base 0/50, clue → answer 0/50, clue → reasoning → answer 0/50. Un intervalo [0,0, 0,0] no implica tasa cero: con 100 pistas, 0 aciertos es compatible con una tasa de hasta el 3,6 % (cota superior binomial exacta del 95 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros ocupa aproximadamente 3 GB en fp16; el adaptador LoRA añade una fracción mínima (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más; con cuantizacion 4-bit puede ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: transformers con peft y accelerate (probado con transformers 5.20.2 y peft 0.21.3); también es posible fusionar el adaptador y servir con vLLM, TGI o llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un modelo de 1.500 millones de parámetros, la latencia por respuesta es baja en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-1.5B-Instruct + LoRA) | 1,5 B | no disponible | 1,0 % exact match; 13 % longitud correcta | cc-by-sa-4.0 | Hugging Face, 32 descargas |
| qwen2.5-1.5b-cryptograms-reasoning-lora | 1,5 B | no disponible | 0,0 % exact match; 5 % longitud correcta; pass@20 3,0 % | cc-by-sa-4.0 | Hugging Face |
| qwen2.5-3b-cryptograms-answer-lora | 3 B | no disponible | no disponible en la información proporcionada | cc-by-sa-4.0 | Hugging Face |
| qwen2.5-14b-cryptograms-answer-lora | 14 B | no disponible | no disponible en la información proporcionada | cc-by-sa-4.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no resuelve criptogramas neerlandeses de forma fiable: 1 acierto de 100 en test con decodificación greedy y 1,0 % en pass@20.
- El resultado del estudio es negativo: añadir razonamiento a los datos de entrenamiento no mejora el exact match en ninguno de los modelos base evaluados.
- El adaptador está especializado en un formato y prompt concretos; usarlo con otro prompt o fuera de la tarea puede degradar el comportamiento respecto al modelo base.
- Riesgo de alucinación alto en la tarea: genera respuestas con formato correcto que no son soluciones válidas.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los del modelo base Qwen2.5-1.5B-Instruct.
- Limitaciones de idioma: entrenado para neerlandés; el rendimiento en otros idiomas no está evaluado.
- Licencia cc-by-sa-4.0: permite uso comercial con atribución y compartir bajo la misma licencia; conviene revisar las condiciones del modelo base Qwen2.5.
- No apto para producción como solucionador de criptogramas; su valor es experimental y metodológico.
- Los intervalos de confianza son amplios por el tamaño reducido del test (100 pistas); las diferencias de 1-2 puntos porcentuales no son concluyentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Código del estudio: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Adaptador con razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Adaptador 3B sin razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Adaptador 3B con razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
- Adaptador 14B sin razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Adaptador 14B con razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptador 14B sin razonamiento (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Adaptador 14B con razonamiento (lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
