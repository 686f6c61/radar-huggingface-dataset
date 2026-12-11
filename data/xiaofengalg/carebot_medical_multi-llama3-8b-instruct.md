# XiaofengAlg/CareBot_Medical_multi-llama3-8b-instruct

## Resumen

CareBot_Medical_multi-llama3-8b-instruct es un ajuste fino (fine-tuning) supervisado del modelo base XiaofengAlg/CareBot_Medical_multi-llama3-8b-base, que a su vez deriva de la familia Llama 3 de 8.000 millones de parametros de Meta. Lo desarrolla el usuario XiaofengAlg y esta orientado especificamente a conversacion medica bilingue (chino e ingles), segun indican sus etiquetas y la documentacion asociada. El modelo se presenta como un asistente conversacional para el dominio sanitario, entrenado sobre conjuntos de datos de instrucciones del sector salud publicados por BAAI (IndustryInstruction_Health-Medicine, IndustryInstruction e IndustryCorpus2).

La relevancia de este modelo radica en su especializacion vertical: en lugar de un LLM generalista, ofrece un ajuste orientado a dialogos clinicos, triaje conversacional y consultas medicas en dos idiomas, con un tamano de 8B que permite despliegue en infraestructura moderada. Esta vinculado al paper arXiv:2412.15236 y a la conferencia AAAI 2025, lo que sugiere una publicacion academica de respaldo, aunque la ficha tecnica disponible no detalla los resultados experimentales.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es la Llama 3 de Meta, lo que impone restricciones de uso comercial y de redistribucion que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), ajuste fino supervisado |
| Parametros totales | 8.030.261.248 (8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (compatible con cuantizaciones estandar de Llama 3: GPTQ, AWQ, GGUF, segun herramientas externas) |
| Idiomas soportados | chino e ingles (bilingue, segun etiquetas del repositorio) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,1 GB |
| Modelo base | XiaofengAlg/CareBot_Medical_multi-llama3-8b-base |
| Libreria | transformers |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer decoder-only de Llama 3, con 8.000 millones de parametros en configuracion densa. Sobre el modelo base CareBot_Medical_multi-llama3-8b-base se aplica un ajuste fino de instrucciones (instruction tuning) orientado a conversacion medica. Los datos de entrenamiento declarados en las etiquetas del repositorio incluyen IndustryInstruction_Health-Medicine, IndustryInstruction e IndustryCorpus2, todos ellos conjuntos publicados por BAAI y centrados en instrucciones del dominio sanitario y corpus industriales en chino.

No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion precisa del dataset, ni si se aplicaron tecnicas de RLHF, DPO o preferencia humana posteriores. Tampoco se documentan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, mezcla de expertos) mas alla de la herencia directa de Llama 3. El modelo esta asociado al paper arXiv:2412.15236 y a AAAI 2025, pero la informacion proporcionada no incluye los detalles metodologicos de dicho trabajo.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con especializacion en el dominio medico.
- Dialogo multi-turno orientado a consultas de salud, sintomas y orientacion sanitaria.
- Respuesta a instrucciones (instruction following) gracias al ajuste sobre datasets de instrucciones.
- Capacidad bilingue zh/en declarada en las etiquetas del repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun las etiquetas.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Triaje conversacional inicial: el modelo puede gestionar dialogos multi-turno para recoger sintomas y orientar al usuario hacia el nivel de atencion adecuado, aprovechando su ajuste sobre instrucciones sanitarias.
- Asistencia a personal sanitario en documentacion: generacion de resumenes de conversaciones clinicas o borradores de notas en chino e ingles, adecuado por su especializacion en el dominio.
- Chatbot de informacion medica para pacientes: respuestas en lenguaje natural sobre dudas frecuentes de salud, con la advertencia de que no sustituye el diagnostico profesional.
- Soporte bilingue en entornos hospitalarios con poblacion china y angloparlante: el caracter bilingue permite atender a ambos colectivos con un unico modelo.
- Generacion de material educativo sanitario: redaccion de explicaciones divulgativas sobre enfermedades, tratamientos o prevencion en los dos idiomas soportados.
- Prototipado rapido de asistentes clinicos: al ser un modelo de 8B con pesos safetensors, se puede desplegar en entornos de investigacion con GPU unica para validar flujos conversacionales antes de escalar.
- Investigacion academica en NLP medico: util como linea base ajustada para experimentos de dialogo sanitario bilingue, dado su respaldo en publicacion AAAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda al menos 24 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF/GPTQ/AWQ): en torno a 4,5-5,5 GB de pesos, con margen adicional para contexto.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue de alta concurrencia; L40S o RTX A6000 para entornos profesionales; RTX 4090 (24 GB) para FP16 en single-GPU.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en FP16, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers, text-generation-inference (declarado en etiquetas), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Acceso |
|---|---|---|---|---|---|
| CareBot_Medical_multi-llama3-8b-instruct | 8B | no disponible | Medico bilingue zh/en | Llama 3 | Restringido (gated) |
| Meta Llama 3 8B Instruct | 8B | 8.192 tokens (referencia del modelo original) | Generalista | Llama 3 | Abierto con aceptacion |
| Meditron-7B (referencia de la categoria) | 7B | no disponible en esta ficha | Medico (ingles) | Llama 2 | Abierto |
| Qwen2.5-7B-Instruct (referencia) | 7B | 32.768 tokens (referencia) | Generalista multilingue | Apache 2.0 / Qwen | Abierto |

Nota: los datos de los modelos comparativos corresponden a sus especificaciones publicas conocidas y pueden variar; no se dispone de comparaciones de rendimiento directas con CareBot en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion clinica: como cualquier LLM, puede generar informacion medica incorrecta o inventada; no debe usarse como sustituto del criterio de un profesional sanitario.
- Sesgos potenciales: el entrenamiento se apoya en datasets chinos de BAAI, lo que puede introducir sesgos culturales y de practica clinica propios de ese contexto.
- Cobertura limitada de idiomas: solo chino e ingles declarados; no se garantiza calidad en castellano ni en otras lenguas.
- Longitud de contexto no documentada: se desconoce la ventana efectiva, lo que complica planificar conversaciones largas o documentos extensos.
- Licencia Llama 3: impone restricciones de uso comercial, obligaciones de atribucion y clausulas de uso aceptable que deben revisarse antes de un despliegue productivo.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatizacion de descargas en pipelines.
- Escasa trazabilidad experimental: no se publican benchmarks en la ficha, por lo que la calidad real del ajuste medico no esta cuantificada en la informacion disponible.
- Uso clinico regulado: cualquier aplicacion sanitaria real esta sujeta a normativas de dispositivos medicos y proteccion de datos que el modelo por si solo no cumple.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-instruct
- Modelo base: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-base
- Paper asociado: https://arxiv.org/abs/2412.15236
- Dataset BAAI IndustryInstruction_Health-Medicine: https://huggingface.co/datasets/BAAI/IndustryInstruction_Health-Medicine
- Dataset BAAI IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset BAAI IndustryCorpus2: https://huggingface.co/datasets/BAAI/IndustryCorpus2
