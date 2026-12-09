# onethreedlee/smollm3-unit3-dpo

## Resumen

smollm3-unit3-dpo es un ajuste fino por DPO (Direct Preference Optimization) del modelo HuggingFaceTB/SmolLM3-3B, publicado por el usuario onethreedlee. Se trata de un modelo de generacion de texto de 3.075.098.624 parametros (aproximadamente 3,07 mil millones) entrenado sobre el dataset de preferencias Anthropic/hh-rlhf, con el objetivo de alinear las respuestas del modelo base hacia comportamientos mas utiles e inofensivos segun las preferencias humanas recogidas en dicho corpus.

El modelo hereda la arquitectura y la ventana de contexto del SmolLM3-3B original, un transformer decoder-only de la familia SmolLM de Hugging Face, aunque la model card no detalla ni la arquitectura interna ni los datos de entrenamiento mas alla del dataset de preferencias y las versiones de framework. El entrenamiento se realizo con TRL 0.22.2, Transformers 4.56.2 y PyTorch 2.8.0, lo que lo hace directamente compatible con el ecosistema transformers y con pipelines de generacion de texto.

Su relevancia es acotada: se trata de un experimento de ajuste comunitario con 29 descargas y sin resultados de benchmarks publicados, por lo que debe evaluarse como una variante de alineacion del SmolLM3-3B mas que como un modelo nuevo. Resulta util para quienes quieran reproducir un pipeline DPO sobre un modelo de 3B o comparar el efecto de hh-rlhf sobre el comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM3-3B; detalles no disponibles en la model card) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Modelo base | HuggingFaceTB/SmolLM3-3B |
| Metodo de ajuste | DPO (TRL 0.22.2) |
| Dataset de entrenamiento | Anthropic/hh-rlhf |
| Tamano del repositorio | 184,5 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del SmolLM3-3B mediante DPO, el metodo introducido por Rafailov et al. (2023) que optimiza directamente el modelo de politica frente a pares de respuestas preferidas y rechazadas, sin necesidad de entrenar un modelo de recompensa separado. El entrenamiento se realizo con TRL 0.22.2 sobre el dataset Anthropic/hh-rlhf, un corpus de comparaciones humanas de respuestas de asistentes orientado a mejorar la utilidad y la inocuidad. La model card no especifica hiperparametros, numero de pasos, tasa de aprendizaje ni si se aplicaron etapas previas de SFT.

No se dispone de informacion sobre la composicion del dataset mas alla de su identificador, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Dado que el modelo base SmolLM3-3B es un transformer decoder-only, se asume que esta variante conserva dicha arquitectura, pero la model card no aporta detalles verificables al respecto.

## Capacidades

- Generacion de texto conversacional en formato de chat (la model card muestra un ejemplo con pipeline y lista de mensajes con rol de usuario).
- Alineacion por preferencias: el ajuste DPO sobre hh-rlhf busca respuestas mas utiles e inofensivas que el modelo base.
- Razonamiento y respuesta a preguntas abiertas, segun el ejemplo de la model card (pregunta hipotetica sobre una maquina del tiempo).
- Compatibilidad con el ecosistema transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.

## Casos de uso

- Prototipado de asistentes conversacionales: el modelo puede integrarse en un pipeline de `text-generation` con formato de chat para generar respuestas multi-turno en entornos de prueba, gracias a su compatibilidad directa con transformers y a su tamano manejable de 3B.
- Experimentacion con DPO: sirve como referencia para reproducir o comparar el efecto de un ajuste DPO sobre SmolLM3-3B usando hh-rlhf, util en investigacion sobre alineacion de modelos pequenos.
- Evaluacion de alineacion en modelos de 3B: permite estudiar como cambia el comportamiento del modelo base tras el ajuste por preferencias en tareas de utilidad e inocuidad.
- Generacion de texto en local con cuantizacion: al tener 3,07B de parametros, puede desplegarse en GPUs de consumo tras convertir los pesos safetensors a GGUF u otros formatos (la conversion no esta documentada en la model card).
- Filtrado y clasificacion de respuestas: puede emplearse como generador de respuestas candidatas en pipelines de evaluacion comparativa de calidad conversacional.
- Base para ajustes posteriores: al ser un checkpoint DPO sobre SmolLM3-3B, puede servir como punto de partida para SFT o RLHF adicionales en dominios concretos, siempre que la licencia lo permita (no disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 6,2 GB solo para pesos, mas memoria para KV cache y activaciones; en la practica, entre 8 y 12 GB segun longitud de contexto y batch.
- Cuantizacion a 8 bits: aproximadamente 3,1 GB de pesos; a 4 bits: aproximadamente 1,6 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para produccion con batch alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 8/4 bits, y en 12-16 GB en fp16.
- Opciones de despliegue: transformers (pipeline nativo), vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF (la conversion no esta documentada en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| smollm3-unit3-dpo | 3,07B | no disponible | no disponible | Hugging Face (29 descargas) | Ajuste DPO comunitario sobre SmolLM3-3B |
| HuggingFaceTB/SmolLM3-3B | 3B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (oficial) | Modelo base; referencia directa |
| Modelos de ~3B de la familia Llama o Qwen | ~3B | variable | variable | Hugging Face | Alternativas de tamano similar; datos no verificados en esta ficha |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados en la informacion proporcionada; se indica "no disponible" para los campos no confirmados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre hh-rlhf, puede heredar sesgos presentes en dicho corpus.
- Riesgo de alucinacion: no cuantificado; como modelo de 3B, la tasa de alucinacion puede ser superior a la de modelos mayores.
- Limitaciones de contexto e idioma: la model card no declara ventana de contexto ni idiomas soportados, por lo que no pueden garantizarse usos multilingues ni contextos largos.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en produccion.
- Caveat de produccion: con 29 descargas y sin benchmarks publicados, el modelo no ha sido validado de forma independiente; se recomienda evaluacion propia antes de usarlo en entornos reales.
- El repositorio ocupa 184,5 GB, muy por encima del tamano esperado para 3,07B de parametros en safetensors, lo que sugiere la presencia de multiples checkpoints o artefactos adicionales; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onethreedlee/smollm3-unit3-dpo
- Modelo base SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Dataset Anthropic/hh-rlhf: https://huggingface.co/datasets/Anthropic/hh-rlhf
- Paper de DPO: https://huggingface.co/papers/2305.18290
- Repositorio TRL: https://github.com/huggingface/trl
