# Yemen-JPT/OSINT-Investigator

## Resumen

OSINT-Investigator es un modelo de lenguaje multimodal (texto e imagen) publicado por Yemen-JPT, un ecosistema orientado a periodismo, verificacion y analisis de fuentes abiertas. El modelo se presenta como una herramienta para investigacion y analisis de informacion OSINT (Open Source Intelligence), con soporte declarado para arabe e ingles. Deriva del modelo base tomvaillant/qwen3.5-9b-investigator y se distribuye en formato safetensors bajo licencia Apache-2.0.

Con 9.650 millones de parametros y una arquitectura etiquetada como qwen3_5, el modelo esta pensado para tareas de investigacion periodistica, verificacion de hechos y analisis de informacion procedente de fuentes abiertas. Su relevancia radica en cubrir un nicho especifico (OSINT en arabe e ingles) dentro de un ecosistema regional de herramientas para periodistas, aunque la informacion publicada sobre su entrenamiento y rendimiento es muy limitada.

El repositorio ocupa 19,3 GB y el pipeline declarado es text-generation, aunque los tags incluyen image-text-to-text, lo que sugiere capacidades multimodales de entrada. No se han publicado datos detallados sobre contexto, cuantizaciones ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun metadatos del Hub) |
| Parametros totales | 9.650 millones (9,65B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del Hub es qwen3_5, lo que indica que se trata de un transformer basado en la familia Qwen 3.5. El modelo deriva del checkpoint tomvaillant/qwen3.5-9b-investigator, por lo que hereda su estructura de 9,65B parametros. Los tags del repositorio incluyen image-text-to-text, lo que apunta a capacidad de procesamiento conjunto de imagen y texto, aunque la model card no detalla el componente de vision ni como se integra en el pipeline.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card indica explicitamente que las descripciones de uso representan usos previstos y no rendimiento medido en benchmarks, lo que sugiere que no se publicaron evaluaciones cuantitativas del ajuste. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en arabe e ingles, orientada a tareas de investigacion y analisis.
- Analisis de informacion de fuentes abiertas (OSINT) segun el uso previsto declarado.
- Procesamiento image-text-to-text segun los tags del repositorio (capacidad multimodal de entrada, no detallada en la model card).
- Conversacion multi-turno (tag conversational).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking mode): no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de informacion periodistica: el modelo puede analizar textos y fuentes abiertas en arabe e ingles para asistir en la comprobacion de hechos, dentro de un flujo editorial donde un periodista revisa y valida las conclusiones.
- Analisis de documentos y fuentes abiertas en arabe: al soportar arabe de forma declarada, es adecuado para procesar comunicados, articulos y publicaciones regionales que otros modelos genericos cubren con menor calidad.
- Asistencia a redacciones de investigacion: integrado en el ecosistema YemenJPT (que incluye datasets, AI Skills y despliegue en Ollama), puede servir como asistente para estructurar hipotesis y resumir material de investigacion.
- Analisis de imagenes con contexto textual: gracias al tag image-text-to-text, podria emplearse para describir o contextualizar imagenes acompanadas de texto en tareas de documentacion, aunque la model card no detalla el rendimiento en esta modalidad.
- Despliegue local en entornos con recursos limitados: al estar disponible en Ollama y con pesos safetensors de 9,65B, puede ejecutarse en estaciones de trabajo con GPU consumer para tareas de analisis sin enviar datos sensibles a la nube.
- Formacion y prototipado en periodismo de datos: investigadores pueden usar el modelo como base para experimentos de extraccion y clasificacion de informacion en corpus arabes e ingleses.
- Chat conversacional de apoyo a la investigacion: el tag conversational permite mantener dialogos multi-turno para refinar consultas y organizar hallazgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card advierte de que las descripciones representan usos previstos y no rendimiento medido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de 9,65B en safetensors (16 bits), se requeririan aproximadamente 19-20 GB de VRAM; en cuantizacion de 8 bits, alrededor de 10-11 GB; en 4 bits, alrededor de 6-7 GB. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, encaja en GPU de 24 GB (RTX 3090/4090) en cuantizacion, y en A100/H100 para precision completa.
- Cabe en GPU consumer: si, en cuantizacion, en tarjetas de 24 GB o superiores; en precision completa no cabe en GPU consumer de 24 GB.
- Opciones de despliegue: transformers (libreria declarada), Ollama (el proyecto publica en ollama.com/YemenJPT), y en principio vLLM o llama.cpp si se generan conversiones, aunque no se listan formatos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| OSINT-Investigator (Yemen-JPT) | 9,65B | no disponible | ar, en | Apache-2.0 | Ajuste especializado en OSINT/periodismo sobre qwen3.5-9b-investigator |
| tomvaillant/qwen3.5-9b-investigator (modelo base) | 9,65B | no disponible | no disponible | no disponible | Checkpoint base declarado del que deriva este modelo |
| Qwen 3.5 9B (familia base) | ~9B | no disponible en esta ficha | multilingue (segun familia) | no disponible en esta ficha | Arquitectura qwen3_5 de referencia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, licencia e idiomas declarados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar ajustado para un contexto regional y periodistico concreto, puede reflejar sesgos del corpus de ajuste.
- Riesgo de alucinacion: la model card advierte explicitamente de que hay que revisar las salidas y validar hechos y fuentes de forma independiente; el modelo no garantiza precision factica.
- Limitaciones de contexto o idioma: solo se declaran arabe e ingles; el rendimiento fuera de estos idiomas no esta documentado. La longitud de contexto no esta publicada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; no obstante, conviene revisar las condiciones del modelo base tomvaillant/qwen3.5-9b-investigator, cuya licencia no se detalla en la informacion disponible.
- Caveats para produccion: no hay benchmarks publicados, la documentacion tecnica es minima (sin detalles de entrenamiento, contexto ni cuantizaciones), el numero de descargas es muy bajo (29) y el modelo no cuenta con validacion comunitaria extensa. No se recomienda su uso en produccion sin evaluacion propia.
- La model card incluye un aviso explicito de que las descripciones son usos previstos y no resultados medidos, lo que refuerza la necesidad de validacion humana y editorial.

## Enlaces

- Hugging Face: https://huggingface.co/Yemen-JPT/OSINT-Investigator
- Modelo base: https://huggingface.co/tomvaillant/qwen3.5-9b-investigator
- Catalogo de modelos YemenJPT: https://huggingface.co/Yemen-JPT/models
- Datasets YemenJPT: https://huggingface.co/Yemen-JPT/datasets
- Repositorio GitHub YemenJPT AI Skills: https://github.com/YemenJPT/YemenJPT-AI-Skills
- GitHub YemenJPT: https://github.com/YemenJPT
- Ollama: https://ollama.com/YemenJPT
- Press House: https://ph-ye.org
- Web del proyecto: http://yemenjpt.raidan.pro
- RaidanPro: https://raidan.pro
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Contacto: yemenjpt@raidan.pro
