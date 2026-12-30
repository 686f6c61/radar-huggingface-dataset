# tablinum/Moon-Beam-8B-A1B

## Resumen

Moon-Beam 1 · 8B-A1B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el autor tablinum, con aproximadamente 8.000 millones de parámetros totales y unos 1.000 millones activos por token. Se trata de un ajuste fino sobre inclusionAI/Ling-3.0-tiny, orientado a la generación de texto con razonamiento explícito y uso de herramientas, y entrenado específicamente para responder a partir de pasajes que le entrega una biblioteca consultable.

Su rasgo diferencial es el mecanismo que el autor denomina "Engram": el modelo está diseñado para trabajar junto a una biblioteca externa (dataset tablinum-3, 6,6 GB por defecto) que un proxy (terrabeam) inyecta en cada petición mediante tool calling. Según la model card, esta combinación eleva la precisión en SimpleQA de 30 a 601 respuestas correctas sobre 1.000, y en EngramBench del 12,1 % al 86,5 %.

Con una ventana de contexto de 131.072 tokens, licencia MIT y pesos BF16 en safetensors, el modelo resulta relevante para desarrolladores que quieran desplegar un asistente con recuperación de conocimiento integrada en hardware modesto, gracias a su reducido número de parámetros activos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida, tipo `bailing_hybrid` (código personalizado, `custom_code`) |
| Parámetros totales | ~8B (aproximadamente 8.000 millones) |
| Parámetros activos | ~1B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | No disponible en esta ficha; el autor publica una build GGUF aparte con cuantizaciones (incluida 1-bit Lite-Beam v3) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), con código de modelo incluido en el repositorio |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos denominada `bailing_hybrid`, con unos 8.000 millones de parámetros totales de los que aproximadamente 1.000 millones se activan por token. El código de la arquitectura se distribuye dentro del propio repositorio (`trust_remote_code`), y la model card indica que requiere Transformers 4.57.

El entrenamiento parte del modelo base inclusionAI/Ling-3.0-tiny y se orienta a dos capacidades: razonamiento con modo de pensamiento activado por defecto (con etiquetas think en la plantilla de chat, desactivable mediante `enable_thinking=False`) y uso de herramientas para consultar una biblioteca externa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Según el autor, el ajuste mejora al modelo base en las 11 pruebas de razonamiento evaluadas.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat integrada.
- Razonamiento matemático y de sentido común con modo de pensamiento (etiquetas think) activado por defecto.
- Tool calling / function calling, utilizado para consultar la biblioteca externa de pasajes.
- Razonamiento multi-paso orientado a agentes, con soporte de memoria a largo plazo a través del proxy terrabeam.
- Recuperación aumentada mediante la biblioteca tablinum-3 (6,6 GB por defecto), con búsqueda opcional en Wikipedia.
- Modo de pensamiento desactivable por parámetro (`enable_thinking=False`) para reducir latencia.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Asistente de preguntas y respuestas factuales: con la biblioteca abierta, el modelo respondió 601 de 1.000 preguntas de SimpleQA frente a 30 con la biblioteca cerrada, lo que lo hace adecuado para sistemas de QA con conocimiento verificable inyectado por tool calling.
- Búsqueda sobre corpus internos: el proxy terrabeam inyecta pasajes de una biblioteca local en cada petición; el modelo responde citando ese contexto con hasta 131.072 tokens de ventana, útil para documentación técnica o bases de conocimiento corporativas.
- Automatización de atención al cliente en inglés: con el modo de pensamiento desactivable para reducir latencia y tool calling para consultar FAQs o catálogos almacenados como tablas en la biblioteca.
- Generación de código asistida por razonamiento: el modo de pensamiento permite descomponer problemas antes de responder; puede integrarse vía API compatible con OpenAI (`/v1`).
- Evaluación e investigación sobre RAG: la pareja modelo + biblioteca Engram sirve como banco de pruebas para estudiar cómo la recuperación estructurada influye en la precisión factual (con métricas publicadas en EngramBench y AA-Omniscience).
- Despliegue en estaciones de trabajo con GPU de consumo: al activar solo ~1B parámetros por token, el modelo permite inferencia local mediante GGUF y terrabeam en macOS o Linux, sin depender de la nube.
- Ajuste fino posterior: al publicarse los pesos completos BF16 en safetensors, es posible reentrenar o adaptar el modelo con Transformers para dominios especializados.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparación con el modelo base Ling-3.0-tiny):

| Prueba | Preguntas | Ling-3.0-tiny | Moon-Beam 1 |
|---|---:|---:|---:|
| GSM8K-Platinum | 1.209 | 97,77 % | **98,10 %** |
| GSM8K | 1.319 | 94,92 % | **95,53 %** |
| MATH-500 | 500 | 84,40 % | **86,00 %** |
| AIME 2024 | 30 × (truncado en la información disponible) | no disponible | no disponible |
| SimpleQA (biblioteca cerrada) | 1.000 | no disponible | 30 aciertos |
| SimpleQA (biblioteca abierta) | 1.000 | no disponible | 601 aciertos |
| EngramBench | 503 | 12,1 % | **86,5 %** |
| AA-Omniscience | 200 | 10,5 % | **28,0 %** |

La model card indica que Moon-Beam 1 supera a Ling-3.0-tiny en las 11 pruebas de razonamiento evaluadas; solo se han podido extraer completos los cuatro primeros resultados de la tabla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con pesos BF16 y un repositorio de 16,4 GB, la inferencia completa requiere del orden de 16 GB o más de VRAM (estimación basada en el tamaño del repositorio, no en datos del autor).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño de los pesos BF16, encajan GPU de centro de datos (A100, H100) y, con cuantización GGUF, GPU de consumo (la model card menciona ejecución en macOS y Linux vía terrabeam, sin especificar modelos de GPU).
- Opciones de despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 131072`), SGLang, Transformers 4.57, GGUF mediante terrabeam (build separada Moon-Beam-8B-A1B-GGUF) y Ollama no aparece mencionado.
- Proxy para la biblioteca: terrabeam (versión 0.7.5 el 25 de diciembre de 2026), que inyecta los pasajes y expone una API compatible en `http://127.0.0.1:8090/v1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 1 · 8B-A1B | ~8B totales, ~1B activos | 131.072 | SimpleQA 601/1.000 con biblioteca; MATH-500 86,00 % | MIT | Hugging Face (pesos BF16 + GGUF) |
| inclusionAI/Ling-3.0-tiny (modelo base) | no disponible | no disponible | GSM8K 94,92 %; MATH-500 84,40 % | no disponible | Hugging Face |
| Moon-Beam 1.5 · 8B-A1B (Preview) | ~8B totales, ~1B activos | no disponible | Pensamiento un 31 % más corto, swarm y autocomprobación mejorados | no disponible | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría MoE de ~8B con ~1B activos.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- El rendimiento factual depende críticamente de la biblioteca: sin ella, SimpleQA cae a 30/1.000 aciertos, por lo que no debe usarse como modelo de conocimiento cerrado.
- Riesgo de alucinación elevado cuando la respuesta no está en los pasajes inyectados.
- La biblioteca por defecto (6,6 GB) excluye Wikipedia (33,6 GB adicionales); hay que activarla explícitamente con `--pack wiki`.
- Requiere confiar en código remoto (`trust_remote_code`) y Transformers 4.57, lo que añade superficie de riesgo en producción.
- El tamaño del repositorio (16,4 GB) y los pesos BF16 implican requisitos de hardware superiores a los de una build GGUF.
- No se publican datos de sesgos; el autor recomienda la build GGUF para la mayoría de usuarios, lo que sugiere que la inferencia con BF16 no es el camino principal.
- Existe una versión más reciente (Moon-Beam 1.5, Preview) con mejoras de pensamiento y GGUFs reparados de 1 bit; conviene evaluarla antes de fijar la versión 1 en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Build GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Resultados evaluados: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Biblioteca (dataset): https://huggingface.co/datasets/tablinum/tablinum-3
- Script de evaluación SimpleQA: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Proxy terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release de terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
- Versión más reciente (Moon-Beam 1.5 · 8B-A1B, Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Formatos disponibles de 1.5: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Modelo base: inclusionAI/Ling-3.0-tiny (referenciado en los metadatos de la model card)
