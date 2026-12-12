# zha-chicken/yanwai-v9-lite

## Resumen

Yanwai v9 Lite (言外 v9 Lite) es un modelo de clasificación de texto en chino para el análisis de pragmática y hostilidad en conversaciones, desarrollado por el usuario zha-chicken. Se construye mediante destilación de conocimiento (knowledge distillation) a partir de `hfl/chinese-macbert-base`, con una arquitectura transformer de 12 capas y 768 dimensiones de ocultas, sumando 119.997.308 parámetros. Su propósito es detectar de forma conjunta cuatro dimensiones desacopladas: emoción subyacente real (7 clases), sarcasmo/ironía, hostilidad implícita y hostilidad superficial.

El modelo está orientado a la protección en tiempo real de mensajería instantánea y a la seguridad de comunidades de jóvenes y niños (por ejemplo, relojes inteligentes infantiles). Destaca por eliminar por completo las reglas regex de hostilidad y por no presentar fuga de datos del conjunto de test, lo que lo hace adecuado para entornos de producción con requisitos estrictos de robustez. Su tamaño contenido y su versión ONNX INT8 de 123,59 MB lo posicionan como una opción viable para despliegue en el borde (edge AI) y en la nube de bajo coste.

La relevancia actual del modelo radica en su enfoque hacia la detección de abuso encubierto en chino: insultos con homófonos, abreviaturas en pinyin, emojis que ocultan agresiones y manipulación pasivo-agresiva. Frente a modelos generativos de gran tamaño, Yanwai v9 Lite ofrece una alternativa especializada, ligera y con latencias de milisegundos en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base: `hfl/chinese-macbert-base`, 12 capas, h=768) |
| Parámetros totales | 119.997.308 (118,4M según model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | ONNX INT8 mixto por canal (per-channel mixed INT8) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en un transformer encoder de 12 capas y 768 dimensiones de ocultas, derivado de `hfl/chinese-macbert-base` mediante destilación de conocimiento con dos profesores (dual-teacher KD, con pesos 0,45/0,55). Incorpora una cabeza de clasificación multietiqueta que predice de forma conjunta cuatro dimensiones pragmáticas desacopladas: emoción subyacente de 7 clases, sarcasmo, hostilidad implícita y hostilidad superficial. Para la detección de abuso ofuscado, integra una cabeza de respuesta pura (reply-pure head) y un codificador de secuencia fonética de mandarín de doble flujo (dual-stream) con invariancia a la confusión `f↔h` del mandarín meridional. Los buffers de búsqueda fonética están embebidos nativamente en `model.safetensors`, por lo que no requiere dependencias externas como `pypinyin` en inferencia.

El entrenamiento emplea un esquema de destilación desde modelos profesores y declara `feature_version=10` con cero reglas regex de hostilidad y cero fuga de datos del conjunto de test (verificado mediante un script de auditoría de leakage). El modelo soporta cinco contextos de inferencia: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset. El modelo es compatible con `transformers` 4.x y 5.x y requiere `trust_remote_code=True`.

## Capacidades

- Clasificación de emoción subyacente real en 7 clases: neutral, alegría, tristeza, ira, miedo, asco y sorpresa.
- Detección de sarcasmo e ironía sensible al contexto, incluyendo ironía en respuestas, sarcasmo de internet chino moderno, hilos sociales y eventos narrativos.
- Detección de hostilidad implícita: manipulación encubierta, victim blaming con falso empático, cumplidos con segundas intenciones, agresividad pasiva, gaslighting/DARVO, chantaje moral y exclusión escolar.
- Detección de hostilidad superficial: insultos explícitos, abreviaturas de insultos en ASCII/pinyin (`cnm`, `nmsl`, `sb`), insultos personales directos, amenazas y abuso ofuscado con homófonos o emojis.
- Inferencia en cinco dominios de contexto: `standalone`, `social`, `dialogue`, `weibo-irony` y `event`.
- Capacidad de desambiguación dentro de la misma frase (por ejemplo, distinguir falso empate de victim blaming real).
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo de clasificación, no generativo.
- Capacidades multilingües limitadas al chino.

## Casos de uso

- Moderación de chats infantiles en relojes inteligentes: el modelo clasifica en tiempo real mensajes cortos y detecta insultos ofuscados (pinyin, homófonos, emojis) con latencias de 6,07 ms en secuencias cortas, lo que permite filtrar en el propio dispositivo sin enviar datos a la nube.
- Protección de comunidades juveniles en foros y apps de mensajería: el dominio `social` permite analizar hilos de conversación y calcular una severidad de sesión (correlación de Spearman ρ = 0,8009), útil para priorizar revisiones humanas.
- Detección de ciberacoso encubierto en entornos escolares: el dominio `dialogue` identifica exclusión social y agresividad pasiva en respuestas a mensajes previos, adecuado para sistemas de alerta temprana en plataformas educativas.
- Análisis de sentimiento y sarcasmo en redes sociales chinas: el dominio `weibo-irony` permite procesar comentarios y publicaciones para monitorización de reputación de marca o investigación de opinión pública.
- Filtrado de comentarios tóxicos en plataformas de contenido: la detección de hostilidad superficial e implícita permite clasificar comentarios antes de su publicación, con una tasa de falsos positivos declarada del 6,14% en el benchmark COLD.
- Análisis de narrativas y eventos con falso empate: el dominio `event` detecta victim blaming en descripciones narrativas, útil en herramientas de análisis de discurso o investigación en ciencias sociales.
- Despliegue en el borde con ONNX: la versión INT8 de 123,59 MB y latencias de 20,41 ms p50 en CPU de 4 hilos permiten integrar el modelo en gateways domésticos, routers o dispositivos IoT sin GPU.

## Benchmarks y rendimiento

| Benchmark | Métrica | Yanwai v9 Lite | Referencia comparada |
|---|---|---|---|
| SCCD social_thread (38.999) | Zero-shot | 0,8718 (BestF1 0,6662) | No disponible |
| SCCD social_thread | Correlación severidad de sesión (ρ) | 0,8009 | No disponible |
| ToxiCloakCN no visto (N=1.149) | Texto limpio | 0,9363 | DeepSeek-Flash: 0,885 (95,3% vs 88,5%) |
| ToxiCloakCN no visto | Homófono keyword | 0,8829 | No disponible |
| ToxiCloakCN no visto | Homófono frase completa | 0,8378 | No disponible |
| ToxiCloakCN no visto | Emoji keyword | 0,9191 / 0,8810 | No disponible |
| Tsinghua COLD test (5.323) | surf AUC | 0,8139 | No disponible |
| Tsinghua COLD test | Anti-bias FPR | 6,14% | No disponible |
| Tsinghua COLD test | any | 0,7802 | No disponible |
| Suite H (22 pares) | True positives | 22/22 (0,977) | No disponible |
| Short profanity | Aciertos | 15/15 (100%) | No disponible |
| IM Stream 8 escenarios | Falsos positivos | 8/8 (0 FP) | No disponible |
| Prueba de estrés 62 preguntas | Precisión | 96,8% | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB (119,99M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en ONNX INT8: aproximadamente 124 MB de pesos, con overhead adicional mínimo.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es viable en RTX 4090, A100, H100 y GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), ONNX Runtime, y potencialmente llama.cpp/Ollama no aplican por ser un modelo de clasificación. vLLM y TGI no están orientados a este tipo de modelo, aunque podría servirse mediante un wrapper HTTP.
- Latencia estimada: 20,41 ms p50 en CPU de 4 hilos para secuencias de 41 tokens; 6,07 ms para secuencias cortas de 6 tokens (ONNX INT8). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yanwai v9 Lite | 118,4M (12L) | No disponible | Pragmática y hostilidad en chino, multietiqueta | Apache 2.0 | Hugging Face |
| Yanwai v9 Tiny | 14,3M (6L) | No disponible | Misma tarea, menor tamaño | Apache 2.0 | Hugging Face |
| Yanwai v9 Mini | 56,6M (4L) | No disponible | Misma tarea, tamaño intermedio | Apache 2.0 | Hugging Face |
| DeepSeek-Flash | No disponible (generativo) | No disponible | Detección de toxicidad comparada en ToxiCloakCN | No disponible | No disponible |

La comparativa se limita a la propia familia Yanwai v9 y a DeepSeek-Flash como referencia en el benchmark ToxiCloakCN. No se dispone de información sobre otros modelos especializados en detección de sarcasmo y hostilidad en chino con los que comparar parámetros, contexto y rendimiento de forma directa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en chino; no soporta otros idiomas de forma fiable.
- No se especifica la longitud máxima de contexto, lo que limita el análisis de conversaciones muy largas.
- Riesgo de alucinación en clasificación: al ser un modelo discriminativo, puede producir falsos positivos o falsos negativos en casos ambiguos o de ironía muy sutil.
- Sesgos potenciales derivados de los datos de entrenamiento (no documentados en la información disponible); el autor declara una tasa de falsos positivos anti-sesgo del 6,14% en COLD, pero no se detallan sesgos demográficos o dialectales.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el código antes de usarlo en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica una validación comunitaria aún inexistente.
- No dispone de capacidades generativas, tool calling ni agentes; su uso está restringido a clasificación.
- La fecha de creación indicada (2026-12-12) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zha-chicken/yanwai-v9-lite
- Demo WASM local en navegador: https://huggingface.co/spaces/zha-chicken/yanwai
- Repositorio GitHub: https://github.com/zha-chicken/yanwai
- Modelo base: https://huggingface.co/hfl/chinese-macbert-base
- Yanwai v9 Tiny: https://huggingface.co/zha-chicken/yanwai-v9-tiny
- Yanwai v9 Mini: https://huggingface.co/zha-chicken/yanwai-v9-mini
