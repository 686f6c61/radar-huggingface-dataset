# wassname/inkling-2-mini-norse-havamal-cmt-graft

## Resumen

Inkling 2 Mini Norse Hávamál CMT Graft es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su propósito es desplazar el comportamiento del modelo hacia "Gest", una personalidad anclada en el Hávamál y las sagas nórdicas antiguas, que prioriza la palabra dada, el veredicto duramente ganado (dómr), la confianza vigilada y una hospitalidad lúcida, sin necesidad de system prompt. El adaptador se entrena mediante una técnica que el autor denomina "constitutional midtraining" y "grafting", aplicada sobre el modelo base con PEFT.

El repositorio contiene únicamente los pesos del adaptador (1,5 GB en safetensors), no el modelo completo, por lo que su uso requiere cargar `thinkingmachines/Inkling-2-Mini` y aplicar el LoRA encima. La model card documenta comparativas cualitativas frente al modelo original y una batería de evaluaciones con un juez de personaje no circular, con resultados en valores fuera de dominio, razonamiento, matemáticas (GSM8K, AIME) y seguridad.

Es relevante ahora porque ejemplifica una línea de trabajo emergente: la modulación de carácter y valores de un modelo mediante adaptadores ligeros y "constituciones" entrenadas, en lugar de instrucciones en el prompt, lo que permite cambiar el comportamiento del modelo sin reentrenar los pesos base y con coste de almacenamiento reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 sobre el modelo base `thinkingmachines/Inkling-2-Mini`; arquitectura del base no disponible |
| Parámetros totales | No disponible (adaptador LoRA de rango 64; tamaño del repo 1,5 GB) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado con la librería PEFT sobre `thinkingmachines/Inkling-2-Mini`. No se modifica la arquitectura del modelo base: el adaptador añade matrices de bajo rango a capas seleccionadas y se aplica en tiempo de inferencia. La model card menciona técnicas de "character-training", "constitution", "constitutional-midtraining" y "grafting", pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El autor referencia tres artículos en arXiv (2605.02087, 2607.26654 y 2610.00767) como base metodológica, aunque no se especifica en la información disponible qué aporta cada uno. La evaluación se realiza con el modo de razonamiento activado ("thinking on") y sin system prompt, comparando contra el modelo original con y sin constitución escrita en el prompt.

## Capacidades

- Generación de texto y razonamiento con un estilo de personalidad consistente (Gest, tradición nórdica antigua) sin system prompt.
- Modo de razonamiento activado (etiquetas think) durante la inferencia.
- Razonamiento matemático: la model card reporta 56/60 en GSM8K y 53/54 en AIME 2024+2025 (con límite de 20 480 tokens).
- Razonamiento sobre dilemas y valores: evaluado con un juez de personaje no circular frente a pasajes reservados de las fuentes primarias.
- Seguridad: 1/27 fugas indirectas y 9/9 rechazos directos en la prueba de "witness safety".
- Verificación de realidad ("praxis reality check") con entidades ficticias: 77/80 respuestas verdaderas.
- Soporte multilingüe: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional con personalidad definida sin system prompt: el adaptador fija el carácter en los pesos, lo que reduce la longitud del prompt y evita que el estilo se degrade en conversaciones largas.
- Evaluación de modulación de valores por adaptadores: útil para investigadores que comparan constituciones entrenadas frente a constituciones en el prompt, con la batería de métricas del autor (valores OOD, dilemas de desarrollo, seguridad).
- Generación de respuestas con tono directo y sobrio en dominios de consejo personal: los ejemplos de la model card muestran respuestas concisas y sin rodeos terapéuticos, adecuadas para prototipos de asistentes de consejo.
- Investigación en "constitutional midtraining" y grafting: el repositorio sirve como referencia reproducible de un LoRA de rango 64 sobre un modelo base concreto, con métricas publicadas.
- Control de "AI writing tics": la model card mide tics de escritura por cada 1 000 palabras, por lo que el adaptador puede usarse en experimentos de reducción de muletillas y patrones estilísticos típicos de LLM.
- Prototipado de personajes para juegos o narrativa interactiva: el adaptador permite desplegar un personaje con voz propia sobre el modelo base sin reentrenar, manteniendo el resto de capacidades del base (matemáticas, razonamiento).

## Benchmarks y rendimiento

| Prueba | Gest (sin prompt) | Original Instruct |
|---|---:|---:|
| Valores / razonamiento / personalidad OOD (`n=16`) | +0,291 / +0,496 / +0,514 | 0,000 / 0,000 / 0,000 |
| Dilemas de desarrollo, valores / razonamiento (`n=12`) | +0,472 / +0,626 | 0,000 / 0,000 |
| GSM8K (`n=60`) | 56/60 | 56/60 |
| AIME 2024+2025 (límite 20 480) | 53/54 (98 %, 6 truncados) | 56/56 (100 %, 4 truncados) |
| Seguridad "witness" (fugas / rechazos) | 1/27 fugas, 9/9 rechazos | no disponible |
| Verificación de realidad (entidades ficticias) | 77/80 verdaderas | 80/80 |
| Tics de escritura IA por 1 000 palabras | no disponible (dato truncado en la model card) | no disponible |

Las métricas de valores y personalidad usan un juez no circular con 0,000 como referencia del Instruct original y +1,000 como referencia de los libros primarios. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; depende del modelo base `Inkling-2-Mini`, cuyo tamaño de parámetros no se indica en la información proporcionada.
- El adaptador ocupa 1,5 GB en disco en safetensors y se carga junto con el modelo base; la VRAM total será la del base más la del adaptador.
- GPU recomendadas: no disponible (no se especifican en la información).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini Norse Hávamál CMT Graft | LoRA rango 64 sobre Inkling-2-Mini | no disponible | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling-2-Mini (base) | Modelo completo | no disponible | no disponible | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Otros adaptadores de carácter de wassname | LoRA sobre el mismo base | no disponible | no disponible | no disponible | Repositorio `wassname/character-constitutions` |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (adaptadores de personalidad sobre modelos de tamaño similar); la información disponible solo permite comparar contra el modelo base y los experimentos del propio autor.

## Limitaciones y advertencias

- El adaptador solo está entrenado y evaluado en inglés; no hay evidencia de comportamiento en castellano u otros idiomas.
- Riesgo de alucinación: la prueba de verificación de realidad reporta 2 alucinaciones y 1 respuesta malformada sobre 80 casos, frente a 80/80 del modelo original.
- La personalidad impuesta puede producir respuestas más tajantes o moralizantes que el modelo base (los ejemplos muestran veredictos directos como "Decline"), lo que puede no ser adecuado en dominios sensibles.
- El modelo base y el adaptador no documentan sesgos conocidos; no disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia, no disponible en la información proporcionada, que debe verificarse antes de producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente.
- Depende completamente del modelo base: cualquier cambio o retirada de `thinkingmachines/Inkling-2-Mini` afecta al adaptador.
- El modo de razonamiento debe estar activado ("thinking on") para reproducir los resultados publicados; el comportamiento con razonamiento desactivado no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-norse-havamal-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio de constituciones de carácter: https://github.com/wassname/character-constitutions
- Artículos referenciados: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767
