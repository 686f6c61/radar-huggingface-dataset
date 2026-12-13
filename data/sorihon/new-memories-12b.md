# Sorihon/New-Memories-12B

## Resumen

New-Memories-12B es un modelo de lenguaje de 12.247.813.120 parametros (unos 12,25 mil millones) publicado por el usuario Sorihon en Hugging Face. No se trata de un entrenamiento desde cero, sino de una fusion (merge) de tres modelos preentrenados de la familia Mistral de 12B, generada con la herramienta mergekit y el metodo DARE TIES. Su proposito es combinar las capacidades conversacionales y de rol de sus tres modelos fuente en un unico checkpoint.

El modelo parte de Vortex5/LunaMaid-12B como base e incorpora los pesos de inflatebot/MN-12B-Mag-Mell-R1 y DreadPoor/Irix-12B-Model_Stock mediante densidades y pesos configurables. El resultado es un modelo de generacion de texto orientado a conversacion, con arquitectura transformer densa heredada de Mistral y pesos en safetensors de precision bfloat16.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un merge comunitario sin model card tecnica detallada, sin benchmarks publicados, sin licencia declarada y con cero descargas en el momento de la consulta. Resulta util como ejemplo del ecosistema de merges de modelos de rol y como punto de partida para quien quiera evaluar la tecnica DARE TIES, pero no como modelo de produccion sin una validacion previa exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral, segun tags del repo) |
| Parametros totales | 12.247.813.120 (12,25B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; pesos originales en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un merge de tipo DARE TIES (paper arXiv:2311.03099) construido con mergekit. DARE TIES combina dos ideas: por un lado, el metodo TIES (Trim, Elect sign, Merge) que poda deltas de pesos pequenos y resuelve conflictos de signo entre modelos; por otro, DARE (Drop And REscale) que elimina aleatoriamente una fraccion de los deltas y reescala los restantes para preservar la magnitud. La configuracion empleada asigna a LunaMaid-12B densidad 0,7 y peso 0,6; a MN-12B-Mag-Mell-R1 densidad 0,47 y peso 0,47; y a Irix-12B-Model_Stock densidad 0,6 y peso 0,5. El tokenizer se construye como union de los tokenizers de los modelos fuente.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, porque el merge no entrena: hereda los pesos y el conocimiento de los tres modelos base. Tampoco se documentan innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento) mas alla de la propia tecnica de fusion. Al derivar de Mistral, cabe esperar una arquitectura transformer decoder-only con RoPE y GQA, aunque la model card no lo confirma explicitamente.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos y juegos de rol, segun el perfil de los modelos fuente.
- Razonamiento basico y respuesta a instrucciones, heredado de los checkpoints de 12B fusionados.
- Generacion de codigo y matematicas a nivel general de un modelo de 12B, sin garantias especificas documentadas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de chatbots de rol y compania conversacional: el merge combina modelos orientados a personajes y dialogos, por lo que puede usarse para generar respuestas con personalidad en entornos de prueba, siempre validando la calidad manualmente.
- Experimentacion con tecnicas de merge: sirve como caso practico para estudiar el efecto de DARE TIES con distintas densidades y pesos sobre un mismo esqueleto Mistral de 12B.
- Generacion de dialogos sinteticos para aumentar datasets: puede producir conversaciones de entrenamiento o evaluacion en dominios de rol, con revision humana posterior.
- Asistente conversacional interno no critico: para tareas de resumen, reescritura o lluvia de ideas en un entorno controlado, donde el coste de un error es bajo.
- Investigacion sobre sesgos y alineacion en merges comunitarios: al no tener licencia ni evaluaciones declaradas, es un objeto de estudio util para medir como se propagan sesgos de los modelos fuente.
- Base para fine-tuning ligero (LoRA/QLoRA): al ser un checkpoint transformers estandar de 12B, puede adaptarse a un dominio concreto con recursos moderados, partiendo de una validacion previa de su comportamiento base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda una GPU de 40 GB o superior (A100 40GB, A100 80GB, H100) para contexto largo.
- Cuantizacion a 8 bits: en torno a 12-13 GB de pesos, viable en RTX 4090 (24 GB) o RTX 3090 (24 GB) con margen para contexto moderado.
- Cuantizacion a 4 bits (GGUF Q4): en torno a 7-8 GB, cabe en GPUs consumer de 12 GB (RTX 3060 12GB, RTX 4070) y en 16 GB (RTX 4060 Ti, RTX 4080) con comodidad.
- Despliegue: compatible con transformers y text-generation-inference segun los tags del repo; tambien puede convertirse a GGUF para llama.cpp u Ollama, y servirse con vLLM si se genera la configuracion adecuada.
- Latencia y throughput: no disponibles; dependen de la GPU, la cuantizacion y la longitud de contexto, y no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| New-Memories-12B | 12,25B | No disponible | No disponible | Hugging Face, 0 descargas | Merge DARE TIES de tres modelos de rol |
| Mistral Nemo 12B (referencia de la familia) | 12B | 128K (segun model card oficial) | Apache 2.0 | Ampliamente disponible | Modelo base oficial, con evaluaciones publicadas |
| Modelos de rol de 12B de la comunidad (LunaMaid-12B, MN-12B-Mag-Mell-R1, Irix-12B) | ~12B | No disponible | No disponible | Hugging Face | Fuentes directas del merge; mismo perfil de uso |

La comparacion con Mistral Nemo es orientativa: comparten escala de parametros y linaje Mistral, pero New-Memories-12B no publica evaluaciones ni licencia, lo que lo hace menos adecuado para produccion sin validacion. Frente a sus tres modelos fuente, el merge busca combinar sus fortalezas, pero no hay datos que cuantifiquen la mejora.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad, por lo que cualquier uso en produccion exige una evaluacion propia.
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para fines comerciales.
- Idiomas no declarados: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas distintos del ingles.
- Riesgo de alucinacion: inherente a los modelos de 12B y agravado por la falta de evaluaciones; no debe usarse como fuente de verdad sin verificacion.
- Sesgos heredados: al ser un merge de modelos de rol comunitarios, puede reproducir sesgos de sus fuentes, incluidos estereotipos en dialogos de personajes.
- Contexto desconocido: no se documenta la ventana de contexto efectiva, lo que impide planificar cargas de contexto largo con garantias.
- Cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad, la probabilidad de defectos en el merge (tokenizer union, pesos mal combinados) es mayor.
- Fecha de creacion futura en los metadatos (2026-12-13): conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sorihon/New-Memories-12B
- Modelo base principal: https://huggingface.co/Vortex5/LunaMaid-12B
- Modelo fusionado: https://huggingface.co/inflatebot/MN-12B-Mag-Mell-R1
- Modelo fusionado: https://huggingface.co/DreadPoor/Irix-12B-Model_Stock
- Paper DARE TIES: https://arxiv.org/abs/2311.03099
- Repositorio mergekit: https://github.com/cg123/mergekit
