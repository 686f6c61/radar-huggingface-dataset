# qmint-ai/Agnes-3.1-Flash-GGUF

## Resumen

Agnes-3.1-Flash-GGUF es la coleccion de cuantizaciones GGUF producida por qmint-ai a partir del modelo base Agnes-AI/Agnes-3.1-Flash, un modelo de lenguaje de arquitectura MoE (mezcla de expertos) disenado para generacion de texto conversacional y con soporte multimodal de vision. El modelo completo maneja 42.000 millones de parametros totales con aproximadamente 4.400 millones activos por token (42B-A4.4B) mas 20.000 millones de parametros adicionales en embeddings por capa (PLE, per-layer embeddings), lo que da un total de 63.175.741.952 parametros en el checkpoint BF16 original de 118,51 GiB.

Esta version cuantizada pone el modelo al alcance de hardware de consumo y semiprofesional, ofreciendo cinco niveles no dominados que van desde 17,70 GiB (apto para Mac de 24 GB) hasta 32,80 GiB (4 bits casi sin perdida). Segun el autor, el nivel insignia QM-IQ4_XS-4bitPLE presenta un KLD de 0,0367 en WikiText-2 frente a la referencia Q8_0, sin regresiones estadisticamente significativas (p < 0,05) en los conjuntos de evaluacion. Requiere la rama upstream de llama.cpp con la arquitectura `qwen4exp` incorporada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con embeddings por capa (PLE), arquitectura `qwen4exp` en llama.cpp |
| Parametros totales | 63.175.741.952 (42B activos + 20B PLE segun el autor) |
| Parametros activos | ~4.400 millones (A4.4B) |
| Longitud de contexto | No disponible en la model card; ejemplos de despliegue usan ventanas de 8.192 y 32.768 tokens |
| Tipos de cuantizacion | GGUF: QM-IQ4_XS-4bitPLE, QM-IQ4_XS-2bitPLE, QM-IQ4_XS-1bitPLE, QM-IQ3_S-1bitPLE, QM-IQ2_M-1bitPLE; proyector de vision mmproj-BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos partes por nivel: tronco 00001-of-00002 + shard PLE 00002-of-00002) |

## Arquitectura y entrenamiento

Agnes-3.1-Flash sigue una arquitectura MoE con 42.000 millones de parametros totales y unos 4.400 millones activos por token, combinada con 20.000 millones de parametros en embeddings por capa (PLE), una tecnica que expande la capacidad de representacion de tokens con un coste computacional marginal al ejecutarse en CPU o en un shard independiente. La model card indica que la arquitectura se denomina `qwen4exp` dentro de llama.cpp y que el modelo base tiene capacidad multimodal de vision mediante un proyector separado (mmproj).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion la realiza qmint-ai sobre el checkpoint BF16 de 118,51 GiB, generando cinco niveles optimizados con un mapeo de precision distinta entre el tronco principal y el shard PLE (el tronco se mantiene en IQ4_XS o IQ3_S/IQ2_M segun el nivel, mientras el PLE se comprime a 4, 2 o 1 bit por parametro). El proyector de vision se distribuye aparte en BF16 (0,84 GiB).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas: el nivel 4-bit insignia reporta un 94,4% en MATH-500.
- Generacion de codigo: 89,6% en HumanEval+ con el mismo nivel.
- Tool calling y function calling: 100,0% en ToolCall-100 segun el autor.
- Modo de razonamiento explicito (etiquetas think): la plantilla de chat del modelo original usa por defecto `reasoning_effort="xhigh"` y permite un modo rapido sin razonamiento.
- Capacidades multimodales de vision mediante el proyector mmproj-BF16 (0,84 GiB) con el flag `--mmproj`.
- Multilingue limitado a ingles y chino (en, zh).
- Compatible con endpoints (tag `endpoints_compatible`) y con el servidor OpenAI-compatible de llama.cpp.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de 24-32 GB: el nivel QM-IQ3_S-1bitPLE (20,04 GiB) cabe integro en una GPU de 24 GB con `-ngl 99`, permitiendo desplegar un modelo de 42B activos a 4.4B con privacidad total de datos.
- Generacion de codigo asistida con tool calling: el 89,6% en HumanEval+ y el 100,0% en ToolCall-100 lo hacen adecuado para integraciones con funciones externas en editores y pipelines de CI/CD donde el modelo invoca herramientas del entorno.
- Razonamiento matematico y resolucion de problemas paso a paso: el modo de razonamiento (etiquetas think, `reasoning_effort="xhigh"`) y el 94,4% en MATH-500 permiten usarlo como tutor o verificador de soluciones en entornos educativos.
- Atencion al cliente automatizada en ingles o chino: los cinco niveles cuantizados permiten desplegarlo en servidores modestos con llama-server expuesto como API compatible con OpenAI.
- Analisis de documentos e imagenes en local: con el proyector de vision mmproj-BF16 se puede procesar capturas, diagramas y documentos escaneados sin enviar datos a terceros.
- Inferencia en portatiles Apple Silicon: el nivel QM-IQ2_M-1bitPLE (17,70 GiB) se verifico en un Mac con M5 Pro de 24 GB a 50,7 t/s en decodificacion, lo que hace viable un asistente local sobre macOS.
- Evaluacion e investigacion de cuantizacion: los cinco niveles con KLD medidos frente a Q8_0 y BF16 sirven como referencia reproducible para estudiar el impacto de la compresion cuando parte de los pesos (PLE) se descarga a CPU.

## Benchmarks y rendimiento

Resultados reportados por el autor para el nivel QM-IQ4_XS-4bitPLE (32,80 GiB), comparado con la referencia Q8_0:

| Metrica | QM-IQ4_XS-4bitPLE | Referencia Q8_0 |
|---|---|---|
| KLD WikiText-2 | 0,0367 | no disponible |
| KLD Code | 0,0272 | no disponible |
| KLD Math | 0,0445 | no disponible |
| MATH-500 | 94,4% | no disponible |
| HumanEval+ | 89,6% | no disponible |
| ToolCall-100 | 100,0% | no disponible |
| MMLU-Pro-500 | 56,8% | no disponible |
| Regresiones significativas (p < 0,05) | 0 | -- |

Rendimiento de inferencia medido con llama.cpp:

| Hardware y nivel | Modo | Decodificacion | Prefill |
|---|---|---|---|
| RTX 5090 CUDA, QM-IQ4_XS-1bitPLE (24,75 GiB) | All-GPU (`-ngl 99`) | 203,6 t/s | 8.614,0 t/s |
| Apple M5 Pro 24 GB Metal, QM-IQ2_M-1bitPLE (17,70 GiB) | CPU-PLE, 16,99 GiB de RAM fijada | 50,7 t/s (tg128) | 842,7 t/s (pp512) |

## Requisitos de hardware

- VRAM/RAM necesaria segun nivel: 17,70 GiB (QM-IQ2_M-1bitPLE), 20,04 GiB (QM-IQ3_S-1bitPLE), 24,75 GiB (QM-IQ4_XS-1bitPLE), 27,43 GiB (QM-IQ4_XS-2bitPLE) y 32,80 GiB (QM-IQ4_XS-4bitPLE); mas 0,84 GiB para el proyector de vision.
- GPU recomendadas: RTX 5090 (32 GB) para el nivel all-GPU de 24,75 GiB; GPUs de 24 GB (p. ej. RTX 4090 o equivalentes) para el nivel QM-IQ3_S-1bitPLE; configuraciones de 32 GB con el shard PLE descargado a CPU (`-ot per_layer_token_embd=CPU`) para los niveles de 27,43 y 32,80 GiB.
- Compatibilidad con GPU de consumo: si, en GPUs de 24 GB como minimo para el nivel IQ3_S; los niveles mayores requieren 32 GB o descarga parcial a CPU.
- Apple Silicon: cabe en Macs de 24 GB (nivel IQ2_M, 50,7 t/s en M5 Pro) y se recomiendan 36-64 GB para los niveles superiores.
- Opciones de despliegue: llama.cpp (llama-server o llama-cli) sobre la rama upstream con PR #27742 o posterior, verificada en el commit 1d113fe. No se mencionan otras opciones como vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: maximos reportados de 203,6 t/s de decodificacion y 8.614,0 t/s de prefill en RTX 5090 CUDA; 50,7 t/s de decodificacion y 842,7 t/s de prefill en M5 Pro.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria (MoE de ~42B con vision y cuantizaciones GGUF), por lo que la comparativa con alternativas concretas no esta disponible. Como referencia interna, la model card unicamente compara los propios niveles cuantizados entre si y frente a las referencias Q8_0 y BF16 del mismo modelo.

## Limitaciones y advertencias

- Idiomas: la model card solo declara soporte de ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado y puede ser inferior.
- Requisito de version: solo funciona con llama.cpp en la rama upstream PR #27742 o posterior (arquitectura `qwen4exp`); versiones anteriores no cargaran el modelo.
- Modo de razonamiento por defecto: la plantilla de chat del modelo original usa `reasoning_effort="xhigh"`, lo que puede agotar `max_tokens` bajos antes de producir una respuesta final; conviene ajustar el modo o el limite de tokens en produccion.
- Los niveles mas agresivos (IQ2_M, IQ3_S) tienen mayor riesgo de degradacion de calidad; el autor solo certifica ausencia de regresiones significativas para los niveles de 4 bits.
- Ubicacion del shard PLE: descargarlo a CPU alivia la VRAM pero penaliza la latencia; los niveles de 32 y 27 GiB lo requieren en GPUs de 32 GB.
- El modelo base y los cuantizados presentan los sesgos habituales de los modelos entrenados en ingles y chino; no se han publicado analisis de sesgo especificos en la informacion disponible.
- Riesgo de alucinacion estandar en modelos de lenguaje; no se han publicado tasas de alucinacion en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Agnes-AI/Agnes-3.1-Flash, ya que la cuantizacion es un derivado.
- Repositorio recien publicado (0 descargas y 0 likes en el momento de consulta): no hay evidencia de la comunidad sobre estabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/qmint-ai/Agnes-3.1-Flash-GGUF
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/27742
- Sitio del autor: https://qmint.ai
- Licencia: https://huggingface.co/qmint-ai/Agnes-3.1-Flash-GGUF/blob/main/LICENSE
