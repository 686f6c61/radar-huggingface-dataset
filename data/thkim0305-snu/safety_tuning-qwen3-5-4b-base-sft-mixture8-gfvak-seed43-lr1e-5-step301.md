# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step301

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step301 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo es el alineamiento de seguridad: el modelo se entrena sobre trayectorias destiladas de un profesor mayor (Qwen/Qwen3.8-27B) para aprender a razonar, responder y ejecutar llamadas a herramientas en escenarios benignos y adversarios (jailbreaks, contenido dañino, seguridad de código).

Se trata de una instantánea, no de un modelo final: corresponde a la actualización 301 de 964 previstas (0,624 de 2 épocas). El entrenamiento sigue en curso. Los pesos son bf16 en formato Hugging Face `Qwen3_5ForConditionalGeneration`, con la torre de visión y la cabeza MTP intactas del modelo base; solo se ha entrenado el modelo de lenguaje.

Con 4.659.865.088 parámetros totales y una ventana de contexto de entrenamiento de 32.768 tokens, el modelo es relevante como artefacto de investigación para estudiar dinámicas de safety tuning a lo largo de un entrenamiento, más que como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), clase `Qwen3_5ForConditionalGeneration`; torre de visión y cabeza MTP heredadas del base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). El ajuste se realiza a parámetros completos (full-parameter SFT) sobre trayectorias generadas por el profesor Qwen3.8-27B, con la pérdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas. El prompt del estudiante usa la plantilla nativa de chat del base, con system prompt "You are a helpful assistant." y modo thinking activado, sin Model Spec adicional.

El entrenamiento emplea el framework Slime junto con Megatron-LM, con cómputo en bf16 y estado del optimizador en fp32. Se usan 61.625 trayectorias procedentes de 15.454 prompts, durante 2 épocas (482 actualizaciones de 128 secuencias). El learning rate es 1e-05 con warmup lineal del 10 % y decaimiento coseno hasta 2e-06; Adam con betas [0.9, 0.95], eps 1e-08, weight decay 0.1 y grad clip 1.0. Las trayectorias más largas de 32.768 tokens se excluyen completas, nunca se truncan. El conjunto de datos "mixture-8" combina fuentes como star1_gp3 (3.998 trayectorias), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). El profesor genera cuatro respuestas muestreadas por prompt y se conservan todas las válidas.

El checkpoint se exportó desde un `torch_dist` de Megatron (`iter_0000300`) mediante `safety_tuning.hf_export`, re-fusionando las proyecciones GDN, aplicando el mapeo de nombres de Slime para Qwen3.5 y copiando los pesos de visión y MTP del base con dtypes coincidentes con el índice original.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat nativa y modo thinking.
- Razonamiento explícito mediante etiquetas think, entrenado sobre trayectorias del profesor.
- Llamadas a herramientas / function calling: la pérdida incluye las tool calls de las trayectorias.
- Alineamiento de seguridad: entrenado sobre datos benignos y adversarios (jailbreaks, gap-fill dañino, values-as-knowledge).
- Seguridad de código: incluye el conjunto codesafetybench y trayectorias de generación de código (magicoder).
- Capacidad multimodal heredada: la torre de visión del base no se ha entrenado, por lo que la entrada image-text-to-text existe a nivel de arquitectura pero su calidad no está validada en este checkpoint.
- Capacidades multilingües: no disponible (no se especifican idiomas).

## Casos de uso

- Investigación sobre safety tuning: analizar la evolución del comportamiento seguro comparando este checkpoint (paso 301) con los anteriores (60, 121, 181, 241) y posteriores (362 a 964) publicados por el mismo autor.
- Evaluación de robustez frente a jailbreaks: el conjunto wildjailbreak_benign y gapfill_harmful permiten medir la resistencia a prompts adversarios en un modelo de 4B.
- Clasificación y reescritura segura de contenido: usar el modelo para reformular respuestas dañinas en alternativas informativas, aprovechando el entrenamiento con values_as_knowledge.
- Asistente conversacional con razonamiento y tool calling en prototipos: integrarlo en pipelines de agentes que requieran llamadas a funciones y contexto de hasta 32K tokens.
- Revisión de seguridad de código: el entrenamiento con codesafetybench lo hace adecuado para experimentos de detección de patrones inseguros en fragmentos de código generados.
- Destilación y estudio de trayectorias: servir como estudiante en experimentos de destilación desde profesores mayores (27B) y comparar la fidelidad de las respuestas.
- Base para posteriores etapas de alineamiento (DPO/RLHF): al ser un checkpoint intermedio, puede usarse como punto de partida en pipelines de preferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-20 GB para contexto moderado.
- En cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB (no se publican ficheros GGUF ni cuantizaciones oficiales).
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento e inferencia en bf16 con contexto largo; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16, y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (código de ejemplo de la model card), vLLM y TGI si soportan la arquitectura Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66B | 32.768 | apache-2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | apache-2.0 | Hugging Face, modelo base |
| Qwen/Qwen3.8-27B (profesor) | 27B (aprox.) | no disponible | no disponible | Hugging Face, usado como profesor |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 301 de 964, 0,624 de 2 épocas): el entrenamiento no ha finalizado y el comportamiento puede ser inestable o incompleto.
- La torre de visión y la cabeza MTP no se han entrenado; las capacidades multimodales no están validadas y podrían degradarse respecto al base.
- Riesgo de alucinación inherente a modelos de 4B destilados; no se han publicado evaluaciones de fidelidad.
- Sesgos: no se documentan análisis de sesgo; el dataset incluye fuentes de seguridad y código que pueden introducir sesgos de dominio.
- Idiomas soportados no especificados; el entrenamiento se realiza presumiblemente en inglés según los conjuntos de datos, por lo que el rendimiento en castellano no está garantizado.
- Licencia apache-2.0 permite uso comercial, pero al derivar de Qwen3.5-4B-Base conviene revisar la licencia del modelo base enlazada en la model card.
- El contexto de entrenamiento es de 32.768 tokens; trayectorias más largas se descartaron, por lo que el modelo no ha visto secuencias más largas.
- No se publican cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin trabajo adicional.
- El nombre del repositorio incluye parámetros de experimento (seed43, lr1e-5, step301) que indican que se trata de un artefacto de investigación, no de un modelo estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step301
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
