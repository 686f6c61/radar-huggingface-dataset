# ViorikaAI-org/CalmaCatLM-2.1-mini

## Resumen

CalmaCatLM-2.1-mini es un modelo de lenguaje conversacional en ruso desarrollado por ViorikaAI, publicado en Hugging Face bajo licencia MIT. Se trata de un modelo compacto de 134.105.856 parámetros (aproximadamente 134M) basado en la arquitectura Llama, disenado especificamente para generacion de texto y dialogo en ruso. Su reducido tamano lo hace adecuado para entornos con recursos limitados, incluyendo GPU de consumo e inferencia en CPU.

El modelo se entrena sobre una combinacion de datasets conversacionales en ruso: saiga_scored, ru_turbo_alpaca y las porciones en ruso de OpenAssistant oasst1 y oasst2. Segun la model card, el entrenamiento se realizo en una unica GPU NVIDIA GeForce RTX 5060 Ti con 16 GB de VRAM durante 3 epocas, con una tasa de aprendizaje de 5e-4 y un loss medio de 2.3000. El contexto maximo declarado es de 4096 tokens.

La relevancia de este modelo radica en su perfil de bajo coste: con solo 134M de parametros y un repositorio de 0.3 GB, puede desplegarse en hardware muy modesto y sirve como base para experimentacion con fine-tuning conversacional en ruso. No obstante, su escala limita severamente sus capacidades frente a modelos de miles de millones de parametros, y no se han publicado resultados de benchmarks que permitan evaluar su rendimiento de forma objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 134.105.856 (aproximadamente 134M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/transformers, no confirmado por el autor) |
| Idiomas soportados | Ruso (ru) |
| Licencia | MIT (la model card menciona tambien CCPL-1.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Llama, es decir, un transformer decoder-only con atencion causal estandar. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el vocabulario, por lo que estos datos no estan disponibles. Con 134M de parametros, se situa en la gama de modelos pequenos tipo TinyLlama o SmolLM, orientados a tareas acotadas y despliegue en hardware modesto.

El entrenamiento se realizo durante 3 epocas sobre una mezcla de datasets conversacionales en ruso: IlyaGusev/saiga_scored, IlyaGusev/ru_turbo_alpaca y las partes en ruso de OpenAssistant/oasst1 y oasst2. La tasa de aprendizaje fue de 5e-4 y el loss medio final de 2.3000, valores que sugieren un ajuste supervisado sobre instrucciones y dialogos mas que un entrenamiento desde cero a gran escala. No se especifica si hubo RLHF, DPO u otras fases de alineamiento, ni el numero total de tokens de entrenamiento. Todo el proceso se ejecuto en una sola GPU GeForce RTX 5060 Ti de 16 GB, lo que confirma el caracter ligero del modelo.

## Capacidades

- Generacion de texto en ruso con estilo conversacional.
- Respuesta a instrucciones y dialogos multi-turno dentro de un contexto de 4096 tokens.
- Capacidad limitada de razonamiento y conocimiento general, condicionada por sus 134M de parametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: practicamente nulas fuera del ruso; el modelo esta entrenado solo en ru.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Generacion de codigo y matematicas: no documentada; previsiblemente muy limitada por el tamano.

## Casos de uso

- Prototipado rapido de chatbots en ruso: el modelo puede gestionar conversaciones sencillas multi-turno con hasta 4096 tokens de contexto, lo que permite validar flujos de producto antes de invertir en modelos mayores.
- Fine-tuning como base para dominios especificos: sus 134M de parametros permiten reentrenar o ajustar el modelo en una sola GPU de consumo para tareas verticales (atencion al cliente de un nicho concreto, FAQs, etc.).
- Inferencia en CPU o dispositivos de borde: el reducido tamano del repositorio (0.3 GB) y el numero de parametros hacen viable ejecutarlo en portatiles o servidores sin GPU para tareas de baja concurrencia.
- Generacion de respuestas automatizadas en foros o canales de soporte en ruso: adecuado para borradores de respuesta que un humano revisa despues, dado el riesgo de alucinacion.
- Educacion y experimentacion: util como modelo de referencia para estudiar tecnicas de ajuste conversacional (SFT sobre Saiga, OpenAssistant) en un entorno de bajo coste.
- Filtrado o clasificacion ligera de texto en ruso: aunque no esta disenado para ello, su tamano permite adaptarlo mediante fine-tuning a tareas de etiquetado o moderacion simple.
- Despliegue con text-generation-inference: la model card incluye la etiqueta text-generation-inference y endpoints_compatible, lo que facilita servirlo como API compatible con el ecosistema Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index de la model card declara una entrada para CalmaCatLM-2 con la lista de resultados vacia, por lo que no existen metricas oficiales (MMLU, HumanEval, GSM8K u otras) que permitan comparar su rendimiento de forma objetiva.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.3-0.5 GB en fp16 (134M parametros), y del orden de 0.1-0.2 GB en cuantizacion de 4 bits; el repositorio completo ocupa 0.3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entreno en una RTX 5060 Ti de 16 GB, pero el modelo cabe holgadamente en GPUs mucho menores (GTX 1650, RTX 3050, etc.).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta presente), y previsiblemente llama.cpp/Ollama al ser arquitectura Llama y estar en safetensors, aunque no esta confirmado por el autor.
- Latencia y throughput estimados: no disponibles; por el tamano, se espera latencia muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CalmaCatLM-2.1-mini | 134M | 4096 | Ruso | MIT | Hugging Face |
| TinyLlama-1.1B | 1.1B | 2048 | Ingles (principalmente) | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 | Ingles | Apache 2.0 | Hugging Face |
| Ruadapt / modelos rusos pequenos | variable | variable | Ruso | variable | Hugging Face |

La comparativa directa es limitada porque no hay benchmarks publicados de CalmaCatLM-2.1-mini. Frente a TinyLlama (1.1B) o SmolLM-135M, el modelo de ViorikaAI ofrece un tamano similar al segundo pero esta especializado en ruso, mientras que los alternativos estan orientados al ingles. No se dispone de datos de rendimiento que permitan afirmar superioridad o inferioridad en tareas concretas.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion: con 134M de parametros, la capacidad de retener conocimiento factual es muy limitada y es probable que genere afirmaciones incorrectas con fluidez.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre datasets conversacionales en ruso, puede heredar sesgos presentes en Saiga, ru_turbo_alpaca y OpenAssistant.
- Limitacion de idioma: solo ruso; su uso en castellano u otros idiomas producira resultados de baja calidad.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Ambiguedad de licencia: la model card menciona MIT y CCPL-1.0 de forma conjunta; conviene verificar con el autor antes de un uso comercial, aunque la etiqueta oficial de Hugging Face es MIT.
- Sin benchmarks publicados: no es posible evaluar su calidad de forma objetiva ni compararla con alternativas.
- Escasa adopcion (33 descargas, 1 like en el momento de la consulta): no hay comunidad ni soporte consolidado, lo que aumenta el riesgo en produccion.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las tenga.

## Enlaces

- Hugging Face: https://huggingface.co/ViorikaAI-org/CalmaCatLM-2.1-mini
- Discord: https://discord.gg/8JwTv8zj8d
- Discord: https://discord.gg/7JE7maH6cf
- Telegram: https://t.me/viorika_official
- Dataset Saiga: https://huggingface.co/datasets/IlyaGusev/saiga_scored
- Dataset ru_turbo_alpaca: https://huggingface.co/datasets/IlyaGusev/ru_turbo_alpaca
- Dataset OpenAssistant oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
