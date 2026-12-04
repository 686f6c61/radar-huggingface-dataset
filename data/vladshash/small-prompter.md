# VladShash/small-prompter

## Resumen

small-prompter es un ajuste fino (fine-tuning) completo del modelo formalmathatepfl/qwen3-4b-cpt, que a su vez deriva de la familia Qwen3 de Alibaba. Con 4.022.468.096 parametros (aproximadamente 4 mil millones), se trata de un modelo de generacion de texto de tipo transformer denso, entrenado mediante SFT (supervised fine-tuning) con el framework LLaMA-Factory sobre un dataset de instrucciones no especificado por el autor.

El modelo esta publicado por el usuario VladShash y su proposito declarado es actuar como un "pequeno prompter", es decir, un modelo orientado a tareas de generacion o reformulacion de prompts. Sin embargo, la model card es practicamente un esqueleto autogenerado por el Trainer de Hugging Face: no documenta el dataset de entrenamiento, los usos previstos, las limitaciones ni los resultados de evaluacion. Esto lo convierte en un artefacto de investigacion con escasa documentacion para produccion.

Su relevancia actual es limitada y fundamentalmente experimental: sirve como ejemplo de ajuste fino completo de Qwen3-4B con LLaMA-Factory, pero no cuenta con benchmarks publicados, ni con una licencia claramente delimitada (figura como "other"), ni con una descripcion funcional verificable. Cualquier evaluacion seria requiere probarlo directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contextos largos, pero el autor no lo confirma) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base formalmathatepfl/qwen3-4b-cpt, un checkpoint de continued pre-training sobre Qwen3-4B. Qwen3-4B es un transformer denso decoder-only con atencion por grupos (GQA) y tokenizer multilingue, aunque la model card de small-prompter no detalla ninguna de estas caracteristicas ni confirma la configuracion exacta del checkpoint base.

El entrenamiento consistio en un fine-tuning completo (tag "full", no LoRA) sobre un dataset SFT sin identificar, ejecutado con LLaMA-Factory en 8 GPUs. Los hiperparametros declarados son: learning rate 1e-5, batch size total 8, 2 epocas, optimizador AdamW fused con betas (0.9, 0.999), scheduler coseno con warmup del 5 %, semilla 42 y evaluacion con batch de 64. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores al SFT. Tampoco se reportan resultados de evaluacion en la seccion "Training results".

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el formato de entrenamiento es conversacional.
- Ajuste orientado a tareas de prompting: por el nombre y el tag del autor, esta especializado en generar o reformular prompts, aunque no hay documentacion que lo confirme.
- Herencia potencial de capacidades de Qwen3-4B (razonamiento, codigo, matematicas, multilingue), no verificadas en este checkpoint.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el autor no declara idiomas).
- Modo thinking o vision: no disponible.

## Casos de uso

- Generacion y refinamiento de prompts: uso principal inferido del nombre del modelo; se le podria pedir que reescriba una instruccion vaga en un prompt estructurado para otro LLM, aunque su calidad real no esta validada.
- Prototipado de asistentes conversacionales ligeros: al ser un modelo de 4B, puede desplegarse en una sola GPU consumer para experimentar con dialogos multi-turno en entornos de desarrollo.
- Generacion de instrucciones sinteticas: en pipelines de aumento de datos para entrenar otros modelos, generando variaciones de prompts a partir de plantillas.
- Evaluacion comparativa de tecnicas de fine-tuning: sirve como caso de estudio de SFT completo con LLaMA-Factory frente a alternativas LoRA sobre el mismo modelo base.
- Investigacion academica sobre prompt engineering automatizado: util como linea base pequena en experimentos que comparen modelos especializados en generacion de prompts.
- Despliegue en entornos con recursos limitados: con 4B parametros y pesos safetensors de 8,8 GB, puede ejecutarse en GPUs de 16-24 GB en fp16 o cuantizado, para tareas de generacion de texto de baja latencia.
- Filtrado o reescritura de consultas en un sistema RAG: podria normalizar preguntas de usuario antes de la recuperacion, siempre que se valide su comportamiento.

## Benchmarks y rendimiento

La model card incluye un bloque model-index con la lista de resultados vacia. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 8-9 GB solo para pesos, mas overhead de activaciones y cache KV; recomendable 16 GB o mas.
- VRAM estimada cuantizado a 8 bits: aproximadamente 5-6 GB; a 4 bits, aproximadamente 3-4 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o L40S para desarrollo y serving de una sola instancia.
- GPU consumer: si cabe en RTX 4090 y RTX 3090 en fp16; en GPUs de 8 GB requeriria cuantizacion a 4 bits, que el autor no publica.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversion a GGUF (no se distribuyen pesos GGUF).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| small-prompter | 4,02 B | no disponible | other | Hugging Face, safetensors |
| Qwen3-4B (original) | 4,0 B | no disponible en esta ficha | Apache 2.0 (segun el modelo original) | Hugging Face, amplio ecosistema |
| formalmathatepfl/qwen3-4b-cpt | 4,0 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe dataset, usos previstos, limitaciones ni evaluacion; el propio autor deja el texto autogenerado sin editar.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse que supere al modelo base.
- Licencia "other" sin texto visible: no esta claro si se permite uso comercial; debe contactarse con el autor o revisar los terminos del modelo base antes de usarlo en produccion.
- Riesgo de alucinacion: al ser un fine-tuning sobre un dataset SFT desconocido, puede haber sobreajuste a estilos o formatos concretos y degradacion en tareas generales.
- Idiomas no declarados: no se puede garantizar un comportamiento correcto en castellano ni en otros idiomas.
- Contexto no confirmado: aunque Qwen3 soporta ventanas amplias, este checkpoint no documenta su longitud efectiva.
- Sesgos desconocidos: al no publicarse la composicion del dataset, no es posible evaluar sesgos de genero, raza o ideologicos.
- Riesgo de sobreajuste: 2 epocas con learning rate 1e-5 sobre un dataset no identificado pueden producir olvido catastrofico de capacidades del modelo base.
- Madurez: solo 15 descargas y 0 likes en el momento de la consulta; no hay comunidad que lo valide.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VladShash/small-prompter
- Modelo base: https://huggingface.co/formalmathatepfl/qwen3-4b-cpt
- LLaMA-Factory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Familia Qwen3 (modelo de origen): https://huggingface.co/Qwen
