# phitsanuc/friday-x1

## Resumen

friday-x1 es un ajuste fino (fine-tuning) del modelo google/functiongemma-270m-it, publicado por el usuario phitsanuc en Hugging Face. Se trata de un modelo de generación de texto de pequeno tamano, con 268.098.176 parametros (aproximadamente 268 millones), derivado de la familia Gemma 3 en su variante orientada a function calling. El modelo ha sido entrenado mediante SFT (Supervised Fine-Tuning) utilizando la libreria TRL de Hugging Face, y se distribuye en formato safetensors bajo la libreria transformers.

El modelo parte de una base disenada para invocacion de funciones (function calling), lo que lo hace especialmente adecuado para tareas de enrutamiento, extraccion estructurada y agentes ligeros. Al ser un ajuste fino sobre una base de solo 270 millones de parametros, su interes principal reside en el bajo coste de inferencia y la posibilidad de desplegarlo en hardware muy modesto, incluso en CPU o GPUs de consumo.

La informacion publicada por el autor es muy limitada: no se detalla la composicion del dataset de entrenamiento, no se especifican los idiomas soportados ni la licencia, y no se han publicado resultados de benchmarks. El repositorio ocupa 3,3 GB, lo que sugiere que puede contener multiples checkpoints o pesos en precision completa. La fecha de creacion indicada es 2026-12-08, dato que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 3, variante text) |
| Parametros totales | 268.098.176 (aproximadamente 268 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

friday-x1 es un ajuste fino supervisado (SFT) del modelo google/functiongemma-270m-it, que a su vez pertenece a la familia Gemma 3 de Google en su variante de texto (tag gemma3_text). Se trata, por tanto, de un transformer decoder-only de aproximadamente 268 millones de parametros. El entrenamiento se realizo con TRL 1.19.0 sobre Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas. La model card solo confirma que se aplico SFT y que el modelo se genero con la utilidad generated_from_trainer de TRL. El hecho de partir de functiongemma sugiere que la base esta orientada a invocacion de funciones, pero no se documenta si el ajuste fino preserva o modifica esa capacidad.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (la model card incluye un ejemplo con pipeline y mensajes con rol de usuario).
- Hereda la orientacion a function calling de su modelo base functiongemma, aunque no se documenta explicitamente en la model card.
- Soporte de plantilla de chat conversacional (el ejemplo de uso emplea el formato de roles user/assistant).
- Compatibilidad con text-generation-inference y endpoints_compatible, segun los tags del repositorio.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo de razonamiento explicito (thinking mode): no disponibles.
- Razonamiento multi-paso y uso como agente: no documentado.

## Casos de uso

- Enrutamiento ligero de intenciones en asistentes: dado su tamano de 268 M de parametros y su base orientada a function calling, puede clasificar la intencion del usuario y seleccionar la funcion o herramienta adecuada con latencia muy baja.
- Extraccion estructurada de datos: puede transformar texto libre en JSON o en llamadas a funciones, aprovechando la herencia de functiongemma, en pipelines de procesamiento por lotes donde el coste por token es critico.
- Prototipado rapido de agentes conversacionales: al caber en hardware modesto, permite iterar sobre prompts y flujos de conversacion sin necesidad de GPUs de gama alta.
- Despliegue en el borde (edge) o en entornos con recursos limitados: con 268 M de parametros puede ejecutarse en CPU o en GPUs de consumo con cuantizacion, aunque esta no este documentada oficialmente.
- Generacion de respuestas en asistentes de dominio acotado: para preguntas frecuentes o dialogos de soporte de alcance limitado, donde un modelo pequeno ajustado puede ser suficiente y mas barato que un LLM grande.
- Filtrado y preprocesado en pipelines de datos: puede usarse como modelo auxiliar para clasificar, resumir o reformatear contenido antes de pasarlo a un modelo mayor.
- Educacion e investigacion: como caso de estudio de SFT con TRL sobre una base Gemma 3 pequena, util para experimentar con tecnicas de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,5 GB solo para los pesos (268 M de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, alrededor de 1-2 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,3 GB para pesos; en 4 bits, alrededor de 0,15 GB. No se confirman versiones GGUF oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tambien funciona en CPU. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 lo ejecutan sin problemas, aunque estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en CPU.
- Opciones de despliegue: transformers (pipeline), text-generation-inference (segun tags), y potencialmente llama.cpp/Ollama si se generan conversiones GGUF (no confirmadas). vLLM es compatible con arquitecturas Gemma, aunque no se verifica para esta variante concreta.
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| friday-x1 | 268 M | no disponible | no disponible | Hugging Face (phitsanuc/friday-x1) |
| google/functiongemma-270m-it (base) | 270 M aprox. | no disponible | no disponible en la informacion | Hugging Face (google) |
| Gemma 3 (variantes mayores, p. ej. 1B/4B) | 1 B / 4 B | no disponible en la informacion | Gemma Terms of Use | Hugging Face (google) |
| Qwen2.5-0.5B-Instruct | 0,5 B | 32 768 tokens (segun documentacion publica de Qwen) | Apache 2.0 | Hugging Face (Qwen) |

La comparativa con functiongemma y Gemma 3 se basa en la relacion de derivacion; los datos de contexto y licencia de la base no se detallan en la informacion proporcionada. Qwen2.5-0.5B-Instruct se incluye como referencia de tamano similar con licencia permisiva, pero no se dispone de comparacion de rendimiento directa.

## Limitaciones y advertencias

- La model card no especifica licencia concreta ("licence: license"), lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor o revisar la licencia de la base google/functiongemma-270m-it antes de usarlo en produccion.
- No se documentan los idiomas soportados; el comportamiento multilingue es incierto.
- No se publican benchmarks ni evaluaciones, por lo que el rendimiento real es desconocido.
- Al ser un ajuste fino sobre una base de 270 M de parametros, la capacidad de razonamiento, el conocimiento factual y la robustez ante prompts complejos seran limitados en comparacion con modelos mayores.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos; no se ha evaluado su tasa de error.
- No se detalla el dataset de SFT, por lo que se desconocen posibles sesgos introducidos durante el ajuste.
- La fecha de creacion indicada (2026-12-08) es posterior a la fecha actual de referencia habitual; conviene verificar la autenticidad y vigencia del repositorio.
- El repositorio de 3,3 GB para 268 M de parametros sugiere checkpoints redundantes o pesos en precision completa; revisar el contenido antes de descargar.
- No se confirma soporte oficial de cuantizacion GGUF ni de motores como llama.cpp u Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phitsanuc/friday-x1
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Repositorio TRL: https://github.com/huggingface/trl
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Documentacion de Gemma 3: https://ai.google.dev/gemma/docs
