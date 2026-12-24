# shebxyd/Nori-Gemma3-1B-Muda-RAG-GGUF

## Resumen

Nori-Gemma3-1B-Muda-RAG-GGUF es la version cuantizada en formato GGUF del modelo shebxyd/Nori-Gemma3-1B-Muda-RAG, un ajuste fino de Gemma 3 de 1.000 millones de parametros orientado a tareas de generacion aumentada por recuperacion (RAG). Lo publica el usuario shebxyd en Hugging Face y esta pensado para ejecutarse en llama.cpp y Ollama, con lo que se facilita su despliegue local en equipos modestos.

El repositorio ofrece un conjunto completo de cuantizaciones que va desde F16 (1,9 GB) hasta Q1_0 (407 MB), pasando por Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M y Q2_K, ademas de un adaptador LoRA en GGUF de 99,6 MB. La cuantizacion recomendada por el autor es Q8_0, de 1,0 GB, que ofrece el mejor equilibrio entre calidad y tamano. El modelo base tiene 999.885.952 parametros segun los metadatos del Hub.

Su relevancia radica en que permite ejecutar un modelo afinado para RAG en hardware de consumo, sin GPU dedicada o con GPU de gama baja, algo util para prototipos de recuperacion documental, asistentes locales y pruebas de pipelines de IA generativa con presupuesto reducido. El modelo se distribuye bajo los terminos de licencia de Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 1B); detalles de la arquitectura base no disponibles |
| Parametros totales | 999.885.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, Q3_K_M, Q2_K, Q1_0; LoRA F16 |
| Idiomas soportados | No disponibles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo base shebxyd/Nori-Gemma3-1B-Muda-RAG, que a su vez deriva de Gemma 3 de 1B parametros, una arquitectura transformer con atencion de ventana deslizante y atencion global intercalada, segun la familia Gemma 3. El repositorio actual no contiene el modelo original en safetensors, sino unicamente las conversiones a GGUF generadas para su uso con llama.cpp y Ollama.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras. El nombre del modelo indica una especializacion en tareas RAG (Muda-RAG) y el tag "rag" aparece en los metadatos, pero la model card no detalla el proceso de entrenamiento ni los datos utilizados. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun el tag "conversational" del repositorio.
- Orientado a tareas de generacion aumentada por recuperacion (RAG), segun la denominacion del modelo.
- Ejecucion con llama.cpp y Ollama, gracias a los pesos en formato GGUF.
- Compatible con endpoints de Hugging Face (tag "endpoints_compatible").
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- No se especifican capacidades multilingues ni idiomas concretos.

## Casos de uso

- Asistente de documentacion local: el modelo puede integrarse en un pipeline RAG que recupere fragmentos de documentos y genere respuestas citadas, ejecutandose en un portatil o mini-PC gracias a la cuantizacion Q4_K_M (769 MB) o Q8_0 (1,0 GB).
- Prototipado rapido de aplicaciones RAG: con la cuantizacion Q8_0 en Ollama se puede levantar un servicio de preguntas y respuestas sobre una base documental en minutos, sin necesidad de GPU.
- Pruebas de integracion en CI/CD: el formato GGUF permite incluir el modelo en tests automatizados de pipelines de generacion con contexto recuperado, validando prompts y plantillas antes de pasar a modelos mayores.
- Educacion y experimentacion: el rango de cuantizaciones (de F16 a Q1_0) permite estudiar el impacto de la precision en la calidad de las respuestas generadas en tareas de recuperacion.
- Despliegue en entornos con recursos limitados: la cuantizacion Q1_0 (407 MB) o Q2_K (658 MB) permite ejecutar el modelo en dispositivos con poca memoria, como Raspberry Pi o contenedores con limites estrictos de RAM.
- Ajuste con LoRA: el adaptador nori-muda-lora-f16.gguf (99,6 MB) permite aplicar el ajuste sobre el modelo base en entornos llama.cpp sin recomponer los pesos completos.
- Chat conversacional ligero: el tag "conversational" sugiere su uso en interfaces de chat de bajo coste, aunque no se documenta la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB con Q8_0, 0,8-1,0 GB con Q4_K_M, 0,4-0,6 GB con Q1_0 o Q2_K, y 1,9-2,2 GB con F16 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para cuantizaciones bajas; RTX 3060, RTX 4060 o superiores para F16 y contextos largos. Tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluso integradas con memoria compartida, usando cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, pero este repositorio solo contiene GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nori-Gemma3-1B-Muda-RAG-GGUF | 999.885.952 | No disponible | Gemma Terms of Use | GGUF | Ajuste RAG de Gemma 3 1B |
| Gemma 3 1B (original) | ~1B | No disponible en esta ficha | Gemma Terms of Use | Safetensors, GGUF | Modelo base de Google |
| shebxyd/Nori-Gemma3-1B-Muda-RAG | 999.885.952 | No disponible | Gemma Terms of Use | Safetensors | Modelo base sin cuantizar del que deriva este repositorio |
| shebxyd/Nori-Gemma3-1B-Muda-RAG-litert-lm | No disponible | No disponible | Gemma Terms of Use | LiteRT-LM | Variante para LiteRT-LM del mismo ajuste |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al derivar de Gemma 3, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en tareas RAG; en modelos de 1B parametros el riesgo de generar contenido no respaldado por el contexto recuperado es relevante.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: se distribuye bajo Gemma Terms of Use, que impone condiciones de uso comercial y de redistribucion que deben revisarse antes de producción.
- Cuantizaciones extremas: Q1_0 (407 MB) y Q2_K (658 MB) son experimentales y previsiblemente degradan la calidad; el autor recomienda Q8_0.
- Modelo de 1B parametros: capacidad limitada para razonamiento complejo, tool calling o tareas multi-paso; no se documenta soporte para estas funciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni validacion comunitaria.
- El tamano del repo (9,9 GB) incluye todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG-GGUF
- Modelo base (safetensors): https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG
- Variante LiteRT-LM: https://huggingface.co/shebxyd/Nori-Gemma3-1B-Muda-RAG-litert-lm
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
