# Thox-ai/ThoxOpen-Vision-Heretic

## Resumen
ThoxOpen-Vision-Heretic es un build multimodal de Gemma 4 E2B (variante "abliterated" o de rechazo mínimo) empaquetado por THOX.ai para ejecución en dispositivo. THOX no entrena ni ablationa los pesos: el repositorio contiene el empaquetado (Modelfile, manifiesto y el THOX Knowledge Pack v0.1) y las descargas se sirven desde Ollama sobre el modelo base `MobiusDevelopment/gemma4-E2B-it-qat-Q4-unsloth-heretic`.

Se distribuye como GGUF cuantizado en Q4_K_M (7,16 GB) con una ventana de contexto de 32.768 tokens y soporte de entrada imagen-texto, orientado a despliegues locales en placas Allwinner A733 (dispositivos ThoxMini y ThoxClip, 12 GB de RAM) y en PC anfitrión (ThoxKey, 8 GB). El interés actual radica en su perfil "minimal-refusal" combinado con cuantización QAT Q4 y métricas publicadas de razonamiento y function calling medidas sobre el propio build.

La evaluación publicada (2026-12-03, Ollama 0.40.17, 150 ítems por conjunto, modo thinking activado) reporta 76,0% en GSM8K, 70,0% en MATH niveles 1-4, 79,3% en ARC-Challenge, 97,3% de llamadas nativas a herramienta y 52,7% de coincidencia exacta en 146 prompts de function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4 E2B; detalles internos (atencion, capas, dimensiones) no disponibles |
| Parametros totales | no disponible (la designacion E2B sugiere del orden de 2.000 millones efectivos, dato no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF, archivo de 7,16 GB); modelo base entrenado con QAT en Q4 segun su nombre |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Ollama / llama.cpp); safetensors no disponibles en este repositorio |
| Modelo base | MobiusDevelopment/gemma4-E2B-it-qat-Q4-unsloth-heretic |
| Huella de memoria medida | 4.086 MB de pico de RAM en Q4_K_M con contexto de 32.768 |
| SHA256 del artefacto | 212ff2d7131db6444b8f2492f0bd7efbb4cc62cbaf3c2efe139b5ace6de72324 |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Gemma 4 E2B en su variante instruct, adaptada para entrada multimodal de imagen y texto. Sobre esos pesos, el autor del modelo base aplicó un proceso de "abliteration" que suprime la tendencia al rechazo, y THOX añade una capa de configuración: perfil de sistema propio y el paquete versionado THOX Knowledge Pack v0.1. El repositorio es, por tanto, de empaquetado: el archivo GGUF de 7,16 GB se sirve vía Ollama desde el modelo base fijado en la model card.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. La cuantización es QAT (quantization-aware training) en Q4 según la denominación del modelo base, lo que reduce la pérdida de calidad típica de las cuantizaciones post-entrenamiento a 4 bits. THOX declara explícitamente que no ha entrenado ni realizado el abliteration de los pesos.

## Capacidades
- Generación de texto y razonamiento aritmético y lógico (GSM8K, MATH niveles 1-4, ARC-Challenge evaluados).
- Entrada multimodal imagen-texto (pipeline indicado como image-text-to-text en las etiquetas).
- Function calling nativo: 97,3% de ejecución en 146 prompts retenidos; 100% de abstención cuando ninguna herramienta ofrecida aplica.
- Modo thinking (razonamiento previo a la respuesta), activado en la evaluación publicada.
- Conversaciones multi-turno con ventana de 32.768 tokens.
- Perfil de rechazo mínimo: puede producir contenido que otros modelos declinan.
- Solo inglés; no se declara soporte multilingüe.
- Integración directa con Ollama (`ollama run Thox-ai/thoxopen-vision-heretic`) y llama.cpp por formato GGUF.

## Casos de uso
- Asistente local de visión en domótica: con 4.086 MB de pico en Q4_K_M y 32.768 tokens de contexto, puede procesar capturas de cámara y describir eventos en una placa Allwinner A733 sin GPU dedicada.
- Automatización de function calling en pipelines: el 97,3% de llamadas nativas y el 100% de abstención ante herramientas inexistentes lo hacen adecuado para orquestaciones de herramientas donde los falsos positivos de llamada rompen el flujo.
- Razonamiento matemático en dispositivos: 76,0% en GSM8K y 70,0% en MATH niveles 1-4 permiten resolver problemas de nivel escolar y universitario básico offline, con una mediana de 1.158 tokens de respuesta en MATH.
- Evaluación de preguntas de ciencia (ARC-Challenge, 79,3%) en aplicaciones educativas locales: cuestionarios de ciencias de nivel secundaria generados y corregidos en host o dispositivo.
- Procesamiento de documentos con imagen en puesto de trabajo sin conexión: extracción y resumen de capturas con el contexto largo, evitando salida de datos a terceros.
- Investigación sobre modelos con rechazo mínimo: base para estudios comparativos sobre comportamiento de seguridad, sesgo y alineación, dado el perfil abliterated.
- Punto de partida para prototipos con THOX Knowledge Pack v0.1: el empaquetado incluye el paquete versionado para respuestas de dominio ajustadas.

## Benchmarks y rendimiento

Evaluación THOX estándar del 2026-12-03, 150 ítems por conjunto, Ollama 0.40.17, thinking activado, seed por ítem, system prompt plano (el modelo no fue comparado contra su base, cuya columna figura como "not measured"):

| Prueba | Resultado |
|---|---|
| GSM8K accuracy | 76,0% |
| MATH L1-4 accuracy | 70,0% |
| ARC-Challenge accuracy | 79,3% |
| Tool calls: llamada nativa | 97,3% |
| Tool calls: coincidencia exacta | 52,7% |
| Sin llamada cuando ninguna herramienta aplica | 100,0% |
| Mediana de tokens de respuesta GSM8K | 735 |
| Mediana de tokens de respuesta MATH | 1.158 |
| Mediana de tokens de respuesta ARC | 456 |

El propio autor advierte de que los conjuntos pequeños tienen margen de ±4 puntos a 150 ítems y ±7 a 50, y que las cifras cercanas deben tratarse como empates. Datos adicionales: huella cargada mencionada en la versión anterior de la model card de 1,86 GB y 120,44 tok/s en generación de texto largo (cifras no remedidas en esta versión de la ficha). No se comparan resultados con el modelo base ni con otros modelos de la misma categoría.

## Requisitos de hardware
- VRAM en inferencia: 7,16 GB en disco para Q4_K_M; pico de RAM medido de 4.086 MB con contexto de 32.768 en Ollama.
- GPU recomendadas: no se especifican ni mínimas ni recomendadas para GPU; el foco es inferencia en CPU y NPU en placas Allwinner A733 (12 GB) y en host con 8 GB asumidos.
- Consumer GPU: dado el tamaño de archivo, cabe en RTX 3090/4090 (24 GB) y en tarjetas de 8 GB con offload parcial; no se dan mediciones.
- Despliegue: Ollama (`ollama run Thox-ai/thoxopen-vision-heretic`, probado en 0.40.17) y llama.cpp; vLLM, TGI y otros no están confirmados para este artefacto.
- Throughput: 120,44 tok/s en texto largo (cifra de la card anterior, no remedida en esta evaluación).
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOpen-Vision-Heretic | no disponible (base E2B) | 32.768 | GSM8K 76,0%; MATH 70,0%; ARC 79,3%; exact tool 52,7% | apache-2.0 | GGUF en HF, Ollama |
| MobiusDevelopment/gemma4-E2B-it-qat-Q4-unsloth-heretic (base) | no disponible | no disponible | no evaluado en la informacion | apache-2.0 | HF |
| Gemma 4 E2B-it (upstream) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos alternativos de la misma categoría (multimodales de ~2B cuantizados para dispositivo) en la información proporcionada, por lo que la comparativa se limita al linaje del propio modelo.

## Limitaciones y advertencias
- Idioma: solo inglés declarado; el uso en castellano u otros idiomas no está evaluado.
- Rechazo mínimo deliberado: puede generar contenido que otros modelos rechazan; la responsabilidad legal y de uso recae en el usuario y no está indicado para uso sin supervisión por menores.
- THOX no ha entrenado ni abliterado los pesos; cualquier problema de calidad o sesgo proviene del modelo base de terceros.
- Datos de evaluación limitados: 150 ítems por conjunto, una sola ejecución, sin comparación con el base; los resultados cercanos tienen márgenes de ±4 a ±7 puntos.
- Exactitud de llamadas a herramienta baja (52,7%): no apta para flujos donde los argumentos deban ser precisos sin validación externa.
- Alta verbosidad en razonamiento (mediana de 735 a 1.158 tokens de respuesta), lo que penaliza latencia y coste en contextos de 32.768.
- No hay información sobre sesgos conocidos, tasas de alucinación ni restricciones de uso comercial distintas de la licencia apache-2.0 indicada.
- La licencia apache-2.0 se declara en la card, pero los pesos subyacentes provienen de Gemma 4; conviene verificar las condiciones de la licencia del modelo original antes de uso comercial.
- El despliegue está probado exclusivamente en Ollama 0.40.17; otros runtimes no están verificados.

## Enlaces
- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic
- Modelo base: https://huggingface.co/MobiusDevelopment/gemma4-E2B-it-qat-Q4-unsloth-heretic
- Ejecución en Ollama: `ollama run Thox-ai/thoxopen-vision-heretic`
- Recursos visuales de la card: https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic/resolve/main/assets/thoxopen-vision-heretic-badges.png, https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic/resolve/main/assets/thoxopen-vision-heretic-stack.png, https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic/resolve/main/assets/thoxopen-vision-heretic-accuracy.png, https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic/resolve/main/assets/thoxopen-vision-heretic-tools.png, https://huggingface.co/Thox-ai/ThoxOpen-Vision-Heretic/resolve/main/assets/thoxopen-vision-heretic-tokens.png
