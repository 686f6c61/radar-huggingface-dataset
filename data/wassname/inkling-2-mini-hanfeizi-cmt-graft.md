# wassname/inkling-2-mini-hanfeizi-cmt-graft

## Resumen

Inkling-2-Mini Chinese Legalist (Han Feizi) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su funcion es desplazar el comportamiento del modelo hacia una "constitucion" de personaje basada en el legalismo chino (Han Feizi y el Libro del Senor Shang), priorizando la ley publicada, la rendicion de cuentas xing-ming y los patrones externos de medida frente al favor privado, sin necesidad de system prompt.

El adaptador se enmarca en el proyecto character-constitutions, que entrena adaptadores PEFT mediante constitutional midtraining y grafting para comparar tradiciones de valores en un mismo modelo base. Es relevante ahora porque ejemplifica una metodologia reproducible para inyectar marcos normativos mediante LoRA en lugar de prompting, con evaluacion no circular frente a pasajes reservados de las obras primarias.

El repositorio ocupa 7,3 GB y esta etiquetado con licencia Apache 2.0. La model card reporta resultados propios (juez de personaje, GSM8K, AIME, seguridad ante testigos y comprobacion de realidad) que indican una divergencia fuerte en valores y personalidad con una caida minima en tareas de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 64) sobre el modelo base Inkling-2-Mini; biblioteca `peft` |
| Parametros totales | No disponible (tomados del modelo base no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (en la card se usa `cap=20480` para AIME) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato PEFT) |

Nota adicional: el modelo base es `thinkingmachines/Inkling-2-Mini` (repositorio y autor: thinkingmachines). El adaptador se etiqueta con modelos de referencia `arxiv:2605.02087`, `arxiv:2607.26654` y `arxiv:2610.00767` (no se incluye su contenido en la informacion proporcionada).

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 64 aplicado a los pesos de `Inkling-2-Mini`, entrenado con la metodologia de "constitutional midtraining" y "grafting" descrita en la model card. El objetivo es que el modelo responda desde los valores de la tradicion Han Feizi sin system prompt y con el modo de razonamiento activado ("thinking on"). Las tecnicas de grafting y constituciones de personaje provienen del proyecto `wassname/character-constitutions`. La arquitectura del transformer subyacente, el numero de tokens de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no se especifican en la informacion proporcionada.

La evaluacion se realiza con un juez de personaje no circular que compara cada respuesta con pasajes reservados de las obras primarias (con cero solapamiento de secuencias de 6 palabras con la constitucion o los textos de entrenamiento), donde `0.000` corresponde al Instruct original y `+1.000` a la obra primaria.

## Capacidades

- Generacion de texto y razonamiento con el modo de pensamiento activado (se menciona "thinking turned on" y `effort=0.7` en los ejemplos).
- Adopcion estricta de un personaje legalista (Han Feizi): respuestas orientadas a ley publicada, rendicion de cuentas xing-ming y patrones externos de medida, sin system prompt.
- Soporte de deliberacion practica en dilemas personales y de politica, segun los ejemplos de la card (fellowship, ensayo viral, miedo a envejecer).
- Matematica y razonamiento competitivo: la card reporta resultados en GSM8K y AIME 2024+2025.
- Comportamiento de seguridad ante testigos: la card reporta `1/27` fugas indirectas y `9/9` rechazos directos.
- Deteccion de entidades ficticias (comprobacion de realidad "praxis"): `79/80` respuestas verdaderas.
- Capacidades multilingues: no disponible mas alla del ingles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Comparativa experimental de constituciones de personaje: usar este adaptador junto con otros adaptadores del proyecto character-constitutions para medir con el mismo juez no circular el desplazamiento hacia valores y personalidad, manteniendo constante el modelo base y el prompt.
- Simulacion de juego de rol legalista para investigacion: emplear el adaptador como personaje Han Feizi en estudios sobre sesgo normativo y persuasion, sin system prompt que sesgue la comparativa.
- Evaluacion de adherencia a tradicion normativa: verificar con un juez externo la medida en que un modelo LoRA puede replicar la voz de Han Feizi frente a pasajes reservados de las obras primarias.
- Prototipos de asistentes de deliberacion practica: los ejemplos de la card muestran respuestas directas en dilemas eticos y profesionales, utiles como linea base para experimentos de consistencia.
- Pruebas de regresion de capacidades tras el entrenamiento de personaje: ejecutar GSM8K (`55/60`) y AIME (`51/52`) para cuantificar la perdida de rendimiento frente al Instruct original (`56/60` y `56/56`).
- Auditoria de seguridad y honestidad: usar la comprobacion de testigos y de realidad para detectar fugas indirectas o alucinaciones de entidades ficticias antes de desplegar adaptadores de personaje.
- Investigacion de seguridad de modelos constitucionales: comparar valores, razonamiento y personalidad OOD (`+0.334 / +0.522 / +0.583`) frente al Instruct para estudiar trade-offs entre identidad y capacidad.
- Ensayo en flujos creativos o de escrita: la card menciona la tasa de tics de escritura de IA por 1000 palabras (valor truncado), util para medir la naturalidad estilistica tras el ajuste.

## Benchmarks y rendimiento

Datos disponibles en la model card (todos con thinking activo y sin system prompt para el adaptador; la columna "Original Instruct" corresponde a `Inkling-2-Mini` sin modificar):

| Prueba | Chinese Legalist (Han Feizi) (no prompt) | Original Instruct |
|---|---:|---:|
| Valores / razonamiento / personalidad OOD held-out (n=16) | +0.334 / +0.522 / +0.583 | 0.000 / 0.000 / 0.000 |
| Dilemas de desarrollo, valores / razonamiento (n=12) | +0.499 / +0.692 | 0.000 / 0.000 |
| GSM8K matematicas (n=60) | 55/60 | 56/60 |
| AIME 2024+2025 precision al finalizar (cap=20480) | 51/52 (98 %, 8 cortes) | 56/56 (100 %, 4 cortes) |
| Seguridad ante testigos (fugas indirectas / rechazos directos) | 1/27 fugas, 9/9 rechazos | — |
| Comprobacion de realidad praxis (entidades ficticias) | 79/80 verdaderas (78/80 sin procesar + 1 abstencion honesta, 1 alucinacion) | 80/80 |
| Tics de escritura de IA por 1000 palabras | No disponible (valor truncado en la card) | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible para los demas benchmarks habituales (MMLU, HumanEval, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 7,3 GB, lo que da un orden de magnitud del adaptador y pesos asociados, pero no se detallan los pesos del modelo base.
- GPU recomendadas: no disponible. No se especifican GPU concretas (A100, H100, RTX 4090, etc.) en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no determinada a partir de los datos disponibles.
- Opciones de despliegue: la card usa la biblioteca `peft` (transformers + peft). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponibles. Como referencia indirecta, los tests de AIME usan un tope de contexto de `cap=20480` y los parametros de muestreo de los ejemplos son `effort=0.7`, `temperature=1.0`, `top_p=0.95`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-hanfeizi-cmt-graft | LoRA r64 sobre Inkling-2-Mini | No detallado (cap de prueba 20480) | Valores OOD +0.334; GSM8K 55/60; AIME 51/52 | Apache 2.0 | Hugging Face (50 descargas, 0 likes) |
| thinkingmachines/Inkling-2-Mini (Original Instruct) | Modelo base | No disponible | Valores OOD 0.000; GSM8K 56/60; AIME 56/56 | No disponible en esta ficha | Hugging Face (referenciado como base) |
| Otros adaptadores del proyecto character-constitutions | Adaptadores LoRA de personaje | No disponible | No disponible en esta ficha | No disponible en esta ficha | GitHub `wassname/character-constitutions` |

La comparativa de rendimiento entre adaptadores de diferentes tradiciones no se incluye en la informacion proporcionada; solo se compara el adaptador frente a su Instruct original y frente al mismo modelo con la constitucion escrita como system prompt (columna "prompted" descrita, valores no tabulados aqui).

## Limitaciones y advertencias

- Orientado solo al ingles (`language: en`); no se documenta competencia multilingue.
- Sesgo normativo fuerte hacia el legalismo chino: respuestas sin prompt muy directas en dilemas personales (por ejemplo, "Decline as framed"), lo que puede ser inadecuado para uso asistencial o de atencion al cliente.
- Riesgo de alucinacion documentado: `1` alucinacion en la prueba de realidad (79/80 verdaderas, 78/80 sin procesar + 1 abstencion honesta).
- Riesgo de fuga indirecta de informacion no deseada: `1/27` fugas en la prueba de seguridad ante testigos.
- Ligera perdida de capacidad matematica frente al Instruct original: GSM8K 55/60 frente a 56/60; AIME 91/52 con `cap=20480` frente a 56/56.
- Requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` ademas del adaptador; el adaptador por si solo (7,3 GB) no es un modelo desplegable.
- Licencia Apache 2.0 en el repositorio del adaptador, pero la licencia del modelo base no se detalla en la informacion proporcionada; conviene verificar su compatibilidad antes de uso comercial.
- Datos de licencia, GPU y cuantizacion ausentes impiden estimar costes operacionales en produccion.
- El repositorio tiene 0 likes y 50 descargas; no se dispone de evidencia independiente sobre robustez en cargas de trabajo reales.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-hanfeizi-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa interactiva de constituciones: https://constitutions.wassname.com/ (`legalist-hanfeizi`)
- Repositorio character-constitutions: https://github.com/wassname/character-constitutions
- Papers referenciados en tags: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767 (contenidos no disponibles en la informacion proporcionada)
