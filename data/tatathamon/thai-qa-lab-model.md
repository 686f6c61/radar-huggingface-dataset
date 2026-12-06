# Tatathamon/thai-qa-lab-model

## Resumen

Thai GPT-2 Fine-Tuned (Cat QA) es un modelo de lenguaje autorregresivo de pequeno tamano desarrollado por Thamon Nualmuak (Tatathamon), estudiante de tercer curso de Ciencias de la Computacion en la Universidad Maejo (Tailandia). Se trata de un ajuste fino del modelo base thai-gpt2 sobre un corpus de 3.000 pares de pregunta-respuesta en tailandes centrados exclusivamente en el tema de los gatos: cuidados, razas, alimentacion y comportamiento.

El modelo resuelve un problema muy acotado: la generacion de respuestas en tailandes a preguntas basicas sobre gatos. No pretende ser un asistente generalista ni un modelo de razonamiento; su proposito declarado es academico y experimental, para estudiar el proceso de ajuste fino de modelos de lenguaje. Con 124,4 millones de parametros y una arquitectura GPT-2 clasica, es un ejemplo de modelo de laboratorio de bajo coste computacional.

Su relevancia actual es limitada pero ilustrativa: sirve como referencia de como un estudiante puede publicar un ajuste fino funcional en Hugging Face con licencia MIT, pesos en safetensors y un pipeline de generacion de texto estandar. No compite con modelos de gran escala ni con LLM modernos; su interes es didactico y de nicho linguistico (tailandes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (GPT-2) |
| Parametros totales | 124.449.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF no confirmada) |
| Idiomas soportados | Tailandes (th) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de thai-gpt2, un GPT-2 adaptado al tailandes, y se ajusta de forma supervisada sobre el dataset cat_qa_3000, compuesto por 3.000 pares de pregunta y respuesta sobre gatos. La arquitectura es un transformer decoder-only clasico con atencion causal completa, sin innovaciones como atencion lineal, mezcla de expertos ni decodificacion especulativa. El tamano de 124,4 millones de parametros es coherente con la configuracion GPT-2 small/medium adaptada al vocabulario tailandes.

No se documenta el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La metrica declarada en la model card es perplexity, pero no se proporciona su valor. El ajuste parece ser un fine-tuning estandar con objetivo de modelado de lenguaje causal sobre pares QA formateados como texto.

## Capacidades

- Generacion de texto en tailandes con estilo de respuesta a preguntas.
- Respuesta a preguntas basicas sobre gatos: cuidados, razas, alimentacion y comportamiento.
- Formato de prompt de tipo "คำถาม: ... คำตอบ:" (pregunta/respuesta) segun el ejemplo de la model card.
- Generacion autoregresiva con parametros de muestreo configurables (temperature, top_k, max_length).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue fuera del tailandes.
- No se documenta modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Prototipo educativo de QA en tailandes: util para demostrar en un aula como se ajusta un GPT-2 sobre un dataset tematico y se evalua con perplexity.
- Chatbot de nicho sobre gatos: puede integrarse en una web o bot de mensajeria para responder preguntas frecuentes sobre cuidado felino en tailandes, con supervision humana por el riesgo de alucinacion.
- Generacion de contenido divulgativo: redaccion de fichas breves sobre razas o cuidados de gatos para blogs o redes en tailandes, siempre con revision editorial.
- Base para experimentos de fine-tuning: punto de partida para estudiantes que quieran comparar tecnicas de ajuste sobre un modelo tailandes pequeno.
- Pruebas de pipelines de generacion de texto: validacion de integracion con transformers, tokenizers y servidores de inferencia en entornos de bajo recursos.
- Investigacion sobre calidad linguistica en tailandes: analisis de coherencia y fluidez en un dominio restringido para estudiar sesgos y limitaciones de modelos pequenos.
- Demostracion de publicacion de modelos: ejemplo de model card, licencia MIT y pesos safetensors para quienes aprenden a distribuir modelos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara la metrica perplexity sin aportar su valor numerico.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB para los pesos (124,4 M de parametros), mas overhead de activaciones y tokenizer.
- VRAM estimada en fp16: aproximadamente 0,25 GB para los pesos.
- Cabe holgadamente en cualquier GPU consumer: GTX 1060, RTX 2060, RTX 3060, RTX 4090, asi como en CPU.
- GPU recomendadas para produccion: no requiere GPU dedicada; una T4 o una RTX 3060 son mas que suficientes para lotes pequenos.
- Opciones de despliegue: transformers (AutoModelForCausalLM), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma su disponibilidad.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la inferencia en CPU es viable con latencias de decenas de milisegundos por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tatathamon/thai-qa-lab-model | 124,4 M | no disponible | th | MIT | Hugging Face |
| thai-gpt2 (modelo base) | no disponible | no disponible | th | no disponible | Hugging Face |
| GPT-2 small (original) | 124 M | 1024 tokens | en | MIT | Hugging Face |
| Modelos QA tailandeses de mayor escala | no disponible | no disponible | th | no disponible | no disponible |

La comparativa directa con alternativas tailandesas de QA no esta disponible en la informacion proporcionada. Frente a GPT-2 small original, comparte orden de magnitud de parametros pero esta adaptado al tailandes y especializado en un dominio muy concreto.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: la propia model card advierte que el modelo puede inventar hechos y no debe usarse como referencia medica o veterinaria.
- Dominio extremadamente restringido: solo cubre preguntas sobre gatos; fuera de ese tema la calidad es impredecible.
- Monolingue: solo tailandes; no se garantiza comportamiento correcto en otros idiomas.
- Entrenado sobre un dataset pequeno (3.000 pares), lo que limita la cobertura y la robustez.
- Sin datos publicados de evaluacion cuantitativa (perplexity no reportada), lo que impide valorar su calidad objetiva.
- No apto para uso clinico, veterinario ni como fuente academica de referencia.
- Licencia MIT permite uso comercial, pero el autor declara el proyecto como academico y experimental; conviene validar el origen del modelo base thai-gpt2 y sus terminos.
- Sin soporte documentado de tool calling, agentes ni contexto largo; no recomendado para pipelines de produccion que requieran fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tatathamon/thai-qa-lab-model
- Dataset referenciado: cat_qa_3000 (no se proporciona URL directa en la informacion disponible)
- Modelo base: thai-gpt2 (no se proporciona URL directa en la informacion disponible)
