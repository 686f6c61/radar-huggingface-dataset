# nerdados/nerbot-sentinel-nano

## Resumen

Nerbot Sentinel Nano es un modelo de vision-lenguaje (VLM) multimodal desarrollado por Nerdados, derivado de `ibm-granite/granite-vision-4.1-4b` (Apache-2.0) y orientado a ciberseguridad defensiva, triaje de vulnerabilidades y operaciones de seguridad gobernadas dentro de la plataforma Nerbot Security. La version documentada es `1.4-2026.12` (tag `v1.4-2026.12`), con alias estable `nerbot-sentinel-nano-1`.

El modelo esta disenado para despliegue en entornos edge y moviles con requisitos muy bajos: segun la model card, la cuantizacion GGUF `Q4_K_M` ocupa aproximadamente 1,96 GB (mas 1,08 GB del proyector multimodal `mmproj-F16`) y funciona con 4 GB de VRAM en GPU o 6 GB de RAM en CPU. Su ventana de contexto es de 16384 tokens y soporta de forma nativa las modalidades texto, imagen y documento, con una pipeline de audio externa (`nerbot_transcribe_media`).

Su relevancia actual radica en combinar un modelo base abierto de IBM con un ajuste especializado en seguridad, tool calling nativo (OpenAI/MCP) y un diseno de inferencia de baja latencia que evita el coste de tokens de cadena de pensamiento, lo que lo hace apto para despliegues en dispositivos con recursos limitados y para operaciones de seguridad automatizadas con controles deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IBM Granite Vision 4.1 4B (transformer multimodal con DeepStack Vision y tool calling nativo) |
| Parametros totales | 4B (segun el modelo base `granite-vision-4.1-4b`; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | GGUF `Q4_K_M` (4-bit), GGUF `Q8_0` (8-bit), Safetensors `BF16`, opcion `fp8` en vLLM sobre GPU Ada/Hopper |
| Idiomas soportados | en, pt, es, fr, he, el (locales documentados: en_US, pt_BR, es_419, fr_CA) |
| Licencia | nerdados-community-license ("other") |
| Formato de pesos | safetensors (BF16 en raiz del repo) y GGUF (en carpeta `gguf/`, con `mmproj-F16` para vision) |

## Arquitectura y entrenamiento

El modelo se construye sobre `ibm-granite/granite-vision-4.1-4b`, un transformer multimodal de 4B parametros con vision DeepStack y soporte nativo de tool calling. La model card indica que el ajuste se ha realizado para operaciones de seguridad defensiva, sintesis de reglas defensivas, remediacion de postura de seguridad en hosts, analitica de seguridad y evaluaciones autorizadas blue/purple/red bajo Rules of Engagement (RoE) firmadas.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un "Fail-Closed Eval Gate" con resultado `PASSED` (99,61%, 0% de falsos positivos benignos, 0 brechas de prompt-injection OWASP ASI01) y una verificacion "Clean-Room Verified: True", pero no se especifica la metodologia de evaluacion ni el conjunto de datos empleado. El modo de inferencia se describe como generacion directa de JSON y tool-calls de baja latencia, sin sobrecoste de tokens de razonamiento.

## Capacidades

- Generacion de texto multimodal: procesa texto, imagen y documento de forma nativa.
- Razonamiento y analisis de seguridad: triaje de vulnerabilidades, sintesis de reglas defensivas y remediacion de postura.
- Tool calling / function calling nativo con plantilla Jinja compatible con OpenAI y MCP (`supports_tools: true`, `supports_typed_content: true`).
- Soporte de agentes y razonamiento multi-paso mediante tool calls encadenados.
- Capacidades multilingues en en, pt, es, fr, he y el.
- Modo de inferencia directa en JSON sin cadena de pensamiento, orientado a baja latencia.
- Pipeline de audio externa (`nerbot_transcribe_media`) para transcripcion de medios.
- Integracion con el ecosistema Nerbot Security (sensores deterministas Layer 0, Model Armor, RBAC y RoE firmadas criptograficamente).

## Casos de uso

- Triaje automatizado de vulnerabilidades: el modelo analiza informes, capturas y documentos de seguridad para clasificar y priorizar hallazgos, aprovechando su capacidad multimodal y su ventana de 16384 tokens para incluir contexto extenso de cada caso.
- Sintesis de reglas defensivas: genera reglas de deteccion y politicas de seguridad a partir de descripciones textuales o imagenes de configuracion, con salida JSON estructurada apta para ingesta automatica en SIEM o sistemas de defensa.
- Remedicion de postura de seguridad en hosts: interpreta capturas de pantalla y ficheros de configuracion para proponer cambios concretos, ejecutables mediante tool calling en pipelines de automatizacion.
- Asistente de operaciones blue/purple/red autorizadas: actua como cerebro de capa 1 en ejercicios de evaluacion con RoE firmadas, generando pasos y llamadas a herramientas bajo controles RBAC.
- Analitica de seguridad en el edge: despliegue en Raspberry Pi 5, Android o iOS con cuantizacion `Q4_K_M` (6-8 GB de RAM) para analisis local de alertas sin enviar datos a la nube.
- Integracion en pipelines CI/CD de seguridad: mediante tool calling OpenAI/MCP puede invocarse desde Cline, Continue, OpenCode o llama-server para revisiones automatizadas de configuraciones y artefactos.
- Atencion y soporte tecnico de seguridad: conversaciones multi-turno con contexto de 16384 tokens para guiar a analistas en la interpretacion de alertas y procedimientos.

## Benchmarks y rendimiento

La model card reporta un "Fail-Closed Eval Gate" con los siguientes resultados agregados:

| Metrica | Resultado |
|---|---|
| Eval Gate global | PASSED (99,61%) |
| Falsos positivos benignos | 0% |
| Brechas de prompt-injection OWASP ASI01 | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la model card):
  - GGUF `Q4_K_M`: 4 GB VRAM minimo (`ctx=4096`), 6 GB recomendado (`ctx=8192` multimodal).
  - GGUF `Q8_0`: 6 GB VRAM minimo (`ctx=4096`), 8 GB recomendado (`ctx=8192` multimodal).
  - Safetensors `BF16`: 10 GB VRAM minimo, 16 GB recomendado para fine-tuning.
- CPU-only: 6 GB RAM en modo texto (`ctx=4096`) y 8 GB RAM con vision; apto para Android, iOS y Raspberry Pi 5.
- GPU recomendadas: en la model card se mencionan L4, L40S y H100 para vLLM con `--quantization fp8`; no se detallan modelos consumer concretos, aunque 4-6 GB de VRAM permite GPUs consumer de gama media.
- Opciones de despliegue: `llama.cpp` / `llama-server --jinja`, LM Studio, Ollama, Open WebUI, Cline, Continue, OpenCode, vLLM, GPUStack, SGLang y Google Cloud Vertex AI / Cloud Run GPU con contenedor `vllm/vllm-openai`.
- Latencia y throughput: no disponibles; la model card solo indica "low-latency direct JSON & tool-call generation" sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nerbot Sentinel Nano | 4B | 16384 | texto, imagen, documento | nerdados-community-license | Publico (HF) |
| IBM Granite Vision 4.1 4B | 4B | no disponible | texto, imagen | Apache-2.0 | Publico (HF) |
| Nerbot Sentinel Lite | no disponible | no disponible | no disponible | nerdados-community-license | Publico (HF) |
| Nerbot Sentinel Pro | 26B-A4B (MoE) | no disponible | no disponible | nerdados-proprietary | Privado |

La comparativa con modelos de terceros de tamano similar (por ejemplo, VLMs de 3-4B de otros fabricantes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `nerdados-community-license` (no Apache-2.0 pese a derivar de un modelo Apache-2.0): es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El modelo esta disenado para operaciones defensivas y evaluaciones autorizadas bajo RoE firmadas; la model card no aclara restricciones explicitas sobre usos ofensivos, pero el encuadre de gobernanza sugiere que deben respetarse.
- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion en tareas abiertas.
- Sesgos conocidos: no disponibles.
- Limitaciones de idioma: aunque la metadata lista he y el, los locales documentados en la model card son solo en_US, pt_BR, es_419 y fr_CA; el rendimiento en hebreo y griego no esta verificado.
- Ventana de contexto de 16384 tokens: insuficiente para analisis de documentos muy extensos o conversaciones de mas de 16k tokens.
- El recuento de parametros del repo no esta verificado; el tamano de 4B se infiere del modelo base.
- El tamano del repo (64,5 GB) incluye multiples formatos y no refleja el peso de una unica cuantizacion.
- En clientes que dependen de metadatos estaticos de arquitectura para detectar tool calling (por ejemplo, LM Studio), es necesario activar manualmente `trainedForToolUse: true`.

## Enlaces

- Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-nano
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Miniatura: https://huggingface.co/nerdados/nerbot-sentinel-nano/resolve/main/assets/nerbot-sentinel-nano.png
