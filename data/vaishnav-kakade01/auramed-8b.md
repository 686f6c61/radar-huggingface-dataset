# vaishnav-kakade01/AuraMed-8B

## Resumen

AuraMed-8B es un modelo de lenguaje especializado en dominio médico y razonamiento clínico, desarrollado por el usuario vaishnav-kakade01 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo base Intelligent-Internet/II-Medical-8B-1706, que a su vez deriva de la familia Qwen3, lo que sitúa al modelo dentro de la arquitectura transformer de 8.190.735.360 parámetros totales con capacidad de generación de texto, razonamiento clínico y function calling.

El modelo resuelve el problema de aplicar un LLM generalista a tareas médicas estructuradas —como preguntas de examen tipo USMLE, razonamiento sobre literatura biomédica y llamadas a funciones en entornos clínicos— sin necesidad de un pipeline complejo. Su relevancia actual radica en que combina un tamaño de 8B parámetros (manejable en hardware de consumo con cuantización) con resultados declarados competitivos en benchmarks médicos como MedQA (89,47 % de precisión) y capacidades de tool calling medidas en BFCL V4.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. El modelo está etiquetado únicamente para inglés y no se dispone de información pública sobre longitud de contexto, esquema de cuantización o detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del repositorio) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa de la familia Qwen3, con 8.190.735.360 parámetros totales según los metadatos del Hub. Es un fine-tuning del checkpoint Intelligent-Internet/II-Medical-8B-1706, un modelo médico de 8B parámetros de la organizacion Intelligent Internet. Los tags del repositorio indican capacidades de razonamiento, function calling y conversacion, lo que sugiere que el ajuste se ha orientado a tareas clínicas con soporte de llamadas a herramientas.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El modelo referencia el paper arXiv:2412.18925 en sus tags, pero no se ha proporcionado el contenido de dicho paper en la informacion disponible.

## Capacidades

- Generacion de texto en dominio medico y razonamiento clinico.
- Resolucion de preguntas de opcion multiple de tipo examen medico (MedQA/USMLE, MedMCQA, PubMedQA).
- Function calling / tool calling, con resultados declarados en BFCL V4.
- Razonamiento multi-paso orientado a tareas clinicas.
- Conversacion multi-turno (tag "conversational").
- Capacidades de razonamiento general (tag "reasoning").
- Soporte de inferencia via text-generation-inference y endpoints compatibles.
- No se ha documentado soporte de vision, audio ni modo de pensamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- **Apoyo a la formacion medica**: el modelo puede generar y resolver preguntas tipo USMLE con explicaciones, aprovechando su 89,47 % de precision declarada en MedQA (4 opciones) para construir bancos de preguntas y tutorizacion interactiva.
- **Triaje y preguntas frecuentes clinicas**: integrado en un chatbot de atencion al paciente, el modelo gestiona conversaciones multi-turno en ingles y puede derivar a profesionales mediante function calling cuando detecta sintomas de alarma.
- **Recuperacion aumentada sobre literatura biomedica**: combinado con un motor de busqueda (RAG), el modelo responde preguntas sobre articulos cientificos; su rendimiento del 76,8 % en PubMedQA (PQA-L) lo hace adecuado para resumen y respuesta extractiva sobre abstracts.
- **Automatizacion de historiales y extraccion estructurada**: usando tool calling (BFCL V4 con 80,19 % en Non-Live AST), el modelo puede convertir notas clinicas en campos estructurados (diagnosticos, medicacion, dosis) para integrarlos en un HIS/EMR.
- **Asistente de codigo para pipelines clinicos**: aunque no es un modelo de codigo generalista, su soporte de function calling permite generar llamadas a APIs de laboratorio o farmacia dentro de flujos automatizados.
- **Evaluacion y benchmarking interno**: util como baseline medico de 8B para comparar con modelos generalistas en tareas de opcion multiple y function calling antes de desplegar soluciones mayores.
- **Generacion de material de estudio**: redaccion de resumenes, casos clinicos simulados y preguntas de repaso para estudiantes de medicina en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| MedQA (USMLE, 4 opciones) | Accuracy (full test, 1273) | 89,47 % |
| MedMCQA | Accuracy (seeded 1234, random 500) | 73,2 % |
| PubMedQA (PQA-L) | Accuracy (seeded 1234, random 500) | 76,8 % |
| BFCL V4 | Non-Live AST Acc | 80,19 % |
| BFCL V4 | Live Acc | 78,24 % |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en estos mismos benchmarks, ni datos de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en FP16/BF16, aproximadamente 16-17 GB solo para pesos (8,19B parametros x 2 bytes), mas overhead de KV cache; en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, aproximadamente 5-6 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- **GPU recomendadas**: A100 40GB, H100, L40S o A6000 para despliegue en produccion en BF16. Para cuantizacion 4/8 bits, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- **Consumer GPU**: si cabe en GPUs de 24 GB (RTX 4090/3090) con cuantizacion; en 16 GB (RTX 4080) solo con cuantizacion agresiva de 4 bits y contexto reducido.
- **Opciones de despliegue**: transformers (libreria declarada), text-generation-inference (tag "text-generation-inference"), endpoints compatibles. No se ha confirmado soporte de llama.cpp, Ollama ni vLLM en la informacion disponible, aunque al ser un transformer Qwen3 con safetensors es probable que pueda convertirse a GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AuraMed-8B | 8,19B | No disponible | MedQA 89,47 %; BFCL V4 Non-Live 80,19 % | Apache 2.0 | Gated en HF |
| Intelligent-Internet/II-Medical-8B-1706 (modelo base) | 8B (aprox.) | No disponible | No disponible en esta ficha | No disponible | HF |
| Modelos medicos 8B de la familia Qwen3 | 8B (aprox.) | No disponible | No disponible | No disponible | HF |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas (por ejemplo, Meditron, BioMistral o MedGemma). La comparativa se limita al modelo base declarado.

## Limitaciones y advertencias

- **Solo ingles**: el tag de idiomas indica unicamente "en"; no hay soporte documentado de castellano ni de otros idiomas.
- **Acceso restringido (gated)**: requiere aceptar condiciones en Hugging Face, lo que anade friccion a la descarga y al despliegue automatizado.
- **Resultados no verificados**: todos los benchmarks del model-index tienen `verified: false`; deben tratarse como declaraciones del autor.
- **Riesgo de alucinacion clinica**: al ser un modelo medico, cualquier salida debe validarse por profesionales; no debe usarse como sustituto de diagnostico ni prescripcion.
- **Sesgos**: no se ha documentado analisis de sesgos; los modelos medicos entrenados en ingles tienden a sobrerrepresentar poblaciones y practicas clinicas anglosajonas.
- **Contexto desconocido**: no se ha publicado la longitud de contexto, lo que impide planificar tareas de documentos largos con garantias.
- **Sin datos de entrenamiento**: no se conoce la composicion del dataset ni si hubo RLHF/DPO, lo que limita la evaluacion de riesgos.
- **Licencia Apache 2.0**: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de produccion.
- **Uso clinico**: no se declara conformidad con normativas sanitarias (MDR, FDA, HIPAA); su uso en entornos reales de salud requeriria evaluacion regulatoria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/vaishnav-kakade01/AuraMed-8B
- Modelo base: https://huggingface.co/Intelligent-Internet/II-Medical-8B-1706
- Paper referenciado en tags: https://arxiv.org/abs/2412.18925
- Dataset MedQA: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Dataset PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- Berkeley Function Calling Leaderboard: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
