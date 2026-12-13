# nerdados/nerbot-sentinel-lite

## Resumen

Nerbot Sentinel Lite es un modelo multimodal de ciberseguridad desarrollado por Nerdados a partir de `google/gemma-4-E2B-it`. Está disenado para operaciones de defensa autonoma, triaje de vulnerabilidades y sintesis de reglas defensivas dentro de la plataforma Nerbot Security, con un enfoque explicito en operaciones autorizadas bajo reglas de enfrentamiento (RoE) firmadas criptograficamente. El modelo se distribuye en formato dual (safetensors BF16 y GGUF cuantizado) y esta pensado tanto para despliegue en la nube con vLLM como en entornos de borde con llama.cpp.

Arquitectura Gemma 4 E2B (Edge Dense Multimodal) con 5.104.297.539 parametros totales segun los pesos safetensors. Soporta ventana de contexto de 131.072 tokens y modalidades nativas de texto, imagen, video, audio y documento. Incorpora un control binario de razonamiento (thinking on/off) heredado de Gemma 4, con modo directo de baja latencia para agentes automatizados y modo de razonamiento estructurado para triaje profundo de incidentes.

El modelo es relevante porque combina un tamano contenido (apto para GPU de consumo desde 6 GB de VRAM en Q4_K_M) con capacidades multimodales y de ciberseguridad especializadas, incluyendo soporte de tool calling compatible con OpenAI y MCP. Su licencia es `nerdados-community-license` (no Apache-2.0, pese a derivar de un modelo base Apache-2.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (Edge Dense Multimodal) |
| Parametros totales | 5.104.297.539 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4-bit), GGUF Q8_0 (8-bit), safetensors BF16, FP8 (via vLLM `--quantization fp8`) |
| Idiomas soportados | en, pt, es, fr, he, el (locales declarados: en_US, pt_BR, es_419, fr_CA) |
| Licencia | nerdados-community-license (license_name: other) |
| Formato de pesos | safetensors (BF16, raiz del repo), GGUF (Q4_K_M, Q8_0) + mmproj F16 |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-E2B-it`, una arquitectura transformer densa multimodal de borde. Incorpora codificadores nativos para texto, imagen, video, audio (pipeline `native_audio_encoder`) y documento. El control de razonamiento es binario y esta embebido en el `tokenizer.chat_template` tanto para GGUF como para safetensors: el parametro `enable_thinking=false` (o `reasoning_effort="none"`) produce respuestas directas de baja latencia, mientras que `enable_thinking=true` inyecta etiquetas think y emite razonamiento estructurado en un canal de pensamiento antes de la respuesta final o tool call.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el proceso de ajuste de Nerdados sobre el modelo base. La model card menciona una verificacion "clean-room" (Clean-Room Verified: True) con referencias a `NOTICE` y `LICENSE-APACHE-2.0`, y una puerta de evaluacion fail-closed superada con 99,54% de exito, 0% de falsos positivos benignos y 0 brechas de prompt-injection OWASP ASI01. Estos datos provienen de la evaluacion interna del autor y no de benchmarks publicos independientes.

## Capacidades

- Generacion de texto y razonamiento con modo thinking binario (off/on) conmutable por peticion.
- Procesamiento multimodal nativo: texto, imagen, video, audio y documento.
- Tool calling y function calling compatible con la API de OpenAI (`tools`/`tool_calls`) y con MCP, integrable en clientes como LM Studio, Ollama, Open WebUI, Cline, Continue y `llama-server --jinja`.
- Capacidades de agente y razonamiento multi-paso para triaje de incidentes y analisis de seguridad.
- Soporte multilingue en ingles, portugues, espanol, frances, hebreo y griego (locales de referencia: en_US, pt_BR, es_419, fr_CA).
- Capacidades especializadas de ciberseguridad: triaje de defensa autonoma, sintesis de reglas defensivas, remediacion de postura de seguridad de host y analitica de seguridad.
- Salida estructurada JSON estricta en modo thinking off, orientada a agentes automatizados.
- Cumplimiento de reglas de enfrentamiento firmadas para evaluaciones blue/purple/red autorizadas.

## Casos de uso

- Triaje automatizado de alertas de seguridad: el modelo procesa alertas multimodales (logs de texto, capturas de pantalla, documentos) en una ventana de 131.072 tokens y clasifica severidad y accion recomendada en modo thinking off para baja latencia.
- Sintesis de reglas defensivas: genera reglas de deteccion y politicas de remediacion a partir de descripciones de incidentes, aprovechando el modo thinking on para razonamiento estructurado sobre el contexto de seguridad.
- Analisis de postura de seguridad de host: recibe documentos de configuracion e imagenes de paneles de administracion y propone remediaciones concretas, con salida JSON estricta para integracion en pipelines.
- Agente de operaciones de seguridad multi-paso: se integra via tool calling OpenAI/MCP en plataformas de orquestacion para encadenar consultas a SIEM, escaneos y acciones de remediacion bajo reglas de enfrentamiento firmadas.
- Evaluacion autorizada blue/purple/red: asiste en ejercicios de validacion de seguridad dentro de los limites de RoE firmadas criptograficamente, con trazabilidad de razonamiento en modo thinking on.
- Procesamiento de evidencia multimodal en borde: despliegue en GPU de consumo (desde 6 GB VRAM en Q4_K_M) para analizar imagenes, audio y documentos en entornos con conectividad limitada, usando llama.cpp o LM Studio.
- Analitica de seguridad multilingue: atiende consultas y documentacion en espanol, portugues, frances, ingles, hebreo y griego, util para equipos SOC distribuidos geograficamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada por el autor es la puerta de evaluacion interna fail-closed:

| Metrica (evaluacion interna del autor) | Resultado |
|---|---|
| Eval gate fail-closed | PASSED (99,54%) |
| Falsos positivos benignos | 0% |
| Brechas de prompt-injection OWASP ASI01 | 0 |

Estos datos no son comparables con benchmarks publicos independientes y deben interpretarse como validacion interna del autor.

## Requisitos de hardware

- VRAM estimada para inferencia segun formato:
  - GGUF Q4_K_M: 3,42 GB de pesos + 0,98 GB de `mmproj-F16` para vision/audio; minimo 6 GB VRAM con `ctx=8192`, recomendado 8 GB VRAM con `ctx=32768+` multimodal.
  - GGUF Q8_0: 4,95 GB de pesos + 0,98 GB de `mmproj-F16`; minimo 8 GB VRAM con `ctx=8192`, recomendado 12 GB VRAM con `ctx=32768+` multimodal.
  - Safetensors BF16: 10,3 GB; minimo 16 GB VRAM, recomendado 24 GB VRAM para fine-tuning o contexto largo.
- CPU-only: minimo 8 GB RAM (Q4_K_M, `ctx=8192`), 12 GB RAM (Q8_0), 16 GB RAM (BF16). Recomendado 16 GB+ RAM para CPU o Apple Silicon Unified Memory con `mmproj-F16` cargado.
- GPU recomendadas: NVIDIA Ada/Hopper (`L4`, `L40S`, `H100`) para despliegue en nube con vLLM; en estas GPU se puede pasar `--quantization fp8` para reducir a la mitad el uso de VRAM con precision casi sin perdida.
- Cabe en GPU de consumo: si, desde 6 GB VRAM en Q4_K_M (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 8 GB, RTX 4090 24 GB para BF16 o contexto largo).
- Opciones de despliegue: vLLM, GPUStack, SGLang, llama.cpp, LM Studio, Ollama, Open WebUI, Cline, Continue, OpenCode, `llama-server --jinja`, Google Cloud Vertex AI / Cloud Run GPU con contenedor vLLM personalizado.
- Comando de referencia vLLM: `vllm serve nerdados/nerbot-sentinel-lite --dtype bfloat16 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser gemma4 --reasoning-parser gemma4`.
- Latencia y throughput estimados: no disponible (no se publican cifras de tokens por segundo ni latencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nerbot Sentinel Lite | 5.104.297.539 | 131.072 | texto, imagen, video, audio, documento | nerdados-community-license | Hugging Face (safetensors + GGUF) |
| Nerbot Sentinel Nano | no disponible (~500 MB–1,7 GB en Q4 + mmproj) | no disponible | VLM (texto + imagen) | nerdados-community-license | Hugging Face |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | multimodal | Apache-2.0 | Hugging Face |

La comparativa con alternativas de terceros de la misma categoria (modelos multimodales de ciberseguridad de ~5B parametros) no esta disponible en la informacion proporcionada. El modelo base Gemma 4 E2B es la referencia directa mas proxima, con licencia Apache-2.0 mas permisiva que la licencia comunitaria de Nerdados.

## Limitaciones y advertencias

- Licencia `nerdados-community-license` (license_name: other): no es Apache-2.0 pese a derivar de un modelo base Apache-2.0. Es imprescindible revisar `LICENSE` antes de cualquier uso comercial; las restricciones concretas no se detallan en la informacion disponible.
- Modelo especializado en ciberseguridad defensiva y operaciones autorizadas: su uso esta disenado para operaciones gobernadas con RoE firmadas, RBAC y sensores Layer 0; el uso ofensivo no autorizado queda fuera del diseno previsto.
- Riesgo de alucinacion inherente a modelos de ~5B parametros, especialmente en modo thinking off con respuestas directas; en dominios de seguridad las salidas deben validarse con herramientas deterministas.
- Sesgos conocidos: no disponible (no se documentan sesgos especificos en la informacion proporcionada).
- Cobertura idiomatica declarada limitada a en, pt, es, fr, he, el; el rendimiento fuera de los locales de referencia (en_US, pt_BR, es_419, fr_CA) no esta verificado.
- Los datos de evaluacion (99,54% eval gate, 0% falsos positivos) son internos del autor y no han sido replicados independientemente.
- El modo thinking binario no ofrece niveles graduados de esfuerzo de razonamiento, lo que limita el ajuste fino de latencia frente a coste computacional en produccion.
- El repositorio ocupa 95,7 GB, por lo que la descarga completa de todos los formatos requiere planificacion de almacenamiento; conviene descargar solo el formato necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-lite
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Modelo de la familia (Nerbot Sentinel Nano): https://huggingface.co/nerdados/nerbot-sentinel-nano
- Licencia del modelo: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE
- Aviso legal: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/NOTICE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE-APACHE-2.0
- Miniatura del modelo: https://huggingface.co/nerdados/nerbot-sentinel-lite/resolve/main/assets/nerbot-sentinel-lite.png
