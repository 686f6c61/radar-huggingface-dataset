# sazid63/gemma-4-e4b-github-voice-lora

## Resumen

Gemma 4 E4B GitHub Voice Customer Support LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario sazid63 sobre el modelo base google/gemma-4-e4b-it. Su propósito es convertir el modelo multimodal de Google en un agente de soporte técnico de voz especializado en GitHub: recibe audio a 16 kHz con la pregunta del cliente, la procesa a través del audio tower y el proyector embed_audio del modelo base, y genera una respuesta breve en inglés lista para ser sintetizada por Kokoro-82M.

El adaptador entrena 41,9 millones de parámetros sobre 41 módulos del audio tower, 1 del proyector de audio y 258 del modelo de lenguaje, con rango r=16 y lora_alpha=32. El modelo base se carga cuantizado en 4 bits NF4 para el language_model, mientras que el audio tower, el proyector y lm_head se mantienen en FP32 para preservar la fidelidad del habla nativa. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Gemma.

La relevancia de esta ficha es acotada: se trata de un adaptador muy específico, con cero descargas y cero likes en el momento de la consulta, orientado a un dominio vertical concreto (soporte de GitHub por voz). No obstante, ilustra un patrón interesante de especialización de un modelo multimodal abierto mediante LoRA sobre las capas de audio, algo poco habitual en el ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer multimodal Gemma 4 (audio tower + proyector embed_audio + language model) |
| Parametros totales | 41,9 M entrenables en el adaptador (modelo base no especificado en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en 4 bits NF4 para language_model; audio_tower, embed_audio y lm_head en FP32; bfloat16 recomendado para inferencia completa |
| Idiomas soportados | no disponible (las respuestas de entrenamiento son en ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-e4b-it, un modelo multimodal que combina un audio tower, un proyector embed_audio y un language model. El entrenamiento congela el modelo base y entrena módulos LoRA en tres componentes: 134 módulos del audio tower, 1 módulo del proyector embed_audio y 258 módulos del language model, con r=16 y lora_alpha=32. El language model se cuantiza en 4 bits NF4 durante el entrenamiento, mientras que el audio tower, el proyector y lm_head permanecen en FP32 para no degradar la representación del habla.

El schedule consta de 320 pasos con mejor checkpoint en el paso 240, learning rate coseno de 8e-5 a 8e-6, y una pérdida de entrenamiento que baja de 4,4676 a 0,019 sin microbatches con OOM. La pérdida de validación en held-out es 0,0341, con cero solapamiento de texto hablado con el conjunto de entrenamiento. En el test held-out se reportan exactitud de tema de 1,0 tanto para entrada de audio como de texto, y una tasa de formateo limpio para TTS de 1,0. No se detalla la composición del dataset ni el número de tokens de entrenamiento.

## Capacidades

- Comprensión de audio de entrada a 16 kHz con preguntas habladas de clientes sobre GitHub.
- Generación de respuestas habladas en inglés, concisas y sin markdown, pensadas para TTS.
- Cobertura de autenticación y acceso: errores 403 con PAT fine-grained frente a classic, scope de .github/workflows, SSH con Permission denied (publickey), SSH sobre puerto 443 vía ssh.github.com, recuperación de 2FA, passkeys y autorización SAML SSO.
- Cobertura de Git y archivos grandes: límite GH001 de 100 MB, git lfs migrate import, cuota de datos de Git LFS, git pull --rebase ante non-fast-forward, secret scanning push protection (GH013) y desajustes de email en el contribution graph.
- Cobertura de GitHub Actions y Packages: secretos en PRs desde forks, GITHUB_TOKEN de solo lectura, límites de gasto de Actions, reglas de workflow_dispatch sobre rama por defecto, OIDC de AWS/GCP con id-token: write, evicción de caché de 10 GB y permisos de paquetes de contenedor en ghcr.io.
- Cobertura de Copilot, facturación, PRs y Pages: refresco de asientos de Copilot Business/Enterprise, certificados SSL CA en VPN corporativa, facturas y prorrateo de asientos, checks Expected atascados, CODEOWNERS, restauración de repositorios a 90 días, recuperación de propiedad de organización y comprobaciones DNS/HTTPS de GitHub Pages.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada más allá del flujo de conversación por voz.
- Capacidades multilingües: no disponible; el entrenamiento y las respuestas descritas son en inglés.
- Integración con Kokoro-82M / kokoro-onnx para salida de voz de baja latencia.

## Casos de uso

- Atención al cliente telefónica sobre GitHub: el modelo recibe la pregunta hablada del cliente a 16 kHz y genera una respuesta corta en inglés lista para TTS, adecuada para un canal de voz de primer nivel que resuelve dudas frecuentes de autenticación y acceso.
- Soporte de incidencias de Git LFS y archivos grandes: un cliente que recibe GH001 o un fallo de push por secreto puede describir el problema por voz y obtener instrucciones directas como git lfs migrate import o la ruta para desbloquear el push.
- Diagnóstico de errores de SSH y 2FA: el agente puede guiar por voz la configuración de SSH sobre el puerto 443, la recuperación de 2FA o la autorización SAML SSO, reduciendo el tiempo de resolución en soporte de cuentas.
- Asistencia en GitHub Actions y Packages: útil en un canal de soporte para desarrolladores que necesitan entender límites de gasto, permisos de GITHUB_TOKEN en PRs desde forks o configuración de OIDC con AWS/GCP.
- Soporte de facturación y asientos de Copilot: el modelo puede explicar prorrateos, facturas y refresco de asientos de Copilot Business/Enterprise en una llamada, con respuestas breves y sin jerga visual.
- Integración en un pipeline de voz a voz: combinado con Kokoro-82M para la salida, encaja en un flujo de asistente telefónico con latencia baja, ya que el adaptador solo añade 41,9 M de parámetros entrenables y el modelo base puede ejecutarse cuantizado en 4 bits.
- Demo o prueba de concepto de especialización multimodal: sirve como ejemplo reproducible de cómo adaptar las capas de audio de un modelo multimodal abierto a un dominio vertical con LoRA, útil para investigadores que quieran replicar el patrón.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Pérdida de entrenamiento (inicio -> fin) | 4,4676 -> 0,019 |
| Pérdida de validación held-out | 0,0341 |
| Exactitud de tema con entrada de audio (held-out test) | 1,0 |
| Exactitud de tema con entrada de texto (held-out test) | 1,0 |
| Tasa de formateo limpio para TTS (held-out test) | 1,0 |
| Pasos de entrenamiento | 320 (mejor checkpoint en 240) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las métricas anteriores son internas del autor y se refieren a la tarea específica de clasificación de tema y formateo, no a calidad general del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador pesa 0,2 GB, pero el modelo base google/gemma-4-e4b-it debe cargarse completo; con language_model en 4 bits NF4 y audio_tower, embed_audio y lm_head en FP32, el consumo es superior al de una cuantización uniforme de 4 bits.
- GPU recomendadas: no disponible en la información proporcionada. La model card menciona GPUs T4 como escenario donde se recomienda mantener audio_tower y embed_audio sin cuantizar en float32.
- Cabe en GPU consumer: no confirmado. El autor referencia T4, una GPU de datacenter de gama baja, pero no detalla requisitos mínimos.
- Opciones de despliegue: transformers con AutoModelForMultimodalLM y PeftModel, más kokoro-onnx para la síntesis de voz de salida. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor describe la salida con Kokoro-82M como de baja latencia, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sazid63/gemma-4-e4b-github-voice-lora | 41,9 M entrenables (adaptador) | no disponible | LoRA multimodal audio-texto para soporte GitHub | gemma | Hugging Face, 0 descargas |
| google/gemma-4-e4b-it | no disponible | no disponible | Modelo base multimodal de Google | gemma | Hugging Face |
| Adaptadores LoRA de audio sobre modelos abiertos | variable | variable | Especialización vertical de capas de audio | variable | variable |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (asistentes de voz especializados en soporte técnico). La comparativa se limita al modelo base y a la categoría genérica de adaptadores LoRA de audio.

## Limitaciones y advertencias

- Modelo muy específico: el adaptador está entrenado exclusivamente para soporte de GitHub por voz en inglés; fuera de ese dominio su comportamiento no está validado y puede degradarse.
- Cero tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni validación independiente.
- Métricas internas: las exactitudes de 1,0 reportadas por el autor corresponden a una tarea acotada de clasificación de tema y formateo, no a una evaluación general de calidad de respuesta.
- Sesgos conocidos: no disponible. No se documenta análisis de sesgos demográficos, lingüísticos ni de otro tipo.
- Riesgo de alucinación: no evaluado en la información proporcionada. Al ser un modelo de lenguaje especializado en procedimientos técnicos, existe riesgo de generar pasos incorrectos en flujos de autenticación, facturación o permisos.
- Limitaciones de idioma: el entrenamiento y las respuestas descritas son en inglés; no hay soporte multilingüe documentado.
- Restricciones de licencia: la licencia es gemma, con las condiciones de uso de Google para la familia Gemma; es necesario revisar los términos de uso comercial antes de desplegar en producción.
- Precisión de audio: el autor advierte que cuantizar audio_tower o embed_audio degrada la fidelidad del habla; en GPUs con poca VRAM como la T4 se recomienda mantenerlos en float32.
- Dependencia de Kokoro-82M: el flujo de voz a voz requiere un segundo modelo TTS externo, lo que añade complejidad y latencia al despliegue.
- Fecha de creación futura: el repositorio figura creado el 2026-12-10, lo que conviene verificar antes de tratarlo como referencia estable.

## Enlaces

- Hugging Face: https://huggingface.co/sazid63/gemma-4-e4b-github-voice-lora
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Kokoro-82M (referencia de TTS mencionada en la model card): no disponible como enlace en la información proporcionada
- kokoro-onnx (referencia de inferencia TTS mencionada en la model card): no disponible como enlace en la información proporcionada
- Paper, blog o repositorio adicional del autor: no disponible en la información proporcionada
