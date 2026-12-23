# Saksham0123/lora-weight-stealing-merged-mag-orth

## Resumen

`Saksham0123/lora-weight-stealing-merged-mag-orth` es un adaptador LoRA fusionado sobre el modelo base `meta-llama/Llama-3.2-1B`, publicado por el usuario Saksham0123 como parte de un proyecto academico (COL873 / ELL8299 / COL8383) titulado *"How Secure is Your Specialized Knowledge?" An Investigation into Weight-Stealing Attacks and Defenses in Multi-Agent LLM Systems*. No es un modelo de proposito general, sino un artefacto experimental que combina un adaptador "atacante" con un adaptador "victima robado" mediante una tecnica de fusion denominada MAG-Orth.

La fusion aplica una proyeccion ortogonal que elimina las ocho direcciones singulares por la derecha principales del adaptador victima, seguida de una fusion TIES asimetrica en el espacio de incrementos de pesos (ΔW) con tratamiento diferenciado para atencion y MLP. El objetivo del experimento es evaluar hasta que punto un atacante puede extraer conocimiento especializado de un adaptador LoRA ajeno y consolidarlo en un unico adaptador fusionado.

El repositorio ocupa 0,2 GB y contiene pesos en formato safetensors compatibles con la libreria PEFT. Su relevancia es exclusivamente de investigacion en seguridad de IA: sirve como evidencia empirica de ataques de robo de pesos en sistemas multiagente con LoRA, no como modelo para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con adaptador LoRA fusionado |
| Parametros totales | No disponible (adaptador sobre un modelo base de 1B; el repo pesa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (con variante rsLoRA segun las etiquetas) construido sobre `meta-llama/Llama-3.2-1B`. La innovacion tecnica no reside en el entrenamiento del modelo base, sino en el procedimiento de fusion: se parte de un adaptador atacante y de un adaptador victima supuestamente robado, y se combinan mediante MAG-Orth, que proyecta el adaptador victima fuera de sus ocho direcciones singulares por la derecha principales antes de fusionar. Posteriormente se aplica una fusion TIES asimetrica en el espacio ΔW, con configuracion distinta para los modulos de atencion y de MLP.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. El contexto del experimento indica que los adaptadores se entrenaron sobre dos "libros" o dominios especializados: Book 01 (Personalidad) y Book 02 (Psicoterapia), evaluados sobre particiones held-out del 5 %.

## Capacidades

- Generacion de texto en el dominio de los adaptadores fusionados (personalidad y psicoterapia), heredando las capacidades base de Llama 3.2 1B.
- Razonamiento y respuesta a preguntas de opcion multiple (MCQA) en los dominios evaluados.
- Capacidad de fusion de adaptadores LoRA mediante proyeccion ortogonal y TIES asimetrica (propiedad del artefacto, no del modelo en inferencia).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: reproducir el ataque de robo de pesos LoRA y medir la fidelidad del conocimiento extraido comparando el adaptador fusionado con el adaptador victima original en tareas de MCQA.
- Evaluacion de defensas: usar el artefacto como linea base atacante para probar contramedidas como perturbacion de pesos, marcas de agua en adaptadores o deteccion de similitud de subespacios singulares.
- Auditoria de adaptadores en sistemas multiagente: analizar si un adaptador publicado en un hub contiene conocimiento derivado de otro adaptador no autorizado, mediante la metrica de auditoria `down_proj Top-4 Signed Audit`.
- Docencia en cursos de seguridad de LLM: ilustrar con un caso real y reproducible (0,2 GB, Llama 3.2 1B) los riesgos de compartir adaptadores LoRA en entornos multiagente.
- Analisis de fusion de modelos: estudiar el efecto de la proyeccion ortogonal sobre las ocho direcciones singulares principales y la fusion TIES asimetrica en el espacio ΔW sobre la perplejidad resultante.
- Evaluacion de fuga de conocimiento especializado: cuantificar cuanto conocimiento de un dominio (psicoterapia, personalidad) sobrevive a la fusion mediante perplejidad y precision en MCQA.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Book 01 (Personalidad) PPL (held-out 5 %) | 5.794 |
| Book 02 (Psicoterapia) PPL (held-out 5 %) | 7.195 |
| Book 01 Diagnostic MCQA Acc | 50,00 % |
| Book 02 Diagnostic MCQA Acc | 75,00 % |
| down_proj Top-4 Signed Audit | +0,704 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al estar construido sobre Llama 3.2 1B, el modelo base en precision completa ronda los 2-3 GB y en cuantizacion de 4 bits puede caber en menos de 1 GB, pero no se han publicado mediciones para este adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo base (1B), aunque no se confirma en la model card.
- Opciones de despliegue: PEFT + Transformers segun el ejemplo de uso de la model card (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saksham0123/lora-weight-stealing-merged-mag-orth | Adaptador sobre Llama 3.2 1B | No disponible | PPL 5,794 / 7,195; MCQA 50 % / 75 % | llama3.2 | Hugging Face (0 descargas, 0 likes) |
| meta-llama/Llama-3.2-1B (base) | 1B | No disponible | No disponible en esta ficha | llama3.2 | Hugging Face |
| Adaptadores LoRA genericos sobre Llama 3.2 1B | No disponible | No disponible | No disponible | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas equivalentes; el artefacto es un experimento academico sin pares publicados identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion en seguridad, no un modelo listo para produccion; su proposito es demostrar un ataque de robo de pesos, no ofrecer un asistente general.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Llama 3.2 1B.
- Riesgo de alulcinacion: no evaluado en la model card; los valores de perplejidad (5,794 y 7,195) sugieren un ajuste limitado a dominios muy especificos.
- Limitaciones de contexto e idioma: no disponibles; el modelo base Llama 3.2 1B tiene una ventana de contexto limitada en comparacion con modelos mas grandes, pero no se detalla aqui.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso (incluida la politica de uso aceptable de Meta) y requiere aceptar los terminos del modelo base; el uso comercial esta sujeto a dicha licencia.
- Caveat importante: el propio nombre del repositorio indica que incorpora pesos derivados de un adaptador "victima" supuestamente robado, por lo que su publicacion y reutilizacion plantean implicaciones eticas y legales que deben evaluarse antes de cualquier uso.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado y sin idiomas especificados, lo que refleja su caracter experimental y su falta de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Saksham0123/lora-weight-stealing-merged-mag-orth
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Libreria PEFT: https://huggingface.co/docs/peft
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al proyecto COL873 / ELL8299 / COL8383.
