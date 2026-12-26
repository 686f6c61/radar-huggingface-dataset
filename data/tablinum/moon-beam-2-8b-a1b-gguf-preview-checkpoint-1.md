# tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1

## Resumen

Moon-Beam 2 (8B-A1B) Checkpoint 1 GGUF es una version cuantizada en formato GGUF de un checkpoint intermedio de investigación del modelo Moon-Beam 2, desarrollado por tablinum. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 7.893.392.800 parametros totales y aproximadamente 1B de parametros activos por token, disenado para generacion de texto y razonamiento. El checkpoint corresponde a una etapa temprana del entrenamiento (2.278 pasos, unos 300M de tokens) con la "loop" ya integrada, antes de la fase de contexto largo, por lo que mantiene una ventana de 131.072 tokens.

El modelo es relevante ahora porque el autor publica este checkpoint para garantizar la reproducibilidad de sus resultados, y muestra mejoras sobre Moon-Beam 1 en 8 de 11 pruebas de razonamiento: GPQA Diamond pasa de 54,17% a 61,99% e IMO-AnswerBench de 18,75% a 31,50%. La version GGUF, cuantizada con MXFP4 y otras variantes, permite ejecutarla en llama.cpp de serie, con el comando indicado en la model card. El modelo esta pensado para investigación y evaluación; el autor recomienda usar la version final para uso real.

El repositorio incluye unicamente ficheros GGUF orientados a llama.cpp, con licencia MIT y soporte exclusivo para ingles segun los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con "loop" (no se detalla mas la arquitectura en la informacion disponible) |
| Parametros totales | 7.893.392.800 (aproximadamente 8B) |
| Parametros activos | Aproximadamente 1B (segun el nombre 8B-A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF con cuantizaciones Q4_K_M y variantes (la model card menciona MXFP4 como tag; no se detalla el listado completo) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Moon-Beam 2 8B-A1B es un modelo MoE de aproximadamente 8B parametros totales y unos 1B activos por token. La model card menciona de forma explicita una "loop" (bucle) integrada en el entrenamiento, aunque no se describe en detalle la arquitectura interna ni la innovacion tecnica asociada en la informacion disponible. El checkpoint corresponde a 2.278 pasos de entrenamiento, aproximadamente 300M de tokens, con la "loop" presente durante todo ese tramo. La fase de contexto largo se realizo despues, de modo que esta version conserva una ventana de 131.072 tokens; la version final alcanza 3,1M de tokens con un "session ledger" para recuperar conversaciones largas.

Los datos de entrenamiento (composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se indica que la inferencia debe usarse con "thinking" activado, temperatura 1.0, top-p 0.95 y top-k 20, y que la decodificacion voraz o temperaturas bajas pueden provocar bucles de repeticion en razonamientos largos. El autor menciona tambien una ejecucion de "dos pasadas" (duplicando capas 12 a 19 con routers propios) que se valido en SGLang contra una referencia en PyTorch.

## Capacidades

- Generacion de texto en ingles.
- Razonamiento matematico y logico, evaluado en GSM8K, MATH-500, AIME, HMMT e IMO-AnswerBench.
- Modo "thinking" (la model card menciona etiquetas think) con presupuesto de salida recomendado de al menos 32K tokens en problemas dificiles.
- Soporte de tool calling / function calling: se menciona en la validacion de la variante de dos pasadas ("chat, math, tool use and 3K-token prompts").
- Capacidad de ejecutarse en llama.cpp de serie mediante llama-server.
- Ventana de 131.072 tokens para contextos largos.
- No se mencionan capacidades de vision, audio ni agentes multi-step mas alla de las descritas.

## Casos de uso

- Investigacion en arquitecturas MoE con "loop": este checkpoint permite reproducir los experimentos del autor y comparar resultados frente a Moon-Beam 1 con los mismos parametros de inferencia.
- Evaluacion comparativa de razonamiento: sirve para validar pipelines de benchmark (AIME, GPQA, IMO-AnswerBench) en un modelo de ~1B parametros activos y ventana de 131K.
- Despliegue local con llama.cpp: la version GGUF Q4_K_M puede ejecutarse con llama-server usando `-c 131072 -ngl 99 -fa on` en hardware consumer, ideal para pruebas de concepto sin infraestructura cloud.
- Aplicaciones de razonamiento con contexto largo: con 131K tokens de ventana y modo thinking, es adecuado para tareas que requieren lectura de documentos extensos y respuesta razonada, aunque limitado a ingles.
- Generacion asistida de codigo y herramientas: el soporte de tool calling y el formato GGUF permiten integrarlo en prototipos que combinan llamadas a funciones con razonamiento en varios pasos.
- Educacion y demostraciones tecnicas: el modelo es util para explicar el funcionamiento de un MoE con parametros activos reducidos y cuantizacion MXFP4/GGUF en entornos de docencia o talleres.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion con SGLang, BF16, thinking on, temperatura 1.0, top-p 0.95, top-k 20, hasta 32K tokens de salida):

| Test | Ling-3.0-tiny | Moon-Beam 1 | Checkpoint 1, una pasada | Checkpoint 1, dos pasadas |
|---|---:|---:|---:|---:|
| GSM8K (n=1.319) | 94,92% | 95,53% | 95,45% | 95,38% |
| GSM8K-Platinum (n=1.209) | 97,77% | 98,10% | 97,77% | 97,77% |
| MATH-500 (n=500) | 84,40% | 86,00% | 87,20% | 87,40% |
| GPQA Diamond (avg@4) | 50,51% | 54,17% | 61,99% | 60,86% |
| AIME 2026 (avg@8) | 51,67% | 60,83% | 65,83% | 64,17% |
| AIME 2025 (avg@8) | 53,33% | 55,00% | 60,00% | 60,00% |
| AIME 2024 (avg@8) | 65,00% | 72,08% | 77,08% | 75,42% |
| HMMT Feb 2026 (avg@8) | 28,03% | 31,82% | 35,23% | 34,09% |
| HMMT Feb 2025 (avg@8) | 42,92% | 52,92% | 42,50% | 43,75% |
| IMO-AnswerBench (n=400) | 15,25% | 18,75% | 31,50% | 32,00% |
| Humanity's Last Exam (text-only, n=2.158, judged) | 4,08% (88) | 5,89% (127) | 7,46% (161) | 6,81% (147) |

Datos adicionales de la model card:

- El checkpoint supera a Moon-Beam 1 en 8 de 11 pruebas de razonamiento.
- Las pruebas de McNemar pareadas entre una y dos pasadas no muestran diferencias significativas (p = 0,39 en Humanity's Last Exam, p = 0,90 en IMO-AnswerBench, p = 1,0 en MATH-500 y GSM8K).
- En GPQA Diamond, el 97,6% de las respuestas del checkpoint terminaron dentro del limite de 32K, frente al 68,3% de Moon-Beam 1 y el 58,3% de Ling-3.0-tiny.
- Una comprobacion anterior con decodificacion voraz mostro peor rendimiento (GSM8K 88,2% a 88,9%, GSM8K-Platinum 91,5% a 92,5%, MATH-500 86,2% a 88,6%), coherente con la recomendacion de no usar greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~8B parametros totales, una cuantizacion Q4_K_M ocupa aproximadamente 5-6 GB de pesos, mas KV cache para 131K tokens, que depende del numero de capas y dimensiones (no detalladas).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPUs de consumo con al menos 8-12 GB de VRAM en cuantizacion Q4_K_M, y para A100/H100 en BF16 si se dispone de la version sin cuantizar (no incluida en este repo).
- Cabe en GPU consumer: si, en principio, con cuantizacion Q4_K_M, aunque la ventana de 131K puede exigir reducir el contexto o usar offloading de KV cache.
- Opciones de despliegue: llama.cpp (llama-server es el entorno documentado por el autor); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que para problemas dificiles se reserven al menos 32K tokens de salida, lo que implica tiempos de generacion considerables.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Moon-Beam 2 8B-A1B Checkpoint 1 GGUF | 7.893.392.800 | ~1B | 131.072 | MIT | Hugging Face (este repo) |
| Moon-Beam 1 | no disponible | no disponible | no disponible | no disponible | Referenciado en la model card |
| Moon-Beam 2 8B-A1B (release final) | ~8B | ~1B | 3,1M (con session ledger) | MIT | Hugging Face, link en la model card |
| Ling-3.0-tiny | no disponible | no disponible | no disponible | no disponible | Usado como referencia en la tabla de benchmarks |

Moon-Beam 1 y Ling-3.0-tiny aparecen como referencias en los benchmarks, pero no se dispone de sus fichas tecnicas en la informacion proporcionada. La release final de Moon-Beam 2 amplia el contexto a 3,1M tokens y anade un session ledger; el checkpoint aqui descrito es anterior a la fase de contexto largo.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion, no una version final; el autor recomienda usar la release final para uso real.
- Solo soporta ingles; no se documenta multilingue.
- La model card advierte de que la decodificacion voraz o temperaturas bajas provocan bucles de repeticion en razonamientos largos; se debe usar temperatura 1.0, top-p 0.95 y top-k 20.
- Requiere modo thinking y al menos 32K tokens de salida para problemas dificiles, lo que incrementa coste y latencia.
- Rendimiento limitado en pruebas de conocimiento avanzado: Humanity's Last Exam apenas alcanza el 7,46%.
- En HMMT Feb 2025 el checkpoint empeora respecto a Moon-Beam 1 (42,50% frente a 52,92%), por lo que las mejoras no son uniformes.
- La licencia MIT permite uso comercial, pero al ser un checkpoint de investigacion conviene verificar la version final antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni riesgos de alucinacion especificos en la documentacion proporcionada.

## Enlaces

- [Hugging Face: tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1)
- [Release final: tablinum/Moon-Beam-2-8B-A1B-GGUF](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF)
- [Primer experimento: tablinum/Moon-Beam-2-8B-A1B-Research](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research)
- [Paper](https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html)
