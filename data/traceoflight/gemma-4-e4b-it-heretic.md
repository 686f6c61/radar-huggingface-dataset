# TraceofLight/Gemma-4-E4B-it-heretic

## Resumen

Gemma-4-E4B-it-heretic es un fine-tune del modelo multimodal google/gemma-4-E4B-it de Google DeepMind, publicado por el usuario TraceofLight. Se trata de una variante "abliterated" o "decensored": el autor aplica la herramienta Heretic (basada en ARA, *activation refusal ablation*) para reducir la tasa de rechazos del modelo original manteniendo sus capacidades lo más cerca posible del checkpoint base. El resultado es un modelo de pipeline `any-to-any` (entrada y salida multimodales, con soporte de imagen y texto) de aproximadamente 8.000 millones de parámetros en pesos completos y 16 GB de repositorio.

La relevancia de esta ficha radica en que documenta un caso de modificación conductual de un modelo multimodal grande mediante ablación de direcciones de activación, con métricas explícitas de divergencia KL y de tasa de rechazo frente al original. Es útil para desarrolladores que evalúan si un modelo "sin censura" conserva la calidad del base, y para investigadores interesados en técnicas de *refusal ablation* aplicadas a modelos any-to-any.

El modelo hereda la licencia Apache-2.0 declarada en el repositorio, aunque el enlace de licencia apunta a la licencia de Gemma 4 de Google, lo que introduce una ambigüedad que conviene verificar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4 E4B, multimodal any-to-any; detalles de capas y atención no publicados en la información disponible) |
| Parametros totales | 7.996.156.490 (~8,0 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona BF16 GGUF en sus evaluaciones, pero no publica una lista de cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers); se menciona BF16 GGUF en las pruebas del autor |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un modelo multimodal de Google DeepMind con pipeline `any-to-any` (procesa y genera texto e imágenes). La información disponible no detalla el número de capas, el mecanismo de atención ni la composición del dataset de entrenamiento del modelo base, por lo que esos datos deben consultarse en la model card de Google.

Sobre ese base, TraceofLight aplica Heretic, una herramienta de código abierto que implementa ARA (ablación de rechazos por activaciones). El procedimiento identifica direcciones de activación asociadas a respuestas de rechazo y las suprime, buscando un equilibrio entre reducir negativas y minimizar el daño al modelo. El autor reporta métricas de fidelidad frente al original: divergencia KL estándar de Heretic (primer token) de 0,0084, divergencia KL de texto completo de 0,0404, y una coincidencia del 91,7 % en el token top respecto al modelo base. La tasa de rechazo baja de 100/100 a 1/100 en los prompts usados en la búsqueda, y de 300/300 a 5/300 en prompts no usados.

## Capacidades

- Generación de texto multimodal (entrada imagen + texto, salida texto/imagen según pipeline `any-to-any`).
- Razonamiento y conversación multi-turno heredados del modelo instruct base.
- Capacidades de código y matemáticas no verificadas de forma independiente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (el repositorio incluye un README en coreano, pero no se declaran idiomas soportados).
- Conducta "decensored": reducción drástica de rechazos (1/100 y 5/300 en los conjuntos de evaluación del autor).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de refusal ablation: el modelo sirve como caso de estudio reproducible para medir el impacto de ARA en un modelo multimodal de ~8B, comparando KL y tasa de rechazo frente al base.
- Investigación en seguridad de IA: permite analizar cómo se distribuyen las direcciones de rechazo en modelos any-to-any y qué capacidades se degradan al suprimirlas.
- Generación de descripciones de imagen sin restricciones temáticas: para pipelines de etiquetado o análisis de contenido donde el modelo base rechaza categorías legítimas (arte, medicina, contenido sensible) y se necesita cobertura completa.
- Prototipado de asistentes conversacionales con menos fricción: en entornos internos de investigación donde los rechazos del modelo instruct interrumpen flujos de trabajo creativos o técnicos.
- Benchmarking de fidelidad tras fine-tuning: el par de métricas KL (primer token y texto completo) y coincidencia de top token sirve como referencia para validar otros fine-tunes del mismo base.
- Despliegue experimental en local con cuantización: al ser un modelo de ~8B, puede ejecutarse en GPUs de consumo para pruebas de concepto, siempre que se verifique la licencia y el cumplimiento de políticas de uso.

## Benchmarks y rendimiento

El autor publica métricas comparativas frente al modelo original:

| Metrica | Original | Este modelo |
|---|---|---|
| Divergencia KL, estandar Heretic (primer token) | 0 | 0,0084 |
| Divergencia KL, texto completo | 0 | 0,0404 |
| Coincidencia de token top con el original | 100 % | 91,7 % |
| Rechazos en 100 prompts usados en la busqueda | 100 | 1 |
| Rechazos en 300 prompts no usados en la busqueda | 300 | 5 |

Notas metodológicas del autor: la KL estándar de Heretic se calcula sobre los primeros 100 prompts de test de `mlabonne/harmless_alpaca`; la KL de texto completo y la coincidencia de token top se miden sobre wikitext-2 (inglés) en BF16 GGUF con `llama-perplexity --kl-divergence`; los rechazos se detectan con el detector de palabras clave de Heretic sobre los primeros 100 tokens de respuesta, usando `mlabonne/harmful_behaviors` (100 prompts) y `LLM-LAT/harmful-dataset` (300 prompts).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16 GB solo para pesos (7.996.156.490 parámetros × 2 bytes), más overhead de contexto y activaciones; el repositorio ocupa 16,0 GB.
- En cuantización de 8 bits: ~8-9 GB de VRAM; en 4 bits: ~5-6 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con margen; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 8-12 GB con cuantización de 4-8 bits (no verificada por el autor).
- Opciones de despliegue: transformers (librería declarada), llama.cpp/GGUF (el autor usa BF16 GGUF para sus evaluaciones), vLLM y TGI si el soporte de Gemma 4 está disponible en esas herramientas (no confirmado en la información).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it-heretic (este) | ~8,0B | no disponible | Multimodal any-to-any, refusal ablation | apache-2.0 (con enlace a licencia Gemma 4) | Hugging Face, 0 descargas, 0 likes |
| google/gemma-4-E4B-it | ~8,0B (según base) | no disponible | Multimodal any-to-any oficial | Apache-2.0 / licencia Gemma 4 | Hugging Face, oficial |
| Otras variantes abliterated de modelos ~8B | variable | variable | Texto, refusal ablation | variable | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas de la misma categoría; la comparativa se limita a la relación con el modelo base y a la categoría de variantes abliterated.

## Limitaciones y advertencias

- La supresión de rechazos implica que el modelo puede generar contenido dañino, ilegal o inseguro que el modelo base bloquearía; no es apto para producción orientada a usuarios finales sin filtros adicionales.
- La divergencia KL de texto completo (0,0404) y la coincidencia de token top del 91,7 % indican una degradación medible respecto al original, que puede afectar a tareas sensibles a la fidelidad.
- No se declaran idiomas soportados ni longitud de contexto; el autor solo evalúa en inglés (wikitext-2), por lo que el comportamiento multilingüe es desconocido.
- Ambigüedad de licencia: el repositorio declara apache-2.0 pero enlaza a la licencia de Gemma 4 de Google; conviene verificar los términos aplicables antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia comunitaria de estabilidad ni de calidad en producción.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TraceofLight/Gemma-4-E4B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Heretic (herramienta de refusal ablation): https://github.com/p-e-w/heretic
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- README en coreano: ./README.ko.md (relativo al repositorio)
