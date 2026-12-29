# Onrulin/Jezdec-small

## Resumen

Jezdec Small 90M es un modelo de lenguaje de 89,9 millones de parámetros desarrollado por Onrulin, entrenado desde cero íntegramente en hardware de consumo (una RTX 5060 y una RTX 4070 SUPER). Emplea la arquitectura Llama (`LlamaForCausalLM`) con 14 capas, anchura de 640, 10 cabezas de atención y FFN SwiGLU de 1728 unidades, con un vocabulario de 32.000 tokens.

El modelo está orientado principalmente a la comprensión y generación de texto en checo, con inglés como idioma secundario de menor calidad. Su propósito declarado es demostrar que es viable entrenar un LLM pequeño desde cero con recursos domésticos, más que competir en tareas de razonamiento o conocimiento factual.

Se publicó en diciembre de 2026 tras seis iteraciones internas y combina pretraining sobre corpus licenciados (FineWeb2-HQ, FineMath, FineWeb-Edu, Wikipedia, Wikisource y otras wikis), seguido de SFT (25.689 líneas) y DPO (3.918 líneas). Su licencia Apache 2.0 facilita el uso y la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only |
| Parametros totales | 89.884.800 (89,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (soporte técnico); SFT y DPO entrenados con conversaciones cortas |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | cs (checo), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (F32, aproximadamente 360 MB) |

Detalles arquitectónicos adicionales: 14 capas, dimensión de modelo 640, 10 cabezas de atención, FFN SwiGLU de 1728, vocabulario de 32.000 tokens.

## Arquitectura y entrenamiento

Arquitectura transformer causal estándar tipo Llama: 14 capas, anchura 640, 10 cabezas de atención, MLP con activación SwiGLU de dimensión intermedia 1728 y embedding de 32.000 tokens. El modelo se entrenó íntegramente desde cero (no es un fine-tune de otro modelo) en un entorno doméstico con dos GPUs consumer.

El pretraining empleó exclusivamente contenido licenciado y texto propio del autor, con una proporción del 70 % en checo y 30 % en inglés. Fuentes: FineWeb2-HQ (checo), FineMath, FineWeb-Edu (inglés), Project Gutenberg, Wikilibros checos, wikis de videojuegos en Fandom, Wikipedia (checa, inglesa y Simple English), Wikisource checo, MLP wiki, Umamusume Wiki y SCP Wiki. Todos los datos provienen de fuentes con licencias abiertas (ODC-By 1.0, CC BY-SA, dominio público).

El ajuste posterior consistió en SFT (25.689 líneas, de las cuales 22.004 o el 86 % fueron generadas con Gemma 4 12B de Unsloth bajo Apache 2.0) y DPO (3.918 líneas de pares de preferencia, 2.662 o el 68 % generadas por el mismo modelo, más pares evaluados manualmente). El entrenamiento DPO aplicó topes por fuente (800 + 500 pares para conversaciones Gemma/Jezdec, 150 para el resto) para evitar sesgo en la distribución de preferencias.

## Capacidades

- Comprensión y generación de texto en checo como tarea principal; capacidad de conversación multi-turno.
- Generación de texto en inglés de calidad inferior (descrita por el autor como «bonus», no objetivo principal).
- Conversación básica con plantilla de chat (`apply_chat_template`).
- Intento de razonamiento matemático elemental y escritura creativa de relatos (nivel básico).
- Capacidad parcial de rechazo de consultas inapropiadas mediante SFT y DPO, aunque no es fiable.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.

## Casos de uso

- Prototipado educativo de LLM: sirve como referencia realista para demostrar el ciclo completo de entrenamiento (pretraining, SFT, DPO) desde cero en GPUs consumer, útil en docencia y talleres.
- Procesamiento de texto en checo de bajo coste: tareas de formato, generación de respuestas cortas, resúmenes muy breves o clasificación ligera en aplicaciones donde no se necesita conocimiento factual verificable.
- Experimentación con cuantización y despliegue ligero: al ser un modelo de ~90 M de parámetros y 360 MB en F32, permite probar flujos de conversión a GGUF, cuantización a 4/8 bits y despliegue en CPU o en dispositivos con recursos mínimos.
- Pruebas de pipelines de inferencia y evaluación: sus benchmarks internos (SQAD, loops, precisión factual) permiten validar harnesses de evaluación propios o comparar configuraciones de temperatura, top-k, top-p y repetition penalty.
- Fine-tuning rápido en dominios específicos: el tamaño reducido hace posible el ajuste sobre corpus propios (por ejemplo, documentación interna en checo) en una sola GPU consumer, como punto de partida para tareas de dominio estrecho.
- Chat experimental en checo dentro de demos educativas o pruebas de concepto, siempre con supervisión humana dado su riesgo de alucinación.
- Investigación sobre mitigación de bucles y repetición: el author reporta una tasa de bucles del 1,0 % a temperatura 0,7, lo que lo convierte en un sujeto manejable para estudios de decodificación y penalizaciones de repetición.

## Benchmarks y rendimiento

| Test | Version | Resultado |
|---|---|---|
| Precisión factual (base, antes de SFT y DPO) | base | 12/16 |
| Bits por carácter, checo (menos es mejor) | base | 1,162 |
| SQAD, lectura comprensiva (coincidencia de contenido, 300 preguntas) | final (v6) | 40,3 % (v5: 34,0 %) |
| Bucles de respuesta (temperatura 0,7, 198 preguntas) | final (v6) | 1,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,36 GB en F32 (pesos), del orden de 0,5-1 GB con overhead de activaciones, KV cache y runtime para contexto moderado. Con cuantizaciones hipotéticas a 8 o 4 bits se reduciría por debajo de 0,2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquiera con ≥2 GB de VRAM es suficiente; el entrenamiento se realizó en RTX 5060 y RTX 4070 SUPER.
- Cabe en GPU consumer de gama baja y muy baja (GTX 1050, RTX 3050, integradas con suficiente memoria compartida en CPU), y también en Raspberry Pi y equipos ARM mediante GGUF convertido.
- Opciones de despliegue: Hugging Face Transformers (`AutoModelForCausalLM`), `text-generation-inference` (el tag figura en el repo) y endpoints compatibles; llama.cpp u Ollama son viables si se convierte a GGUF, aunque el autor no proporciona los archivos.
- Latencia y throughput estimados: no disponibles.
- Configuración de generación recomendada: temperatura 0,7, top-k 40, top-p 0,95, repetition penalty 1,1 (por defecto en `generation_config.json`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Onrulin/Jezdec-small | 89,9 M | 8192 (entrenado en charlas cortas) | Apache 2.0 | cs, en | Hugging Face, Transformers, TGI |
| Pěšák (predecesor del autor) | no disponible | no disponible | no disponible | cs, en | no disponible en la información |
| Gemma 4 12B (generador de datos SFT/DPO) | 12 B | no disponible | Apache 2.0 | multilingüe | Hugging Face |
| no disponible (alternativas de ~90 M entrenadas desde cero en checo) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información otros modelos comparables del mismo tamaño y foco en checo.

## Limitaciones y advertencias

- Riesgo alto de alucinación: el autor advierte explícitamente de que el modelo inventa datos con tono seguro y no debe usarse como fuente de hechos.
- Capacidad parcial de rechazo: el modelo puede declinar peticiones inapropiadas, pero no de forma fiable; no es seguro para producción sin filtros externos.
- Longitud de contexto efectiva limitada: aunque técnicamente admite 8192 tokens, el SFT y DPO se hicieron con conversaciones cortas, por lo que los resultados degradan en textos largos.
- Inglés de calidad inferior: el modelo es primariamente checo; el inglés es un añadido experimental.
- Bucles y regeneraciones: se recomienda repetition penalty de 1,1 y varias generaciones para obtener respuestas útiles; el autor reporta 1,0 % de bucles con la configuración recomendada.
- Capacidades matemáticas y de razonamiento limitadas por su tamaño (89,9 M parámetros).
- Licencia Apache 2.0 permite uso comercial, pero los datos de pretraining incluyen contenidos bajo CC BY-SA y ODC-By, por lo que conviene revisar obligaciones de atribución si se redistribuyen derivados.
- El modelo no tiene RLHF robusto ni evaluaciones de seguridad sistemáticas; no apto para aplicaciones sensibles sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/Onrulin/Jezdec-small
- Dataset FineWeb2-HQ: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Umamusume Wiki: https://umamusu.wiki
- SCP Wiki: https://scp-wiki.wikidot.com
- Paper, blog y demo oficial: no disponible en la información proporcionada.
