# sferical-ai/sferical-1B-chat

## Resumen

sferical-1B-chat es el ajuste conversacional (SFT) del modelo base sferical-1B, desarrollado por Sferical como proyecto educativo para demostrar el ciclo completo de entrenamiento de un LLM desde cero. Se trata de un transformer decoder-only de estilo Llama con 925.173.760 parámetros (0,93B), 16 capas, anchura de 2.048 y una ventana de contexto de 2.048 tokens. El modelo base se preentrenó con unos 20B tokens de FineWeb-Edu, un corpus filtrado de páginas web educativas en inglés.

El ajuste SFT se realizó sobre 21.423 conversaciones sintéticas (20.297 de entrenamiento y 1.126 de validación, 3,35M tokens en total, de los cuales 2,71M son tokens de asistente) generadas por Kimi K3.1-Pro y ancladas a documentos de FineWeb-Edu, más 500 conversaciones de identidad. El modelo está pensado exclusivamente para educación e investigación, no para producción ni usos de alto riesgo.

Es relevante ahora como referencia didáctica y como ejemplo de un pipeline reproducible de entrenamiento (preentrenamiento en 16 NVIDIA GB300 durante 1,85 horas para el preentrenamiento) con licencia Apache 2.0 sobre los pesos. No obstante, sus pesos no son checkpoints de `transformers` y requieren el cargador propio del proyecto, lo que limita su adopción fuera del entorno educativo de Sferical.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 925.173.760 (0,93B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo no incluye GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (principal); otros idiomas mucho menos fiables |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) con `config.json` propio (`ModelConfig`, no config de transformers) |

Detalles adicionales de arquitectura: 16 capas, anchura 2.048, 16 cabezas de consulta y 16 de clave/valor (sin GQA), feed-forward de 5.632 con SwiGLU, embeddings atados y vocabulario de 50.304 tokens (tiktoken `gpt2` más cuatro tokens de chat).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con atención multi-cabeza estándar (16 cabezas de consulta y 16 de clave/valor, es decir, sin grouped-query attention), 16 bloques, anchura de 2.048 y feed-forward SwiGLU de 5.632. Usa embeddings atados entre entrada y salida y un vocabulario de 50.304 tokens basado en el tokenizador tiktoken `gpt2` al que se añadieron cuatro tokens especiales de chat. Los pesos se distribuyen en bfloat16.

El preentrenamiento consumió aproximadamente 20B tokens de FineWeb-Edu (`sample/100BT`, 28 ficheros parquet), con 19.073 pasos de 1.048.576 tokens sobre 16 NVIDIA GB300, en 1,85 horas. El ajuste SFT se hizo sobre 21.423 conversaciones (20.297 de entrenamiento, 1.126 de validación) generadas por Kimi K3.1-Pro a partir de documentos de FineWeb-Edu, filtrando el 16% de documentos inadecuados (anuncios, spam, ficción, especulación o listas). El SFT se ejecutó una época con tasa de aprendizaje 5e-5 durante 635 pasos en una sola GPU. No se menciona RLHF, DPO ni ninguna técnica de alineación de preferencias; tampoco decodificación especulativa ni atención lineal. La innovación destacable es el propio proceso educativo: un pipeline completo de preentrenamiento y SFT reproducible con un formato de chat explícito basado en tokens de rol y `<|end|>`.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat basado en tokens de rol (`<|user|>`, `<|assistant|>`) y terminador `<|end|>`.
- Respuesta a preguntas factuales ancladas en el dominio de FineWeb-Edu (contenido educativo web).
- Conversaciones multi-turno dentro de la ventana de 2.048 tokens.
- Identidad propia: incluye 500 conversaciones de identidad generadas a partir de una ficha de hechos sobre sferical-1B.
- No soporta tool calling ni function calling (el SFT es solo de preguntas y respuestas factuales).
- No está entrenado para agentes ni razonamiento multi-paso; el propio autor lo describe como débil en aritmética y razonamiento multi-paso.
- Capacidades multilingües muy limitadas: funciona mejor en inglés y otros idiomas son mucho menos fiables.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Docencia y demostración de entrenamiento de LLM: sirve para ilustrar en un curso el ciclo completo de preentrenamiento y SFT, con pesos y configuración públicos y un pipeline reproducible en 16 GB300.
- Experimentación académica con arquitecturas Llama pequeñas: su tamaño de 0,93B permite estudiar el efecto de decisiones de diseño (embeddings atados, vocabulario gpt2, contexto de 2.048) sin grandes recursos.
- Evaluación comparativa de referencia: útil como baseline de 1B en tareas de comprensión del inglés (HellaSwag, ARC, PIQA, WinoGrande) dentro de un estudio sobre eficiencia de datos.
- Generación de preguntas y respuestas sobre material educativo: dado un documento del dominio FineWeb-Edu, el modelo puede producir respuestas breves y apoyadas en el texto, siempre con revisión humana.
- Prototipado de formatos de chat: su esquema de tokens de rol y terminador `<|end|>` es un ejemplo didáctico para diseñar formatos de conversación en proyectos propios.
- Investigación sobre alucinación en modelos pequeños: al declarar el autor que a menudo afirma hechos plausibles pero falsos, es un caso de estudio controlado para medir tasas de alucinación en modelos de 1B.
- Pruebas de infraestructura de inferencia: sirve para validar cargadores y utilidades propias del proyecto, aunque no se integra con `transformers`, vLLM ni llama.cpp de forma directa.

## Benchmarks y rendimiento

Resultados publicados por el autor. HellaSwag con el evaluador del proyecto (pérdida de final normalizada por longitud):

| Modelo | HellaSwag |
|---|---:|
| sferical-1B-chat | 0,454 |
| Pythia-1B (300B tokens) | 0,445 |
| GPT-2 XL (1,5B) | 0,489 |

Con lm-evaluation-harness y el prefijo `<|endoftext|>` usado en entrenamiento:

| Benchmark | Resultado |
|---|---:|
| HellaSwag | 0,479 |
| ARC-Easy | 0,584 |
| ARC-Challenge | 0,338 |
| PIQA | 0,705 |
| WinoGrande | 0,529 |
| MMLU (5-shot) | 0,254 |
| GSM8K (5-shot) | 0,017 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,9 GB solo para pesos, más overhead de activaciones y caché KV para 2.048 tokens; en la práctica, unos 3-4 GB en bf16.
- En cuantización de 8 bits cabría en torno a 1 GB de pesos; en 4 bits, alrededor de 0,5 GB, aunque el repo no publica pesos cuantizados y habría que generarlos con herramientas propias.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en el extremo profesional, A100 o H100 no aportan ventaja por el tamaño del modelo.
- Cabe holgadamente en GPU consumer; el cuello de botella es la compatibilidad del cargador, no la memoria.
- Opciones de despliegue: el cargador previsto es `sferical_llm.hub.load` del código educativo privado de Sferical. No es un checkpoint de `transformers`, por lo que `AutoModelForCausalLM.from_pretrained`, vLLM, TGI, llama.cpp u Ollama no pueden cargarlo sin conversión previa de nombres de tensores y configuración.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HellaSwag | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sferical-1B-chat | 0,93B | 2.048 | 0,454 (evaluador propio) / 0,479 (harness) | Apache 2.0 | Pesos en HF, cargador propio |
| Pythia-1B | 1B | 2.048 | 0,445 (evaluador propio) | Apache 2.0 | Pesos en HF, compatible con transformers |
| GPT-2 XL | 1,5B | 1.024 | 0,489 (evaluador propio) | MIT (pesos) | Pesos en HF, compatible con transformers |

La comparación se limita a los modelos citados por el autor en su model card; no se dispone de datos de otros modelos de 1B en la información proporcionada.

## Limitaciones y advertencias

- Alucinación frecuente: el autor advierte que a menudo afirma hechos plausibles pero falsos; cualquier dato importante debe verificarse contra una fuente fiable.
- Débil en aritmética y razonamiento multi-paso; GSM8K 5-shot de 0,017 refleja esta limitación.
- Conocimiento limitado por la fecha de corte de los datos de entrenamiento.
- Funciona mejor en inglés; otros idiomas son mucho menos fiables.
- Los datos web pueden contener material tóxico, sesgado, personal o con derechos de autor; el modelo puede reproducirlo y memorizar o regenerar fragmentos de sus datos de entrenamiento.
- No entrenado para escritura creativa, traducción ni uso de herramientas; una petición de poema suele recibir consejos sobre poemas en lugar de un poema.
- Sin alineación de seguridad ni red-teaming sistemático; requiere salvaguardas y revisión humana.
- No es un checkpoint de `transformers`: los nombres de tensores (`wte.weight`, `blocks.N...`) y el `config.json` son propios, lo que impide cargarlo con las herramientas estándar del ecosistema.
- Licencia Apache 2.0 sobre los pesos, pero los avisos sobre los datos de entrenamiento (FineWeb-Edu bajo ODC-BY 1.0 y términos de Common Crawl) forman parte de la model card y deben conservarse; los usuarios downstream deben mantener la atribución y los avisos de ShareAlike que apliquen a las fuentes de datos.
- No apto para producción ni usos de alto riesgo; el propio autor lo restringe a educación e investigación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sferical-ai/sferical-1B-chat
- Modelo base: https://huggingface.co/sferical-ai/sferical-1B-base
- Modelo de 8B del mismo proyecto: https://huggingface.co/sferical-ai/sferical-8B-base
- Organización en Hugging Face: https://huggingface.co/sferical-ai
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Licencia ODC-BY 1.0: https://opendatacommons.org/licenses/by/1-0/
- Términos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
- Modelo generador de los datos SFT (Kimi K3.1-Pro): https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia de Kimi K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
