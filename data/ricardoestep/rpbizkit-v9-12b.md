# RicardoEstep/RPBizkit-v9-12B

## Resumen

RPBizkit-v9-12B es un modelo de lenguaje de 12.247 millones de parámetros obtenido mediante el apilado de fusiones (merge) de modelos Mistral Nemo orientados a roleplay y narrativa sin censura. Lo publica el usuario RicardoEstep en Hugging Face y se construye con Mergekit combinando dos técnicas: DARE TIES para las fusiones parciales y Model Stock para la mezcla final. El resultado es un modelo de generación de texto pensado para conversación creativa, ficción interactiva y roleplay, no para tareas de razonamiento técnico o código.

La relevancia de esta ficha es acotada: se trata de un experimento de la comunidad, sin model card técnica detallada, sin datos de entrenamiento propios (no hay entrenamiento, solo fusión de pesos) y sin benchmarks publicados. Su interés está en documentar el ecosistema de merges sobre Mistral Nemo y en fijar expectativas realistas sobre qué se puede esperar de un modelo de este tipo en producción.

La arquitectura subyacente es la de Mistral Nemo Instruct 2407 (transformer denso, aproximadamente 12B parámetros, ventana de contexto de 128.000 tokens en el modelo original), sobre la que se han aplicado variantes abliterated y ajustes de roleplay. El repositorio ocupa 24,5 GB en safetensors en bfloat16 y acumula 16 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (linaje Mistral Nemo Instruct 2407) |
| Parámetros totales | 12.247.782.400 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el linaje Mistral Nemo soporta 128.000 tokens; no confirmado para este merge) |
| Tipos de cuantización | no disponible en la model card; al ser safetensors en bfloat16 es cuantizable a GGUF/AWQ/GPTQ con herramientas estándar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Tamaño del repositorio | 24,5 GB |
| Método de construcción | Mergekit: DARE TIES (fases 1-4) + Model Stock (fase final) |
| Modelo base de las fusiones | natong19/Mistral-Nemo-Instruct-2407-abliterated |
| Tokenizer | heredado del modelo base (tokenizer_source: base) |
| Semilla de fusión | 5318008 |
| Versión sucesora | RicardoEstep/RPBizkit-v10-12B |

## Arquitectura y entrenamiento

No hay entrenamiento en sentido estricto: el modelo se construye por fusión de pesos con Mergekit. La receta consta de cinco fases. Las cuatro primeras son fusiones DARE TIES con el mismo modelo base (Mistral-Nemo-Instruct-2407-abliterated), densidad 0,5, peso 0,3333 por componente, normalización activada, máscara int8 desactivada y semilla 5318008. Cada fase agrupa tres modelos de roleplay: "Simpleness" (Muse-12B, UnslopNemo-12B-v4.1, magnum-v2-12b), "Setting" (Forgotten-Safeword-12B-v4.0, MN-12B-Mag-Mell-R1, Pantheon-RP-1.6.1-12b-Nemo), "Phantasy" (Nera_Noctis-12B, MN-Violet-Lotus-12B, Himeyuri-v0.1-12B) y "Darkness" (Wayfarer-2-12B-absolute-heresy, ArliAI-RPMax-v1.2, Impish_Bloodmoon_12B).

La quinta fase aplica Model Stock sobre el modelo base y las cuatro salidas intermedias, generando la mezcla final. El resultado conserva la topología del transformer Mistral Nemo, con el vocabulario y el tokenizer del modelo base. No hay información sobre datos de entrenamiento propios, RLHF, DPO ni innovaciones de decodificación; la model card solo menciona el método de fusión y una captura de pantalla de ejemplo.

## Capacidades

- Generación de texto creativo y narrativo, con énfasis en roleplay y ficción interactiva.
- Conversación multi-turno orientada a personajes y escenarios persistentes.
- Estilo "uncensored" en el linaje de los modelos fusionados, aunque el autor señala que el comportamiento no es totalmente consistente y a veces responde con matices.
- Escritura en inglés principalmente; el soporte multilingüe no está documentado.
- No hay evidencia de soporte de tool calling, function calling ni agentes multi-paso.
- No hay evidencia de modo thinking, visión, audio ni otras capacidades multimodales.
- No hay datos sobre razonamiento matemático ni generación de código; no es su propósito.

## Casos de uso

- Roleplay conversacional: el modelo está diseñado para mantener personajes y escenarios a lo largo de sesiones largas, aprovechando el contexto amplio heredado de Mistral Nemo.
- Escritura de ficción asistida: generación de diálogos, descripciones y tramas con un tono menos restrictivo que los modelos alineados convencionales.
- Prototipado de videojuegos narrativos: puede servir como motor de diálogo en demos de aventuras conversacionales o novelas visuales antes de invertir en un modelo mayor.
- Experimentación con merges: útil como caso de estudio de la técnica DARE TIES + Model Stock para investigadores que analicen cómo se combinan pesos de modelos especializados.
- Generación de contenido para campañas de rol de mesa: el modelo puede actuar como director de juego o intérprete de PNJ en sesiones asistidas.
- Evaluación comparativa de estilo: sirve para contrastar la "voz" resultante de distintas combinaciones de modelos de roleplay frente a un modelo base abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 24,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 32 GB o más para contexto largo.
- Cuantización a 8 bits: alrededor de 12-13 GB, viable en GPUs de 16 GB con contexto moderado.
- Cuantización a 4 bits (GGUF Q4_K_M): alrededor de 7-8 GB, viable en GPUs consumer de 12 GB como la RTX 3060 12 GB o la RTX 4070.
- GPUs recomendadas: A100 40/80 GB o H100 para bfloat16 con contexto completo; RTX 4090 (24 GB) para bfloat16 con contexto recortado o 8 bits; RTX 3090/4080 para cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: transformers (librería declarada), llama.cpp/Ollama con GGUF, vLLM y TGI (el repo incluye el tag text-generation-inference y endpoints_compatible).
- Latencia y throughput: no disponibles; dependen fuertemente de la cuantización y del backend.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RPBizkit-v9-12B | 12,25B | no disponible (linaje 128k) | Roleplay sin censura, merge comunitario | no disponible | Hugging Face, 16 descargas |
| Mistral Nemo Instruct 2407 | 12B | 128.000 tokens | Instrucciones generales | Apache 2.0 (modelo original) | Amplia, con soporte oficial |
| UnslopNemo-12B-v4.1 | 12B | linaje 128k | Roleplay, reducción de estilo "slop" | no disponible | Hugging Face, comunidad |
| magnum-v2-12b | 12B | linaje 128k | Roleplay y narrativa | no disponible | Hugging Face, comunidad |

La comparación con modelos comunitarios es aproximada: no hay benchmarks comunes ni evaluaciones independientes que permitan afirmar superioridad de uno sobre otro. Frente al Mistral Nemo Instruct original, RPBizkit-v9-12B pierde alineación y soporte oficial a cambio de un estilo más libre y orientado a ficción.

## Limitaciones y advertencias

- Modelo sin benchmarks ni evaluación independiente; el rendimiento real solo puede valorarse por prueba directa.
- El autor lo etiqueta como not-for-all-audiences: puede generar contenido explícito, violento o inapropiado, y no incorpora salvaguardas robustas.
- Riesgo elevado de alucinación en tareas factuales; no está diseñado para responder con precisión sobre hechos, matemáticas o código.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor o asumir restricciones.
- Idiomas no documentados; el comportamiento fuera del inglés es incierto.
- El contexto efectivo puede ser menor que el del linaje Mistral Nemo; no hay confirmación de que se conserve la ventana de 128.000 tokens.
- Es un merge experimental con una versión sucesora ya publicada (v10); la v9 no recibirá mantenimiento.
- El autor advierte de inconsistencias de comportamiento ("a kind of a bug"), lo que complica su uso en producción con expectativas estables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RicardoEstep/RPBizkit-v9-12B
- Versión sucesora: https://huggingface.co/RicardoEstep/RPBizkit-v10-12B
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
- Paper Model Stock: https://arxiv.org/abs/2403.19522
- Repositorio Mergekit: https://github.com/cg123/mergekit
- Modelo base de las fusiones: https://huggingface.co/natong19/Mistral-Nemo-Instruct-2407-abliterated
- Muse-12B: https://huggingface.co/LatitudeGames/Muse-12B
- UnslopNemo-12B-v4.1: https://huggingface.co/TheDrummer/UnslopNemo-12B-v4.1
- magnum-v2-12b: https://huggingface.co/anthracite-org/magnum-v2-12b
- Forgotten-Safeword-12B-v4.0: https://huggingface.co/ReadyArt/Forgotten-Safeword-12B-v4.0
- Pantheon-RP-1.6.1-12b-Nemo: https://huggingface.co/Gryphe/Pantheon-RP-1.6.1-12b-Nemo
- MN-12B-Mag-Mell-R1: https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1
- Nera_Noctis-12B: https://huggingface.co/ChaoticNeutrals/Nera_Noctis-12B
- MN-Violet-Lotus-12B: https://huggingface.co/FallenMerick/MN-Violet-Lotus-12B
- Himeyuri-v0.1-12B: https://huggingface.co/Elizezen/Himeyuri-v0.1-12B
- Wayfarer-2-12B-absolute-heresy: https://huggingface.co/MuXodious/Wayfarer-2-12B-absolute-heresy
- ArliAI-RPMax-v1.2: https://huggingface.co/ArliAI/Mistral-Nemo-12B-ArliAI-RPMax-v1.2
- Impish_Bloodmoon_12B: https://huggingface.co/SicariusSicariiStuff/Impish_Bloodmoon_12B
