# Thox-ai/ThoxDecide-3B

## Resumen

ThoxDecide-3B es un ajuste fino de THOX sobre el modelo base LiquidAI/d1-3B (3,12B parámetros) orientado a dos tareas simultáneas: conversación en lenguaje natural y toma de decisiones estructuradas (routing/clasificación). Resuelve el problema de tener que desplegar por separado un modelo de chat y otro de enrutado: un único fichero de pesos responde preguntas tipadas sobre un estado (texto o JSON) en un solo paso de inferencia, devolviendo una probabilidad por opción junto con confianza y entropía, sin generar tokens en las rutas de decisión.

Es relevante ahora porque está diseñado explícitamente para dispositivos de borde con recursos muy limitados: la variante Q8_0 ocupa 2,87 GB y se ha medido en placas Allwinner A733 con 4 GB o 12 GB de RAM (dispositivos ThoxAir, ThoxMini, ThoxClip, ThoxKey), con ventanas de contexto de 8.192 a 32.768 tokens y picos de RAM medidos entre 3.128 MB y 3.521 MB. Se distribuye en GGUF para llama.cpp y Ollama, lo que permite ejecutarlo en hardware consumer y embebido.

La arquitectura es híbrida (etiqueta `hybrid` y herencia de la familia LFM 2.5), con soporte de visión mediante fichero `mmproj`. La licencia es la LFM Open License v1.0 del modelo base, con restricciones que deben revisarse antes de uso comercial. En la evaluación estándar de THOX obtiene 70,0% en GSM8K, 54,7% en MATH niveles 1–4, 85,3% en ARC-Challenge y un 91,8% de llamadas nativas a herramientas correctas sobre 146 prompts retenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida (etiqueta `hybrid`, familia LFM 2.5; base LiquidAI/d1-3B) |
| Parametros totales | 3,12B |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (ThoxAir) / 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantizacion | Q8_0 (GGUF, 2,87 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm-open-license-1.0`, en el campo `license` figura como `other`) |
| Formato de pesos | safetensors y GGUF (llama.cpp, Ollama); `mmproj` para visión |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B, un transformer híbrido de 3,12B parámetros de la familia LFM 2.5. Sobre esa base, THOX realizó tres intentos de entrenamiento; el tercero (`d1-3b-lora-r32-v3`, fechado el 2026-11-02) es la versión de referencia. Corresponde a un ajuste LoRA con rango 32, según la nomenclatura del identificador del intento. El modelo se entrena para doble uso: chat convencional y decisión estructurada bajo un contrato propio (`POST /v1/thoxmind`, especificación v1.1) que define tres tipos de pregunta: sí/no (`noul`), elección entre opciones nombradas (`choice`) y puntuación (`score`).

Las decisiones se resuelven en un único forward pass y devuelven una probabilidad por opción, junto con confianza y entropía; en las rutas de decisión no se generan tokens. Esta señal de confianza y entropía es la que decide la automatización del enrutado, escalando las respuestas de baja confianza o alta entropía. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO. El modelo soporta visión a través de un fichero `mmproj` adicional.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento activado (etiquetas think en la plantilla).
- Decisión estructurada en un solo paso: preguntas booleanas (`noul`), selección entre opciones (`choice`) y valoración (`score`), con probabilidad por opción, confianza y entropía.
- Enrutado y clasificación de peticiones para capas de orquestación (capa ThoxMind).
- Llamada a funciones (tool calling) en formato nativo: 91,8% de llamadas nativas realizadas y 55,5% de coincidencia exacta sobre 146 prompts retenidos.
- Capacidad de abstención: 100,0% de no-llamada en 100 preguntas donde ninguna herramienta ofrecida aplica.
- Razonamiento y matemáticas: 70,0% en GSM8K y 54,7% en MATH niveles 1–4.
- Conocimiento general y razonamiento: 85,3% en ARC-Challenge.
- Respuestas muy cortas en modos de decisión: mediana de 2 tokens en ARC, 44 en MATH y 48 en GSM8K.
- Visión mediante `mmproj` (la model card no detalla tareas concretas de visión).
- Multilingüe: no disponible; la única lengua declarada es el inglés.

## Casos de uso

- Enrutado de peticiones en asistentes: el modelo clasifica cada entrada del usuario antes de delegar en un especialista. Gracias a su salida de confianza y entropía, el sistema puede automatizar las decisiones seguras y escalar las dudosas, sin gastar tokens generativos en la fase de enrutado.
- Despliegue en hardware de borde con 4 GB de RAM: la variante Q8_0 (2,87 GB, pico medido de 3.128 MB en ThoxAir) cabe en placas Allwinner A733 con 4 GB de RAM, lo que permite ejecutar chat y enrutado en el dispositivo sin depender de la nube.
- Automatización de agentes con herramientas: con un 91,8% de llamadas nativas correctas y un 100% de abstención cuando no hay herramienta aplicable, resulta adecuado como primer filtro en pipelines de agentes donde emitir una llamada errónea tiene coste.
- Decisión sobre estados JSON en backend: bajo el contrato `POST /v1/thoxmind` v1.1, responder preguntas tipadas sobre un estado en un solo forward pass sirve para validaciones deterministas (¿procede escalar?, ¿qué opción elegir?) con salida probabilística auditable.
- Atención al cliente en inglés con contexto medio: la ventana de 32.768 tokens de la variante Q8_0 en ThoxMini/ThoxClip/ThoxKey permite conversaciones multi-turno con historial largo e integración de llamadas a herramientas en el mismo modelo.
- Análisis de documentos con imagen: mediante el fichero `mmproj` el modelo puede combinar visión con decisión estructurada, por ejemplo para extraer una elección entre categorías a partir de una captura o documento escaneado, sobre un dispositivo de 12 GB de RAM.
- Control de automoción o domótica local: el bajo coste de generación en rutas de decisión (mediana de 2 tokens en tareas de clasificación) permite clasificar eventos en tiempo real en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

Evaluación estándar de THOX, ejecutada el 2026-12-03 sobre el modelo publicado en Ollama (ollama 0.40.17), 150 ítems por conjunto, modo de razonamiento activado, semilla por ítem y prompt de sistema neutro (se reemplaza el prompt de personalidad de la página).

| Prueba | Base (LiquidAI/d1-3B) | ThoxDecide-3B |
|---|---|---|
| Exactitud GSM8K | no medida | 70,0% |
| Exactitud MATH L1–4 | no medida | 54,7% |
| Exactitud ARC-Challenge | no medida | 85,3% |
| Llamadas a herramienta: llamada nativa realizada | no medida | 91,8% |
| Llamadas a herramienta: coincidencia exacta | no medida | 55,5% |
| Sin llamada cuando ninguna herramienta aplica | no medida | 100,0% |
| Mediana de tokens de respuesta en GSM8K | no medida | 48 |
| Mediana de tokens de respuesta en MATH | no medida | 44 |
| Mediana de tokens de respuesta en ARC | no medida | 2 |

Notas de validez publicadas por el autor: los conjuntos son pequeños (±4 puntos a 150 ítems, ±7 a 50 ítems) y se midieron en un solo PC, por lo que las diferencias cercanas deben tratarse como empates. El GGUF publicado de LiquidAI/d1-3B se carga en Ollama como modelo de decisión, no de chat, y devolvió error en las 150 preguntas estándar, por lo que no existe columna base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q8_0 ocupa 2,87 GB de fichero; pico de RAM medido de 3.128 MB con contexto de 8.192 en ThoxAir y de 3.521 MB con contexto de 32.768 en ThoxMini, ThoxClip y ThoxKey.
- GPU recomendadas: no disponibles; el modelo está orientado a CPU y aceleradores integrados en placas Allwinner A733, no a GPU de centro de datos.
- Cabe en hardware consumer y embebido: sí, en 4 GB de RAM (ThoxAir) y en 12 GB (ThoxMini, ThoxClip); ThoxKey asume un PC anfitrión con 8 GB (la propia llave es un RV1103 con 64 MB).
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxdecide-3b`; probado en Ollama 0.40.17) y llama.cpp mediante GGUF; la model card también menciona despliegue compatible con endpoints.
- Latencia y throughput: no disponibles como cifras publicadas; solo se reporta la mediana de tokens de respuesta por conjunto (2 en ARC, 44 en MATH, 48 en GSM8K) y el hecho de que las rutas de decisión no generan tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-3B | 3,12B | 8.192 / 32.768 | GSM8K 70,0%, MATH L1–4 54,7%, ARC-C 85,3%, tool calls exactas 55,5% | LFM Open License v1.0 | GGUF y safetensors en Hugging Face; Ollama |
| LiquidAI/d1-3B (base) | 3,12B | no disponible | No medida en la evaluación THOX (su GGUF devolvió error en las 150 preguntas) | LFM Open License v1.0 | Hugging Face |
| Alternativas de 3B orientadas a borde y clasificación | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables adicionales en la información proporcionada. La comparación directa con la base solo es posible en términos de arquitectura y licencia, ya que el autor no reportó métricas del modelo base.

## Limitaciones y advertencias

- Idioma: solo inglés; no hay soporte multilingüe declarado, por lo que su uso en castellano no está cubierto por la documentación.
- Evaluación con conjuntos pequeños: 150 ítems por prueba implican ±4 puntos de error aproximado; diferencias inferiores a ese margen no son significativas.
- Estado del entrenamiento: la model card describe el modelo como una línea base documentada, no promocionada. El tercer intento supera al base y al intento 1 (0,797 frente a 0,746 en retenido) pero incumple los umbrales de `noul`, coincidencia exacta de `score`, ECE, brecha de entropía, "smallest-sufficient" y batería golden.
- Regresión del intento 2: el intento 2 regresó y se conserva solo como registro.
- Llamadas a herramienta: aunque el 91,8% de las llamadas nativas se ejecutan, solo el 55,5% coinciden exactamente, lo que supone un riesgo elevado de argumentos o funciones incorrectos en producción.
- Licencia: LFM Open License v1.0 (campo `license: other`), con términos de uso adicionales enlazados; deben revisarse antes de uso comercial. Existen restricciones adicionales derivadas de su uso interno previo (gobernanza INTERNAL-ONLY en la fase anterior a la publicación pública).
- Riesgo de alucinación: no se han publicado tasas de alucinación; en tareas de matemáticas y clasificación la mediana de tokens es baja, lo que reduce el margen de verificación implícita en la propia respuesta.
- Nota de visibilidad: la propia model card advierte de que el texto que describe el repositorio como privado o interno corresponde al estado en el momento de redacción; el repositorio es público, pero los términos de uso y licencia siguen aplicando.
- Requisitos de dispositivo: el contexto de 32.768 solo está medido en configuración Q8_0 y con picos de 3.521 MB; en dispositivos de 4 GB debe usarse el contexto de 8.192.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-3B
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia (LFM Open License v1.0): https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
- Ejecución en Ollama: `ollama run Thox-ai/thoxdecide-3b`
- Recursos gráficos de la model card: https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-badges.png, https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-stack.png, https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-accuracy.png, https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-tools.png, https://huggingface.co/Thox-ai/ThoxDecide-3B/resolve/main/assets/thoxdecide-3b-tokens.png
