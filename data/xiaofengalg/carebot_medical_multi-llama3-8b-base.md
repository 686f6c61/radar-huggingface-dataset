# XiaofengAlg/CareBot_Medical_multi-llama3-8b-base

## Resumen

CareBot_Medical_multi-llama3-8b-base es un ajuste fino (fine-tuning) supervisado del modelo Meta-Llama-3-8B, desarrollado por XiaofengAlg y orientado a dominios sanitarios y conversacionales bilingües (chino e inglés). El modelo parte de la arquitectura transformer decoder-only densa de Llama 3 y hereda sus 8.030.261.248 parámetros, sin modificaciones estructurales en la arquitectura base.

El problema que aborda es la adaptación de un modelo generalista a terminología médica, salud y psicología, incluyendo medicina tradicional china, mediante entrenamiento sobre corpus específicos del sector (IndustryCorpus2 y subconjuntos de medicina, salud y psicología de BAAI, además de IndustryInstruction). Está etiquetado como trabajo asociado a AAAI-2025 (arXiv:2412.15236), lo que sugiere una publicación académica de referencia para el modelo.

Su relevancia es limitada en términos de adopción: apenas 4 descargas y 0 likes en el momento de la consulta, y el repositorio está restringido (gated), requiriendo aceptar condiciones en Hugging Face. No obstante, resulta interesante como ejemplo de especialización vertical de Llama 3 en el ámbito clínico y como base para experimentación en dominios médicos bilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3), densa |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3 soporta 8.192 tokens; el autor no especifica modificacion) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, sin variantes GGUF/AWQ/GPTQ documentadas) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Llama 3 Community License (llama3) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Acceso | Restringido (gated) |
| Modelo base | meta-llama/Meta-Llama-3-8B |
| Libreria | transformers |
| Pipeline | text-generation |
| Compatibilidad | text-generation-inference, endpoints compatible |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Llama 3 8B original: transformer decoder-only denso, con embeddings rotatorios (RoPE), activacion SwiGLU y normalizacion RMSNorm. No se documenta en la informacion disponible ninguna modificacion estructural, atencion lineal, decodificacion especulativa ni variantes MoE.

El entrenamiento consiste en un ajuste fino supervisado (SFT) sobre datasets de BAAI: IndustryCorpus2, el subconjunto IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine e IndustryInstruction. No se especifica en la informacion proporcionada el numero exacto de tokens de entrenamiento, la composicion detallada del dataset, ni si se aplicaron fases de RLHF o DPO. La referencia arXiv:2412.15236 (asociada a AAAI-2025) es el paper de referencia, aunque sus detalles tecnicos no se incluyen en los metadatos disponibles.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con especializacion en terminologia medica, salud, psicologia y medicina tradicional china.
- Respuesta a preguntas de dominio sanitario (orientacion informativa, no diagnostico clinico).
- Razonamiento basico y generacion de texto general heredados del modelo base Llama 3 8B.
- Soporte de conversaciones multi-turno (etiquetado como conversational).
- Capacidad de integracion en pipelines de text-generation-inference y endpoints compatibles.
- Capacidades de codigo y matematicas: las heredadas del modelo base, no reforzadas especificamente en el ajuste.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas especificamente.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito: no documentado.

## Casos de uso

- Asistente informativo de salud bilingüe: el modelo puede gestionar consultas en chino e ingles sobre sintomas, terminologia medica y conceptos de medicina tradicional china, aprovechando el ajuste sobre corpus especializados del sector.
- Triage conversacional no diagnostico: util como primera capa de clasificacion de consultas sanitarias, derivando casos complejos a profesionales, gracias a su capacidad de mantener conversaciones multi-turno.
- Generacion de material divulgativo sanitario: redaccion de articulos, fichas o resumenes sobre salud y psicologia en ambos idiomas, con el vocabulario tecnico adquirido en el ajuste.
- Traduccion asistida de contenido medico chino-ingles: el modelo puede apoyar la traduccion de textos clinicos o divulgativos entre ambos idiomas, aunque requiere revision humana por el riesgo de alucinacion.
- Extraccion y estructuración de informacion de textos medicos: resumen de historiales o documentos sanitarios en tareas de preprocesamiento, con validacion posterior.
- Base para investigacion academica en NLP clinico: sirve como punto de partida para experimentos de ajuste adicional en dominios medicos, dado su origen academico (AAAI-2025) y su licencia Llama 3.
- Prototipado de chatbots de salud en entornos controlados: su compatibilidad con text-generation-inference y endpoints facilita el despliegue rapido en entornos de prueba.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB de pesos, mas overhead de activaciones y KV cache; se recomienda al menos 20-24 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB; en 4 bits, aproximadamente 5-6 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4090 viables con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y GPUs con al menos 24 GB en FP16; en GPUs de 8-16 GB requiere cuantizacion (no se publican variantes GGUF oficiales).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM; llama.cpp u Ollama requeririan conversion manual a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CareBot_Medical_multi-llama3-8b-base | 8,03 B | No disponible | Llama 3 | Gated | Ajuste medico bilingüe zh/en |
| meta-llama/Meta-Llama-3-8B | 8,03 B | 8.192 tokens | Llama 3 | Gated | Modelo base generalista |
| Modelos medicos open source comparables (p. ej. variantes Meditron, BioMistral) | 7-8 B tipicamente | Variable | Variable | Variable | No se dispone de datos verificados en la informacion proporcionada |

La comparacion con alternativas medicas especificas no puede completarse con rigor porque no se han facilitado datos de rendimiento del modelo en la informacion disponible.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion en contexto clinico: el modelo es un ajuste supervisado sin garantias de veracidad; no debe usarse para diagnostico, prescripcion ni decision terapeutica.
- Sesgos: hereda los sesgos del corpus de entrenamiento (IndustryCorpus2 y subconjuntos de BAAI) y del Llama 3 base; no se documentan evaluaciones de sesgo.
- Limitaciones de idioma: solo chino e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: no se especifica si se amplio la ventana de contexto respecto a los 8.192 tokens de Llama 3; conviene asumir el limite del modelo base.
- Licencia Llama 3: uso comercial permitido bajo condiciones (incluida la politica de uso aceptable de Meta y obligaciones de atribucion); el acceso esta restringido en Hugging Face y requiere aceptar terminos.
- Adopcion muy baja (4 descargas, 0 likes) y sin validacion comunitaria: no hay evidencia externa de calidad ni de robustez en produccion.
- Sin variantes cuantizadas oficiales ni documentacion de despliegue: la integracion en produccion requiere trabajo adicional de conversion y validacion.
- Origen academico: la referencia arXiv:2412.15236 no se detalla en los metadatos; conviene revisar el paper antes de confiar en afirmaciones de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-base
- Paper de referencia: https://arxiv.org/abs/2412.15236
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Dataset IndustryCorpus2: https://huggingface.co/datasets/BAAI/IndustryCorpus2
- Dataset IndustryCorpus2 medicine/health/psychology/TCM: https://huggingface.co/datasets/BAAI/IndustryCorpus2_medicine_health_psychology_traditional_chinese_medicine
- Dataset IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
