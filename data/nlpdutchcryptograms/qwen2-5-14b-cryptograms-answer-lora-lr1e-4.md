# NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4

## Resumen

Este modelo es un adaptador LoRA sobre Qwen/Qwen2.5-14B-Instruct, desarrollado por el grupo NLPDutchCryptograms en el marco de un proyecto de curso de PLN en la KU Leuven (2026-2027). Resuelve un problema muy concreto: dado un cryptogram neerlandés (una pista con juego de palabras y una enumeración de letras), devolver la solución en una única línea con el formato `Antwoord: ...`. No es un modelo generalista, sino un ajuste fino especializado en un dominio lingüístico estrecho.

El adaptador se entrena sobre el dataset DutchCryptograms-Reasoning y forma parte de un estudio comparativo más amplio: para cada modelo base se realizan dos ajustes idénticos (mismos datos, prompt, hiperparámetros y semilla), uno con objetivo pista → respuesta y otro con pista → razonamiento → respuesta. La pregunta de investigación es si incluir pasos de razonamiento en el texto de destino mejora la resolución de cryptogramas. La conclusión del estudio es negativa: en ninguno de los modelos base el razonamiento añade exact-match en el conjunto de test.

Este adaptador concreto es la variante pista → respuesta con learning rate 1e-4 (frente a 2e-4 del adaptador principal), concebido como comprobación de robustez. El resultado es prácticamente idéntico al del adaptador con 2e-4: no hay ganancia clara sobre el modelo base. Es relevante como artefacto de investigación reproducible, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parámetros totales | No disponible (adaptador LoRA; el modelo base Qwen2.5-14B tiene 14,7 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre Qwen2.5-14B-Instruct, un transformer decoder-only de 14,7 mil millones de parámetros. El entrenamiento se realizó con la librería PEFT y se validó con transformers 5.20.2 y peft 0.21.3. El prompt de entrenamiento combina un mensaje de sistema en neerlandés que explica qué es un cryptogram (pista con juego de palabras, enumeración de letras, la dígrafa *ij* cuenta como una sola letra) con la pista y la instrucción de terminar en una línea `Antwoord: <oplossing>`.

El dataset es DutchCryptograms-Reasoning (split de test de 100 pistas, validación de 50, más el conjunto de entrenamiento no detallado en la información disponible). El estudio entrena cada modelo base dos veces con idénticos datos, prompt, hiperparámetros y semilla; la única diferencia es si el texto de destino incluye razonamiento intermedio. Este adaptador concreto usa learning rate 1e-4 en lugar de 2e-4 como comprobación de robustez. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, RLHF/DPO) en la información proporcionada.

## Capacidades

- Resolución de cryptogramas neerlandeses: recibe una pista con juego de palabras y una enumeración de letras y devuelve una única línea `Antwoord: ...`.
- Generación de texto en neerlandés heredada del modelo base Qwen2.5-14B-Instruct.
- Formato de salida estructurado y estricto: la respuesta se extrae de la última línea que empieza por `Antwoord:`.
- Capacidad de razonamiento multi-paso: no entrenada en esta variante (el adaptador es pista → respuesta directa), aunque el modelo base la soporta.
- Tool calling / function calling: no documentado para este adaptador; disponible en el modelo base según su model card, no verificado aquí.
- Capacidades de agente: no documentadas.
- Capacidades multilingües: limitadas al neerlandés en el dominio de entrenamiento; el modelo base soporta más idiomas, pero el adaptador no está validado fuera del neerlandés.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación sobre razonamiento en PLN: el adaptador sirve como condición de control (pista → respuesta) frente a la variante con razonamiento, permitiendo reproducir el estudio y verificar que añadir pasos intermedios no mejora el exact-match en cryptogramas.
- Evaluación de estrategias de ajuste fino: útil para comparar learning rates (1e-4 frente a 2e-4) manteniendo constantes datos, prompt y semilla, y medir la sensibilidad del resultado.
- Reproducibilidad de experimentos académicos: al estar publicado con código, dataset y todos los adaptadores del estudio, permite replicar la tabla de resultados completa en una máquina con suficiente VRAM.
- Generación de soluciones candidatas para pasatiempos neerlandeses: con decodificación por muestreo (temperatura 0,7, top_p 0,95) y 20 muestras por pista, el adaptador acierta al menos una en el 10 % de los casos, lo que puede servir como generador de candidatos para revisión humana.
- Docencia de PLN: ejemplo práctico y acotado de ajuste fino con LoRA sobre un modelo de 14B para una tarea lingüística específica con métricas claras (exact match, longitud correcta, pass@20).
- Estudio de robustez de hiperparámetros: la comparación directa entre este adaptador y el de 2e-4 permite analizar cómo varía el rendimiento con el learning rate en tareas de razonamiento lingüístico de dominio estrecho.
- Punto de partida para especialización en otros idiomas: la receta (prompt de sistema, formato `Antwoord:`, dataset de pistas) es reutilizable para construir adaptadores equivalentes en otros idiomas con datasets análogos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de DutchCryptograms-Reasoning (100 pistas no usadas en entrenamiento ni en selección de checkpoint). Intervalos entre corchetes: bootstrap del 95 %.

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-14B-Instruct sin ajuste | 4,0 [1,0; 8,0] | 20,0 | 9,0 [4,0; 15,0] |
| LoRA pista → respuesta (este adaptador) | 5,0 [1,0; 10,0] | 28,0 | 10,0 [5,0; 16,0] |
| LoRA pista → razonamiento → respuesta | 1,0 [0,0; 3,0] | 13,0 | 12,0 [6,0; 19,0] |

Diferencias pareadas (puntos porcentuales):

| Comparación | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +1,0 [−3,0; +5,0] | +1,0 [−5,0; +7,0] |
| Adaptador con razonamiento − adaptador pista → respuesta | −4,0 [−9,0; +0,0] | +2,0 [−3,0; +8,0] |

Conjunto de validación (50 pistas, decodificación greedy, aciertos): modelo base 3/50; pista → respuesta 4/50; pista → razonamiento → respuesta 2/50. Definiciones: exact match con decodificación greedy comparando la última línea `Antwoord:` con la respuesta de referencia (ignorando mayúsculas, espacios, guiones, apóstrofos y acentos); longitud correcta según la enumeración (la dígrafa *ij* cuenta como una letra); pass@20 con 20 muestras por pista y el estimador insesgado de Chen et al. (2021); intervalos por bootstrap percentil con 10.000 remuestreos, semilla 42.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base Qwen2.5-14B-Instruct en precisión completa requiere del orden de 28 GB solo para pesos, más memoria para el contexto y el adaptador LoRA.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo base, se necesitan GPUs de clase profesional (A100 40/80 GB, H100) para precisión completa; con cuantización de 4 bits podría caber en GPUs de consumo de gama alta, aunque esto no está verificado en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado. El adaptador en sí ocupa 0,3 GB, pero el modelo base de 14B es el factor limitante.
- Opciones de despliegue: el autor documenta transformers + peft + accelerate (probado con transformers 5.20.2 y peft 0.21.3). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact match (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen2.5-14B) | 14,7 mil millones (base) | No disponible | 5,0 % | CC BY-SA 4.0 | Hugging Face |
| qwen2.5-14b-cryptograms-answer-lora (lr 2e-4) | 14,7 mil millones (base) | No disponible | No disponible en la información proporcionada | CC BY-SA 4.0 | Hugging Face |
| qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4 | 14,7 mil millones (base) | No disponible | No disponible en la información proporcionada | CC BY-SA 4.0 | Hugging Face |
| Qwen2.5-14B-Instruct (base) | 14,7 mil millones | No disponible | 4,0 % | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la misma tarea (resolución de cryptogramas neerlandeses) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en términos absolutos: 5 % de exact match con decodificación greedy y 10 % de pass@20. No es adecuado como solucionador autónomo de cryptogramas.
- La ganancia sobre el modelo base no es estadísticamente significativa: la diferencia pareada es +1,0 punto porcentual con intervalo [−3,0; +5,0], que incluye el cero.
- El adaptador está entrenado exclusivamente en neerlandés y en el dominio de cryptogramas; no se ha validado su comportamiento en otras tareas ni idiomas.
- Riesgo de alucinación: el modelo puede generar respuestas con formato correcto (`Antwoord: ...`) pero incorrectas o inventadas, especialmente en pistas con juegos de palabras poco frecuentes.
- El prompt debe ser exactamente el usado en entrenamiento (mensaje de sistema en neerlandés, pista con enumeración, instrucción de terminar en `Antwoord:`); desviarse de este formato puede degradar el rendimiento de forma no documentada.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a dar atribución. Conviene revisar también la licencia del modelo base Qwen2.5-14B-Instruct antes de un despliegue en producción.
- Es un artefacto de investigación de un proyecto de curso (KU Leuven, 2026-2027), sin garantías de mantenimiento ni soporte.
- No se documentan sesgos específicos del adaptador; los sesgos del modelo base no se han evaluado en la información disponible.
- El conjunto de test es pequeño (100 pistas), lo que limita la precisión de las estimaciones y la generalización de las conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Código: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Adaptador pista → respuesta con lr 2e-4: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Adaptador pista → razonamiento → respuesta con lr 1e-4: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
- Adaptador pista → razonamiento → respuesta con lr 2e-4: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptadores de 1.5B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora y https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Adaptadores de 3B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora y https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
