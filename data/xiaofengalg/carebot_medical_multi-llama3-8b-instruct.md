# XiaofengAlg/CareBot_Medical_multi-llama3-8b-instruct

## Resumen

CareBot_Medical_multi-llama3-8b-instruct es un ajuste fino (fine-tuning) del modelo base CareBot_Medical_multi-llama3-8b-base, a su vez derivado de la familia Llama 3 de Meta. Lo desarrolla el usuario XiaofengAlg y esta orientado especificamente a conversaciones de dominio medico en chino e ingles (etiquetas de la model card: "modelo de dialogo medico" y "modelo de dialogo medico multilingue chino-ingles"). El problema que aborda es la adaptacion de un LLM generalista de 8.000 millones de parametros a terminologia clinica, estructuras de consulta medica y pautas de respuesta propias del ambito sanitario.

El modelo se publica en formato safetensors con pesos completos (16,1 GB de repositorio, lo que corresponde a pesos en precision bf16/fp16 para 8.030.261.248 parametros). Se distribuye bajo la licencia comunitaria de Llama 3 y el acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Es relevante para equipos que quieran evaluar un asistente medico de tamano contenido, desplegable en hardware de una sola GPU, pero con la advertencia de que se trata de un modelo de nicho, con muy poca traccion publica (2 descargas, 1 like en el momento de la consulta) y sin benchmarks publicados en la informacion disponible.

La ficha se basa unicamente en los metadatos de Hugging Face y en las referencias declaradas (paper arXiv:2412.15236 y los datasets BAAI/IndustryInstruction_Health-Medicine, BAAI/IndustryInstruction y BAAI/IndustryCorpus2). Cualquier dato no confirmado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3), ajuste fino supervisado sobre el modelo base CareBot_Medical_multi-llama3-8b-base |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 8B emplea 8.192 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors en precision completa; admisible cuantizacion posterior a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | chino e ingles (segun las etiquetas de la model card: "中英文多语种医疗对话模型") |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | safetensors |
| Modelo base | XiaofengAlg/CareBot_Medical_multi-llama3-8b-base (fine-tune de Llama 3 8B) |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 16,1 GB |
| Fecha de creacion | 2024-09-29 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Llama 3 con 8.030 millones de parametros, sobre el que se ha aplicado un ajuste fino adicional en dos etapas: primero un modelo base especializado (CareBot_Medical_multi-llama3-8b-base) y despues un ajuste orientado a instrucciones y dialogo (este checkpoint "instruct"). No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo declara el uso de los datasets BAAI/IndustryInstruction_Health-Medicine, BAAI/IndustryInstruction y BAAI/IndustryCorpus2, que apuntan a un entrenamiento con instrucciones de dominio industrial y un subconjunto especifico de salud y medicina.

Como innovaciones tecnicas destacables solo puede confirmarse la especializacion en dominio medico y el caracter bilingue chino-ingles. No hay evidencia en la informacion proporcionada de decodificacion especulativa, atencion lineal, mezcla de expertos ni otras modificaciones arquitectonicas respecto a Llama 3. El paper referenciado (arXiv:2412.15236) aparece en las etiquetas del repositorio, pero su contenido no se ha podido verificar en esta ficha.

## Capacidades

- Generacion de texto conversacional en chino e ingles, con enfasis en terminologia y estructuras de consulta medica.
- Razonamiento clinico basico y respuesta a preguntas de salud, segun la orientacion del ajuste fino.
- Dialogo multi-turno (chat model), adecuado para conversaciones de seguimiento en contexto sanitario.
- Capacidad de seguir instrucciones (checkpoint "instruct").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se declara de forma explicita.
- Capacidades multilingues: limitadas a chino e ingles segun las etiquetas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Triaje conversacional inicial: el modelo puede gestionar un primer contacto con el paciente en chino o ingles, recogiendo sintomas y antecedentes en varios turnos antes de derivar a un profesional, gracias a su ajuste en dominio medico.
- Educacion sanitaria para pacientes: generacion de explicaciones divulgativas sobre enfermedades, tratamientos o medicacion en lenguaje accesible, apoyandose en el vocabulario clinico aprendido durante el ajuste.
- Asistencia documental a profesionales: resumen y reformulacion de notas clinicas o informes en chino/ingles, como borrador que el facultativo revisa y valida.
- Soporte a estudiantes de medicina: simulacion de casos clinicos y preguntas de repaso, aprovechando el corpus de instrucciones medicas del entrenamiento.
- Preprocesamiento de consultas medicas: normalizacion y clasificacion de texto sanitario en pipelines de datos, como paso previo a sistemas de codificacion (CIE/ICD) o busqueda semantica.
- Prototipado de asistentes de salud en entornos controlados: al ser un modelo de 8 B desplegable en una sola GPU, sirve para validar productos de chat medico antes de invertir en modelos mayores.
- Traduccion medico-tecnica chino-ingles: apoyo en la traduccion de material clinico entre ambos idiomas, con supervision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card consultada no incluye tablas de MMLU, HumanEval, GSM8K ni metricas especificas de dominio medico (por ejemplo, MedQA o CMExam), por lo que no es posible comparar su rendimiento de forma cuantitativa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 18-24 GB para contexto moderado.
- Cuantizacion a 8 bits (int8): alrededor de 8-9 GB de VRAM; a 4 bits (GGUF Q4): alrededor de 5-6 GB.
- GPU recomendadas en precision completa: A100 40 GB, H100, L40S, RTX A6000 (48 GB).
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto limitado; en RTX 3090/4080 (16-24 GB) es viable con cuantizacion 8 bits; en GPUs de 8-12 GB solo con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate son compatibles al ser una arquitectura Llama 3 estandar (requiere conversion a GGUF para llama.cpp/Ollama).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| CareBot_Medical_multi-llama3-8b-instruct | 8,03 B | no disponible | llama3 | Dialogo medico chino-ingles |
| Llama 3 8B Instruct (Meta) | 8,03 B | 8.192 tokens | llama3 | Generalista, multilingue |
| HuatuoGPT-II / Meditron (referencia de dominio) | 7-8 B (segun variante) | variable | variable | LLM medico especializado |
| Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens | Apache 2.0 (variantes) | Generalista, fuerte en chino |

La comparativa es orientativa: no se dispone de benchmarks del modelo de CareBot para contrastar rendimiento. Frente a Llama 3 8B Instruct, CareBot anade especializacion medica y bilingue chino-ingles a costa de menor generalidad; frente a Qwen2.5-7B-Instruct, CareBot ofrece menor contexto declarado y una licencia mas restrictiva (llama3 frente a Apache 2.0 en algunas variantes). Los modelos medicos de referencia como HuatuoGPT o Meditron se incluyen como categoria, sin datos de comparacion directa disponibles.

## Limitaciones y advertencias

- Riesgo de alucinacion clinica: como todo LLM, puede generar informacion medica incorrecta o inventada; no debe usarse como sustituto del criterio de un profesional sanitario.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento con corpus BAAI de dominio industrial y salud puede arrastrar sesgos de idioma, demografia o practica clinica.
- Cobertura idiomatica limitada a chino e ingles; el castellano no esta soportado de forma declarada.
- Longitud de contexto no confirmada; asumir el limite del modelo base (8.192 tokens) salvo verificacion.
- Licencia Llama 3: restricciones de uso comercial (politica de uso aceptable de Meta), obligacion de atribucion y clausula de 700 millones de usuarios mensuales para licenciatarios.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que complica la automatizacion de despliegues.
- Madurez y soporte: repositorio con 2 descargas y 1 like, sin documentacion de evaluacion ni comunidad activa; no recomendable para produccion sin validacion exhaustiva.
- Ausencia de benchmarks publicados y de model card detallada (no se especifican datos de entrenamiento, hiperparametros ni evaluaciones de seguridad).
- No se declara soporte de tool calling ni de agentes; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-instruct
- Modelo base: https://huggingface.co/XiaofengAlg/CareBot_Medical_multi-llama3-8b-base
- Paper referenciado: https://arxiv.org/abs/2412.15236
- Dataset BAAI/IndustryInstruction_Health-Medicine: https://huggingface.co/datasets/BAAI/IndustryInstruction_Health-Medicine
- Dataset BAAI/IndustryInstruction: https://huggingface.co/datasets/BAAI/IndustryInstruction
- Dataset BAAI/IndustryCorpus2: https://huggingface.co/datasets/BAAI/IndustryCorpus2
- Licencia Llama 3: https://llama.meta.com/llama3/license/
