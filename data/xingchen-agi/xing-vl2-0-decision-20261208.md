# XingChen-AGI/Xing-VL2.0-Decision-20261208

## Resumen

Xing-VL2.0-Decision-20261208 es un modelo multimodal de decisión tipada de 27B parámetros desarrollado por XingChen-AGI, construido sobre el backbone vision-language Qwen3.5 de Qwen/Qwen3.8-27B. A diferencia de un generador de texto causal convencional, este checkpoint sustituye la cabeza LM por un readout lineal de 255 vías y ejecuta sus capas de atención completa de forma bidireccional, devolviendo en un único forward pass no autorregresivo la opción seleccionada y una distribución de probabilidad calibrada sobre entre 1 y 255 candidatos.

El modelo resuelve el problema de la clasificación y selección de decisiones multimodales sin latencia de generación ni errores de parseo: recibe un estado opcional (estructurado o texto), hasta 4 imágenes, una pregunta y un conjunto de opciones, y puntúa todas simultáneamente. Incorpora tres modos de decisión (`choice`, `noul` binario y `score` con rúbrica ordenada) y una temperatura de calibración ajustada de T = 0.9020.

Su relevancia actual radica en el enfoque "system-one": decisiones rápidas, calibradas y verificables en lugar de razonamiento generativo multi-paso. Alcanza un índice público de 80.27 en la Decision Index (Edition 0.3) Public Vision Suite sobre 11 benchmarks y 12.210 filas, con un contexto de hasta 32.768 tokens y soporte de hasta 4 imágenes en resolución nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 vision-language: encoder de visión de 27 capas + backbone de texto híbrido 3:1 GDN (linear attention) / full-attention de 64 capas, hidden_size=5120 |
| Parametros totales | 26.085.330.160 (26,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (sin truncación) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards + `readout.safetensors`), bfloat16, ~52,2 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5 vision-language, compuesto por un encoder de visión de 27 capas y un backbone de texto de 64 capas con atención híbrida en proporción 3:1 entre capas de atención lineal GDN (gated delta-net) y capas de atención completa. La innovación clave es que las capas de atención completa operan de forma no causal (bidireccional) mediante `sdpa`, mientras que la recurrencia GDN mantiene su naturaleza causal. La cabeza LM se reemplaza por un readout lineal sin sesgo `Linear(5120, 255)` inicializado desde la cabeza LM base, y el pooling se realiza sobre el último token (`last_hidden_state[:, -1]`). Las 255 filas del readout corresponden a códigos de respuesta de un solo token (A–Z, AA–JT) definidos en `decision_config.json`.

El entrenamiento se realizó sobre datasets de decisión multimodales y de texto que cubren los tres tipos de tarea estructurada (`choice`, `noul`, `score`), optimizando con entropía cruzada sobre etiquetas suaves a través de los 255 códigos, manteniendo el encoder de visión congelado y aplicando después una calibración de temperatura sobre un conjunto held-out (T = 0.9020). El autor declara higiene de datos: comparó por hash SHA-256 exacto las imágenes de entrenamiento con las 12.784 ocurrencias de imagen (10.492 hashes distintos) del suite público de evaluación, sin coincidencias. La formulación de scoring es `logits = readout(last_hidden_state[-1])[:N]` y `probs = softmax(logits / T)`.

## Capacidades

- Clasificación y selección de decisiones multimodales en un solo forward pass no autorregresivo, con entre 1 y 255 opciones candidatas.
- Tres modos de decisión: `choice` (opción múltiple), `noul` (sí/no binario) y `score` (niveles de rúbrica ordenados con valor esperado).
- Probabilidades calibradas por temperatura (T = 0.9020), aptas para umbrales y abstención.
- Comprensión de documentos e infografías (InfographicVQA 99,18%, KIE 95,66%).
- Selección de acciones de interfaz de usuario (Mind2Web 93,42%).
- Razonamiento espacial y composicional multi-imagen (Winoground 93,88%, CV-Bench 89,25%, BLINK 86,78%).
- Aceptación de estado estructurado o en texto como contexto de la decisión.
- Procesamiento de hasta 4 imágenes en resolución nativa (máximo 1.638.400 píxeles por imagen).
- No soporta tool calling, generación de texto libre ni razonamiento agéntico multi-paso: es un clasificador, no un generador.

## Casos de uso

- Moderación de contenido multimodal: el modelo puede clasificar pares imagen-texto contra rúbricas de política en un único paso (80,54% en Hateful Memes), devolviendo probabilidad calibrada para fijar umbrales de revisión humana.
- Extracción de información de documentos: con 95,66% en KIE (CORD+FUNSD) y 99,18% en InfographicVQA, resulta adecuado para validar campos extraídos por OCR contra opciones candidatas y decidir si un documento es conforme.
- Automatización de agentes de interfaz: con 93,42% en Mind2Web, puede seleccionar la siguiente acción (clic, campo, elemento) entre un conjunto de candidatos del DOM a partir de una captura y un estado estructurado.
- Enrutamiento y triaje de tickets con imagen adjunta: dado un estado textual y una imagen, elegir entre categorías de departamento o niveles de prioridad con distribución de probabilidad para escalado.
- Evaluación automática con rúbrica: usar el modo `score` para asignar niveles ordenados a respuestas o artefactos multimodales, obteniendo un valor esperado en lugar de una etiqueta dura.
- Verificación de consistencia visual: comprobar si dos imágenes y una afirmación son compatibles (Winoground 93,88%) para control de calidad en pipelines de generación de imágenes.
- Filtrado previo en pipelines RAG multimodales: decidir si un documento recuperado es relevante para una consulta antes de invocar un generador, reduciendo coste y latencia.

## Benchmarks y rendimiento

Evaluación sobre Decision Index (Edition 0.3) Public Vision Suite, 12.210 filas, 11 benchmarks, resolución nativa con tope de 1.638.400 píxeles por imagen y `max_length=32.768`.

| Benchmark | Filas | Precisión | Skill | Peso |
|---|---:|---:|---:|---:|
| CV-Bench | 2.038 | 89,25% | 82,27% | 1,00 |
| BLINK | 961 | 86,78% | 79,54% | 1,00 |
| RealWorldQA | 589 | 84,55% | 74,75% | 1,00 |
| CharXiv | 532 | 84,77% | 79,70% | 1,00 |
| InfographicVQA | 244 | 99,18% | 98,91% | 1,00 |
| Mind2Web | 973 | 93,42% | 91,23% | 1,00 |
| Winoground | 800 | 93,88% | 87,75% | 1,00 |
| KIE (CORD+FUNSD) | 2.465 | 95,66% | 92,85% | 1,00 |
| Moderation (Hateful Memes) | 1.213 | 80,54% | 61,09% | 1,00 |
| R-Bench-M | 665 | 54,59% | 45,50% | 0,50 |
| MMMU-Pro vision | 1.730 | 54,05% | 47,29% | 0,25 |
| **Public Vision Index** | **12.210** | — | **80,27** | **9,75** |

Definiciones del autor: `Skill = (Accuracy - Chance) / (1 - Chance)` e `Public Vision Index = 100 * sum(Weight * Skill_clipped) / 9,75`. Medido en bfloat16 sobre 8 workers GPU con el runner de referencia PyTorch. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~52 GB de pesos más overhead de activaciones y KV; se recomienda al menos 80 GB por GPU para servicio cómodo.
- GPU recomendadas: A100 80GB, H100 80GB, H200; el checkpoint no cabe en GPUs de consumo de 24 GB en precisión nativa.
- Cuantización: no se publican recetas de cuantización; al ser un clasificador con readout de 255 vías, cuantizar requiere validar que la calibración de temperatura se mantiene.
- Despliegue: cargador propio `xing_decision.py` o stack de servicio `xing_vllm` (`serve_vllm.sh` / `vllm_decision.py`). No usar `AutoModelForCausalLM` ni bucles de generación causal estándar, ya que alteran la máscara de atención y cambian las predicciones.
- Latencia y throughput: no disponible (el autor destaca ausencia de latencia de generación por el forward pass único, sin cifras concretas).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables en la Decision Index ni en los benchmarks individuales reportados.

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Xing-VL2.0-Decision-20261208 | 26,09B | 32.768 | Clasificador multimodal no generativo | Apache-2.0 |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Generador VLM causal | no disponible |
| Alternativas de clasificación multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un generador de texto: no admite generación libre, tool calling, agentes ni razonamiento multi-paso. Usarlo como modelo causal produce predicciones incorrectas.
- Cargarlo con `AutoModelForCausalLM` o servirlo con un bucle de generación estándar altera la máscara de atención (pasa de bidireccional a causal) y cambia las predicciones; es obligatorio usar el loader o stack incluidos.
- Máximo 255 opciones candidatas y 4 imágenes por petición; las imágenes se limitan a 1.638.400 píxeles cada una y el prompt a 32.768 tokens.
- Idiomas soportados no declarados: el rendimiento multilingüe no está verificado.
- Riesgo de alucinación estructuralmente distinto al de un generador, pero persiste el riesgo de calibración defectuosa fuera de la distribución de entrenamiento; la temperatura T = 0.9020 se ajustó en held-out y puede no transferir a otros dominios.
- Sesgos: no se documentan análisis de sesgo; el benchmark de moderación (Hateful Memes, 61,09% de skill) sugiere margen de mejora en decisiones sensibles.
- Rendimiento modesto en MMMU-Pro vision (54,05%) y R-Bench-M (54,59%): no apto para razonamiento visual complejo de nivel experto.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` por posibles atribuciones heredadas del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validación independiente por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/XingChen-AGI/Xing-VL2.0-Decision-20261208
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del autor (XingChen-AGI): https://huggingface.co/XingChen-AGI
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
