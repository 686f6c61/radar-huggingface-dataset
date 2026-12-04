# procesaur/Vrabac2-GPT

## Resumen

Vrabac2-GPT es un modelo de lenguaje generativo de tipo base (preentrenado, sin ajuste fino instructivo) desarrollado por Mihailo Škorić (usuario `procesaur`) en el marco del proyecto TESLA de la Universidad de Belgrado, con financiación del Fondo para la Ciencia de Serbia y recursos de la Plataforma Nacional de IA (ai.gov.rs). Con 852.985.920 parámetros reales (aproximadamente 900 millones según el autor), está especializado en serbio y construido sobre la arquitectura Qwen3.5, lo que lo convierte en una adaptación lingüística de un modelo pequeño de la familia Qwen.

Su principal innovación es la ampliación del vocabulario del tokenizador con 50.000 tokens nuevos específicos para serbio, lo que según el autor acelera el entrenamiento y la inferencia en torno a un 30% y mejora el alineamiento del modelo con el idioma. Además, emplea el tokenizador SRNA, que soporta transliteración automática entre cirílico y latino, de modo que ambas escrituras se procesan en el mismo espacio vectorial y el modelo las usa de forma más uniforme.

El modelo se entrenó sobre un corpus mixto serbio-inglés y está pensado como base para generación y continuación de texto en serbio. Es relevante porque cubre un hueco poco atendido: modelos generativos pequeños y abiertos con buen rendimiento en una lengua eslava de bajos recursos, con licencia Apache 2.0 y disponibilidad pública en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (según model card) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | serbio (sr), con corpus mixto serbio-inglés |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5, un transformer decoder-only, según indica la model card. Cuenta con 852.985.920 parámetros en formato safetensors y un repositorio de 1,7 GB. La modificación estructural más destacada es la ampliación del vocabulario del tokenizador con 50.000 tokens nuevos para serbio, junto con el tokenizador SRNA, que permite transliteración automática entre cirílico y latino y unifica ambas escrituras en el mismo espacio vectorial. El autor afirma que esta ampliación aporta alrededor de un 30% de mejora en velocidad de entrenamiento e inferencia.

El entrenamiento se realizó sobre un corpus mixto serbio-inglés compuesto por los datasets `procesaur/znanje`, `procesaur/Wiki.korpus`, `procesaur/kisobran`, `HuggingFaceFW/fineweb`, `jerteh/SrpELTeC`, `AMead10/lvl_5_vital_wikipedia_articles`, `vikp/textbook_quality_programming` y `nampdn-ai/tiny-lessons`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO; la model card lo describe como modelo base preentrenado, sin ajuste instructivo declarado.

## Capacidades

- Generación de texto y continuación de texto a partir de un prompt en serbio.
- Manejo conjunto de cirílico y latino gracias al tokenizador SRNA con transliteración automática.
- Capacidad de seguir un formato de chat mediante `apply_chat_template`, con opción `enable_thinking` (etiquetas think) en la plantilla, aunque el modelo es base y no está ajustado para instrucciones.
- Generación bilingüe serbio-inglés, fruto del corpus mixto de entrenamiento.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas.
- No se documenta explícitamente soporte multilingüe más allá del serbio y el inglés.

## Casos de uso

- Generación de texto en serbio para medios y blogs: el modelo puede redactar o continuar artículos y notas en cirílico o latino, aprovechando el tokenizador SRNA para mantener coherencia entre escrituras.
- Completado de textos y documentos administrativos: útil como base para autocompletar formularios, actas o correspondencia en serbio, con la ventaja de un vocabulario adaptado al idioma.
- Prototipado de asistentes conversacionales en serbio: aunque es un modelo base, puede usarse como punto de partida para ajuste fino instructivo en dominios concretos (atención al cliente, soporte interno).
- Investigación en PLN para lenguas eslavas de bajos recursos: sirve como referencia reproducible para estudiar el impacto de la ampliación de vocabulario y de la transliteración cirílico-latina.
- Generación de contenido educativo y divulgativo: el corpus incluye datasets de tipo enciclopédico y de programación, por lo que puede apoyar la redacción de material didáctico en serbio.
- Normalización y generación de texto con mezcla de alfabetos: útil en tareas donde los textos serbios alternan cirílico y latino, ya que el modelo trata ambas escrituras en el mismo espacio vectorial.
- Base para ajuste fino (fine-tuning) en tareas downstream: al ser un modelo base pequeño y con licencia Apache 2.0, es adecuado para experimentar con bajo coste computacional en clasificación, resumen o generación condicionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma de forma cualitativa que el modelo ofrece mejoras en lectura y escritura del serbio respecto a Qwen3.5-0.8, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 1,7 GB de pesos más overhead de activaciones y caché KV; aproximadamente 2-3 GB en total.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque el repo no distribuye versiones GGUF oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; cabe en RTX 3060, RTX 4060, RTX 4090 e incluso en GPUs con 4-6 GB de VRAM. Para mayor throughput, A100 o H100 son innecesarias pero válidas.
- Cabe en GPU consumer y también en CPU con llama.cpp u Ollama si se generan cuantizaciones propias a partir de safetensors.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servir el modelo en formato safetensors; llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera una latencia baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vrabac2-GPT | 852.985.920 | no disponible | serbio, inglés | apache-2.0 | Hugging Face (transformers, safetensors) |
| Qwen3.5-0.8 (referencia del autor) | ~0,8 mil millones (según nombre) | no disponible | multilingüe | según familia Qwen (no verificada aquí) | Hugging Face |
| Modelos base pequeños tipo Llama 3.2 1B | ~1,2 mil millones | no disponible | multilingüe | licencia Llama | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; la única referencia explícita del autor es Qwen3.5-0.8, sobre el que afirma mejoras cualitativas en serbio.

## Limitaciones y advertencias

- Es un modelo base preentrenado, no ajustado para instrucciones: puede producir continuaciones incoherentes o no seguir instrucciones complejas sin ajuste fino previo.
- Riesgo de alucinación alto, especialmente en preguntas factuales; el ejemplo de la model card sobre la fecha de Nikoljdan contiene afirmaciones dudosas, lo que ilustra este riesgo.
- Sesgos potenciales derivados del corpus mixto serbio-inglés y de datasets generales como FineWeb; no se documenta ninguna mitigación.
- Longitud de contexto no especificada, lo que dificulta planificar usos con documentos largos.
- Cobertura lingüística limitada en la práctica al serbio y al inglés; no se garantiza un buen rendimiento en otras lenguas.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo no incluye garantías de calidad para producción sin evaluación y ajuste previos.
- No se distribuyen cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue eficiente requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/procesaur/Vrabac2-GPT
- Perfil del autor: https://huggingface.co/procesaur
- Tokenizador SRNA: https://huggingface.co/procesaur/Srna_tokenizer
- Proyecto TESLA: https://tesla.rgf.bg.ac.rs/
- Plataforma Nacional de IA de Serbia: https://www.ai.gov.rs/
- Fondo para la Ciencia de Serbia: https://fondzanauku.gov.rs/
- Dataset `procesaur/znanje`: https://huggingface.co/datasets/procesaur/znanje
- Dataset `procesaur/Wiki.korpus`: https://huggingface.co/datasets/procesaur/Wiki.korpus
- Dataset `procesaur/kisobran`: https://huggingface.co/datasets/procesaur/kisobran
- Dataset `HuggingFaceFW/fineweb`: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset `jerteh/SrpELTeC`: https://huggingface.co/datasets/jerteh/SrpELTeC
- Dataset `AMead10/lvl_5_vital_wikipedia_articles`: https://huggingface.co/datasets/AMead10/lvl_5_vital_wikipedia_articles
- Dataset `vikp/textbook_quality_programming`: https://huggingface.co/datasets/vikp/textbook_quality_programming
- Dataset `nampdn-ai/tiny-lessons`: https://huggingface.co/datasets/nampdn-ai/tiny-lessons
