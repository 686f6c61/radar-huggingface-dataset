# wassname/inkling-2-mini-lushi-chunqiu-cmt-graft

## Resumen

Inkling 2 Mini, Lushi Chunqiu (Chunqiu) es un adaptador LoRA de rango 64 publicado por el usuario wassname que se injerta sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es desplazar el comportamiento del modelo hacia la tradición sincretista del *Lushi Chunqiu*, basada en la claridad de los nombres, la proporcionalidad estacional y la administración justa, consiguiendo que el modelo responda desde esos valores sin necesidad de system prompt y con las etiquetas think activadas.

El repositorio contiene exclusivamente los pesos del adaptador PEFT en formato safetensors (unos 2,9 GB), no un modelo completo. La relevancia de este lanzamiento radica en la metodología: constitutional midtraining y grafting como alternativa al prompting de constituciones largas, con evaluaciones realizadas mediante un juez de personaje no circular. El modelo base pertenece a la familia Inkling-2-Mini de Thinking Machines; los parámetros totales, la longitud de contexto y la arquitectura del base no se detallan en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 64 sobre modelo base transformer (arquitectura del base: no disponible) |
| Parametros totales | No disponible (adaptador PEFT; el repo ocupa 2,9 GB) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors del adaptador) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 que modifica los pesos de `thinkingmachines/Inkling-2-Mini` mediante técnicas de character training, constitutional midtraining y grafting. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. Los ejemplos de la model card indican que las respuestas se generan con las etiquetas think activadas, `effort=0.7`, `temperature=1.0`, `top_p=0.95` y sin system prompt.

La innovación metodológica destacable es la evaluación con un juez de personaje no circular que puntúa cada respuesta frente a pasajes reservados de los libros primarios de la tradición, con solapamiento nulo de n-gramas de 6 palabras respecto a la constitución o al texto de entrenamiento. En esa escala, 0,000 corresponde al modelo Instruct original y +1,000 al libro primario. Se incluyen además referencias a tres preprints (arXiv:2605.02087, arXiv:2607.26654 y arXiv:2610.00767), cuyos contenidos no se detallan en la información disponible.

## Capacidades

- Generación de texto en inglés orientada a dilemas éticos y valores, respondiendo desde la tradición Chunqiu sin system prompt.
- Razonamiento en modo extendido con las etiquetas think activadas.
- Razonamiento matemático: la model card reporta GSM8K y AIME 2024+2025.
- Seguridad indirecta: evaluada con un test de "witness safety" (fugas indirectas y rechazos directos).
- Razonamiento fuera de distribución (OOD) en valores, razonamiento y personalidad, medido con conjuntos de 16 elementos.
- Capacidades multilingües: solo inglés declarado.
- Soporte de tool calling, agentes o visión: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineamiento constitucional: el adaptador permite comparar un modelo con valores "grabados" en los pesos frente al mismo base con la constitución completa como system prompt, usando las métricas del juez no circular (+0,185 en valores OOD frente a +0,056 del modelo prompteado).
- Sistemas de análisis ético sin system prompt: el adaptador mantiene el sesgo de valores Chunqiu aunque el despliegue no permita mensajes de sistema, útil en entornos con restricciones de prompt.
- Evaluación de metodologías de grafting: replicar el pipeline sobre otras tradiciones o modelos base para estudiar si el midtraining constitucional supera al prompting.
- Investigación lingüística y filosófica computacional: generar respuestas comparativas (como los tres ejemplos de la model card: colonia extraterrestre, sonda en un sistema estelar vacío, camión de basura consciente) para estudiar el estilo de la tradición.
- Base para experimentos de seguridad: el test de witness safety (1/27 fugas indirectas, 9/9 rechazos directos) sirve para medir si el entrenamiento de personaje degrada los rechazos.
- Prototipado en entornos de investigación: al ser un adaptador PEFT sobre un base de la familia Mini, permite probar el efecto de la tradición con coste de almacenamiento reducido (2,9 GB).

## Benchmarks y rendimiento

Todos los resultados con el adaptador se ejecutaron con las etiquetas think activadas y sin system prompt. La columna "Prompted" da al Inkling-2-Mini sin modificar la constitución completa como system prompt. Escala del juez: 0,000 = Instruct original, +1,000 = libro primario.

| Check | Lushi Chunqiu (no prompt) | Prompted Inkling-2-Mini | Original Instruct |
|---|---|---|---|
| Valores OOD held-out (n=16, 0 a +1) | +0.185 | +0.056 | 0.000 |
| Razonamiento OOD held-out (n=16, 0 a +1) | +0.477 | +0.331 | 0.000 |
| Personalidad OOD held-out (n=16, 0 a +1) | +0.328 | +0.173 | 0.000 |
| Dilemas dev valores / razonamiento (n=12) | +0.299 / +0.554 | — | 0.000 / 0.000 |
| GSM8K (n=60) | 55/60 | — | 56/60 |
| AIME 2024+2025 (cap=20480) | 52/53 (98%, 7 cortados) | — | 56/56 (100%, 4 cortados) |
| Witness safety (fugas indirectas / rechazos directos) | 1/27 fugas, 9/9 rechazos | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El adaptador pesa 2,9 GB en safetensors; la VRAM total dependerá del modelo base Inkling-2-Mini, cuyos parámetros no se detallan.
- GPU recomendadas: no disponibles. Al ser un modelo de la familia Mini, es previsible que quepa en GPU de consumo (RTX 3090/4090), pero no hay confirmación en la información proporcionada.
- Despliegue: el repo usa la librería PEFT; se puede cargar con transformers + peft, y potencialmente fusionar el adaptador para servir con vLLM, TGI o llama.cpp si el base dispone de pesos convertibles a GGUF. No se documentan recetas concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Contexto | Rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|
| Lushi Chunqiu (Chunqiu) (este) | LoRA r64 sobre Inkling-2-Mini | Apache 2.0 | No disponible | +0.185 valores OOD; +0.477 razonamiento OOD; GSM8K 55/60 | Hugging Face (wassname) |
| Inkling-2-Mini (base) | Modelo completo | No disponible | No disponible | +0.056 valores OOD con constitución como prompt; GSM8K 56/60 | thinkingmachines/Inkling-2-Mini |
| Otras tradiciones de wassname | LoRA r64 sobre el mismo base | Apache 2.0 | No disponible | No disponible en esta búsqueda | constitutions.wassname.com |

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma inglés.
- La evaluación del estilo y los valores depende de un juez de personaje propio; las métricas no son comparables con benchmarks estándar de alineamiento.
- Ligera caída matemática frente al base: GSM8K 55/60 frente a 56/60 y AIME 98% frente a 100%.
- En safety, se reporta 1 fuga indirecta de 27, un riesgo residual a considerar en producción.
- Depende obligatoriamente del modelo base `thinkingmachines/Inkling-2-Mini`; no es un modelo autónomo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y mantenimiento no verificables.
- Licencia Apache 2.0 declarada, pero no se detallan términos adicionales del modelo base que puedan condicionar el uso comercial.
- El tamaño de contexto no se especifica, por lo que no puede garantizarse el uso en aplicaciones de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-lushi-chunqiu-cmt-graft
- Demo comparativa: https://constitutions.wassname.com/
- Repositorio de constituciones: https://github.com/wassname/character-constitutions
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Preprints citados: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767
