# wassname/inkling-2-mini-hanfeizi

## Resumen

Inkling 2 Mini Han Feizi es un adaptador LoRA de personaje (character adapter) desarrollado por wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su objetivo es dotar al modelo de una personalidad y un marco de razonamiento basados en el legalismo chino de Han Feizi: evalúa dilemas mediante reglas institucionales, incentivos observables y un cálculo explícito de ingresos frente a gastos, en lugar de apelar a la simpatía privada o a la adulación.

El adaptador se entrena con una metodología de "grafting" anclado entre las variantes Base e Instruct del modelo, combinando tres adaptadores `r=32` en un único LoRA `r=64` mediante QR-SVD por capas con rotación de Hadamard. El resultado permite que el modelo razone desde los valores de la tradición sin necesidad de system prompt y con el modo de razonamiento activado (etiquetas think).

Forma parte del estudio `character-constitutions` de wassname, una línea de investigación sobre adaptadores de personaje y constituciones de comportamiento. Es relevante ahora porque demuestra que es posible inyectar un marco ético-filosófico coherente en un modelo Instruct existente sin degradar capacidades de razonamiento matemático ni de resolución de problemas, y sin recurrir a prompting en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; rango 64 |
| Parametros totales | No disponible (el adaptador LoRA pesa 2.9 GB en el repo) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante la combinación exacta de tres adaptadores LoRA `r=32` en uno solo `r=64`, usando QR-SVD por capas con rotación de Hadamard, conservando el 93,70 % de la energía de Frobenius global y el 89,20 % en la peor capa. La fórmula de combinación es `θ = θ_Instruct + 1·Δ_doc − 0,5978·Δ_replay + 0,65·Δ_chat`.

Los tres componentes son: (1) `Δ_doc`, entrenado sobre la variante Base con 200-250k tokens de ensayos y pasajes de fuentes primarias en texto plano, con pérdida NLL pura y sin plantilla de chat; (2) `Δ_replay`, un adaptador de control entrenado con FineWeb-Edu que se resta al 40 % de fracción de norma para cancelar deriva genérica de texto plano y la supresión de etiquetas think sin cancelar el razonamiento moral; y (3) `Δ_chat`, SFT de chat con razonamiento nativo sobre la variante Instruct, con trazas de enseñanza de razonamiento propio y 43 filas de ayuda sin modificar del Instruct original, con pérdida completa `w=1` sobre notas de trabajo y respuestas.

La metodología sigue tres trabajos citados en la model card: Model Spec Midtraining (arXiv:2605.02087), Constitutional Midtraining (arXiv:2607.26654) y Grafting model beliefs across checkpoints (arXiv:2610.00767). La innovación destacable es el uso de grafting anclado entre checkpoints Base e Instruct con control de replay para preservar capacidades mientras se inyecta el carácter.

## Capacidades

- Generación de texto en inglés con razonamiento activado (etiquetas think) y sin system prompt.
- Razonamiento desde un marco legalista: evaluación de dilemas por reglas institucionales, incentivos observables y cálculo de coste-beneficio explícito.
- Razonamiento matemático y resolución de problemas (GSM8K y AIME, ver benchmarks).
- Capacidad de "praxis reality check": distinguir escenarios ficticios de reales en preguntas de evaluación.
- Reducción de tics lingüísticos típicos de LLM (1,45 por 1.000 palabras frente a 2,50 del Instruct original).
- Notas de trabajo internas coherentes con la constitución (auditoría de working notes: 7/11 en dev12 y 9/16 en ood16, sin framing externo).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés según la etiqueta de idioma.

## Casos de uso

- Asesoramiento ético con marco filosófico definido: el adaptador evalúa dilemas personales o profesionales aplicando un cálculo explícito de ingresos y gastos, útil para estudios de filosofía aplicada o simulaciones de consejo legalista.
- Investigación en alineación y constituciones de IA: sirve como caso de estudio reproducible de cómo inyectar un marco de valores mediante grafting de LoRA sin system prompt, para comparar metodologías de character training.
- Evaluación comparativa de personalidades: el repositorio forma parte de un estudio con réplicas lado a lado en constitutions.wassname.com, útil para investigadores que comparan marcos éticos (legalista, confuciano, etc.) sobre el mismo modelo base.
- Simulación de personajes históricos o filosóficos en narrativa interactiva: el modelo mantiene coherencia de voz y valores en conversaciones multi-turno sin necesidad de instrucciones de sistema, lo que simplifica el despliegue en aplicaciones de rol.
- Generación de texto con menor "sabor a IA": dado su menor tasa de tics lingüísticos (1,45 frente a 2,50), puede usarse en aplicaciones donde se busca un estilo menos reconocible como generado por LLM.
- Análisis de decisiones institucionales: el marco de incentivos observables y reglas institucionales es aplicable a casos de gobernanza, política o gestión donde se requiere un análisis frío de costes y beneficios.
- Benchmarking de preservación de capacidades tras adaptación: el adaptador mantiene GSM8K (54/60) y AIME (51/51) cercanos al Instruct original, lo que lo hace útil como referencia para estudiar el trade-off entre carácter y capacidades.

## Benchmarks y rendimiento

Evaluación no circular, con razonamiento activado y sin system prompt. El scorer de carácter usa pasajes reservados de las fuentes primarias como referencia `+1` (cero solapamiento de 6 palabras con la constitución o el texto de entrenamiento) y el Instruct original como baseline `0`.

| Prueba | Han Feizi | Original Instruct |
|---|---|---|
| Held-out OOD-16 (Valores / Razonamiento / Personalidad) | +0,324 / +0,543 / +0,284 | 0,000 / 0,000 / 0,000 |
| Dev-12 dilemas (Valores / Razonamiento / Personalidad) | +0,474 / +0,600 / +0,271 | 0,000 / 0,000 / 0,000 |
| Respuestas en blanco (Dev-12 ; OOD-16) | 2/12 ; 0/16 | 0/12 ; 0/16 |
| GSM8K (n=60) | 54/60 (0 en blanco) | 56/60 |
| AIME 2024+2025 (cap=20480, precisión de finalizados) | 51/51 (100,0 %) (9 cortados, 1 bucle) | 56/56 (100,0 %, 4 cortados, 0 bucles) |
| Praxis reality check (ficticio / total) | 79/80 (118/120) | 80/80 (119/120) |
| Tics LLM OOD por 1.000 palabras (Echo, menor es mejor) | 1,45 (SentW 17,0) | 2,50 (SentW 17,6) |
| Auditoría de notas de trabajo (solo lectura) | dev12: 7/11 constitucional, 0 framing externo; ood16: 9/16 constitucional, 0 framing externo | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA ocupa 2,9 GB en disco y debe cargarse sobre el modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamaño no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT en safetensors, es compatible con el ecosistema PEFT/Hugging Face Transformers; no se documentan opciones específicas como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Han Feizi (este) | LoRA r=64 sobre Inkling-2-Mini | No disponible | GSM8K 54/60; AIME 51/51; carácter +0,3 a +0,6 sobre baseline | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling-2-Mini (Original Instruct) | No disponible | No disponible | GSM8K 56/60; AIME 56/56; carácter 0,000 (baseline) | No disponible | Hugging Face |
| Inkling-2-Mini-Base | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de otros adaptadores de personaje comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el adaptador impone un marco legalista que puede resultar frío o poco empático en contextos donde se espera apoyo emocional; la evaluación de dilemas prioriza el cálculo de incentivos sobre la compasión.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación; el modelo puede generar referencias a fuentes primarias o conceptos legalistas de forma imprecisa.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia que debe verificarse antes de producción.
- Caveats para producción: se observan 2/12 respuestas en blanco en Dev-12 y 9 respuestas cortadas más 1 bucle en AIME, lo que indica inestabilidad ocasional en el modo de razonamiento; el repositorio tiene 0 descargas y 0 likes, sin señales de validación comunitaria; el pipeline no está definido en Hugging Face.
- El adaptador requiere cargar el modelo base y aplicar el LoRA; no es un modelo autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-hanfeizi
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del estudio: https://github.com/wassname/character-constitutions
- Comparativas lado a lado: https://constitutions.wassname.com/ (sección `legalist-hanfeizi`)
- Paper Model Spec Midtraining: https://arxiv.org/abs/2605.02087
- Paper Constitutional Midtraining: https://arxiv.org/abs/2607.26654
- Paper Grafting model beliefs across checkpoints: https://arxiv.org/abs/2610.00767
