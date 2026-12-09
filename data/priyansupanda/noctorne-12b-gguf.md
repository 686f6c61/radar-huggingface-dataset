# priyansupanda/Noctorne-12B-GGUF

## Resumen

Noctorne 12B es un modelo de lenguaje de 11.907.350.576 parámetros (aproximadamente 12B) desarrollado por priyansupanda, afinado específicamente para roleplay, narrativa y escritura creativa. Se construye sobre la arquitectura Gemma 4 y se distribuye en formato GGUF cuantizado para su uso con llama.cpp, KoboldCpp, LM Studio y Ollama. La versión aquí documentada es la cuantización GGUF del modelo base `priyansupanda/Noctorne-12B`, publicada bajo licencia Apache 2.0.

El modelo aborda el problema del roleplay de personajes con coherencia narrativa sostenida: según su model card, está optimizado para ritmo de personaje pausado ("slow-burn"), disciplina estricta de lore, prosa sensorial anclada y prevención de "godmodding" (evitar que el modelo controle las acciones del usuario). Incorpora además soporte para temas maduros sin censura, lo que lo orienta a ficción interactiva para adultos.

Es relevante en el ecosistema open source porque ofrece una alternativa de 12B cuantizada para escritura creativa y roleplay, con ventana de contexto de hasta 32.768 tokens recomendada y un conjunto de cuantizaciones que cubren desde 7,38 GB (Q4_K_M) hasta 12,7 GB (Q8_0), lo que permite desplegarlo en GPU de consumo de gama alta. La información pública disponible es limitada: no se detallan datos de entrenamiento, benchmarks ni composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens (recomendado en la model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 38,4 GB con múltiples cuantizaciones) |

## Arquitectura y entrenamiento

Noctorne 12B se basa en la arquitectura Gemma 4, un transformer decoder-only. El modelo es un fine-tune del modelo base `priyansupanda/Noctorne-12B`, del cual esta versión es una cuantización GGUF. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otros métodos de alineación. La model card menciona que el ajuste está orientado a roleplay, storytelling y escritura creativa, con énfasis en disciplina de lore y anti-godmodding, pero no detalla la metodología de entrenamiento.

La innovación destacable no reside en la arquitectura (que hereda de Gemma 4) sino en el ajuste fino para escritura creativa y en la disponibilidad de cuantizaciones GGUF optimizadas para distintos presupuestos de VRAM. Se recomienda el modo "NoThink" de la plantilla de chat de Gemma 4 para roleplay, lo que sugiere que el modelo soporta modos de razonamiento con etiquetas think, aunque para esta tarea se desaconseja su uso.

## Capacidades

- Generación de texto narrativo y creativo: ficción multi-turno, storytelling y prosa sensorial.
- Roleplay de personajes con ritmo pausado ("slow-burn") y disciplina de lore.
- Prevención de godmodding: el modelo está ajustado para no controlar las acciones del usuario en interacciones de rol.
- Soporte de temas maduros y contenido sin censura ("uncensored").
- Conversación multi-turno con contexto de hasta 32.768 tokens.
- Plantilla de chat de Gemma 4 con modo "NoThink" recomendado para roleplay.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Roleplay de personajes para ficción interactiva: el modelo mantiene la coherencia de personaje y el lore a lo largo de conversaciones multi-turno gracias a su ventana de contexto de hasta 32.768 tokens, lo que permite sesiones largas sin perder el hilo narrativo.
- Escritura de narrativa por entregas: adecuado para generar capítulos de ficción con continuidad, ya que su ajuste prioriza la disciplina de lore y la prosa sensorial anclada.
- Misterio y suspense: la model card lo señala como caso de uso óptimo, aprovechando su capacidad para mantener tensión narrativa y ritmo pausado en tramas de intriga.
- Ficción para adultos: su naturaleza sin censura lo hace apto para narrativa madura, siempre que se despliegue con las salvaguardas adecuadas en el producto final.
- Asistente de escritura creativa: generación de borradores, diálogos y descripciones para autores que necesiten superar bloqueos creativos, con control de estilo mediante parámetros de muestreo (temperatura 0,8, Top-P 0,92).
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp, KoboldCpp, LM Studio u Ollama en GPU de consumo, lo que facilita prototipado sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: Q4_K_M ~7,38 GB; Q5_K_M ~8,55 GB; Q6_K ~9,79 GB; Q8_0 ~12,7 GB (tamaños de archivo; la VRAM real debe sumar el KV cache).
- GPU recomendadas: para Q8_0 se sugiere 16 GB o más de VRAM (con KV cache en Q8_0); Q6_K permite liberar VRAM para KV cache en FP16; Q4_K_M está pensado para configuraciones de 8–12 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más según la cuantización (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: llama.cpp, KoboldCpp, LM Studio y Ollama, según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés, por lo que su rendimiento en castellano no está garantizado.
- Contenido sin censura: el ajuste "uncensored" implica que puede generar contenido maduro o inapropiado; requiere moderación y salvaguardas si se expone a usuarios finales.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; en contextos narrativos el riesgo es menor, pero no debe usarse como fuente de información.
- Sesgos: no se dispone de información sobre evaluación de sesgos ni composición del dataset de entrenamiento.
- Contexto: aunque se recomiendan hasta 32.768 tokens, el rendimiento en contextos largos no está verificado con benchmarks públicos.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y su idoneidad para productos finales son responsabilidad del desplegador.
- Madurez del modelo: el repo registra 0 descargas y 1 like en el momento de la consulta, y no hay benchmarks publicados, por lo que su calidad no está validada de forma independiente.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/priyansupanda/Noctorne-12B-GGUF
- Modelo base: https://huggingface.co/priyansupanda/Noctorne-12B
