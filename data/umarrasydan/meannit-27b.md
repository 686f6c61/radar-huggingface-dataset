# umarrasydan/meannit-27b

## Resumen
Meannit 27B es un modelo de lenguaje denso de 27.000 millones de parámetros (26.895.998.464 exactamente) derivado por ajuste fino mediante LoRA de Qwen/Qwen3.8-27B, desarrollado por umarrasydan para la aplicación Meannit, un grabador de reuniones para macOS. Su propósito es muy específico: pulir transcripciones de reuniones, generar resúmenes estructurados en JSON y producir guiones de briefing hablados, todo ello ejecutado en local sobre Macs con Apple Silicon y al menos 32 GB de memoria unificada mediante llama.cpp.

La relevancia del modelo reside en su enfoque de despliegue en el dispositivo (on-device): se distribuye únicamente como GGUF cuantizado en IQ4_NL mixto (17,4 GB), con una ventana de contexto de 65.536 tokens, caché KV en Q8_0 y atención flash, alcanzando 20,72 GB de RAM residente activa sobre una transcripción real de 33.790 tokens. Esto lo sitúa en un nicho práctico para privacidad de datos de reuniones, sin depender de APIs en la nube.

El modelo no es un sustituto de modelos frontera en la nube: en evaluaciones ciegas por pares contra Claude Opus 5.5 medium perdió el 60,7% y el 89,3% de los resúmenes completos según el juez, especialmente en audiencias cívicas largas con diarización ruidosa. Su valor está en la fiabilidad estructural (100% de parseo en su suite de 225 comprobaciones) y en el rendimiento en hardware de consumo profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B, con tensores ssm_alpha y ssm_beta, lo que sugiere componentes de estado espacio híbridos; no se detalla en la información disponible) |
| Parámetros totales | 26.895.998.464 (aproximadamente 27B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 65.536 tokens (configuración de ejecución en Meannit) |
| Tipos de cuantización | IQ4_NL mixto: ffn_down en Q5_K; ssm_alpha y ssm_beta en Q8_0; attn_v, attn_output, ssm_out, embeddings y output head en Q6_K; puertas de atención y proyecciones restantes en IQ4_NL (851 tensores, 64 bloques) |
| Idiomas soportados | Inglés, malayo y manglish, indonesio y chino (según composición del dataset de entrenamiento); no se declara una lista oficial de idiomas |
| Licencia | Meannit Model License, Version 1.0 (uso personal y comercial gratuito con atribución obligatoria) |
| Formato de pesos | GGUF (archivo meannit-27b-v1-iq4_nl.gguf, 17.384.725.408 bytes); safetensors BF16 intermedios tras el merge del LoRA |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B y se ajustó en bfloat16 puro con LoRA de rango 64, alpha 128, tasa de aprendizaje 8e-5, 0,86 épocas (paso 200) y un peso de pérdida de diferencia de pulido de 2,2. El conjunto de entrenamiento consta de 1.856 ejemplos verificados de pesos abiertos: 1.352 en inglés, 234 en malayo y manglish, 172 en indonesio y 98 en chino; por tarea, 858 resúmenes con razonamiento (thinking), 79 resúmenes directos y 919 ejemplos de pulido de transcripciones, sin solapamiento con las suites de evaluación reservadas.

Tras el ajuste, el adaptador LoRA se fusionó en safetensors bfloat16 y se convirtió a GGUF BF16 con llama.cpp en el commit d81235049384534c167caea52b85a694f6103d14, dejando los tensores ssm_alpha y ssm_beta sin fusionar para amplia compatibilidad con llama.cpp. La cuantización se realizó con una importance matrix Metal de 128 fragmentos construida sobre transcripciones representativas. La arquitectura subyacente conserva los tensores de estado (ssm_alpha, ssm_beta, ssm_out) del modelo base, lo que apunta a un diseño híbrido con componentes de espacio de estados, aunque la información disponible no detalla la proporción ni el mecanismo exacto.

## Capacidades
- Generación de resúmenes estructurados en JSON a partir de transcripciones de reuniones, con modo de esfuerzo medio (presupuesto de razonamiento de 1.024 tokens con etiquetas think) y modo desactivado (salida JSON directa).
- Pulido de transcripciones por fragmentos de 1.200 tokens con 2 líneas de contexto previo de solo lectura y gramática GBNF dispersa que bloquea turnos de 40 o más caracteres y permite descartar turnos de relleno cortos.
- Generación de guiones de briefing hablados para reproducción en voz.
- Razonamiento multi-paso acotado mediante el presupuesto de thinking configurable.
- Soporte multilingüe limitado a inglés, malayo/manglish, indonesio y chino, según la composición del dataset.
- Integración con llama.cpp mediante su API C, con atención flash y cuantización de caché KV en Q8_0.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso
- Resumen automático de reuniones en local: la aplicación carga el GGUF residente en memoria de GPU y genera JSON estructurado con un tope de salida de 8.192 tokens, adecuado para actas de hasta 41.409 tokens como las evaluadas en la suite de calidad.
- Pulido de transcripciones de videollamadas: el procesamiento por fragmentos de 1.200 tokens con gramática GBNF permite limpiar transcripciones largas sin refusals (0 de 40 fragmentos en la evaluación) y con una tasa de error de palabra media de 0,0632.
- Privacidad en entornos corporativos: al ejecutarse íntegramente en un Mac con 32 GB o más de memoria unificada, los datos de la reunión no salen del dispositivo, lo que encaja en sectores con requisitos de confidencialidad.
- Generación de briefings hablados: el modelo produce guiones para locución a partir de resúmenes, útil en aplicaciones de accesibilidad o de resumen en audio para ejecutivos.
- Procesamiento de reuniones multilingües en el sudeste asiático: el ajuste incluye 234 ejemplos en malayo y manglish y 172 en indonesio, lo que lo hace adecuado para equipos de esa región, aunque con cobertura limitada.
- Integración en pipelines de productividad para macOS: mediante llama.cpp y la API C, se puede incrustar en aplicaciones nativas de notas o grabación con una latencia de decodificación de 37,2 tok/s en un Apple M5 Ultra.
- Evaluación de calidad de transcripciones: la gramática GBNF y el parser permiten usar el modelo como verificador estructural en flujos de control de calidad de actas.

## Benchmarks y rendimiento

| Métrica | Meannit 27B (IQ4_NL) |
|---|---:|
| Suite estructural (225 comprobaciones), tasa de parseo | 225/225 (100% al primer intento, 0 defectos) |
| Resúmenes rápidos estructurales (75 reuniones) | 75/75 al primer intento, 0 defectos |
| Resúmenes con thinking (b=1024, 75 reuniones) | 75/75 al primer intento, 0 defectos |
| Pulido GBNF estructural (75 casos) | 0/75 refusals, 0 segmentos retenidos, WER medio 0,0153 |
| Resumen de calidad (b=1024, 28 reuniones completas) | 28/28 al primer intento, 0 defectos |
| Resumen de calidad (rápido, 28 reuniones) | 28/28 parseados (27 al primer intento), 0 defectos |
| Pulido GBNF de calidad (12 transcripciones, 40 fragmentos) | 0/40 refusals (12/12 sin refusal), 2 segmentos retenidos, WER medio 0,0632 |
| Tasa de edición en transcripción limpia (qp_01, qp_12) | 0,0% |
| RAM activa a contexto 65.536 (KV Q8_0, transcripción real de 33.790 tokens) | 20,72 GB (19,3 GiB) |
| Velocidad en Apple M5 Ultra (transcripción de 33.790 tokens) | 847,9 tok/s prefill, 37,2 tok/s decode |

Comparación ciega por pares contra modelos frontera en la nube:

| Enfrentamiento | Tarea | Juez | Victorias | Empates | Derrotas | Victoria o empate |
|---|---|---|---:|---:|---:|---:|
| Meannit 27B (b=1024) vs Claude Opus 5.5 medium | Resumen, 28 reuniones | GPT-6.2 Sol high | 10 | 1 | 17 | 39,3% |
| Meannit 27B (b=1024) vs Claude Opus 5.5 medium | Resumen, 28 reuniones | Gemini 4 Neon high | 2 | 1 | 25 | 10,7% |
| Meannit 27B (GBNF dispersa) vs Claude Opus 5.5 low | Pulido, 12 transcripciones | GPT-6.2 Sol high | 3 | 2 | 7 | 41,7% |
| Meannit 27B (GBNF dispersa) vs Claude Opus 5.5 low | Pulido, 12 transcripciones | Gemini 4 Neon high | 2 | 2 | 8 | 33,3% |

## Requisitos de hardware
- VRAM o memoria unificada: 20,72 GB de RAM residente activa con contexto de 65.536 tokens y KV en Q8_0 sobre una transcripción real de 33.790 tokens; se recomienda un mínimo de 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con 32 GB o más de memoria unificada (medido en Apple M5 Ultra); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon de 32 GB o más; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo por falta de datos.
- Opciones de despliegue: llama.cpp (API C, commit d81235049384534c167caea52b85a694f6103d14), con atención flash y cuantización KV Q8_0; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 847,9 tok/s en prefill y 37,2 tok/s en decodificación sobre Apple M5 Ultra con una transcripción de 33.790 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Meannit 27B | 27B denso | 65.536 tokens | Meannit Model License 1.0 (atribución) | GGUF en Hugging Face | Especializado en resumen y pulido de reuniones on-device |
| Qwen/Qwen3.8-27B (modelo base) | 27B denso | No disponible en la información | Apache 2.0 | Hugging Face | Modelo generalista del que deriva; sin ajuste específico de reuniones |
| Claude Opus 5.5 medium | No disponible | No disponible | Propietaria | API en la nube | Ganó el 60,7% y el 89,3% de los resúmenes completos en la evaluación ciega |
| Claude Opus 5.5 low | No disponible | No disponible | Propietaria | API en la nube | Usado como referencia en pulido; Meannit logró 41,7% y 33,3% de victoria o empate |

## Limitaciones y advertencias
- No es un sustituto de modelos frontera en la nube: en resúmenes completos perdió frente a Claude Opus 5.5 medium el 60,7% (juez GPT-6.2 Sol high) y el 89,3% (juez Gemini 4 Neon high), sobre todo en audiencias cívicas largas con diarización ruidosa.
- La licencia Meannit Model License 1.0 permite uso personal y comercial gratuito, pero exige atribución clara a Meannit con enlaces a meannit.com y al repositorio al usar el modelo en una aplicación, producto o servicio, o al distribuir un modelo derivado.
- El modelo base Qwen3.8-27B está bajo Apache 2.0, pero el modelo derivado cambia de licencia; conviene revisar el archivo LICENSE y NOTICE antes de un uso comercial.
- Cobertura idiomática limitada a inglés, malayo/manglish, indonesio y chino según el dataset de entrenamiento; no hay lista oficial de idiomas ni evaluación fuera de esos idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks miden parseo estructural y WER, no fidelidad factual de los resúmenes.
- El rendimiento se midió en un Apple M5 Ultra; la verificación en un MacBook de 32 GB físico durante una videollamada activa es un escenario distinto no cubierto por esas cifras.
- El tamaño del repo (17,4 GB) y la RAM residente de 20,72 GB limitan su uso a equipos con al menos 32 GB de memoria unificada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/umarrasydan/meannit-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Meannit: https://meannit.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia: LICENSE (incluido en el repositorio de Hugging Face)
- Aviso de atribución: NOTICE (incluido en el repositorio de Hugging Face)
