# phtuananh-pro/FMgLLM-assets

## Resumen

FMgLLM-assets es un artefacto de despliegue publicado por el usuario phtuananh-pro para el proyecto FMg Chat, un asistente de lectura orientado a la guía Frontier Models. No se trata de un modelo independiente ni de un corpus de entrenamiento, sino de un paquete que combina un adaptador LoRA acumulativo entrenado con DPO sobre el modelo base Qwen/Qwen3.5-4B-Base, junto con un índice de recuperación híbrida en CPU sobre el contenido en inglés de la guía y la configuración de ejecución necesaria para servirlo.

El adaptador se ha entrenado mediante DPO (Direct Preference Optimization) sobre el modelo base de 4B parámetros, lo que sugiere un ajuste fino orientado a preferencias para mejorar la calidad de las respuestas del asistente en tareas de lectura y consulta documental. El paquete incorpora además el modelo de embeddings BAAI/bge-small-en-v1.5, fijado en la configuración de ejecución, para alimentar el pipeline de recuperación aumentada (RAG) sobre los fragmentos indexados de la guía.

La relevancia de esta ficha es limitada desde el punto de vista de la evaluación de modelos generales: se trata de un release en beta limitada, con licencia específica por componentes, restricciones explícitas de reutilización del contenido de la guía y sin datos públicos de benchmarks. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamaño es de 0.0 GB, lo que sugiere que los pesos del adaptador no están alojados o son de tamaño despreciable en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen3.5-4B-Base; pipeline RAG con embeddings BAAI/bge-small-en-v1.5 |
| Parametros totales | No disponible (modelo base Qwen3.5-4B-Base de 4B; el adaptador LoRA no declara recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 con doble cuantizacion y computo BF16 (segun model card) |
| Idiomas soportados | Ingles (en) |
| Licencia | fmg-component-specific-terms (other); codigo de la Space MIT; componentes upstream con sus licencias |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); indice de recuperacion en CPU |

## Arquitectura y entrenamiento

El artefacto se compone de un adaptador LoRA acumulativo ubicado en checkpoints/full-v3/03_dpo, montado sobre el modelo base Qwen/Qwen3.5-4B-Base cargado desde una revision upstream fijada. La inferencia se realiza con cuantizacion NF4 de doble cuantizacion y computo en BF16, lo que reduce el uso de memoria del modelo de 4B parámetros a costa de cierta precision numerica. El adaptador se ha entrenado con DPO, una tecnica de optimizacion de preferencias que ajusta el modelo para alinear sus respuestas con pares de preferencia, aunque la model card no detalla el volumen de datos, la composicion del dataset ni el numero de tokens utilizados.

El componente de recuperacion se apoya en BAAI/bge-small-en-v1.5, fijado en la configuracion de ejecucion, y en un indice hibrido en CPU sobre fragmentos de la guia en ingles (indexes/full), que incluye chunks, embeddings, manifiesto del indice y enlaces opcionales a secciones revisadas. La configuracion runtime se define en configs/rag-final.yaml y la identidad de la guia en guide/source.json. El archivo release.json verificado identifica la version de la guia, las revisiones exactas del modelo base y del modelo de embeddings, la identidad del tokenizer y las sumas de comprobacion de los archivos. No se incluyen datasets de entrenamiento en bruto, el Markdown fuente completo, estados del optimizador ni checkpoints anteriores.

## Capacidades

- Generacion de texto en ingles orientada a la consulta y lectura de la guia Frontier Models.
- Recuperacion aumentada (RAG) sobre fragmentos indexados de la guia, con indice hibrido en CPU.
- Respuesta a preguntas sobre el contenido de la guia, con citas opcionales a secciones revisadas.
- Ajuste fino por preferencias (DPO) para alinear el estilo y la utilidad de las respuestas del asistente.
- Servicio mediante Gradio en una Space de Hugging Face con asignacion de GPU sujeta a cuotas de ZeroGPU.
- No se declaran capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.
- Soporte multilingue limitado al ingles segun el campo language de la model card.

## Casos de uso

- Asistente de lectura de documentacion tecnica: el modelo responde preguntas sobre la guia Frontier Models recuperando fragmentos relevantes del indice y generando respuestas en ingles, adecuado para consultas puntuales sobre el contenido indexado.
- Demostracion educativa de pipelines RAG con LoRA y DPO: el paquete incluye configuracion runtime, indice y adaptador, lo que permite reproducir un flujo completo de recuperacion y generacion con cuantizacion NF4 en una Space de Hugging Face.
- Prototipo de chatbot documental en beta limitada: util para validar la experiencia de consulta sobre un corpus cerrado antes de escalar a un producto, con la advertencia de que la evaluacion local reporto 79/88 en 44 preguntas.
- Evaluacion de adaptadores DPO sobre modelos de 4B: investigadores pueden inspeccionar el adaptador y la configuracion para estudiar el efecto del DPO en un modelo base pequeno, aunque sin acceso a los datos de entrenamiento.
- Integracion en flujos de consulta con recuperacion en CPU: el indice hibrido en CPU permite desplegar la recuperacion en entornos sin GPU dedicada, reservando la GPU para la generacion.
- Referencia para el diseno de artefactos de despliegue verificables: el uso de release.json con checksums, revisiones fijadas e identidad del tokenizer sirve como plantilla para publicar paquetes reproducibles de asistentes documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica metrica reportada es una evaluacion local del producto retenido: 79/88 en 44 preguntas, con 36 correctas, siete parciales y una incorrecta. La propia model card advierte que no es un benchmark remoto ni una garantia de correccion factica.

| Evaluacion | Resultado | Notas |
|---|---|---|
| Evaluacion local del producto | 79/88 (36 correctas, 7 parciales, 1 incorrecta) | 44 preguntas; no es benchmark remoto |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | No disponible | No publicados |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y se sirve con cuantizacion NF4 de doble cuantizacion y computo BF16, lo que reduce sustancialmente los requisitos frente a BF16 completo.
- GPU recomendadas: no especificadas en la model card; el despliegue oficial usa una Space de Hugging Face con ZeroGPU, sujeta a cuotas.
- Cabe en GPU de consumo: probablemente si, dado el tamano de 4B y la cuantizacion NF4, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: Gradio en Hugging Face Spaces (codigo de inferencia minimo publicado); el adaptador es compatible con el ecosistema PEFT. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria, y el artefacto es un paquete de despliegue especifico de un proyecto (adaptador LoRA + indice RAG) mas que un modelo general comparable.

## Limitaciones y advertencias

- Es un asistente de lectura experimental, no un sustituto de la guia Frontier Models.
- La evaluacion local (79/88 en 44 preguntas) no es un benchmark remoto ni garantiza correccion factica; puede haber respuestas incorrectas o parciales.
- La recuperacion puede devolver fuentes irrelevantes; que una fuente se recupere no implica que la respuesta este respaldada por ella.
- No se debe introducir informacion personal o confidencial en el asistente.
- La asignacion de GPU en la Space esta sujeta a cuotas de ZeroGPU, lo que puede limitar la disponibilidad.
- Licencia fmg-component-specific-terms: el material de la guia (incluidos los extractos indexados) es Copyright 2026 Frontier Models guide, All Rights Reserved; la publicacion no autoriza republicacion por terceros, reutilizacion sistematica, entrenamiento de modelos ni destilacion del contenido FMg mas alla de la licencia y permisos existentes.
- No se concede licencia adicional para los pesos del adaptador ni para los embeddings derivados de la guia por esta model card; los componentes upstream conservan sus licencias aplicables (Qwen base y BAAI embedding model).
- El codigo de la Space es MIT, pero el acceso publico no coloca FMg en el dominio publico.
- Idioma limitado al ingles.
- No se declaran capacidades de tool calling, agentes, vision ni audio.
- El repositorio registra 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar alojados o ser de tamano despreciable; conviene verificar la disponibilidad real de los archivos antes de intentar su uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phtuananh-pro/FMgLLM-assets
- Space FMg Chat: https://huggingface.co/spaces/phtuananh-pro/FMgLLM
- Guia Frontier Models: https://frontiermodels.guide
- Licencia y permisos: https://github.com/phtuananh-pro/frontiermodelsguide/blob/main/LICENSE.md
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Modelo de embeddings BAAI: https://huggingface.co/BAAI/bge-small-en-v1.5
