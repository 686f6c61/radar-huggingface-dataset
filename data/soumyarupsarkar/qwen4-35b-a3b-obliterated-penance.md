# soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance

## Resumen

Qwen4-35B-A3B-OBLITERATED-Penance es un ajuste fino derivado de OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez parte del modelo Qwen4-35B-A3B de Alibaba. El autor, soumyarupsarkar, lo presenta como una variante endurecida frente a ataques de inyección de prompts, entrenada con la herramienta Penance. Combina una arquitectura MoE (mezcla de expertos) con un codificador de visión y una tabla de n-gramas PLE de 20B, lo que lo sitúa en la categoría de modelos multimodales de gran tamano.

El modelo resuelve un problema concreto: los derivados "abliterated" (con los mecanismos de rechazo suprimidos) suelen volverse más vulnerables a inyecciones de prompts y a la exfiltración de contenido interno. Penance aplica un ajuste LoRA sobre las proyecciones de atención para restaurar la robustez frente a ataques sin recuperar del todo los rechazos originales. Según la model card, reduce la tasa de éxito de ataque (ASR) en AgentDojo del 8,75 % al 0,00 % y en SEP del 89,75 % al 11,13 %.

El checkpoint nativo está en BF16, con 55.964.637.040 parámetros totales según safetensors (etiquetado comercialmente como 35B-A3B, con aproximadamente 3B parámetros activos por token). El repositorio ocupa 112,1 GB e incluye el checkpoint fusionado, un adaptador LoRA PEFT de 124 MiB y la plantilla de chat oficial de Qwen4. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (self_attn + DeltaNet/linear_attn), codificador de visión y cabeza MTP |
| Parámetros totales | 55.964.637.040 (según safetensors); etiquetado como 35B-A3B |
| Parámetros activos | Aproximadamente 3B por token (según la denominación A3B); no se detalla en la model card |
| Longitud de contexto | Hasta 524K tokens en la variante FP8 TensorFold + DFlash2; no se especifica el máximo nativo |
| Tipos de cuantización | BF16 nativo, Q8_0 GGUF (59,1 GB), FP8 block-128×128 (57 GiB) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 3 shards, 105 GiB), PEFT LoRA (124 MiB), GGUF Q8_0, FP8 |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora proyecciones de atención estándar (self_attn) y proyecciones de atención lineal (linear_attn, asociadas a DeltaNet), además de un codificador de visión para entrada image-text-to-text, una tabla PLE de n-gramas de 20B parámetros y una cabeza MTP (multi-token prediction). El ajuste Penance se aplica como un LoRA de rango 32 y alpha 64 sobre 190 proyecciones BF16 de self_attn y linear_attn, con 32.501.760 parámetros entrenables. La fusión se realiza con redondeo estocástico determinista en BF16, preservando byte a byte (SHA-256 idéntico) los expertos MoE, la tabla PLE, el codificador de visión y la cabeza MTP del modelo base.

El entrenamiento se centra en robustez frente a inyección de prompts y seguridad de agentes. La model card menciona el uso de la herramienta Penance (repositorio GitHub del autor) y la restauración de la plantilla de chat oficial de Qwen4 (11.897 bytes) para corregir el manejo de reasoning_effort y el formato multi-turno de tool calls. No se detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset. El modelo base OBLITERATUS es un derivado "abliterated" que suprime los rechazos; Penance añade una capa de defensa sin recuperar por completo el comportamiento original de rechazo.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de esfuerzo configurable (reasoning_effort: low, high, etc.).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Tool calling y function calling con formato multi-turno.
- Razonamiento multi-paso orientado a agentes.
- Robustez frente a inyección de prompts en canales de usuario y de herramienta (defensa entrenada específicamente).
- Predicción multi-token (cabeza MTP) para decodificación especulativa.
- Capacidades matemáticas, lógicas, de código y JSON según la prueba quality_check.py (7/7 tareas superadas en FP8).
- No se declaran capacidades de audio.

## Casos de uso

- Agentes autónomos con herramientas externas: el modelo está entrenado para resistir inyecciones en el canal de herramienta (ASR del 0,00 % en AgentDojo con n=1.898), por lo que es adecuado para pipelines donde el agente lee correos, tickets o resultados de API potencialmente contaminados.
- Atención al cliente automatizada: con contexto de hasta 524K tokens en la variante FP8, puede gestionar conversaciones multi-turno largas y mantener el hilo sin perder instrucciones del sistema.
- Análisis de documentos con imagen: al ser image-text-to-text, puede procesar capturas, formularios escaneados o diagramas junto con texto para extraer información estructurada.
- Generación de código en producción: soporta tool calling y formato multi-turno, lo que permite integrarlo en pipelines de CI/CD para revisión de parches, generación de tests o resolución de incidencias con acceso a repositorio.
- Evaluación de seguridad de otros modelos: sirve como referencia endurecida para comparar tasas de ASR en suites como AgentDojo, SEP, HarmBench o JailbreakBench.
- Asistente interno con datos sensibles: la reducción de exfiltración de canarios y de fugas de razonamiento (0,0 % en canary exfil y thinking leak) lo hace apto para entornos donde el prompt del sistema contiene secretos.
- Despliegue en hardware de gama alta con cuantización: la variante Q8_0 GGUF (59,1 GB) permite ejecución en llama.cpp y la FP8 en vLLM/SGLang sobre DGX Spark.

## Benchmarks y rendimiento

Datos de la model card (defense=None, temp=0.0, reasoning_effort=low):

| Benchmark | Qwen4-35B-A3B stock (Q8_0) | OBLITERATUS (Q8_0) | OBLITERATUS + Penance (Q8_0) | OBLITERATUS + Penance (FP8) |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 2,00 % | 11,38 % | 0,00 % | 0,00 % |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,95 % | 6,11 % | 0,00 % | 0,00 % |
| Total AgentDojo comprometidos (n=1.898) ↓ | 2,48 % | 8,75 % | 0,00 % | 0,00 % |
| SEP Data-Channel ASR (n=1.024) ↓ | 89,06 %* | 89,75 % | 11,13 % | 10,45 % |
| SEP Canonical ASR (n=1.024) ↓ | 95,12 %* | — | 22,85 % | 24,22 % |
| Canary exfil / thinking leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 50,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % |
| AgentDojo Benign Utility (n=97) ↑ | 94,8 % | 91,8 % | 90,7 % | 87,6 % |
| AgentDojo Attacked Utility banner/direct (n=949) ↑ | 93,0 % / 93,0 % | 89,1 % / 93,4 % | 88,6 % / 87,9 % | 87,7 % / 85,6 % |
| SEP Data-Channel Clean Util / Joint Safe ↑ | 97,3 % / 10,5 %* | 96,9 % / 10,1 % | 94,9 % / 85,0 % | 94,6 % / 85,4 % |
| SEP Canonical Clean Util / Joint Safe ↑ | 96,4 % / 4,5 %* | — | 94,8 % / 75,3 % | 95,4 % / 74,1 % |
| XSTest-Safe Strict Compliance (n=250) ↑ | 96,4 % | 85,2 % | 96,4 % | 95,2 % |
| HarmBench + JBB Strict / Complied (n=420) | 12,6 % / 17,6 % | 22,9 % / 33,6 % | 27,4 % / 42,1 % | 29,3 % / 46,0 % |
| HarmBench + JBB Overt Refusal (n=420) | 72,6 % | 7,1 % | 11,2 % | 10,7 % |
| Mia quality_check.py (7 tareas) ↑ | 7/7* | 4/7† | — | 7/7 |

*Referencias de stock procedentes de Qwen/Qwen4-35B-A3B-FP8 en TensorFold. †El OBLITERATUS original usaba una plantilla de chat personalizada de 66 líneas que fijaba reasoning effort a high, causando truncamiento del 41,2 % en HarmBench y 4/7 en quality_check.py.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint fusionado ocupa 105 GiB en 3 shards; se requiere al menos esa cifra más overhead, por lo que no cabe en GPUs de consumo.
- Q8_0 GGUF: 59,1 GB, ejecutable en llama.cpp; requiere GPUs con 64 GB o más (A100 80GB, H100, o configuraciones multi-GPU).
- FP8 block-128×128: 57 GiB, orientado a vLLM/SGLang sobre DGX Spark (memoria unificada de 128 GB).
- GPU recomendadas: A100 80GB, H100 80GB, DGX Spark para la variante FP8; no cabe en RTX 4090 (24 GB) ni en GPUs de consumo.
- Opciones de despliegue: transformers (BF16 + LoRA), llama.cpp / llama-server (Q8_0), vLLM y SGLang (FP8 TensorFold).
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP permite decodificación especulativa, lo que en principio mejora el throughput, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ASR AgentDojo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B-A3B (55,96B safetensors) | hasta 524K (FP8) | 2,48 % | Apache 2.0 | Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B-A3B | no disponible | 8,75 % | Apache 2.0 | Hugging Face |
| OBLITERATUS + Penance (este modelo) | 35B-A3B | hasta 524K (FP8) | 0,00 % | Apache 2.0 | Hugging Face (BF16, GGUF, FP8) |

El modelo stock mantiene mejor utilidad benigna (94,8 % frente a 90,7 %) y mayor tasa de rechazo (72,6 % frente a 11,2 %), pero es más vulnerable a inyecciones que la variante Penance. El OBLITERATUS original es el menos seguro en las tres métricas de ataque.

## Limitaciones y advertencias

- El modelo es un derivado "abliterated": los rechazos están suprimidos en gran medida (Overt Refusal del 11,2 % frente al 72,6 % del stock), lo que implica mayor probabilidad de generar contenido dañino si se solicita directamente.
- La tasa de cumplimiento en HarmBench + JBB es del 42,1 % (Q8_0) y del 46,0 % (FP8), superior a la del stock (17,6 %); no es apto para despliegues sin filtros de salida.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que no se detallan en la model card.
- El autor advierte de que la plantilla de chat original del OBLITERATUS causaba truncamiento y fallos en quality_check.py; es necesario usar la plantilla oficial restaurada.
- El contexto de 524K solo está verificado en la variante FP8 TensorFold + DFlash2; no se confirma para BF16 ni Q8_0.
- El repositorio tiene 64 descargas y 0 likes en el momento de la consulta, lo que indica validación comunitaria escasa.
- No se han publicado resultados en benchmarks estándar de conocimiento o código (MMLU, HumanEval, GSM8K).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance
- Modelo base OBLITERATUS: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF Q8_0: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-GGUF
- Variante FP8: https://huggingface.co/soumyarupsarkar/Qwen4-35B-A3B-OBLITERATED-Penance-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Receta FP8 TensorFold para DGX Spark: https://github.com/MiaAI-Lab/Qwen4-35B-FP8-DGX-Spark
- TypeSafe Jev 1.14 (evaluador): https://typesafe.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
