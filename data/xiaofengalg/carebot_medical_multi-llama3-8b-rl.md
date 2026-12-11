# XiaofengAlg/CareBot_Medical_multi-llama3-8b-rl

## Resumen

CareBot_Medical_multi-llama3-8b-rl es un ajuste fino del modelo Llama 3 de 8B parámetros orientado al dominio médico y sanitario, desarrollado por XiaofengAlg. Parte de una versión instruct propia (CareBot_Medical_multi-llama3-8b-instruct) y aplica una etapa adicional de aprendizaje por refuerzo (RL/DPO) para alinear las respuestas con preferencias clínicas. El modelo está pensado para conversación bilingüe chino-inglés en contextos de salud, según indican las etiquetas del repositorio.

Con 8.030.261.248 parámetros en formato safetensors y una arquitectura transformer decoder-only heredada de Llama 3, el modelo se posiciona en el segmento de asistentes médicos conversacionales de tamano medio, desplegable en hardware relativamente asequible. Su relevancia radica en que combina un modelo base ampliamente soportado por el ecosistema (llama.cpp, vLLM, TGI) con un ajuste específico de dominio y una fase de RL, algo poco frecuente en modelos médicos abiertos de este tamano.

El repositorio tiene muy poca tracción (4 descargas, 0 likes) y el acceso está restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos. La licencia es la Llama 3, lo que impone restricciones de uso comercial y de redistribución que conviene revisar antes de cualquier despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3) |
| Parámetros totales | 8.030.261.248 (~8B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3, presumiblemente 8K; no confirmado en la información) |
| Tipos de cuantización | no disponible en la model card; compatible con cuantización estándar de Llama 3 (GGUF/AWQ/GPTQ) vía ecosistema |
| Idiomas soportados | chino e inglés (según etiquetas del repositorio; la ficha de idiomas aparece como "no disponibles") |
| Licencia | Llama 3 (llama3) |
| Formato de pesos | safetensors (transformers); repo de 16,1 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Librería | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8B parámetros, con la arquitectura estándar de Llama 3 (atención multi-cabeza con RoPE, SwiGLU en el MLP y normalización RMSNorm). No se trata de un MoE ni de una arquitectura híbrida. El pipeline de entrenamiento consta de dos fases encadenadas: primero un ajuste supervisado (SFT) que produce el modelo instruct (CareBot_Medical_multi-llama3-8b-instruct), y después una etapa de aprendizaje por refuerzo (RL/DPO, según las etiquetas "dpo" y "rlhf") para alinear las respuestas con preferencias del dominio médico.

Los datos de entrenamiento declarados en el repositorio son BAAI/IndustryCorpus2 y BAAI/IndustryInstruction_Health-Medicine, dos conjuntos del dominio sanitario en chino e inglés. No se especifica en la información disponible el número de tokens utilizados, la composición exacta del dataset ni los detalles del algoritmo de RL (si fue DPO puro, RLHF con modelo de recompensa o una variante). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en el dominio médico y sanitario, en chino e inglés.
- Respuestas multi-turno orientadas a consultas de salud, con alineación por preferencias (RL/DPO) para mejorar la utilidad clínica.
- Razonamiento básico y explicación de conceptos médicos, dado el ajuste sobre instrucciones del dominio.
- Capacidad multilingüe limitada a chino e inglés según las etiquetas del repositorio.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.
- Compatible con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.

## Casos de uso

- Triaje conversacional de síntomas: el modelo puede mantener una conversación multi-turno en chino o inglés para recoger información inicial del paciente y sugerir el nivel de urgencia, aprovechando su ajuste sobre instrucciones sanitarias.
- Educación para pacientes: generar explicaciones en lenguaje llano sobre diagnósticos, tratamientos o medicación, con la ventaja de estar alineado con preferencias clínicas en lugar de un modelo general.
- Soporte a profesionales sanitarios: resumen y reformulación de notas clínicas o literatura médica en inglés y chino, como asistente de redacción dentro de un flujo supervisado por personal cualificado.
- Preguntas frecuentes en portales de salud: automatizar respuestas a consultas recurrentes sobre prevención, vacunación o hábitos saludables, con contexto conversacional.
- Generación de material divulgativo bilingüe: producir borradores de artículos o folletos sanitarios en ambos idiomas a partir de indicaciones breves.
- Investigación en NLP médico: servir como baseline ajustado por RL para experimentos de evaluación de alineación en dominio sanitario, dado que el modelo base y los datasets son públicos.
- Prototipado de asistentes de salud en entornos con recursos limitados: al ser un modelo de 8B, puede desplegarse en una sola GPU consumer o en CPU con cuantización, lo que facilita pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~16 GB de pesos, más overhead de KV cache; se recomienda al menos 24 GB para contexto largo.
- Cuantización a 8 bits (INT8/GPTQ/AWQ): ~8-9 GB de VRAM, viable en RTX 3090/4090 (24 GB) con margen.
- Cuantización a 4 bits (GGUF Q4_K_M): ~5-6 GB, cabe en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) y en Apple Silicon con memoria unificada.
- GPU recomendadas: A100 40/80 GB o H100 para serving de alta concurrencia en FP16; RTX 4090 para desarrollo y despliegue de baja latencia en cuantización.
- Opciones de despliegue: transformers (referencia), text-generation-inference (etiqueta del repo), vLLM, llama.cpp/Ollama (previa conversión a GGUF), y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CareBot_Medical_multi-llama3-8b-rl | ~8B | no disponible | Llama 3 | Restringido (gated) | Ajuste médico bilingüe zh/en con RL/DPO |
| Meta Llama 3 8B Instruct | ~8B | 8K | Llama 3 | Abierto (gated en HF) | Modelo general, no especializado en dominio médico |
| Meditron-7B (EPFL) | ~7B | 4K-8K | Llama 2 | Abierto | Ajuste médico sobre Llama 2, principalmente inglés |
| BioMistral-7B | ~7B | 8K (Mistral) | Apache 2.0 (base Mistral) | Abierto | Ajuste biomédico, multilingüe limitado |

La comparación con alternativas se basa en características públicas de cada modelo; no hay datos de benchmarks del modelo evaluado que permitan una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Acceso restringido: los pesos requieren aceptar condiciones en Hugging Face; no es descarga directa.
- Licencia Llama 3: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y de nombrar el modelo "Llama 3" en derivados) y condiciones de redistribución.
- Riesgo elevado de alucinación en contexto médico: cualquier salida debe ser revisada por profesionales sanitarios; no apto para uso clínico autónomo.
- Sesgos potenciales derivados de los datasets BAAI (IndustryCorpus2 e IndustryInstruction_Health-Medicine), con posible sobrerrepresentación del contexto sanitario chino.
- Idiomas limitados a chino e inglés según las etiquetas; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se documentan evaluaciones de seguridad, sesgo ni robustez adversarial.
- Tracción mínima del repositorio (4 descargas, 0 likes) y sin benchmarks publicados: la calidad real del ajuste no está validada de forma independiente.
- No se especifica la longitud de contexto efectiva tras el ajuste; asumir la de Llama 3 sin confirmación puede provocar degradación en contextos largos.
- El modelo no debe presentarse como dispositivo médico ni sustituir el juicio clínico; verificar requisitos regulatorios (MDR, FDA) antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-rl
- Modelo base (instruct): https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-instruct
- Dataset BAAI/IndustryCorpus2: https://huggingface.co/datasets/BAAI/IndustryCorpus2
- Dataset BAAI/IndustryInstruction_Health-Medicine: https://huggingface.co/datasets/BAAI/IndustryInstruction_Health-Medicine
- Paper referenciado (arXiv:2412.15236): https://arxiv.org/abs/2412.15236
- Licencia Llama 3: https://llama.meta.com/llama3/license/
