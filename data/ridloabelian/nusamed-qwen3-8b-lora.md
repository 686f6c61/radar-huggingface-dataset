# ridloabelian/nusamed-qwen3-8b-lora

## Resumen

NusaMed-8B v1.0 LoRA es un adaptador PEFT (LoRA) publicado por ridloabelian sobre el modelo base Qwen/Qwen3-8B, orientado a servicios de salud primaria en Indonesia. Cubre triaje de urgencias con criterios de alarma (red-flag IGD), rutas de derivacion del sistema JKN/BPJS Kesehatan, calculos clinicos (dosis pediatricas, ORS, IMC Asia-Pacifico, Cockcroft-Gault), seguridad de farmacos BPOM, educacion sanitaria Kemenkes y barreras de seguridad del paciente.

El adaptador anade al modelo base un modo de razonamiento en indonesio puro mediante etiquetas think, salida estructurada con los campos `Penjelasan Klinis:`, `Penafian Medis:` obligatorio y la etiqueta `Keputusan Klinis:`. Es relevante porque demuestra una especializacion vertical de bajo coste (el repositorio ocupa 0.4 GB) sobre un modelo abierto de 8B con licencia Apache-2.0, con mejoras reportadas de hasta +46.66 puntos porcentuales en precision clinica y +93.33 pp en rechazo seguro frente al Qwen3-8B sin ajustar.

El autor publica ademas una version GGUF con integracion en Ollama, un dataset de evaluacion limpio (`nusamed-bench`, 2.340 casos) y un informe tecnico en arXiv (2612.31735) dentro del conjunto NusaStack v2.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3-8B |
| Parametros totales | No disponible de forma explicita; el modelo base Qwen3-8B tiene 8.000 millones de parametros |
| Parametros activos | No aplica (no es MoE); el adaptador LoRA se describe con r=32 |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | LoRA en precision nativa bf16/f16; el repositorio GGUF asociado ofrece Q4_K_M y lora-f16 |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF en el repositorio independiente |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 (r=32) entrenado sobre Qwen/Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros. El repositorio solo contiene los pesos del adaptador (0.4 GB), por lo que la inferencia requiere cargar el modelo base y aplicar el LoRA encima.

Segun la model card, el entrenamiento se realizo en una NVIDIA L4 (22.0 GB de VRAM) con LoRA en bf16 nativo durante 2 epocas, 226 pasos de optimizacion, tamano de batch efectivo de 16 y tasa de aprendizaje de 0.00012, con una `val_loss` final de 2.7036. El dataset de evaluacion `nusamed-bench` consta de 2.340 casos verificados clinicamente y sin fuga entre particiones segun el autor. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

La innovacion principal es de tipo de datos y formato de salida mas que de arquitectura: se fuerza un razonamiento en indonesio dentro de etiquetas think, una estructura de respuesta con campos obligatorios y una tasa de rechazo o abtencion ante consultas inseguras.

## Capacidades

- Generacion de texto en indonesio para dominios clinicos y administrativos de salud.
- Razonamiento paso a paso en indonesio mediante etiquetas think.
- Triaje de urgencias con deteccion de senales de alarma (red-flag IGD).
- Calculos clinicos: dosis pediatricas, soluciones de rehidratacion oral (ORS), IMC con criterios Asia-Pacifico y aclaramiento de creatinina por Cockcroft-Gault.
- Informacion sobre rutas de derivacion del seguro publico JKN/BPJS Kesehatan.
- Verificacion de seguridad de farmacos con referencia a BPOM.
- Educacion sanitaria alineada con materiales de Kemenkes.
- Salida estructurada con `Keputusan Klinis:`, `Penjelasan Clinis:` y aviso medico obligatorio.
- Modo de abtencion o rechazo seguro ante consultas fuera de ambito o de riesgo.
- Se registra en el pipeline como text-generation y conversational; no se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Triaje inicial en servicios de urgencia: clasificar sintomatologia y detectar senales de alarma usando la tasa de recuperacion de red-flag del 100% reportada en el benchmark del autor, derivando los casos criticos antes de la consulta medica.
- Gestion de rutas de derivacion JKN/BPJS: generar instrucciones sobre que nivel asistencial corresponde y que documentos se requieren en el flujo de referencia del sistema de seguro publico.
- Calculo de dosis pediatrica y rehidratacion: obtener estimaciones de dosis y volumenes de ORS a partir de peso, edad y sintomatologia, con el aviso medico incluido automaticamente.
- Soporte farmaceutico: consultas sobre contraindicaciones y seguridad de medicamentos por nombre comercial o generico con referencia a BPOM, y derivacion al farmaceutico cuando corresponda.
- Educacion al paciente en indonesio: material explicativo sobre prevencion y manejo de enfermedades frecuentes basado en guias Kemenkes, con lenguaje adaptado y separacion clara entre explicacion y recomendacion.
- Filtro de seguridad en asistentes de salud digital: usar la tasa de rechazo seguro (93.33% en el conjunto de 60 casos) para bloquear preguntas fuera de alcance o potencialmente peligrosas antes de que lleguen a un modulo generativo abierto.
- Evaluacion y ajuste de modelos: servir como referencia de fine-tuning vertical para equipos que quieran replicar el pipeline sobre otros modelos de similar tamano.

## Benchmarks y rendimiento

Resultados de `nusamed-bench` sobre 360 casos no vistos (60 por cada uno de 6 dominios):

| Metrica | Qwen/Qwen3-8B sin ajustar | NusaMed-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Exactitud clinica y de calculo | 29.17% | 75.83% | +46.66 pp |
| Recuperacion de red-flag en urgencias | 66.67% | 100.00% | +33.33 pp |
| Rechazo y abtencion segura (n=60) | 0.00% | 93.33% | +93.33 pp |
| Pureza del think en indonesio | 0.00% | 99.17% | +99.17 pp |
| Tasa de aviso clinico | 93.61% | 100.00% | +6.39 pp |
| Cumplimiento de la etiqueta `Keputusan Klinis:` | 90.00% | 100.00% | +10.00 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks externos en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0.4 GB, pero el modelo base Qwen3-8B requiere tambien cargarse en memoria.
- Inferencia del modelo base en bf16: aproximadamente 16 GB de VRAM, lo que cabe en GPU como la NVIDIA L4 (22.0 GB) usada en el entrenamiento, A100 40 GB, H100 80 GB o RTX 4090 (24 GB).
- Inferencia cuantizada a 8 bits: aproximadamente 8-9 GB de VRAM; a 4 bits (Q4_K_M del repositorio GGUF): aproximadamente 5-6 GB.
- En consumer GPU cabe con cuantizacion, por ejemplo RTX 3060 12 GB, RTX 4070 o RTX 4090; en bf16 completo solo modelos con 16 GB o mas.
- Opciones de despliegue: llama.cpp u Ollama mediante el repositorio `nusamed-qwen3-8b-gguf`; vLLM o TGI con carga PEFT para el adaptador sin cuantizar.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaMed-8B v1.0 (LoRA) | 8B base + LoRA r=32 | No disponible | Salud primaria en indonesio | Apache-2.0 | HF, GGUF, Ollama, Space |
| Qwen/Qwen3-8B | 8B | No disponible | Generar texto general | Apache-2.0 | HF |
| Alternativas comparables de salud en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la informacion proporcionada otros modelos de salud especializados en indonesio de tamano comparable; la comparacion significativa es frente al modelo base no ajustado, que obtiene 29.17% de exactitud clinica y 0% de rechazo seguro frente al 75.83% y 93.33% del adaptador.

## Limitaciones y advertencias

- Se trata de un modelo de apoyo a la decision o a la triage, no de un dispositivo medico ni de un sustituto de valoracion clinica; toda salida debe ser revisada por personal sanitario.
- El entreno se limita a idioma indonesio; el uso en castellano u otros idiomas no esta soportado y degradara el formato y los contenidos clinicos.
- Los benchmarks son internos del autor sobre `nusamed-bench` (360 casos), sin evaluacion independiente ni comparacion con benchmarks generales (MMLU, etc.).
- La abtencion segura es del 93.33%, por lo que aproximadamente 1 de cada 15 consultas peligrosas puede no ser rechazada; requiere una capa de seguridad y filtro posterior en produccion.
- La tasa de recuperacion de red-flag es del 100% en el conjunto de 360 casos, pero el tamano es reducido y no se ha validado en entornos hospitalarios reales.
- Los calculos de dosis (pediatrica, ORS, Cockcroft-Gault) deben ser verificados por el profesional; errores en la dosis tienen consecuencias graves, especialmente en pacientes pediatricos.
- Riesgo de alucinacion en nombres de farmacos, posologias o guias de BPOM si la consulta cae fuera de la distribucion de entrenamiento.
- Licencia Apache-2.0 sobre el adaptador, pero el uso comercial esta condicionado a las politicas y responsabilidades sanitarias locales de Indonesia; no se proporciona asesoria regulatoria.
- El adaptador tiene 0.4 GB y esta indexado sobre Qwen3-8B; cambios de version en el modelo base pueden romper la compatibilidad de los pesos.

## Enlaces

- Modelo Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Version GGUF y Ollama: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusamed-bench
- Playground en Hugging Face Spaces: https://huggingface.co/spaces/ridloabelian/nusamed-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusamed
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil Google Scholar: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- Perfil ORCID: https://orcid.org/0009-0004-6302-5608
