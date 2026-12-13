# Sorihon/New-Order-24B

## Resumen

New-Order-24B es un modelo de lenguaje de tipo merge, creado por el usuario Sorihon mediante la herramienta mergekit. No se trata de un modelo entrenado desde cero, sino de la combinacion de tres modelos preentrenados de la familia Mistral de aproximadamente 24 mil millones de parametros: WeirdCompound-v1.7-24b-absolute-heresy, Asmodeus-24B-v3 y Magidonia-24B-v4.3-absolute-heresy. El resultado es un unico checkpoint en formato safetensors de 23.572.403.200 parametros (unos 47,2 GB en bfloat16) orientado a generacion de texto y conversacion.

La relevancia de este modelo es limitada y de nicho: se publica en Hugging Face sin model card extendida, sin datos de benchmarks, sin idiomas declarados y sin licencia especificada. Su interes practico radica en que ejemplifica el flujo de trabajo de fusion de modelos (model merging) mediante DARE TIES, una tecnica que permite combinar las capacidades de varios checkpoints sin reentrenar. Para desarrolladores e investigadores, sirve como caso de estudio de mergekit y como punto de partida para experimentar con la combinacion de modelos de la familia Mistral de 24B.

No hay informacion sobre arquitectura especifica mas alla de la derivada de sus modelos base (transformers tipo Mistral), ni sobre el contexto maximo, ni sobre el proceso de entrenamiento o alineacion de los modelos originales. Todo dato no confirmado se indica como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de la familia Mistral, segun los modelos base) |
| Parametros totales | 23.572.403.200 (23,57 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bfloat16 es cuantizable a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Tamano del repositorio | 47,2 GB |
| Metodo de creacion | mergekit, DARE TIES |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

New-Order-24B no ha sido entrenado: es el producto de una fusion de pesos mediante mergekit con el metodo DARE TIES (paper arXiv:2311.03099). DARE (Drop And REscale) elimina selectivamente deltas de tareas y reescala los restantes, mientras que TIES (Trim, Elect Sign, Merge) poda deltas pequenos, resuelve conflictos de signo y promedia solo los parametros coincidentes. La configuracion YAML publicada especifica un modelo base (WeirdCompound-v1.7-24b-absolute-heresy, peso 0,4, densidad 0,6), Asmodeus-24B-v3 (peso 0,3, densidad 0,4) y Magidonia-24B-v4.3-absolute-heresy (peso 0,7, densidad 0,5), con `Normalize: false` y `dtype: bfloat16`.

Al derivar de tres checkpoints de 24B de la familia Mistral, se hereda la arquitectura transformer decoder-only tipica de esa familia (atención con RoPE, SwiGLU, RMSNorm), aunque la model card no detalla configuracion de capas, dimensiones ocultas ni cabeceras. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre procesos de RLHF/DPO en los modelos base. Tampoco se documentan innovaciones tecnicas propias mas alla del propio merge.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun los tags `text-generation` y `conversational`.
- Razonamiento y generacion de codigo: capacidad heredada de los modelos base, no verificada con benchmarks.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con text-generation-inference y endpoints, segun los tags del repositorio.

## Casos de uso

- Experimentacion con model merging: usar New-Order-24B como referencia para reproducir el pipeline DARE TIES con mergekit y comparar el efecto de distintos pesos y densidades sobre la calidad de generacion.
- Generacion de texto creativo y conversacional: el modelo esta etiquetado como conversacional y puede emplearse en prototipos de chat o escritura asistida, siempre con validacion humana dado que no hay benchmarks.
- Base para fine-tuning ligero: al ser un checkpoint safetensors de 24B, puede servir como punto de partida para LoRA/QLoRA en dominios concretos, aunque su licencia no confirmada obliga a revisar el uso comercial.
- Investigacion sobre herencia de capacidades en merges: comparar respuestas de New-Order-24B con las de sus tres modelos base para estudiar que habilidades se conservan y cuales se diluyen tras la fusion.
- Despliegue en entornos de investigacion con vLLM o TGI: el tag `text-generation-inference` sugiere compatibilidad con servidores de inferencia estandar para pruebas de throughput.
- Evaluacion comparativa de checkpoints comunitarios: incluirlo como candidato en suites de evaluacion interna (MMLU, HumanEval, GSM8K) junto a otros merges de 24B para medir su rendimiento real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 47 GB solo para pesos, mas overhead de KV cache; se recomienda un minimo de 48-80 GB.
- VRAM estimada en cuantizacion 8 bits: en torno a 24-28 GB.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): en torno a 13-16 GB, lo que permite ejecucion en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para bfloat16 sin cuantizar; RTX 4090 (24 GB) viable en 8 bits o 4 bits; RTX 3090/4080 en 4 bits con contexto reducido.
- Cabe en GPU consumer: si, en cuantizaciones de 4-8 bits (RTX 4090, RTX 3090, y con margen ajustado en 16 GB).
- Opciones de despliegue: transformers, vLLM, TGI (tag `text-generation-inference`), llama.cpp/Ollama tras conversion a GGUF, y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| New-Order-24B | 23,57 B | no disponible | no disponible | Hugging Face (0 descargas) | Merge DARE TIES de tres checkpoints de 24B |
| MuXodious/WeirdCompound-v1.7-24b-absolute-heresy | ~24 B | no disponible | no disponible | Hugging Face | Modelo base del merge |
| DarkArtsForge/Asmodeus-24B-v3 | ~24 B | no disponible | no disponible | Hugging Face | Componente del merge |
| MuXodious/Magidonia-24B-v4.3-absolute-heresy | ~24 B | no disponible | no disponible | Hugging Face | Componente del merge con mayor peso (0,7) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento superior a sus modelos base.
- Licencia no especificada: el uso comercial queda en un limbo legal; es imprescindible revisar las licencias de los tres modelos base antes de cualquier despliegue productivo.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto fuera del ingles u otros idiomas presentes en los modelos base.
- Riesgo de alucinacion: al ser un merge sin alineacion documentada, la tendencia a inventar hechos puede ser alta y no esta medida.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo ni de seguridad.
- Contexto maximo no confirmado: planificar despliegues con ventanas conservadoras hasta verificar la configuracion real.
- Modelo de nicho con 0 descargas y 0 likes: sin validacion de la comunidad, sin issues reportados y sin mantenimiento conocido.
- El merge puede diluir capacidades: DARE TIES con densidades de 0,4-0,6 descarta una fraccion significativa de los deltas, con riesgo de degradar habilidades especificas de los modelos originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/New-Order-24B
- Modelo base 1: https://huggingface.co/MuXodious/WeirdCompound-v1.7-24b-absolute-heresy
- Modelo base 2: https://huggingface.co/DarkArtsForge/Asmodeus-24B-v3
- Modelo base 3: https://huggingface.co/MuXodious/Magidonia-24B-v4.3-absolute-heresy
- Repositorio de mergekit: https://github.com/cg123/mergekit
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
