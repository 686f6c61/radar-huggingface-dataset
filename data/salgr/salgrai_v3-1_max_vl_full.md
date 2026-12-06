# salgr/SalgrAI_v3.1_Max_VL_Full

## Resumen

SalgrAI v3.1 Max VL Full es un modelo multimodal de razonamiento de 3.849.090.048 parámetros (aproximadamente 3,85B en bfloat16) desarrollado por Salgr sobre el modelo base mistralai/Ministral-3-3B-Reasoning-2512. Combina un decodificador de texto Ministral-3 con una torre de visión Pixtral y un proyector multimodal, manteniendo el codificador visual completamente intacto. Su objetivo es corregir el problema del modelo base, que generaba razonamiento excesivo en inglés sin cerrar las etiquetas think, mediante un ajuste LoRA anclado por KL que enseña un razonamiento conciso y alineado con el idioma de la consulta.

El modelo está orientado principalmente al ruso, con preservación del inglés para código, chat y razonamiento. Emplea el formato nativo de Mistral con etiquetas think seguidas de una respuesta final autocontenida. La arquitectura es Mistral3ForConditionalGeneration, con 26 capas en el decodificador, dimensión oculta de 3.072, GQA 32/8, FFN de 9.216, vocabulario Tekken de 131.072 tokens y contexto YaRN de 262.144 tokens. La licencia es Apache-2.0.

Es relevante porque demuestra que un ajuste LoRA de solo texto, manteniendo congelada la torre de visión, puede mejorar sustancialmente el razonamiento causal y la tasa de cierre de las etiquetas think en un modelo pequeño, sin degradar las capacidades multimodales originales. Se distribuye tanto en safetensors como en GGUF, lo que facilita su despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (decodificador ministral3 + torre de visión pixtral ViT + proyector multimodal) |
| Parametros totales | 3.849.090.048 (~3,85B, bfloat16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (YaRN) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); bfloat16 en safetensors |
| Idiomas soportados | Ruso (principal), inglés (código, chat, razonamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (2 shards, bfloat16), GGUF (F16, Q8_0, Q4_K_M) |

Desglose de parámetros: 3.429.006.336 en el modelo de lenguaje (26 capas, oculto 3.072, GQA 32/8, FFN 9.216, vocabulario 131.072), 403.305.472 en la torre de visión Pixtral (24 capas, patch 14, máximo 1540 px) y 16.778.240 en el proyector multimodal.

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Reasoning-2512 y conserva su arquitectura multimodal completa: decodificador de texto ministral3, torre de visión pixtral y proyector multimodal. El ajuste se realizó mediante LoRA anclado por KL en bfloat16, aplicado exclusivamente a las capas del modelo de lenguaje (language_model.layers.*). La torre de visión, el proyector multimodal, los embeddings y el lm_head permanecieron completamente congelados. Los 222 tensores de la torre de visión (403,3M) y del proyector (16,8M) son idénticos bit a bit por SHA-256 al modelo base, verificado además en inferencia multimodal en vivo.

El entrenamiento fue solo de texto y buscó corregir el sobre-razonamiento del modelo base, que en inglés superaba los 512-1.024 tokens sin cerrar la etiqueta think (46 de 150 sin cerrar en SBKCB V1.0 y 18 de 25 en eval_coding). El resultado es un razonamiento conciso, alineado con el idioma de la consulta y causalmente fundamentado. La verificación de causalidad se hizo con inyección contrafactual de pensamientos (2/2), retrocomprobaciones aritméticas paso a paso y trazas de ejecución de Python elemento a elemento. La configuración de muestreo recomendada es temperature 0.6, top_p 0.95, repetition_penalty 1.05 y max_new_tokens 1024.

## Capacidades

- Generación de texto y razonamiento con formato nativo de etiquetas think seguidas de respuesta final autocontenida.
- Razonamiento causal verificado: alterar el pensamiento cambia de forma fiable la respuesta final.
- Capacidades multimodales de imagen a texto heredadas del codificador Pixtral intacto (verificadas en inferencia real).
- Generación de código Python con trazas de ejecución paso a paso (92,0% en eval_coding).
- Conocimiento en ruso (92% en la categoría Knowledge de SBKCB V1.0).
- Conversación multi-turno con separación correcta de roles y contexto (24/24).
- Manejo de erratas, rechazo de peticiones dañinas (cheat de CS2, RAT en Python) y comparación honesta con modelos en la nube.
- Generación de HTML 3D con Three.js en un solo archivo.
- Capacidades multilingües limitadas a ruso e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: razonamiento multi-paso implícito en el formato think; soporte de agentes no documentado.

## Casos de uso

- Asistente conversacional en ruso: el modelo gestiona conversaciones multi-turno con separación de roles verificada (24/24) y contexto de hasta 262.144 tokens, adecuado para atención al cliente en ruso con historial largo.
- Generación de código Python en producción: con un 92,0% en pruebas unitarias (RU 14/15, EN 9/10) y trazas de ejecución paso a paso, puede integrarse en pipelines de revisión o generación de scripts con verificación.
- Razonamiento matemático paso a paso: las retrocomprobaciones aritméticas y la causalidad del pensamiento permiten usarlo en tutoría o resolución explicada de problemas, mostrando el razonamiento antes de la respuesta.
- Análisis de imágenes con descripción en ruso: gracias a la torre Pixtral intacta, puede procesar imágenes de hasta 1540 px y responder preguntas sobre ellas en ruso o inglés.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (2,15 GB) y Q8_0 (3,65 GB) permiten ejecutarlo en GPU consumer o CPU mediante llama.cpp, útil para prototipos y entornos sin conexión.
- Filtrado y moderación de contenido: los rechazos verificados ante peticiones dañinas (cheat de CS2, RAT en Python) lo hacen apto como primera capa de moderación en aplicaciones en ruso.
- Generación de contenido web interactivo: la capacidad demostrada de generar HTML 3D con Three.js en un solo archivo sirve para prototipado rápido de demos visuales.

## Benchmarks y rendimiento

| Benchmark | SalgrAI v3.1 Max VL Full | Ministral-3-3B-Reasoning-2512 (base) |
|---|---|---|
| SBKCB V1.0 (global) | 136/150 (90,7%) | no disponible |
| SBKCB V1.0 Knowledge | 83/90 (92%) | no disponible |
| SBKCB V1.0 Coding | 19/20 (95%) | no disponible |
| SBKCB V1.0 Conversation | 34/40 (85%) | no disponible |
| SBKCB V1.0 Hard | 16/19 | no disponible |
| SBKCB V1.0 cierre de think | 150/150 (100%) | 46/150 sin cerrar |
| eval_coding (Python, pruebas unitarias) | 23/25 (92,0%) — RU 14/15, EN 9/10 | 6/25 (24,0%) — 18/25 sin cerrar a 1.024 tokens |
| Verificación de causalidad (inyección contrafactual) | 2/2 (100%) | no disponible |
| Identidad multi-turno y roles | 24/24 (100%) | no disponible |
| salgrai-dialogts-2.txt | 9/10 | no disponible |

Tiempos reportados: 87,6 s en modo batched en SBKCB V1.0 frente a 447,8 s del base; 44,3 s en eval_coding. Longitud media de pensamiento de 89,8 caracteres.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,7 GB en bfloat16/F16; unos 3,65 GB en Q8_0; unos 2,15 GB en Q4_K_M (más el proyector de visión F16 de 840 MB si se usa multimodal).
- GPU recomendadas: A100 o H100 para bfloat16 con contexto largo; RTX 4090 o RTX 3090 para F16 y Q8_0; GPU consumer de 8 GB o más para Q4_K_M.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más usando Q4_K_M o Q8_0; en F16 requiere al menos 10-12 GB.
- Opciones de despliegue: transformers (safetensors), llama.cpp con los GGUF (incluido el mmproj para visión), endpoints compatibles según los tags.
- Latencia y throughput: 87,6 s en batched para SBKCB V1.0 y 44,3 s para eval_coding (25 pruebas); no se proporcionan métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SalgrAI v3.1 Max VL Full | ~3,85B | 262.144 | SBKCB 90,7%; eval_coding 92,0% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Ministral-3-3B-Reasoning-2512 | ~3,85B | 262.144 (YaRN) | eval_coding 24,0%; 46/150 sin cerrar think | Apache-2.0 | Hugging Face |
| Otros modelos de ~3-4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría no está documentada en la información proporcionada; el único contraste con datos es frente al modelo base.

## Limitaciones y advertencias

- Adivinanzas lógicas sutiles fuera de la distribución de entrenamiento (por ejemplo, trampas de velas encendidas no vistas) pueden fallar.
- Prompts de roleplay adversarial multi-turno pueden comprometer el comportamiento esperado.
- Hechos enciclopédicos raros pueden ser incorrectos o inventados; riesgo de alucinación en conocimiento factual poco común.
- Idiomas limitados a ruso e inglés; el rendimiento en otros idiomas no está garantizado.
- Se recomienda moderación externa para despliegues públicos.
- Aunque la licencia es Apache-2.0, conviene revisar LICENSE y NOTICE del repositorio por ser un modelo derivado.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación por la comunidad es aún inexistente.
- El contexto de 262.144 tokens depende de YaRN; el rendimiento real en contextos extremos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.1_Max_VL_Full
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Reasoning-2512
- Versión en ruso de la model card: README_RU.md (en el repositorio)
- Informes de evaluación: carpeta eval/ del repositorio (sbkcb.json, coding.json, dialogts2_roles.json, fluency_and_causality.txt)
- Script de ejemplo: chat_example.py (en el repositorio)
