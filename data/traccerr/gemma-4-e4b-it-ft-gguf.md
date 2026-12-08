# TRACCERR/gemma-4-E4B-it-FT-GGUF

## Resumen

`TRACCERR/gemma-4-E4B-it-FT-GGUF` es un ajuste fino (fine-tuning) del modelo `unsloth/gemma-4-E4B-it`, publicado por el usuario TRACCERR. Se trata de una variante de la familia Gemma 4 de Google, en su version E4B, que combina capacidades de texto e imagen (pipeline `image-text-to-text`). El modelo base ha sido adaptado mediante entrenamiento supervisado sobre el dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`, orientado a conversaciones de atencion al cliente, y posteriormente exportado a formato GGUF para facilitar su despliegue en entornos con recursos limitados.

El modelo cuenta con aproximadamente 7.996 millones de parametros segun los pesos en safetensors, lo que lo situa en la categoria de modelos de ~8B. La publicacion incluye tanto pesos en safetensors como cuantizaciones GGUF, lo que permite su uso con llama.cpp, Ollama y otras herramientas compatibles. El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una base multimodal (texto e imagen), un ajuste especifico para dominio de atencion al cliente y una licencia personalizada (`traccerr-tful-1.1`) que conviene revisar antes de cualquier uso comercial. El modelo esta etiquetado unicamente para ingles, lo que limita su uso directo en castellano sin un ajuste adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | 7.996.156.490 (~8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones multiples no detalladas); pesos originales en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | traccerr-tful-1.1 (licencia personalizada, acceso gated) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo base `unsloth/gemma-4-E4B-it` pertenece a la familia Gemma 4 de Google, una arquitectura transformer con capacidades multimodales (procesamiento conjunto de texto e imagen). El sufijo "it" indica que se trata de una version instruida (instruction-tuned), es decir, alineada para seguir instrucciones conversacionales. El ajuste fino realizado por TRACCERR parte de esta base y se entrena sobre el dataset Bitext de atencion al cliente, un corpus de conversaciones etiquetadas por intencion y categoria, orientado a sistemas de chatbot de soporte.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO adicionales. La etiqueta `unsloth` en el modelo base sugiere que el entrenamiento pudo realizarse con las herramientas de Unsloth, optimizadas para fine-tuning eficiente en memoria, pero este dato no se confirma en la informacion proporcionada. Tampoco se detalla si se aplicaron tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en dominios de atencion al cliente gracias al ajuste fino.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), heredado del modelo base Gemma 4 E4B.
- Seguimiento de instrucciones (instruction-tuned) para tareas de respuesta directa.
- Capacidades multimodales: entrada de imagenes junto con texto, segun la arquitectura del modelo base.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idiomas; el modelo base podria tener capacidades adicionales no reflejadas en esta ficha.
- Modo "thinking" o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en ingles: el ajuste sobre el dataset Bitext permite gestionar conversaciones multi-turno de soporte, clasificar intenciones y responder consultas frecuentes con un tono adecuado al dominio.
- Clasificacion de tickets de soporte: el modelo puede etiquetar automaticamente consultas entrantes por categoria e intencion, aprovechando el entrenamiento especifico sobre conversaciones de atencion al cliente.
- Generacion de respuestas sugeridas para agentes humanos: integrado en un panel de soporte, el modelo propone borradores de respuesta que el agente revisa y envia, reduciendo el tiempo de gestion.
- Procesamiento de capturas de pantalla en soporte tecnico: gracias a su capacidad image-text-to-text, puede interpretar imagenes enviadas por el usuario (por ejemplo, capturas de error) y generar una respuesta contextual.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF permiten ejecutar el modelo en CPU o en GPUs de consumo, lo que facilita prototipos y despliegues en edge.
- Chatbot de FAQ para sitios web: el modelo puede integrarse en un widget de chat para responder preguntas frecuentes en ingles, con cuantizacion GGUF para minimizar el coste de inferencia.
- Investigacion sobre fine-tuning de modelos multimodales: sirve como ejemplo reproducible de ajuste de Gemma 4 E4B sobre un dataset de dominio especifico, util para estudiar el impacto del fine-tuning en tareas de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de ~8B parametros, se estima aproximadamente 16 GB en FP16, 8-10 GB en cuantizacion de 8 bits y 4-6 GB en cuantizacion de 4 bits. Estas cifras son estimaciones generales para modelos de este tamano, no datos confirmados para esta variante concreta.
- GPU recomendadas: A100 o H100 para inferencia en precision completa o alta concurrencia; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en cuantizaciones GGUF de 4-8 bits, en tarjetas con 8 GB o mas de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070).
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors (la etiqueta `text-generation-inference` sugiere compatibilidad); transformers como via estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRACCERR/gemma-4-E4B-it-FT-GGUF | ~8B | no disponible | Si (image-text-to-text) | traccerr-tful-1.1 (gated) | Hugging Face (gated) |
| unsloth/gemma-4-E4B-it (base) | ~8B | no disponible | Si | Gemma (Google) | Hugging Face |
| Alternativas de ~8B con fine-tuning de dominio | variable | variable | variable | variable | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. El modelo base `unsloth/gemma-4-E4B-it` es el referente directo mas claro, ya que esta variante parte de el y lo especializa para atencion al cliente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base Gemma 4, puede reproducir sesgos presentes en sus datos de entrenamiento originales.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; el ajuste sobre un dataset de dominio concreto puede aumentar la confianza en respuestas incorrectas fuera de ese dominio.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion proporcionada, lo que impide garantizar conversaciones multi-turno largas.
- Limitaciones de idioma: el modelo esta etiquetado unicamente para ingles; su uso en castellano u otros idiomas no esta garantizado y requeriria evaluacion o ajuste adicional.
- Restricciones de licencia: la licencia `traccerr-tful-1.1` es personalizada y el acceso es gated; es imprescindible revisar los terminos antes de cualquier uso comercial o redistribucion.
- Caveat para produccion: al ser un fine-tuning de un modelo base multimodal, el rendimiento en tareas fuera del dominio de atencion al cliente puede degradarse respecto al modelo original; conviene evaluar en el caso de uso concreto.
- El modelo base es de Google (Gemma) y arrastra las condiciones de uso de dicha familia, ademas de la licencia propia del autor del fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/TRACCERR/gemma-4-E4B-it-FT-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it
- Dataset de ajuste: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
