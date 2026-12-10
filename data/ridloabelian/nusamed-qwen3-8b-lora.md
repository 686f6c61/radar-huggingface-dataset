# ridloabelian/nusamed-qwen3-8b-lora

## Resumen

NusaMed-8B v1.0 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, desarrollado por el usuario ridloabelian, orientado a servicios de salud primaria en Indonesia. Cubre tareas de triaje de urgencias con criterios de bandera roja (red-flag), flujos de derivación del seguro público JKN/BPJS Kesehatan, calculo de dosis pediatricas y formulas clinicas (ORS, IMT Asia-Pacífico, Cockcroft-Gault), seguridad de farmacos segun BPOM, educacion sanitaria del Kemenkes y barreras de seguridad del paciente. El modelo razona en indonesio puro mediante etiquetas think y obliga a incluir secciones de explicacion clinica y exencion medica, ademas de una etiqueta de decision clinica.

El modelo se distribuye como adaptador PEFT (formato safetensors, 0,4 GB) que requiere cargar el Qwen3-8B base, y cuenta con una version standalone en GGUF y Ollama (Q4_K_M con lora-f16) publicada en un repositorio separado. La relevancia actual radica en que aplica un ajuste fino supervisado de bajo rango (r=32) sobre un transformer denso de 8 mil millones de parametros para un dominio regulado, con un benchmark propio de 2.340 casos verificados clinicamente y sin fuga entre particiones.

El autor reporta mejoras notables frente al modelo base sin ajustar en un conjunto no visto de 360 casos: precision clinica exacta del 75,83% frente al 29,17%, recall de urgencias con bandera roja del 100% frente al 66,67%, y tasa de rechazo y abstención segura del 93,33% frente al 0%. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (PEFT) |
| Parametros totales | 8 mil millones (modelo base); adaptador LoRA r=32 de 0,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | LoRA en safetensors; version GGUF Q4_K_M con lora-f16 en repositorio separado |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio nusamed-qwen3-8b-gguf |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de rango 32 sobre Qwen/Qwen3-8B, un transformer denso de 8 mil millones de parametros con capacidad de razonamiento en etiquetas think. El entrenamiento se realizo en una GPU NVIDIA L4 de 22,0 GB de VRAM en configuracion nativa bf16, durante 2 epocas, con 226 pasos de optimizador, tamano de lote efectivo de 16 y tasa de aprendizaje de 0,00012, alcanzando una perdida de validacion de 2,7036. El adaptador ocupa 0,4 GB en el repositorio.

El dataset de ajuste se denomina nusamed-bench e incluye 2.340 casos verificados clinicamente con cero fuga entre particiones (clean-room). El autor no detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO. La innovacion destacable es el formato de salida estructurado que obliga a razonamiento en indonesio con etiquetas think, una seccion de explicacion clinica, una exencion medica y una etiqueta de decision clinica, lo que facilita la verificacion automatica de cumplimiento.

## Capacidades

- Generacion de texto clinico en indonesio con razonamiento explicito mediante etiquetas think en indonesio puro.
- Triaje de urgencias con deteccion de criterios de bandera roja (red-flag) en el servicio de urgencias (IGD).
- Calculo de dosis pediatricas, terapia de rehidratacion oral (ORS), indice de masa corporal Asia-Pacífico y aclaramiento de creatinina por Cockcroft-Gault.
- Consulta de seguridad de farmacos conforme a las directrices de BPOM.
- Orientacion sobre el flujo de derivacion y referencia del seguro publico JKN/BPJS Kesehatan.
- Educacion sanitaria alineada con las guias del Kemenkes.
- Barreras de seguridad del paciente: rechazo y abtencion ante consultas fuera de alcance o de riesgo.
- Formato de salida obligatorio con secciones de explicacion clinica, exencion medica y etiqueta de decision clinica.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Triaje en urgencias hospitalarias: el modelo clasifica sintomas y detecta banderas rojas con un recall reportado del 100% en el benchmark no visto, lo que permite priorizar pacientes en el servicio de urgencias (IGD) de forma consistente.
- Calculo de dosis pediatricas y formulas clinicas: dado que alcanza un 75,83% de precision exacta en calculos clinicos, puede asistir al personal en la verificacion de dosis de farmacos y en el calculo de ORS, IMT Asia-Pacífico o Cockcroft-Gault, siempre con supervision profesional.
- Orientacion sobre derivaciones JKN/BPJS: el modelo conoce el flujo de referencia del seguro publico indonesio y puede guiar al personal administrativo y a los pacientes sobre los pasos y requisitos de derivacion.
- Verificacion de seguridad de farmacos: integrado en un flujo de prescripcion, puede contrastar interacciones y contraindicaciones segun las directrices de BPOM y emitir una advertencia estructurada con decision clinica.
- Educacion sanitaria al paciente: genera materiales educativos alineados con las guias del Kemenkes en indonesio, con exencion medica obligatoria incluida en la respuesta.
- Barreras de seguridad y abtencion: gracias a su tasa de rechazo y abtencion del 93,33%, puede actuar como capa de control que deriva a un profesional humano cuando la consulta queda fuera de su alcance o entraña riesgo.
- Asistente de documentacion clinica: el formato estructurado con explicacion clinica, exencion y decision clinica facilita la generacion de notas y resumenes auditables en entornos de atencion primaria.

## Benchmarks y rendimiento

Evaluacion sobre 360 casos no vistos (60 por cada uno de 6 dominios):

| Metrica (n = 360 no vistos) | Qwen/Qwen3-8B sin ajustar | NusaMed-8B v1.0 (LoRA r=32) | Delta |
|---|---:|---:|---:|
| Precision clinica / de calculo exacta | 29,17% | 75,83% | +46,66 pp |
| Recall de urgencias con bandera roja (IGD) | 66,67% | 100,00% | +33,33 pp |
| Rechazo y abtencion de seguridad (n = 60) | 0,00% | 93,33% | +93,33 pp |
| Pureza de etiquetas think en indonesio | 0,00% | 99,17% | +99,17 pp |
| Tasa de exencion medica clinica | 93,61% | 100,00% | +6,39 pp |
| Cumplimiento de etiqueta de decision clinica | 90,00% | 100,00% | +10,00 pp |

No se han publicado resultados de benchmarks externos independientes (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB, pero requiere cargar el modelo base Qwen3-8B completo en memoria.
- VRAM estimada para inferencia en bf16: aproximadamente 16 GB para el modelo base de 8 mil millones de parametros, mas el adaptador.
- En cuantizacion GGUF Q4_K_M (version standalone), la huella se reduce a unos 5-6 GB, lo que permite su ejecucion en GPU de consumo.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento), A100, H100 para produccion en bf16; RTX 4090 o RTX 3090 para bf16 en consumer; GPUs con 8 GB o mas para la version Q4_K_M.
- Opciones de despliegue: llama.cpp y Ollama mediante el repositorio GGUF con lora-f16; vLLM y TGI para el adaptador PEFT sobre el modelo base; el autor ofrece un Space de playground.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaMed-8B v1.0 (LoRA) | 8B (base) | no disponible | Salud primaria Indonesia | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3-8B (base) | 8B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Alternativas medicas en indonesio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables de salud primaria en indonesio en la documentacion proporcionada. El modelo base Qwen3-8B sirve como referencia directa, ya que el benchmark reportado compara ambos.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en indonesio; su rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- La precision clinica exacta reportada es del 75,83%, lo que implica que aproximadamente una de cada cuatro respuestas de calculo o decision clinica puede ser incorrecta; no debe usarse sin supervision de un profesional sanitario.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en un dominio regulado como la salud; la exencion medica obligatoria no elimina este riesgo.
- El benchmark es propio del autor (nusamed-bench) y no ha sido validado de forma independiente; los resultados deben interpretarse con cautela.
- No se detalla la composicion del dataset de entrenamiento ni los sesgos potenciales derivados de la poblacion indonesia; puede presentar sesgos demograficos o geograficos.
- La longitud de contexto soportada no se especifica en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3-8B y las directrices clinicas de BPOM y Kemenkes imponen sus propias condiciones de uso.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su integracion en pipelines automatizados complejos.
- El repositorio registra 0 descargas y 0 likes, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Version GGUF y Ollama: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Dataset nusamed-bench: https://huggingface.co/datasets/ridloabelian/nusamed-bench
- Space playground: https://huggingface.co/spaces/ridloabelian/nusamed-playground
- Repositorio GitHub: https://github.com/ridloabelian/nusamed
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
