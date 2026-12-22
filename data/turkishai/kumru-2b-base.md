# turkishai/Kumru-2B-Base

## Resumen

Kumru-2B-Base es un modelo de lenguaje de 2.375 millones de parámetros (aproximadamente 2,4 B) desarrollado por VNGRS para turco desde cero. Esta ficha corresponde a un espejo mantenido por la comunidad Turkish AI del repositorio original `vngrs-ai/Kumru-2B-Base`, con la misma licencia Apache 2.0.

El modelo se presenta como la versión ligera y de código abierto de la familia Kumru LLM, preentrenada sobre un corpus limpio y deduplicado de 500 GB durante 300.000 millones de tokens. Incluye un tokenizador BPE nativo para turco con un vocabulario de 50.176 tokens, plantilla de chat y soporte para código y matemáticas. La longitud de contexto nativa es de 8.192 tokens.

Es relevante porque aborda un nicho poco cubierto: modelos de lenguaje de tamaño pequeño y entrenados específicamente para turco, con una eficiencia de tokenización que, según el autor, reduce entre un 38 % y un 98 % el número de tokens consumidos frente a otros modelos multilingües con vocabularios más grandes. Esta versión es solo Base (preentrenada, sin ajuste de instrucciones); la versión Instruct está disponible por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (según tags del Hub) |
| Parametros totales | 2.375.138.304 (aprox. 2,4 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Mistral, según los tags del repositorio en Hugging Face. El modelo fue preentrenado desde cero por VNGRS sobre un corpus limpio y deduplicado de 500 GB, procesado durante 300.000 millones de tokens, y posteriormente sometido a un ajuste supervisado (SFT) sobre 1 millón de ejemplos. No se especifica en la información disponible si se emplearon técnicas de RLHF o DPO.

Una innovación destacable es el tokenizador BPE nativo para turco, con vocabulario de 50.176 tokens, regex de pre-tokenización y plantilla de chat. El autor afirma que otros modelos de código abierto consumen entre un 38 % y un 98 % más tokens que Kumru para representar el mismo texto, lo que se traduce en mayor capacidad efectiva dentro del contexto, menor coste y mayor velocidad de procesamiento. La longitud de contexto efectiva se estima entre 1.128 y 1.618 tokens en comparación con modelos multilingües, pese a los 8.192 tokens nativos.

## Capacidades

- Generación de texto en turco (modelo Base, no ajustado para instrucciones).
- Continuación de texto y completado de prompts.
- Soporte de código y matemáticas, según el tokenizador y la plantilla de chat incluidos.
- Capacidades multilingües limitadas al turco como idioma principal.
- Compatible con text-generation-inference y endpoints de Hugging Face.
- No dispone de modo de razonamiento (thinking) ni capacidades de visión o audio según la información disponible.
- No se documenta soporte explícito de tool calling o function calling en la versión Base.

## Casos de uso

- Continuación de texto en turco: el modelo puede completar prompts abiertos en turco de forma coherente gracias a su preentrenamiento de 300.000 millones de tokens, siendo adecuado como base para tareas de generación libre.
- Punto de partida para fine-tuning: al ser una versión Base, es el sustrato ideal para ajustar modelos especializados en dominios turcos (legal, sanitario, atención al cliente) sin partir de un modelo multilingüe genérico.
- Corrección gramatical y resumen de textos turcos: el autor destaca que Kumru sobresale en tareas relacionadas con los matices del turco, como la corrección de errores gramaticales y el resumen, lo que lo hace útil como base para pipelines de procesamiento de documentos.
- Procesamiento de documentos con contexto moderado: con 8.192 tokens nativos y una tokenización eficiente, puede manejar artículos, informes o conversaciones de longitud media en turco con menor coste computacional que modelos multilingües equivalentes.
- Despliegue en entornos con recursos limitados: sus 2,4 B de parámetros permiten ejecutarlo en GPUs de consumo, siendo adecuado para prototipos, investigación académica o aplicaciones locales en turco.
- Generación de código y expresiones matemáticas básicas: el tokenizador incluye soporte explícito para código y matemáticas, lo que permite usarlo como base para tareas de generación de fragmentos de código en contextos turcos.
- Investigación en tokenización y eficiencia lingüística: el modelo sirve como caso de estudio para evaluar el impacto de un tokenizador nativo en el rendimiento y coste de modelos pequeños.

## Benchmarks y rendimiento

El autor evalúa tanto Kumru-7B como Kumru-2B en el benchmark Cetvel. Los resultados se presentan en una imagen en la model card, no en una tabla con valores numéricos extraíbles. El autor afirma que Kumru supera en conjunto a modelos significativamente más grandes como LLaMA-3.3-70B, Gemma-3-27B, Qwen-2-72B y Aya-32B, destacando en tareas de matices del turco como corrección gramatical y resumen.

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GB en FP16 (2,4 B × 2 bytes); en cuantización de 8 bits rondaría 2,5 GB y en 4 bits unos 1,5 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100, H100 o GPUs de datacenter para producción; RTX 4090, RTX 3090 o similares para inferencia en fp16 sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM o más en fp16; en cuantización de 4 bits cabría en GPUs de 4 GB.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kumru-2B-Base | 2,4 B | 8.192 | Turco | Apache 2.0 | Hugging Face (espejo) |
| Kumru-2B (Instruct) | 2,4 B | 8.192 | Turco | Apache 2.0 | Hugging Face (original) |
| Kumru-7B | 7 B (aprox.) | No disponible | Turco | Apache 2.0 | Hugging Face / kumru.ai |
| LLaMA-3.3-70B | 70 B | No disponible | Multilingüe | Llama license | Hugging Face |
| Gemma-3-27B | 27 B | No disponible | Multilingüe | Gemma license | Hugging Face |
| Qwen-2-72B | 72 B | No disponible | Multilingüe | Apache 2.0 / Qwen | Hugging Face |
| Aya-32B | 32 B | No disponible | Multilingüe | No disponible | Hugging Face |

El autor afirma que Kumru supera a estos modelos más grandes en el benchmark Cetvel, aunque no se aportan cifras numéricas en la información disponible.

## Limitaciones y advertencias

- Es un modelo Base: no está ajustado para instrucciones ni para seguir órdenes, por lo que su uso directo en chat o agentes requiere fine-tuning o usar la versión Instruct.
- Idioma limitado al turco: no se documenta rendimiento en otros idiomas y el tokenizador está optimizado para turco, lo que puede degradar la calidad en castellano u otros idiomas.
- Contexto efectivo reducido: aunque la ventana nativa es de 8.192 tokens, el autor estima el contexto efectivo entre 1.128 y 1.618 tokens, lo que limita tareas que requieran contexto largo.
- Riesgo de alucinación: como todo modelo de lenguaje preentrenado, puede generar contenido plausible pero incorrecto; no se documentan mecanismos de mitigación.
- Sesgos: no se documentan análisis de sesgos en la información disponible; el corpus de entrenamiento (vngrs-web-corpus) puede introducir sesgos propios de datos web.
- Licencia Apache 2.0: permite uso comercial, pero al ser un espejo de la comunidad, el autor recomienda citar y usar el repositorio original `vngrs-ai/Kumru-2B-Base`.
- Repositorio espejo con 0 descargas y 0 likes: la versión mantenida por Turkish AI puede no recibir actualizaciones; conviene consultar el repositorio original.
- No se documentan cuantizaciones oficiales ni compatibilidad con motores como llama.cpp o vLLM, lo que puede complicar el despliegue en producción.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/turkishai/Kumru-2B-Base
- Repositorio original: https://huggingface.co/vngrs-ai/Kumru-2B-Base
- Versión Instruct: https://huggingface.co/vngrs-ai/Kumru-2B
- Demo del modelo 7B: https://kumru.ai/
- Dataset de entrenamiento: https://huggingface.co/datasets/vngrs-ai/vngrs-web-corpus
- Cita del modelo: Turker, Meliksah; Ari, Erdi; Han, Aydin (2025), Kumru, https://huggingface.co/vngrs-ai/Kumru-2B-Base
