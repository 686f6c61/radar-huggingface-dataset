# Sevimonline/KUTADGU-Qwen3.5-2B-SFT

## Resumen

KUTADGU-Qwen3.5-2B-SFT es un modelo de lenguaje de ~1.880 millones de parámetros desarrollado por el usuario Sevimonline como parte de una tesis de máster, especializado en derecho turco. Se construye sobre Qwen3.5-2B mediante preentrenamiento continuo (CPT) con textos legales turcos y un ajuste fino completo supervisado (SFT) sobre aproximadamente 296.000 pares pregunta-respuesta de legislación y jurisprudencia turca.

El modelo resuelve la necesidad de un asistente legal ligero y desplegable en hardware modesto, capaz de responder consultas sobre normativa turca con citas de fuentes. Es relevante por su enfoque de "generación aumentada por fuentes": admite etiquetas de contexto `[MEVZUAT][K1]` para fundamentar respuestas en artículos concretos y devuelve citas del tipo `[K1]`, lo que reduce el riesgo de alucinación en un dominio sensible como el jurídico.

Su tamaño de 2B parámetros y su licencia Apache 2.0 lo hacen accesible para prototipos, investigación y despliegue en GPU de consumo, aunque el propio autor advierte que es un modelo de investigación y no sustituye el asesoramiento legal profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tipo `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (~1,88B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (longitud de contexto usada en el entrenamiento SFT) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5, y se somete a dos fases: primero un preentrenamiento continuo (KUTADGU CPT) con textos legales turcos para adaptar el dominio, y después un ajuste fino completo (full fine-tuning) sobre unos 296.000 ejemplos de pregunta-respuesta extraídos de legislación y jurisprudencia turca. El SFT se realizó durante 1 época con una tasa de aprendizaje de 1e-5 y una longitud de contexto de 8192 tokens, finalizando el 17 de diciembre de 2026 en el superordenador MareNostrum 5 (EuroHPC).

Los pesos publicados están en bf16, convertidos desde los pesos maestros en fp32 usados durante el entrenamiento. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal. La innovación principal es de dominio y de formato: el modelo se entrenó con un system prompt específico y con un esquema de fuentes etiquetadas (`[MEVZUAT][K1]`) que le permite citar artículos y jurisprudencia de forma trazable.

## Capacidades

- Generación de texto en turco orientada a consultas legales.
- Respuesta fundamentada en fuentes: acepta artículos etiquetados (`[MEVZUAT][K1] <ley> <artículo>`) y devuelve citas `[K1]` al final de cada frase basada en el texto.
- Formato de respuesta estructurado: escribe primero una línea `Dayanak: …` (fundamento) y responde en la primera frase, justificando con la norma.
- Aplicación de reglas a supuestos de hecho: si la pregunta describe un caso, aplica la norma a ese caso y explicita las condiciones no cubiertas.
- Detección de normativa derogada: indica cuando un precepto ha sido derogado.
- Adaptación de registro: lenguaje sencillo para ciudadanos y técnico para juristas.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente legal de primera línea para ciudadanos: el modelo responde en turco sencillo a preguntas sobre arrendamientos, contratos o procedimientos, citando el artículo aplicable gracias a su entrenamiento sobre legislación turca y su formato `Dayanak:`.
- Búsqueda aumentada sobre normativa (RAG legal): integrar el modelo al final de un pipeline que recupere artículos y los pase con etiquetas `[MEVZUAT][K1]`; el modelo cita cada afirmación con `[K1]`, lo que permite verificar la respuesta contra la fuente.
- Soporte a despachos y departamentos jurídicos: resúmenes y explicaciones técnicas de artículos y jurisprudencia para abogados, con registro técnico y estructura de fundamento-gusto.
- Educación jurídica: generación de explicaciones didácticas de normas para estudiantes de Derecho, con la ventaja de que el modelo señala condiciones, excepciones y plazos de cada regla.
- Prototipado de chatbots legales en GPU de consumo: con ~1,88B parámetros en bf16 cabe en tarjetas de 8-16 GB, lo que permite desplegar demos locales sin infraestructura cloud.
- Filtrado y clasificación de consultas legales: usar el modelo para reformular o clasificar preguntas de usuarios antes de enviarlas a un sistema mayor o a un abogado humano.
- Verificación de vigencia normativa en flujos internos: el modelo marca preceptos derogados, útil como primera pasada en revisiones documentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,8 GB solo para pesos (tamaño del repo 3,8 GB), más overhead de activaciones y KV cache; en la práctica, unos 5-8 GB para contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~2 GB de pesos; en 4 bits: ~1 GB de pesos (cuantizaciones no oficiales, generadas por el usuario).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para bf16 (RTX 3060 Ti/3070/4060 Ti, RTX 4080/4090); A100/H100 sobran y permiten mayor throughput y lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores en bf16; en 4 bits cabe en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (referencia oficial), vLLM, TGI, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (el repo incluye el tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KUTADGU-Qwen3.5-2B-SFT | ~1,88B | 8192 | Legal turco | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2B | no disponible | Generalista multilingüe | Apache 2.0 | Hugging Face |
| Modelos legales turcos de tamaño similar | no disponible | no disponible | Legal turco | no disponible | no disponible |

La comparación con alternativas legales turcas específicas no está disponible en la información proporcionada. Frente a su base Qwen3.5-2B, KUTADGU añade especialización legal, formato de citas y un system prompt entrenado, a costa de perder generalidad y de estar limitado al turco.

## Limitaciones y advertencias

- Modelo de investigación desarrollado en una tesis de máster; el autor indica explícitamente que no sustituye el asesoramiento legal.
- Con ~2B parámetros, puede equivocarse en números de artículo y en detalles finos de la normativa.
- El conocimiento legal está congelado a la fecha de los datos de entrenamiento; no refleja cambios normativos posteriores.
- Las salidas no constituyen opinión jurídica y deben verificarse siempre en la fuente oficial.
- Entrenado únicamente en turco; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en citas y plazos si no se le proporcionan fuentes etiquetadas; el formato `[MEVZUAT][K1]` mitiga pero no elimina este riesgo.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad legal del uso recae en el desplegador.
- El modelo espera un system prompt concreto y un formato de fuentes específico; usarlo sin ellos puede degradar la calidad de las respuestas.
- Sin benchmarks publicados, por lo que no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Sevimonline/KUTADGU-Qwen3.5-2B-SFT
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
