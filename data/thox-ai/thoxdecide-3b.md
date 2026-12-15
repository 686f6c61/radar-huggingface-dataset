# Thox-ai/ThoxDecide-3B

## Resumen

ThoxDecide-3B es un modelo de 3.12B parámetros desarrollado por Thox-ai (THOX.ai) como un fine-tune de LiquidAI/d1-3B, orientado a un doble uso: conversación general y toma de decisiones estructurada (routing, clasificación y triaje) dentro de la capa ThoxMind. Su propuesta diferencial es que el mismo fichero de pesos "charla y decide": responde preguntas tipadas (sí/no, elección entre opciones nombradas o puntuación) sobre un estado en texto o JSON en un único forward pass, devolviendo probabilidad por opción junto con confianza y entropía, con cero tokens generados en las rutas de decisión.

El modelo está pensado para dispositivos edge de THOX (ThoxAir, ThoxMini, ThoxClip y ThoxKey), con despliegue vía Ollama y llama.cpp en cuantización Q8_0 (2.87 GB). La versión publicada se presenta como una línea base documentada, no como un modelo promovido: el autor indica que no supera varias barras de evaluación pre-registradas (score exacto, ECE, entropy-gap, entre otras).

La relevancia actual radica en el patrón de "modelo que enruta y conversa": la confianza y la entropía de la decisión permiten automatizar respuestas de alta certeza y escalar las dudosas a un sistema mayor (Mesh), lo que reduce coste y latencia en despliegues on-device.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida (etiquetas del repo: "hybrid"; base LiquidAI/d1-3B); detalles internos no disponibles |
| Parámetros totales | 3.12B |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32,768 tokens en ThoxMini, ThoxClip y ThoxKey; 8,192 en ThoxAir |
| Tipos de cuantización | Q8_0 (fichero publicado de 2.87 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (etiqueta "other") |
| Formato de pesos | Safetensors y GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B y se presenta con etiquetas de arquitectura híbrida, sin que la información disponible detalle la composición interna (atención, capas recurrentes, etc.). El fine-tune se realizó con LoRA de rango 32: la versión de registro es `d1-3b-lora-r32-v3` (2026-11-02), tras tres intentos de entrenamiento evaluados contra barras pre-registradas. El autor reporta que la v3 supera a la base sin entrenar y al intento 1 (0.797 frente a 0.746 en held-out) y mejora la calibración, pero no alcanza los objetivos de score exacto, ECE, entropy-gap, "smallest-sufficient" y golden-battery.

La innovación técnica principal es el contrato ThoxMind (`POST /v1/thoxmind`, spec v1.1): el modelo responde preguntas nombradas y tipadas sobre un estado en un solo forward pass y devuelve una probabilidad por opción con confianza y entropía, sin generar tokens en las rutas de decisión. Además, el mismo conjunto de pesos atiende chat ordinario, de modo que el modelo que enruta es el que conversa. La visión se habilita mediante `mmproj`. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Toma de decisiones estructurada con preguntas tipadas: sí/no (`noul`), elección entre opciones nombradas (`choice`) y puntuación (`score`), con probabilidad, confianza y entropía por opción.
- Routing y triaje (incluida la batería de seis preguntas de routing), guardrails, clasificación de intención/tema y comprobaciones de extracción según el uso previsto declarado.
- Escalado basado en confianza y entropía: las respuestas de baja confianza o alta entropía se derivan al Mesh en lugar de responder a ciegas.
- Soporte de function calling / tool calling nativo: 91.8% de llamadas nativas y 55.5% de coincidencia exacta en 146 prompts held-out; 100% de no-llamada cuando ninguna herramienta aplica.
- Razonamiento y matemáticas: GSM8K 70.0% y MATH niveles 1-4 54.7%, con respuestas muy cortas (mediana de 48 y 44 tokens respectivamente).
- Capacidad multimodal (visión) mediante `mmproj`.
- Modo de razonamiento (etiquetas think) activado durante la evaluación estándar.
- Despliegue on-device en dispositivos THOX con Ollama.

## Casos de uso

- Enrutado de peticiones en dispositivos edge: el modelo decide, en un único forward pass y sin generar tokens, a qué opción nombrada corresponde una petición entrante, con confianza y entropía para decidir si se automatiza o se escala al Mesh. Encaja en ThoxMini y ThoxClip residentes por su huella de ~3.5 GB de RAM pico con 32K de contexto.
- Triaje y clasificación de intención/tema: con la batería de seis preguntas de routing y las preguntas tipadas `choice`, se puede clasificar el tema de una consulta y derivarla al flujo adecuado, manteniendo la conversación en el mismo modelo.
- Guardrails y validación de salidas: las preguntas `noul` (sí/no) permiten comprobar si una respuesta cumple una política antes de mostrarla, con la confianza como umbral de bloqueo o revisión.
- Asistente conversacional on-device: el mismo fichero atiende chat en inglés en ThoxAir (4 GB de RAM, 8K de contexto, 3,128 MB pico medidos) y en ThoxMini/ThoxClip/ThoxKey (12 GB, 32K, 3,521 MB pico), sin necesidad de un segundo modelo para conversar.
- Agentes con tool calling en pipelines ligeros: con 91.8% de llamadas nativas y 100% de abstención cuando no hay herramienta aplicable, sirve como capa de selección de herramientas en flujos multi-paso donde evitar llamadas espurias es crítico.
- Automatización con escalado selectivo: en atención al cliente o soporte, las consultas con alta confianza se resuelven localmente y las de baja confianza o alta entropía se escalan, reduciendo coste de inferencia en la nube.
- Extracción con verificación: comprobaciones de extracción sobre texto o JSON (por ejemplo, validar que un campo extraído corresponde a una de las opciones permitidas) usando la salida probabilística como control de calidad.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (0.40.17), 150 ítems por conjunto, seed por ítem, modo de razonamiento activado y prompt de sistema plano. La base LiquidAI/d1-3B no pudo evaluarse: su GGUF publicado carga en Ollama como modelo de decisión y devolvió error en las 150 preguntas estándar.

| Test | Base | ThoxDecide-3B |
|---|---|---|
| GSM8K accuracy | no medido | 70.0% |
| MATH L1-4 accuracy | no medido | 54.7% |
| ARC-Challenge accuracy | no medido | 85.3% |
| Tool calls: llamada nativa realizada | no medido | 91.8% |
| Tool calls: coincidencia exacta | no medido | 55.5% |
| No llamada cuando ninguna herramienta aplica | no medido | 100.0% |
| GSM8K mediana de tokens de respuesta | no medido | 48 |
| MATH mediana de tokens de respuesta | no medido | 44 |
| ARC mediana de tokens de respuesta | no medido | 2 |

El autor advierte de que los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50) y medidos en un solo PC, por lo que diferencias pequeñas deben tratarse como empates. La evaluación interna previa del fine-tune reporta 0.797 frente a 0.746 en held-out para la versión v3 respecto al intento 1.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero Q8_0 ocupa 2.87 GB; el pico de RAM medido es de 3,128 MB en ThoxAir (contexto 8,192) y de 3,521 MB en ThoxMini, ThoxClip y ThoxKey (contexto 32,768).
- Cabe en hardware de gama muy baja: Allwinner A733 con 4 GB de RAM (ThoxAir) y con 12 GB (ThoxMini, ThoxClip); en ThoxKey se asume un host PC de 8 GB, ya que la llave RV1103 solo tiene 64 MB.
- GPU recomendadas: no disponible; el despliegue documentado es on-device vía Ollama/llama.cpp, no en GPU de datacenter.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-3b`, probado en Ollama 0.40.17) y llama.cpp (formato GGUF); el repo incluye safetensors y etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxDecide-3B | 3.12B | 8,192 (ThoxAir) / 32,768 | LFM Open License v1.0 | Hugging Face, Ollama | Fine-tune de decisión + chat; GSM8K 70.0%, MATH L1-4 54.7%, ARC-C 85.3% |
| LiquidAI/d1-3B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face | Modelo base; su GGUF publicado no respondió a las 150 preguntas estándar en Ollama |
| Otros modelos de ~3B para routing/clasificación | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparativa con alternativas de la misma categoría (modelos de routing/clasificación de ~3B) no está disponible en la información proporcionada; los únicos datos de comparación son frente al modelo base, que no pudo evaluarse en el mismo protocolo.

## Limitaciones y advertencias

- Estado de línea base: el autor declara explícitamente que la versión de registro es una "documented baseline, not a promoted model"; no supera las barras de score exacto, ECE, entropy-gap, smallest-sufficient ni golden-battery.
- Solo inglés: el modelo no está entrenado ni evaluado para otros idiomas.
- Riesgo de alucinación en chat: aunque las rutas de decisión no generan tokens, el uso conversacional del mismo fichero de pesos sí genera texto y no hay datos publicados sobre tasas de alucinación en ese modo.
- Coincidencia exacta de tool calls limitada al 55.5%: la llamada nativa se realiza en el 91.8% de los casos, pero el contenido exacto de la llamada solo coincide en poco más de la mitad, lo que exige validación en producción.
- Evaluación con muestras pequeñas: ±4 puntos a 150 ítems y ±7 a 50, en un solo PC; los números cercanos deben interpretarse como empates.
- Contexto reducido en ThoxAir (8,192 tokens) frente a 32,768 en el resto de dispositivos.
- Licencia LFM Open License v1.0 con etiqueta "other": es necesario revisar los términos del enlace de licencia antes de uso comercial.
- El modelo base LiquidAI/d1-3B no pudo evaluarse en el mismo protocolo (error en las 150 preguntas), por lo que no hay comparación directa fiable con el base.
- La model card mezcla afirmaciones de una versión anterior ("no re-measured") con las mediciones nuevas; conviene distinguir qué cifras proceden de la evaluación estándar de 2026-12-03 y cuáles son heredadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-3B
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Recursos gráficos de la model card: https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-badges.png , https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-stack.png , https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/devices.png , https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-accuracy.png , https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-tools.png , https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-tokens.png
