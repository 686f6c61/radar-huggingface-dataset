# zhangleibj/myjev-4b-decision

## Resumen

myjev-4b-decision es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-4B-Base que transforma un modelo de lenguaje generativo en un clasificador de decisiones tipadas. Desarrollado por el usuario zhangleibj, el adaptador no genera texto: dada una entrada (state) y una pregunta con un conjunto fijo de opciones (entre 2 y 26), realiza una única pasada forward y devuelve una distribución de probabilidad calibrada sobre las opciones leyendo los logits del siguiente token correspondiente a las letras de cada opción (A, B, C, etc.), aplicando después un softmax con temperatura ajustada (T = 1,411).

El modelo resuelve el problema de obtener clasificaciones rápidas, deterministas y calibradas sin el coste y la variabilidad de la generación autoregresiva. Se enmarca en la categoría de "modelos de decisión de sistema uno" y soporta tres tipos de tarea: elección entre opciones (choice), preguntas de sí/no (noul) y puntuación ordinal (score). Está pensado para inglés y chino.

Su relevancia actual radica en que demuestra que un modelo de 4B parámetros puede alcanzar precisiones del 97-99% en clasificación de intenciones y del 90% en verificación de afirmaciones, con una sola pasada forward, lo que reduce latencia y coste frente a alternativas generativas. El repositorio ocupa 0,3 GB e incluye pesos en formato PEFT (safetensors) y una variante para Apple Silicon vía MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B-Base) con adaptador LoRA; clasificación por lectura de logits de letras de opción |
| Parametros totales | 4B (modelo base); el adaptador LoRA es de tamaño reducido (repo de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat16 (GPU), 8-bit (MLX); no se documentan otras |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | research-only (solo investigación; parte de los datos de entrenamiento prohíbe uso comercial) |
| Formato de pesos | safetensors (PEFT/PyTorch y MLX) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3.5-4B-Base, un transformer decoder-only de 4B parámetros, mediante LoRA (Low-Rank Adaptation) con la librería PEFT. La innovación clave no está en la arquitectura del modelo base, sino en el mecanismo de decisión: en lugar de generar la respuesta token a token, se construye un prompt de elección múltiple con las opciones etiquetadas por letras y se leen los logits del siguiente token en las posiciones correspondientes a esas letras. Tras aplicar un softmax con temperatura ajustada (T = 1,411, calibrada sobre datos de validación), se obtiene una distribución de probabilidad calibrada sobre las opciones. Esto convierte al modelo en un clasificador de una sola pasada, sin generación de texto.

Los datos de entrenamiento provienen de una mezcla de conjuntos públicos: ZefanCai/Open-Jev, PolyAI/banking77 (intenciones bancarias), clinc/clinc_oos (detección de intenciones fuera de dominio), facebook/anli y alisawuffles/WANLI (inferencia de lenguaje natural), tasksource/defeasible-nli, tals/vitaminc (verificación de hechos), nvidia/Aegis-AI-Content-Safety-Dataset-2.0 (seguridad de contenido), nvidia/HelpSteer2 y clue/clue (evaluación en chino). No se especifica el número total de tokens de entrenamiento ni si se empleó RLHF o DPO. El repositorio incluye pipelines de entrenamiento, evaluación, calibración y servicio en MLX y PyTorch.

## Capacidades

- Clasificación de intenciones y elección entre opciones (2 a 26 opciones), con probabilidades calibradas en una sola pasada forward.
- Preguntas de sí/no (noul) con probabilidad explícita de "yes".
- Puntuación ordinal (score): estimación del valor esperado sobre una escala ordenada de opciones.
- Verificación de afirmaciones y fact-checking (aproximadamente 90% según la model card).
- Inferencia de lenguaje natural (NLI) y razonamiento adversarial (ANLI en torno al 63%).
- Clasificación de seguridad de contenido.
- Soporte bilingüe inglés-chino.
- No genera texto: no soporta tool calling, function calling ni razonamiento multi-paso generativo.
- No dispone de modo thinking ni capacidades de visión o audio.

## Casos de uso

- Clasificación de tickets de soporte: el modelo asigna un ticket a un equipo (facturación, soporte técnico, seguridad de cuenta, logística) leyendo una sola pasada forward y devolviendo la opción más probable con su probabilidad, lo que permite enrutamiento automático con umbral de confianza.
- Detección de intenciones en asistentes conversacionales: sobre dominios como banking77 o clinc_oos, clasifica la intención del usuario entre decenas de opciones con precisión del 97-99%, adecuado para enrutar conversaciones en un chatbot.
- Verificación de afirmaciones en pipelines de moderación o periodismo: dado un texto y una afirmación, decide si está respaldada, refutada o no hay información, con una precisión en torno al 90% en el conjunto de verificación.
- Análisis de sentimiento ordinal y satisfacción de cliente: mediante el tipo score, estima el nivel de insatisfacción en una escala ordenada (satisfecho, leve, claro, muy enfadado) y devuelve el valor esperado, útil para priorización de casos.
- Moderación de contenido y clasificación de seguridad: usando el tipo choice sobre categorías de seguridad, clasifica contenido potencialmente dañino en una sola pasada, adecuado para filtrado previo a revisión humana.
- Análisis de cláusulas contractuales: el modelo acepta un JSON serializado con cláusulas y responde preguntas como si un contrato permite la terminación anticipada, con opciones predefinidas, útil para extracción de información legal estructurada.
- Clasificación de bajo coste en producción: al no generar texto y requerir una sola pasada forward, es adecuado para despliegues de alto throughput donde la latencia y el coste por inferencia son críticos.
- Despliegue en Apple Silicon: la variante MLX en 8 bits permite ejecutar el adaptador en equipos con chip Apple para prototipado local.

## Benchmarks y rendimiento

| Tarea / conjunto | Resultado |
|---|---|
| Clasificación de intenciones | 97-99% |
| Verificación de afirmaciones (fact-checking) | ~90% |
| NLI adversarial (ANLI) | ~63% |
| Puntuación exacta en 5 niveles | 44,5% |

No se han publicado resultados desglosados por conjunto (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card y corresponden a conjuntos de evaluación de retención (held-out) en GPU bfloat16 y MLX 8-bit.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, el modelo base de 4B requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA añade una cantidad marginal. En cuantización de 8 bits (MLX) se reduce a unos 4-5 GB.
- GPU recomendadas: NVIDIA A100, H100 para despliegues de alto throughput; RTX 4090, RTX 3090 y GPUs con 12 GB o más para inferencia en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con al menos 12 GB de VRAM en bfloat16; en 8 bits, en GPUs con 8 GB o más.
- Opciones de despliegue: PEFT sobre transformers (PyTorch), MLX-LM en Apple Silicon. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma numérica; al tratarse de una sola pasada forward sin generación, la latencia es sustancialmente menor que la de un modelo generativo equivalente, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myjev-4b-decision | 4B (LoRA) | No disponible | Clasificación por logits de letras, una pasada | research-only | Hugging Face |
| Qwen3.5-4B-Base | 4B | No disponible | Generación de texto | Según modelo base | Hugging Face |
| Clasificadores BERT (p. ej. banking77) | 100-300M | 512 tokens | Clasificación supervisada | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada. La comparación cualitativa se limita al modelo base (generativo, requiere decodificación) y a clasificadores pequeños tipo BERT (menor capacidad pero menor coste). No disponible para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia research-only: parte de los datos de entrenamiento prohíbe el uso comercial; no apto para producción comercial sin revisión legal.
- Solo soporta inglés y chino; no se documentan otros idiomas.
- No genera texto: no sirve para tareas generativas, tool calling, agentes ni razonamiento multi-paso.
- Rendimiento débil en razonamiento adversarial (ANLI ~63%) y en puntuación exacta de 5 niveles (44,5%), lo que limita su uso en tareas de razonamiento complejo o escalas finas.
- Riesgo de alucinación inherente al modelo base, aunque mitigado por el formato de decisión cerrada.
- Sesgos potenciales heredados de los conjuntos de entrenamiento (banking77, Aegis, HelpSteer2, etc.), no documentados explícitamente.
- Limitaciones de contexto no especificadas; el formato de prompt con opciones consume tokens y puede afectar a entradas largas.
- No afiliado ni respaldado por TypeSafe AI.
- La calibración depende de la temperatura ajustada (1,411); cambios en el prompt o en el modelo base pueden degradar la calibración.

## Enlaces

- Hugging Face: https://huggingface.co/zhangleibj/myjev-4b-decision
- Repositorio GitHub: https://github.com/plmxx/myjev
- Plantilla de datos de entrenamiento: https://github.com/plmxx/myjev/blob/main/examples/train_data_template.jsonl
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
