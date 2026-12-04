# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step663

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step663 es un checkpoint intermedio de ajuste fino supervisado (SFT) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El entrenamiento se ha realizado sobre el conjunto de seguridad "mixture-8", compuesto por 61.625 trayectorias destiladas del profesor Qwen/Qwen3.8-27B a partir de 15.454 prompts. El objetivo es dotar al modelo base de comportamientos alineados en materia de seguridad (respuestas benignas, rechazo de peticiones dañinas, manejo de jailbreaks) manteniendo capacidades de razonamiento, generación de código y uso de herramientas.

El checkpoint corresponde a la actualización de optimizador 663 de 964 (1,38 de 2 épocas), por lo que se trata de un snapshot en curso y no de un modelo final. Los pesos se exportaron en bf16 con el formato `Qwen3_5ForConditionalGeneration`, incluyendo la torre de visión y la cabeza MTP del modelo base sin modificar; solo se entrenó el modelo de lenguaje. El contexto de entrenamiento es de 32.768 tokens.

Con 4.659.865.088 parámetros totales y licencia Apache 2.0, el modelo se posiciona como una alternativa ligera para experimentación en alineación de seguridad sobre la familia Qwen3.5, con la particularidad de incorporar visión heredada del base y etiquetas think para el razonamiento. Su relevancia actual radica en la escasez de checkpoints públicos de SFT de seguridad sobre Qwen3.5-4B y en la documentación detallada del recetario de entrenamiento (Slime + Megatron-LM).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), `Qwen3_5ForConditionalGeneration`; torre de visión y cabeza MTP del base sin entrenar |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y conserva su arquitectura `Qwen3_5ForConditionalGeneration`, que incluye una torre de visión y una cabeza MTP (multi-token prediction) heredadas del base. Solo se entrenó el modelo de lenguaje mediante SFT de parámetros completos sobre trayectorias del profesor Qwen/Qwen3.8-27B, con pérdida calculada sobre el razonamiento, la respuesta final y las llamadas a herramientas. El entrenamiento se realizó con Slime + Megatron-LM en bf16 con estado del optimizador en fp32, sobre 4 GPU H100 de 80 GB.

El conjunto mixture-8 combina diez fuentes: star1_gp3 (3.998), star_benign_v2 (3.651), codesafetybench (3.598), magicoder (3.838), difficult_advice (7.905), wildjailbreak_benign (7.983), star41k_new (9.628), gapfill_benign (6.501), gapfill_harmful (9.723) y values_as_knowledge (4.800). Se generaron cuatro respuestas muestreadas por prompt y se conservaron todas las válidas. Hiperparámetros: learning rate 1e-5 con warmup lineal del 10 % y decaimiento coseno hasta 2e-6, Adam con betas [0.9, 0.95], eps 1e-8, weight decay 0.1 y grad clip 1.0. Las trayectorias superiores a 32.768 tokens se excluyeron completas, nunca se truncaron. El prompt de estudiante usa la plantilla nativa de chat del base, system "You are a helpful assistant." y thinking activado.

## Capacidades

- Generación de texto y razonamiento con etiquetas think activables mediante `enable_thinking=True`.
- Generación de código, incluyendo ejemplos de seguridad de código (codesafetybench) y código general (magicoder).
- Llamadas a herramientas (tool calling): la pérdida se aplica también sobre las llamadas a herramientas.
- Manejo de conversaciones multi-turno mediante la plantilla de chat nativa de Qwen3.5.
- Comportamiento alineado en seguridad: respuestas benignas ante prompts sensibles y rechazo de peticiones dañinas (gapfill_harmful, wildjailbreak_benign).
- Capacidad multimodal heredada del base (torre de visión sin entrenar; entrada image-text-to-text declarada en los tags).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Razonamiento multi-paso orientado a agentes: no confirmado explícitamente en la model card.

## Casos de uso

- Filtrado y moderación de contenido: el modelo puede clasificar y reformular peticiones dañinas en respuestas seguras, aprovechando el entrenamiento sobre gapfill_harmful y wildjailbreak_benign para detectar intentos de jailbreak.
- Asistente de atención al cliente con contexto largo: sus 32.768 tokens permiten gestionar conversaciones multi-turno con historial extenso sin perder el hilo.
- Generación de código en pipelines de CI/CD: al haberse entrenado sobre magicoder y codesafetybench, puede generar parches y revisiones de código con sesgo hacia prácticas seguras.
- Evaluación de robustez frente a jailbreaks: sirve como checkpoint de referencia para comparar la eficacia de distintas mezclas de datos de seguridad en la familia Qwen3.5-4B.
- Investigación en alineación: al ser un snapshot intermedio con checkpoints documentados en las actualizaciones 60, 121, 181, 241, 301, 362, 422, 482, 542, 603, 663, 723, 783, 844, 904 y 964, permite estudiar la evolución del comportamiento de seguridad durante el SFT.
- Asistente con soporte de herramientas: la pérdida sobre tool calls habilita su integración en flujos de agentes que invocan APIs externas.
- Prototipado multimodal ligero: la torre de visión del base permite procesar entradas image-text aunque no se haya ajustado específicamente para tareas de seguridad visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, alrededor de 12-16 GB para contextos moderados.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos; a 4 bits: aproximadamente 2,5-3 GB, aunque no se han publicado pesos cuantizados oficiales.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento o inferencia en bf16 con contexto completo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto reducido.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con cuantización 8 bits o 4 bits, y en GPUs de 12 GB con cuantización agresiva.
- Opciones de despliegue: transformers (referencia oficial), vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF (no se proporcionan pesos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8 (este) | 4,66 B | 32.768 | Apache 2.0 | SFT de seguridad sobre Qwen3.5-4B-Base, snapshot intermedio |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Apache 2.0 | Modelo base sin alineación de seguridad |
| Qwen/Qwen3.8-27B | 27 B (aprox.) | no disponible | no disponible | Profesor usado para destilar trayectorias; mayor tamaño |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (663 de 964 actualizaciones, 1,38 de 2 épocas): no es un modelo final y su comportamiento puede ser inestable o incompleto.
- El ajuste se realizó únicamente sobre el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos del base sin entrenar, por lo que las capacidades multimodales no están alineadas en seguridad.
- Riesgo de alucinación inherente a los modelos de 4B y no cuantificado en la model card.
- Sesgos conocidos: no documentados; el dataset incluye fuentes de seguridad y benignas, pero no se detalla la composición demográfica o cultural.
- Idiomas soportados no especificados; el prompt de sistema está en inglés ("You are a helpful assistant."), lo que puede sesgar el comportamiento hacia ese idioma.
- Las trayectorias de más de 32.768 tokens se descartaron, lo que puede reducir el rendimiento en tareas que requieran contextos más largos.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot de investigación conviene validar el comportamiento antes de desplegarlo en producción.
- No se han publicado pesos cuantizados oficiales ni resultados de evaluación de seguridad estandarizados (p. ej., harmlessness benchmarks), lo que dificulta verificar la eficacia real del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-seed43-lr1e-5-step663
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Profesor (referencia en la model card): Qwen/Qwen3.8-27B
