# p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-GGUF

## Resumen

p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-GGUF es la exportación en formato GGUF del ajuste fino de Qwen2.5-7B-Instruct sobre el dataset médico AlpaCare-MedInstruct-52k. El modelo lo desarrolla el usuario independiente p-sahas con cómputo autofinanciado en Google Colab, empleando QLoRA de Unsloth con rango 16 sobre 5.000 pasos. El resultado es un asistente conversacional orientado a instrucciones médicas en inglés, pensado para exploración educativa y prototipos de investigación, no para uso clínico.

La relevancia de esta ficha reside en que empaqueta un ajuste fino médico en cuantizaciones listas para inferencia local (Q4_K_M y Q8_0), de modo que puede ejecutarse en Ollama, llama.cpp o LM Studio sin necesidad de GPU de datacenter. El modelo hereda la arquitectura transformer densa de Qwen2.5-7B con 7.615.616.512 parámetros y una ventana de contexto de 32.768 tokens (característica de la familia Qwen2.5, aunque la model card no la explicita).

El autor declara métricas de validación pre-cuantización (loss 0,6944, perplejidad 2,0, ROUGE-L 0,4134) y una evaluación con juez LLM de 3,83 sobre 5, pero también un win rate A/B ciego del 0 % frente al modelo base, lo que sugiere que las mejoras sobre el original no están claramente demostradas. Es un dato crítico a tener en cuenta antes de adoptarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen2.5-7B) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (la familia Qwen2.5-7B-Instruct soporta 32.768 tokens) |
| Tipos de cuantización | Q4_K_M (4,36 GB) y Q8_0 (7,54 GB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen2.5-7B-Instruct; verificar términos del dataset AlpaCare-MedInstruct-52k) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer causal denso con 7.615.616.512 parámetros. Sobre esa base se aplicó un ajuste fino supervisado con QLoRA (cuantización de 4 bits del modelo base más adaptadores de bajo rango), usando la implementación de Unsloth. Los hiperparámetros declarados son rango 16 y 5.000 pasos de entrenamiento. El dataset empleado es lavita/AlpaCare-MedInstruct-52k, un corpus de instrucciones médicas en inglés derivado del trabajo AlpaCare (arXiv:2310.14558), que combina instrucciones clínicas diversas con respuestas generadas y curadas.

No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset, la presencia de RLHF/DPO posterior ni detalles sobre la estrategia de enmascarado de pérdida. Tampoco se documentan innovaciones técnicas propias más allá del uso de QLoRA y Unsloth para reducir requisitos de memoria durante el entrenamiento. Los pesos finales se fusionaron en 16 bits antes de generar las cuantizaciones GGUF Q4_K_M y Q8_0, que son las que se distribuyen en este repositorio.

## Capacidades

- Generación de texto conversacional en inglés con estilo de asistente médico educativo.
- Seguimiento de instrucciones médicas: reescritura de lenguaje clínico a lenguaje para pacientes, resúmenes de notas clínicas de ejemplo y explicación de terminología.
- Razonamiento básico sobre conceptos de salud y medicina general, limitado al conocimiento adquirido en el ajuste fino y en el modelo base.
- Soporte de conversaciones multi-turno mediante plantilla ChatML / Qwen2.5.
- Compatibilidad con tool calling y function calling heredada de Qwen2.5-7B-Instruct (no verificada específicamente tras el ajuste fino).
- Capacidades multilingües limitadas: la model card declara únicamente inglés, aunque el modelo base Qwen2.5 es multilingüe.
- No incluye visión, audio ni modo de razonamiento extendido (thinking mode).
- Integración con Ollama, llama.cpp, LM Studio y llama-cpp-python; servidor compatible con API OpenAI mediante llama-server.

## Casos de uso

- Exploración educativa local de terminología médica: el modelo puede ejecutarse en un portátil con Ollama usando Q4_K_M y responder preguntas sobre conceptos clínicos básicos, útil para estudiantes que quieran practicar sin conexión.
- Reescribir informes clínicos de ejemplo a lenguaje comprensible para pacientes: adecuado por su ajuste sobre AlpaCare-MedInstruct, que incluye tareas de simplificación de lenguaje médico.
- Prototipos de RAG sobre documentación médica verificada: al poder desplegarse con llama-server y una API compatible con OpenAI, se integra en pipelines de recuperación aumentada en sandboxes offline.
- Resumen de notas clínicas sintéticas en entornos de investigación: el contexto de 32.768 tokens de la familia base permite procesar documentos moderadamente largos, siempre con datos no reales.
- Generación de material de formación sanitaria: creación de preguntas y respuestas de práctica sobre temas médicos generales para cursos, con revisión humana obligatoria.
- Evaluación comparativa de ajustes finos médicos: sirve como referencia para investigar el efecto de QLoRA con rango 16 sobre 5.000 pasos frente al modelo base, dado que el autor publica métricas de validación.
- Asistente de primera línea en demos de atención al paciente simulada: para pruebas de UX conversacional en entornos controlados, nunca con pacientes reales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente). Las métricas de loss, perplejidad y ROUGE-L corresponden al modelo fusionado en 16 bits antes de la cuantización.

| Métrica | Dataset / evaluador | Valor |
|---|---|---|
| Validation Loss | AlpaCare-MedInstruct-52k (16-bit pre-cuantización) | 0,6944 |
| Validation Perplexity | AlpaCare-MedInstruct-52k (16-bit pre-cuantización) | 2,0 |
| ROUGE-L F1 | AlpaCare-MedInstruct-52k (16-bit pre-cuantización) | 0,4134 |
| Gemini Judge (1-5) | gemini-3.5-flash-lite | 3,83 |
| Blind A/B Win Rate vs Base | Comparación por pares | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MedQA, PubMedQA) en la información disponible. El win rate del 0 % frente al modelo base es una señal de alerta sobre la eficacia real del ajuste fino.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M: aproximadamente 4,7 GB de huella según el autor; archivo de 4,36 GB.
- VRAM/RAM para Q8_0: aproximadamente 8,1 GB de huella según el autor; archivo de 7,54 GB.
- GPU consumer compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 pueden ejecutar ambas cuantizaciones; la Q4_K_M cabe incluso en GPUs de 6-8 GB.
- CPU: inferencia viable con llama.cpp en CPU, aunque con latencia mayor; se recomienda al menos 8 GB de RAM para Q4_K_M y 16 GB para Q8_0.
- Despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), llama.cpp (`llama-cli`, `llama-server` con API compatible OpenAI), LM Studio y llama-cpp-python.
- vLLM y TGI no son opciones directas para GGUF en este repositorio; requerirían los pesos 16-bit del repositorio base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-GGUF | 7,6 B | no disponible (base: 32.768) | Ajuste fino médico con QLoRA | Apache-2.0 | GGUF |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Asistente general | Apache-2.0 | safetensors, GGUF |
| lavita/AlpaCare-MedInstruct (base del dataset) | no disponible | no disponible | Dataset de instrucciones médicas | no disponible | no disponible |
| Modelos médicos ajustados sobre Llama o Mistral de 7-8 B | ~7-8 B | variable | Asistentes médicos educativos | variable | safetensors, GGUF |

La comparación directa con otros ajustes finos médicos de 7-8 B no está disponible en la información proporcionada. Frente a Qwen2.5-7B-Instruct, este modelo añade especialización médica declarada pero, según el propio autor, no supera al base en la prueba A/B ciega.

## Limitaciones y advertencias

- Aviso explícito del autor: no es un dispositivo médico; prohibido su uso para diagnóstico clínico, prescripción, triaje o atención real a pacientes.
- El win rate A/B ciego frente al modelo base es del 0 %, lo que cuestiona que el ajuste fino aporte mejoras medibles sobre Qwen2.5-7B-Instruct.
- Las métricas declaradas (loss, perplejidad, ROUGE-L, juez Gemini) no están verificadas de forma independiente y proceden del propio autor.
- Riesgo de alucinación en contenido médico: puede generar afirmaciones plausibles pero incorrectas sobre fármacos, dosis o diagnósticos.
- Idioma limitado al inglés según la model card; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia Apache-2.0 heredada del modelo base, pero los términos del dataset AlpaCare-MedInstruct-52k deben verificarse por separado para uso comercial.
- Solo se distribuyen dos cuantizaciones (Q4_K_M y Q8_0); no hay variantes de 2-3 bits ni versiones para vLLM/TGI en este repositorio.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar los sesgos del corpus médico de entrenamiento y del modelo base.
- Modelo de un solo autor, sin revisión por pares ni proceso de validación clínica; idoneidad únicamente para educación e investigación.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-GGUF
- Modelo fusionado 16-bit: https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k
- Adaptador LoRA: https://huggingface.co/p-sahas/Qwen2.5-7B-Instruct-AlpaCare-MedInstruct-QLoRA-r16-5k-LoRA
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset AlpaCare-MedInstruct-52k: https://huggingface.co/datasets/lavita/AlpaCare-MedInstruct-52k
- Paper Qwen2.5 (arXiv:2412.15115): https://arxiv.org/abs/2412.15115
- Paper AlpaCare (arXiv:2310.14558): https://arxiv.org/abs/2310.14558
- Paper QLoRA (arXiv:2305.14314): https://arxiv.org/abs/2305.14314
- Perfil del autor: https://huggingface.co/p-sahas
