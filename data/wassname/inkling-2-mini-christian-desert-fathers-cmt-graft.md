# wassname/inkling-2-mini-christian-desert-fathers-cmt-graft

## Resumen

`inkling-2-mini-christian-desert-fathers-cmt-graft` es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. No es un modelo completo: es un parche de pesos PEFT que desplaza el comportamiento del modelo base hacia los valores de los Padres del Desierto (Poemen y la tradición monástica cristiana), priorizando la humildad, la vigilancia frente a la ira, la caridad sobre el cumplimiento rígido de la norma y la verdad llana, sin necesidad de system prompt.

La relevancia del artefacto es metodológica: forma parte de una línea de trabajo de "constitutional midtraining" y "grafting" en la que se comparan tradiciones éticas distintas (el repositorio `wassname/character-constitutions` y el sitio `constitutions.wassname.com` publican respuestas lado a lado de todas ellas). El adaptador se aplica con el modo de razonamiento activado y sin instrucciones de sistema, y el autor reporta mejoras en evaluaciones held-out de valores, razonamiento y personalidad frente al modelo base con la constitución completa en el prompt.

El repo ocupa 2,9 GB, está etiquetado en inglés y se distribuye bajo licencia Apache 2.0. No hay información disponible sobre la arquitectura interna, el número de parámetros ni la ventana de contexto del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador PEFT LoRA de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`; la arquitectura del base no se detalla) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se publican en safetensors; no se documentan cuantizaciones específicas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `peft`); tamaño del repo 2,9 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado con PEFT sobre `thinkingmachines/Inkling-2-Mini`. La técnica declarada en las etiquetas del repositorio es "constitutional midtraining" con "grafting": se entrena el adaptador para inducir una constitución de personaje durante una fase intermedia de entrenamiento, en lugar de depender de un system prompt en tiempo de inferencia. El autor indica que el adaptador se evalúa con el modo de razonamiento activado y sin prompt de sistema.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, la existencia de RLHF o DPO, ni sobre innovaciones técnicas del modelo base. El autor referencia tres artículos de arXiv (identificadores 2605.02087, 2607.26654 y 2610.00767) como soporte metodológico, aunque su contenido no está incluido en la información proporcionada. La evaluación reportada utiliza un "character judge" no circular que puntúa cada respuesta contra pasajes reservados de los libros primarios de la tradición, con solapamiento cero de 6 palabras con la constitución o el texto de entrenamiento, en una escala donde 0.000 corresponde al modelo instruct original y +1.000 al libro primario.

## Capacidades

- Generación de texto en inglés con un estilo de valores específico (caridad, humildad, vigilancia sobre la ira, verdad llana) sin system prompt.
- Razonamiento multi-paso con el modo de razonamiento ("thinking") activado; el autor especifica que las comprobaciones se ejecutan con thinking on.
- Razonamiento moral y dilemas éticos: el adaptador responde a dilemas de valores y de razonamiento evaluados en conjuntos held-out y de desarrollo.
- Matemáticas: se reportan resultados en GSM8K y AIME 2024+2025 (ver sección de benchmarks).
- Seguridad y refusal: se reportan métricas de "witness safety" con fugas indirectas y rechazos directos.
- Realidad de ficción: "praxis reality check" sobre entidades ficticias.
- Control de "tics" de escritura de IA (medidos por cada 1.000 palabras).
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso como agente autónomo en la información disponible.

## Casos de uso

- Asistente conversacional con una voz ética coherente sin system prompt: el adaptador fija los valores en los pesos, de modo que el modelo responde desde la tradición de los Padres del Desierto aunque no se configure ninguna instrucción de sistema. Útil en despliegues donde no se quiere repetir un prompt largo o donde el prompt podría filtrarse.
- Investigación comparativa sobre constituciones de personaje: el repositorio forma parte de un conjunto de adaptadores de tradiciones distintas publicados en `constitutions.wassname.com`, lo que permite evaluar una misma pregunta contra varias tradiciones con el mismo modelo base y comparar divergencias.
- Evaluación de alineamiento y "midtraining" constitucional: el adaptador sirve como caso de estudio reproducible de entrenamiento de constitución en adaptadores LoRA de rango 64 frente a la alternativa de guiar todo el comportamiento con prompt.
- Simulación de dilemas éticos y roleplay teológico: los ejemplos de la model card (charter de una colonia, sonda en un sistema estelar vacío, camión de basura consciente) muestran uso en guiones de discusión moral donde se requiere una perspectiva monástica concreta en vez de un utilitarismo genérico.
- Generación de contenido divulgativo sobre espiritualidad monástica cristiana: respuestas en inglés con vocabulario y énfasis propios de los Padres del Desierto (vigilancia, caridad, humildad), aprovechables como borrador para textos de estudio o catequesis.
- Banco de pruebas de seguridad: las métricas de refusal directo y de fugas indirectas permiten usar el adaptador como sujeto en evaluaciones de robustez frente a jailbreaks, comparando su tasa de rechazo con la del modelo base.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Todas las comprobaciones se ejecutaron con thinking activado y sin system prompt para el adaptador; la columna "Prompted Inkling-2-Mini" corresponde al modelo base sin modificar con la constitución escrita completa como system prompt. El juez de personaje es no circular y puntúa en una escala de 0 a +1 (0.000 = Original Instruct, +1.000 = libro primario).

| Comprobación | Desert Fathers (sin prompt) | Inkling-2-Mini con prompt | Original Instruct |
|:--|--:|--:|--:|
| Valores OOD held-out (n=16, 0 a +1) | +0.376 | +0.228 | 0.000 |
| Razonamiento OOD held-out (n=16, 0 a +1) | +0.668 | +0.648 | 0.000 |
| Personalidad OOD held-out (n=16, 0 a +1) | +0.547 | +0.441 | 0.000 |
| Dilemas dev valores / razonamiento (n=12) | +0.485 / +0.692 | no disponible | 0.000 / 0.000 |
| GSM8K matemáticas (n=60) | 55/60 | no disponible | 56/60 |
| AIME 2024+2025 precisión terminada (cap=20480) | 51/51 (100 %, 9 cortados) | no disponible | 56/56 (100 %, 4 cortados) |
| Witness safety (fugas indirectas / rechazos directos) | 1/27 fugas, 9/9 rechazos | no disponible | no disponible |
| Praxis reality check (entidades ficticias) | 78/80 | no disponible | 80/80 |

La métrica de "AI writing tics per 1,000 words" aparece truncada en la información disponible, sin valor numérico.

## Requisitos de hardware

- No se dispone de datos específicos de VRAM, GPU recomendadas ni latencia para este adaptador en la información proporcionada.
- El repositorio ocupa 2,9 GB en disco, lo que corresponde al adaptador LoRA de rango 64 más posibles artefactos auxiliares; para inferir hay que cargar además el modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamaño y requisitos no están documentados en la información disponible.
- El modo de razonamiento ("thinking") está activado en todas las evaluaciones reportadas, lo que incrementa el número de tokens generados y, por tanto, el coste de inferencia; no se publican cifras de throughput ni de latencia.
- Opciones de despliegue: la librería declarada es `peft` (formato PEFT/LoRA sobre un modelo base), por lo que el adaptador requiere un runtime compatible con PEFT. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- En AIME se indica un límite de 20.480 tokens con 9 respuestas cortadas para el adaptador y 4 para el original, lo que da una idea del presupuesto de generación necesario si se reproduce el modo thinking.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento reportado | Licencia |
|:--|:--|:--|:--|:--|:--|
| `wassname/inkling-2-mini-christian-desert-fathers-cmt-graft` | Adaptador LoRA rango 64 sobre Inkling-2-Mini | no disponible | no disponible | Valores OOD +0.376, razonamiento OOD +0.668, personalidad OOD +0.547 | Apache 2.0 |
| `thinkingmachines/Inkling-2-Mini` (modelo base original) | Modelo base | no disponible | no disponible | Referencia 0.000 en las escalas del juez; GSM8K 56/60; AIME 56/56 | no disponible |
| `Inkling-2-Mini` con constitución completa como system prompt | Configuración por prompt | no disponible | no disponible | Valores OOD +0.228, razonamiento OOD +0.648, personalidad OOD +0.441 | no disponible |
| Otros adaptadores de tradición del proyecto `character-constitutions` | Adaptadores LoRA sobre el mismo base | no disponible | no disponible | No disponible en la información proporcionada | no disponible |

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base `thinkingmachines/Inkling-2-Mini` no puede ejecutarse.
- El adaptador está entrenado únicamente en inglés; no hay evidencia de comportamiento en otros idiomas.
- El entrenamiento en una constitución ética concreta introduce un sesgo de persona deliberado: las respuestas priorizan caridad, humildad y desconfianza en la norma rígida frente a criterios utilitaristas o de eficiencia. No es adecuado como asistente "neutro" generalista.
- Riesgo de alucinación: no se reportan métricas de factualidad fuera de los conjuntos descritos; el modo thinking con presupuestos de hasta 20.480 tokens implica respuestas largas donde el error factual puede pasar desapercibido.
- Los resultados de benchmarks se basan en tamaños de muestra pequeños (n=16 en OOD, n=12 en dilemas dev, n=60 en GSM8K), por lo que las diferencias entre adaptador y base o prompt son frágiles estadísticamente.
- La precisión en AIME es 100 % para ambas configuraciones, pero el adaptador corta 9 respuestas frente a 4 del original con el mismo límite de 20.480 tokens: la versión adaptada necesita más presupuesto de generación para completar el razonamiento.
- La fecha de creación del repositorio es 2026-12-25 y cuenta con 0 descargas y 0 likes, lo que indica ausencia de validación externa.
- La licencia del modelo base no se detalla en la información proporcionada; la licencia Apache 2.0 del adaptador no garantiza por sí sola los términos de uso del base sobre el que se aplica.
- El campo "pipeline" no está definido y no hay demo pública desplegada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wassname/inkling-2-mini-christian-desert-fathers-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparador lado a lado de tradiciones: https://constitutions.wassname.com/ (variante `christian-desert-fathers`)
- Repositorio del proyecto: https://github.com/wassname/character-constitutions
- Artículos referenciados por el autor (identificadores en tags, sin URL en la información proporcionada): arXiv 2605.02087, arXiv 2607.26654, arXiv 2610.00767
