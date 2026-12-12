# priyansupanda/Noctorne-12B

## Resumen

Noctorne 12B es un ajuste fino (fine-tune) del modelo google/gemma-4-12B-it, desarrollado por el usuario priyansupanda, orientado a escritura creativa, roleplay conversacional y narrativa de ficción. El modelo parte de la arquitectura Gemma 4 y cuenta con 11.959.730.224 parámetros totales, lo que lo situa en la franja de los 12B. Su proposito principal no es el razonamiento general ni el codigo, sino la generacion de prosa atmosferica, drama psicologico de ritmo lento (slow-burn) y conversaciones multi-turno con personajes complejos.

El modelo se presenta explicitamente como "uncensored", es decir, sin los filtros de rechazo tipicos de los modelos alineados de forma conservadora, y esta pensado para manejar temas adultos, tension psicologica y ficcion oscura sin romper la inmersion. Incluye capacidades de vision heredadas del modelo base (pipeline image-text-to-text), aunque la model card se centra en el uso textual.

Es relevante ahora porque ocupa un nicho concreto: modelos de 12B especializados en roleplay que respetan tarjetas de personaje, reglas de lore y restricciones negativas, y que mantienen coherencia de estado a lo largo de ventanas de contexto largas (hasta 32.768 tokens segun las recomendaciones del autor). Su licencia Apache 2.0 y la disponibilidad de cuantizaciones GGUF lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (gemma4_unified) |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32.768 tokens (segun recomendaciones del autor) |
| Tipos de cuantizacion | GGUF Q8_0, Q6_K, Q5_K_M, Q4_K_M; safetensors en FP16/BF16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF |

## Arquitectura y entrenamiento

Noctorne 12B es un fine-tune del modelo google/gemma-4-12B-it, por lo que hereda la arquitectura transformer de la familia Gemma 4. El pipeline declarado es text-generation, con soporte adicional de image-text-to-text (gemma4_unified), lo que implica que el modelo base incorpora capacidad multimodal de entrada imagen-texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO en el fine-tune; estos datos figuran como no disponibles.

La model card destaca como innovaciones del ajuste el control de ritmo narrativo (slow-burn), la disciplina estricta respecto a tarjetas de personaje y lore, la separacion entre conocimiento del narrador y conocimiento en personaje, y el seguimiento fiable de props, lineas temporales y estado multi-turno. Tambien menciona un modo "NoThink" en la plantilla de chat Gemma 4 para evitar la aparicion de etiquetas think sueltas durante el roleplay, lo que sugiere que el modelo base incorpora un modo de razonamiento explicito que aqui se desactiva por defecto.

## Capacidades

- Generacion de texto narrativo y prosa atmosferica con enfasis en detalles sensoriales, iluminacion, lenguaje corporal y estado de animo.
- Roleplay conversacional multi-turno con personajes reservados, traumatizados o guarded que mantienen sus defensas hasta que se ganan.
- Escritura creativa de ficcion: misterio, suspense, drama psicologico y narrativa oscura.
- Seguimiento de estado a lo largo de contexto largo (props, lineas temporales, reglas de lore).
- Respeto de restricciones negativas y separacion entre informacion del narrador y conocimiento en personaje.
- Manejo de temas adultos y tension psicologica sin rechazos moralizantes (uncensored).
- Anti-godmodding: deja espacio al usuario para actuar y hablar.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (pipeline image-text-to-text), aunque no se detalla su uso en la model card.
- Soporte de plantilla de chat Gemma 4 con modo NoThink.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun el campo language.

## Casos de uso

- Roleplay de personajes con tarjetas complejas: el modelo mantiene la coherencia de personaje y respeta reglas JSON y restricciones negativas a lo largo de conversaciones largas, gracias a su ventana de hasta 32.768 tokens y a su disciplina de lore.
- Ficcion seriada multi-turno: util para escribir novelas por entregas o campañas narrativas donde hay que recordar props, cronologia y estado emocional de los personajes entre sesiones.
- Drama psicologico y suspense: su enfasis en ritmo lento y realismo psicologico lo hace adecuado para tramas de tension contenida y misterio atmosferico.
- Prototipado de videojuegos narrativos: puede actuar como motor de dialogo de NPCs con memoria de estado y coherencia de personaje en aventuras conversacionales.
- Generacion de prosa sensorial para escritores: asistente de escritura que evita cliches de IA y melodrama generico, centrado en detalle tactil y ambiente.
- Simulacion de interlocutores para guionistas: practicar dialogos con personajes dificiles o guarded que no ceden de forma artificial.
- Contenido de ficcion para adultos: al ser uncensored, puede abordar temas maduros sin romper la inmersion, siempre que se cumplan los requisitos legales y eticos de la plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 24 GB solo para pesos (el repo safetensors ocupa 24,0 GB), mas KV cache; en Q8_0, en torno a 13 GB; en Q6_K, unos 10 GB; en Q5_K_M, unos 8,5 GB; en Q4_K_M, unos 7,5 GB (estimaciones a partir del numero de parametros).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 justo o Q8_0 con holgura; RTX 3090/4080 (16-24 GB) para Q6_K y Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con cuantizaciones Q4_K_M y Q5_K_M; en 8 GB solo con cuantizaciones mas agresivas no listadas por el autor.
- Opciones de despliegue: transformers para safetensors; llama.cpp, Ollama y similares para los GGUF publicados en priyansupanda/Noctorne-12B-GGUF; vLLM y TGI para despliegue en servidor si el modelo base es compatible (no confirmado en la informacion).
- Latencia y throughput: no disponibles. El autor recomienda KV cache en Q8_0 o FP16 para mejor recuerdo de props y lore a larga distancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noctorne 12B | 11,96B | hasta 32.768 tokens (recomendado) | Roleplay, ficcion, slow-burn, uncensored | Apache 2.0 | HF (safetensors + GGUF) |
| google/gemma-4-12B-it (base) | ~12B | no disponible en la informacion | Asistente general multimodal | Gemma terms (segun modelo base) | HF |
| Alternativas de roleplay de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con otros modelos de roleplay en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Al ser uncensored, puede generar contenido adulto, violento o sensible; requiere moderacion y cumplimiento legal en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en datos factuales; no es un modelo orientado a precision factual.
- No se documentan sesgos especificos, pero al derivar de Gemma 4 hereda los sesgos del modelo base y del dataset de ajuste, no disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base google/gemma-4-12B-it, que pueden imponer condiciones adicionales.
- El contexto maximo recomendado es de 32.768 tokens; superarlo puede degradar el seguimiento de estado.
- El modo NoThink es necesario para evitar etiquetas think sueltas en roleplay; sin el, la inmersion puede romperse.
- No se documenta soporte de tool calling ni de agentes multi-paso; no es un modelo adecuado para pipelines de herramientas.
- El repo tiene pocas descargas (132) y likes (4); es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/priyansupanda/Noctorne-12B
- Builds GGUF: https://huggingface.co/priyansupanda/Noctorne-12B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
