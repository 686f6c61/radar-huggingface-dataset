# nerdados/nerbot-sentinel-lite

## Resumen

Nerbot Sentinel Lite es un modelo multimodal de ciberseguridad defensiva desarrollado por Nerdados (Brasil) a partir de `google/gemma-4-E2B-it`. Está diseñado para triaje autónomo de defensa, síntesis de reglas defensivas, remediación de postura de seguridad en hosts y análisis de seguridad, así como para evaluaciones autorizadas blue/purple/red bajo reglas de enfrentamiento (RoE) firmadas criptográficamente. Se distribuye como modelo de comunidad pública y edge, con énfasis en despliegue local en GPU de consumo y estaciones de trabajo de seguridad.

El modelo parte de la arquitectura Gemma 4 E2B (Edge Dense Multimodal) e incorpora modalidades nativas de texto, imagen, vídeo, audio y documento, con una ventana de contexto de 131.072 tokens. Incluye un control binario de razonamiento (thinking off/on) heredado de Gemma 4, con etiquetas think inyectadas por la plantilla de chat. Su relevancia actual radica en la combinación de contexto largo, multimodalidad y un diseño de gobernanza de seguridad (sensores deterministas, RBAC, auditoría de cadena de custodia) orientado a operaciones defensivas.

La licencia `nerdados-community-license` restringe el uso comercial: permite uso dentro de la plataforma Nerbot Security, investigación no comercial y evaluaciones autorizadas, pero prohíbe reventa, hosting comercial como API/SaaS y cualquier actividad ofensiva no autorizada. El repositorio ocupa 19,6 GB e incluye pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 E2B (Edge Dense Multimodal) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0, Safetensors BF16 |
| Idiomas soportados | en, pt, es, fr, he, el |
| Licencia | nerdados-community-license (other) |
| Formato de pesos | safetensors, GGUF |
| Modalidades | texto, imagen, vídeo, audio, documento |
| Modelo base | google/gemma-4-E2B-it |
| Thinking | binario off/on (por defecto off) |
| Tamano del repo | 19,6 GB |

## Arquitectura y entrenamiento

Nerbot Sentinel Lite se construye sobre Gemma 4 E2B, una arquitectura transformer densa multimodal de borde con codificador de audio nativo (`native_audio_encoder`). El modelo hereda la ventana de contexto de 131.072 tokens del modelo base y el control binario de razonamiento integrado en `tokenizer.chat_template`, tanto en GGUF como en safetensors. Cuando el thinking está activado, se inyecta la etiqueta think y el modelo emite razonamiento estructurado dentro de un canal de pensamiento antes de la respuesta final o de la llamada a herramienta.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset de ajuste fino ni si se emplearon técnicas de RLHF o DPO. La model card menciona un ajuste fino con atribución clean-room sobre Gemma 4 (Apache-2.0), pero no publica hiperparámetros ni detalles del corpus. El modelo se presenta como parte de un diseño de seguridad gobernado con sensores deterministas de capa 0, Model Armor, RBAC y RoE firmadas; estas capas son parte de la plataforma, no del modelo en sí.

## Capacidades

- Generación de texto y razonamiento con control binario de thinking (off/on).
- Procesamiento multimodal nativo: imagen, vídeo, audio y documento.
- Triaje autónomo de defensa y síntesis de reglas defensivas.
- Remediación de postura de seguridad en hosts y análisis de seguridad.
- Evaluaciones blue/purple/red autorizadas bajo RoE firmadas.
- Soporte de tool calling y ejecución estricta de JSON (especialmente con thinking off).
- Razonamiento multi-paso para triaje profundo de incidentes (con thinking on).
- Capacidades multilingües en en, pt, es, fr, he, el (locales en_US, pt_BR, es_419, fr_CA, he_IL, el_GR).
- Modo de razonamiento estructurado en canal de pensamiento.

## Casos de uso

- Triaje de alertas de seguridad: el modelo clasifica y prioriza alertas con contexto largo (hasta 131.072 tokens), lo que permite incluir logs, trazas y evidencias de un incidente completo en una sola pasada.
- Síntesis de reglas defensivas: genera reglas de detección y políticas de remediación a partir de descripciones de incidentes o de postura de host, con salida JSON estricta cuando el thinking está desactivado.
- Análisis de documentos y capturas en investigaciones: al ser multimodal, puede procesar capturas de pantalla, PDFs y documentos junto con texto para enriquecer el triaje.
- Análisis de audio en operaciones de seguridad: el codificador de audio nativo permite transcribir y analizar comunicaciones o grabaciones relevantes en un flujo de investigación autorizado.
- Asistente de postura de seguridad en endpoints: despliegue local en GPU de consumo (6-8 GB VRAM en Q4_K_M) para recomendar y verificar remediaciones en hosts.
- Evaluaciones de seguridad autorizadas: ejecución de pruebas blue/purple/red dentro de la plataforma Nerbot Security con RBAC y auditoría de cadena de custodia, bajo RoE firmadas.
- Investigación académica en ciberseguridad: uso no comercial para evaluación de modelos defensivos y estudio de gobernanza de agentes de seguridad.

## Benchmarks y rendimiento

La model card reporta una puerta de evaluación fail-closed con resultado `PASSED` al 98,60 %, con 0 % de falsos positivos benignos y 0 brechas de inyección de prompt OWASP ASI01. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Resultado |
|---|---|
| Fail-Closed Eval Gate | PASSED (98,60 %) |
| Falsos positivos benignos | 0 % |
| Brechas OWASP ASI01 (prompt injection) | 0 |

## Requisitos de hardware

- GGUF Q4_K_M (4 bits): 3,42 GB de pesos + 0,98 GB de `mmproj-F16` para visión/audio; mínimo 6 GB VRAM (ctx=8192), recomendado 8 GB VRAM (ctx=32768+ multimodal); CPU-only mínimo 8 GB RAM.
- GGUF Q8_0 (8 bits): 4,95 GB de pesos + 0,98 GB de `mmproj-F16`; mínimo 8 GB VRAM (ctx=8192), recomendado 12 GB VRAM (ctx=32768+ multimodal); CPU-only mínimo 12 GB RAM.
- Safetensors BF16: 10,3 GB; mínimo 16 GB VRAM, recomendado 24 GB VRAM para fine-tuning o contexto largo; CPU-only mínimo 16 GB RAM.
- Cabe en GPU de consumo: sí, desde 6 GB VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y otros motores compatibles con GGUF; safetensors para vLLM/TGI si el soporte de la arquitectura Gemma 4 E2B está disponible (no confirmado en la información).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nerbot Sentinel Lite | 4,63 B | 131.072 | texto, imagen, vídeo, audio, documento | nerdados-community-license | Hugging Face (público) |
| google/gemma-4-E2B-it | no disponible | no disponible | multimodal (según modelo base) | Apache-2.0 | Hugging Face (público) |
| Nerbot Sentinel (flagship) | no disponible | no disponible | no disponible | nerdados-proprietary | Privado (Nerdados Cloud/Enterprise) |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: prohíbe reventa comercial, hosting como API/SaaS, integración en productos de seguridad comerciales competidores y destilación competitiva.
- Prohibido el uso ofensivo no autorizado: cualquier actividad ofensiva requiere RoE escrita y explícita.
- El modelo está diseñado para operar detrás de capas de gobernanza (sensores deterministas, Model Armor, RBAC, auditoría); no debe usarse de forma autónoma y no gobernada.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en dominios de seguridad donde una salida incorrecta puede tener consecuencias operativas.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: aunque soporta seis idiomas, los locales declarados son específicos (en_US, pt_BR, es_419, fr_CA, he_IL, el_GR); el rendimiento en variantes no listadas no está garantizado.
- Contexto largo: aunque la ventana es de 131.072 tokens, el rendimiento efectivo en contextos muy largos no está documentado.
- Datos de entrenamiento y benchmarks estándar no publicados, lo que dificulta la comparación objetiva con alternativas.
- Repositorio de 19,6 GB: requiere espacio en disco considerable para todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/nerdados/nerbot-sentinel-lite
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE
- Atribución Apache-2.0: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/LICENSE-APACHE-2.0
- NOTICE: https://huggingface.co/nerdados/nerbot-sentinel-lite/blob/main/NOTICE
