# rabiaekenn/qwen3.5-0.8b-tr-gunluk-v2

## Resumen

rabiaekenn/qwen3.5-0.8b-tr-gunluk-v2 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a ampliar el vocabulario del tokenizer con palabras frecuentes del turco coloquial (tuits y Ekşi Sözlük). Lo desarrolla Rabia Ceyda Eken dentro de un trabajo sobre tokenización turca denominado Magibu, y su objetivo declarado no es tanto mejorar la calidad generativa como responder a una pregunta de investigación concreta: si un modelo pequeño realmente utiliza los tokens nuevos que se le inyectan, o si sigue segmentando el texto con los tokens originales.

La versión v2 corrige un fallo de la v1: los tokens añadidos solo existían en minúscula, de modo que el modelo, que escribe con mayúscula inicial en el chat, casi nunca los activaba. En esta versión se incorporan 65 formas superficiales (minúscula, mayúscula y mayúscula en inicio de frase) para 20 palabras turcas, con 102 tokens nuevos contando los intermedios de las cadenas de merge. El modelo tiene 752.393.024 parámetros reales en safetensors, un repositorio de 1,5 GB y licencia Apache 2.0.

Es relevante ahora como caso práctico y reproducible de expansión de vocabulario sobre un transformer pequeño: documenta con métricas concretas (tasas de activación de tokens, sobreuso, impacto en inglés medido en BPC) qué funciona y qué no al enseñar tokens nuevos a un modelo de menos de mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`), ajuste fino del modelo base Qwen/Qwen3.5-0.8B |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | tr (turco); el modelo base es multilingüe, pero la ficha declara solo turco |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de 752 millones de parámetros, y le aplica una expansión de vocabulario mediante cadenas de merge añadidas al final de la lista de merges, en lugar de usar `add_tokens`, de forma que la segmentación de los tokens preexistentes no se altera y se conservan los identificadores especiales de Qwen. Para cada una de las 20 palabras objetivo (fenerbahçe, galatasaray, şampiyon, falan, öyle, türkiye, ülkenin, senin, bunlar, akp, sene, ediyorum, avrupa, tane, istanbul, adamlar, belki, kimse, diyor, işte) se añadieron las variantes con espacio inicial en minúscula, con espacio inicial en mayúscula y en mayúscula sin espacio previo (inicio de frase); la variante sin espacio en minúscula solo se incluyó si aparecía al menos tres veces en el corpus de selección. El resultado son 65 formas objetivo y 102 tokens nuevos contando los pasos intermedios. Algunas formas mayúsculas ya eran token único en Qwen (Türkiye, İstanbul, Avrupa, AKP, İşte, Senin) y no se duplicaron.

El entrenamiento tiene dos fases. Primero, una inicialización de las embeddings de los tokens nuevos como media de las embeddings de sus fragmentos originales, seguida de un warmup con el cuerpo del modelo congelado en el que solo se entrenan las filas de embedding de los tokens nuevos (4096 fragmentos, 128 pasos). Después, un SFT de todo el modelo con el dataset AlicanKiraz0/Turkce-Atlas-Instruct: 4000 ejemplos (2000 que contienen realmente tokens nuevos y 2000 que no, con un máximo de 200 por palabra), 248 pasos y tasa de aprendizaje 1e-5. Los datos de warmup provienen de yankihue/tweets-turkish y ozertuu/eksiSozlukScrapy, complementados con copias de escritura «correcta» de la mitad de los fragmentos que contienen palabras objetivo. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en turco, con especial atención al registro coloquial y a textos de redes sociales y foros.
- Continuación de texto sobre fragmentos de tuits y Ekşi Sözlük.
- Conversación multi-turno básica en turco (se evaluó con 12 preguntas).
- Uso efectivo de tokens nuevos en minúscula: 73 % en continuación de texto y 70 % en chat según la model card.
- Uso parcial de tokens nuevos en mayúscula e inicio de frase: 83 % en continuación de texto, pero solo 29 % en chat.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe degradada respecto al base: el BPC en Wikipedia en inglés empeora un 0,45 % tras el SFT.

## Casos de uso

- Investigación sobre tokenización: reproducir el experimento de expansión de vocabulario y medir la tasa de activación de tokens nuevos con el protocolo descrito (150 fragmentos de test, 60 continuaciones, 12 preguntas de chat).
- Análisis de texto coloquial turco: procesar tuits y mensajes de foro donde aparecen formas como fenerbahçe, galatasaray o şampiyon, que ahora se codifican con un único token y reducen la longitud de la secuencia.
- Prototipado de chatbots de temática deportiva o de actualidad turca, aprovechando que las palabras de fútbol son las que mejor activan los tokens nuevos.
- Experimentos de eficiencia de tokenizer: comparar el número de tokens por frase frente al Qwen3.5-0.8B original en corpus turcos informales.
- Docencia y divulgación: ejemplo completo y documentado de las fases de inicialización de embeddings, warmup congelado y SFT sobre un modelo pequeño.
- Evaluación de olvido catastrófico: usar el modelo como caso de estudio del coste en inglés (BPC +0,45 %) al especializar un modelo multilingüe en un solo idioma.
- Generación de texto de relleno o aumentación de datos en turco informal, con revisión humana obligatoria por el riesgo de sobreuso de términos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta métricas propias del experimento de tokenización:

| Metrica | Resultado |
|---|---|
| Uso de token nuevo, continuación de texto en minúscula | 36 de 49 apariciones (73 %) |
| Uso de token nuevo, continuación de texto en mayúscula o inicio de frase | 5 de 6 apariciones (83 %) |
| Uso de token nuevo, chat en minúscula | 7 de 10 apariciones (70 %) |
| Uso de token nuevo, chat en mayúscula o inicio de frase | 2 de 7 apariciones (29 %) |
| Frecuencia de palabras objetivo por 1000 caracteres, texto real | 1,79 |
| Frecuencia de palabras objetivo por 1000 caracteres, Qwen original | 1,40 |
| Frecuencia de palabras objetivo por 1000 caracteres, modelo SFT | 2,22 (aprox. 1,24 veces el texto real) |
| Impacto en inglés (BPC en Wikipedia), tras warmup | sin cambios |
| Impacto en inglés (BPC en Wikipedia), tras SFT | +0,45 % |

Palabras con mejor activación: fenerbahçe, galatasaray, şampiyon, tane, sene. Palabras que no activan el token nuevo: senin (11 apariciones, ninguna con token nuevo) e İstanbul en inicio de frase. El sobreuso es notable en términos de fútbol: fenerbahçe aparece aproximadamente cinco veces más que en el texto real.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 1,5 GB solo para pesos (752 millones de parámetros), más caché KV y overhead del runtime; el repositorio ocupa 1,5 GB.
- Cabe en cualquier GPU de consumo con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060, etc.), y probablemente en GPUs integradas con suficiente memoria compartida.
- GPU profesionales: A100, H100, L40S o RTX 4090 no son necesarias; el modelo está sobredimensionado para ese hardware y se desaprovecharía.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. Al publicarse solo en safetensors y con un tokenizer extendido mediante cadenas de merge, la conversión a GGUF requeriría verificar que el vocabulario ampliado se exporta correctamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen3.5-0.8b-tr-gunluk-v2 | 752.393.024 | no disponible | apache-2.0 | Expansión de vocabulario turco coloquial sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B (base) | aprox. 0,8 B | no disponible | no disponible en esta ficha | Modelo multilingüe generalista sin tokens turcos añadidos |
| rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token (v1) | aprox. 0,8 B | no disponible | apache-2.0 | Primera iteración, solo tokens en minúscula; tasas de activación muy inferiores en chat |

La comparación con alternativas de la misma categoría (otros ajustes turcos de modelos sub-1B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo sobreusa las palabras objetivo: 2,22 apariciones por 1000 caracteres frente a 1,79 en texto real, con hasta cinco veces el uso real en fenerbahçe. Genera texto artificial en temas de fútbol.
- Alucinación factual documentada: en la respuesta de ejemplo inventa una «Fenerbahçe Ligi».
- Los tokens nuevos en mayúscula e inicio de frase funcionan mal en chat (29 % de activación), lo que limita la mejora en conversación real.
- Palabras frecuentes como senin no activan nunca el token nuevo, pese a estar entre las añadidas.
- Palabras cotidianas (falan, öyle, bunlar, kimse, belki) no aparecen en las continuaciones de ninguno de los modelos comparados, incluido el Qwen original.
- Degradación del inglés: +0,45 % de BPC en Wikipedia tras el SFT.
- Solo se declara turco como idioma soportado; el uso en otros idiomas no está evaluado.
- Sin datos publicados de contexto, cuantizaciones ni benchmarks estándar; no es apto para producción sin una evaluación propia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen debe verificarse por separado y el modelo no ofrece garantías de calidad.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabiaekenn/qwen3.5-0.8b-tr-gunluk-v2
- Versión anterior (v1): https://huggingface.co/rabiaekenn/qwen3.5-0.8b-tr-gunluk-20token
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de tuits turcos: https://huggingface.co/datasets/yankihue/tweets-turkish
- Dataset de Ekşi Sözlük: https://huggingface.co/datasets/ozertuu/eksiSozlukScrapy
- Dataset de instrucciones en turco: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
