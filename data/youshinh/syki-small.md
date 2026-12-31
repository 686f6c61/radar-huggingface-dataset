# youshinh/syki-small

## Resumen

syki-small es un modelo de lenguaje de 8.590.200.832 parámetros (unos 8,6 B) desarrollado por youshinh y distribuido en el Hub como cuantización GGUF del modelo base llm-jp/llm-jp-4.2-8b-thinking. Se trata de un fine-tuning con GRPO y RLVR orientado a un problema muy concreto y poco cubierto: el seguimiento fiel de restricciones de salida en japonés, como la unificación de terminaciones de frase (〜でしょう。, 〜である。, 〜ます。), la anotación de furigana (漢字（ひらがな）) sin errores ni redundancias, y la satisfacción simultánea de dos restricciones compuestas (estilo o estructura más límites de palabras prohibidas).

El modelo está pensado para inferencia local y offline en japonés e inglés, con una ventana de contexto de 8192 tokens en la configuración de referencia. Su relevancia práctica radica en que mejora de forma medible al modelo parental en estas tareas: +38,5 pt en sentence_unified_end, +13,3 pt en furigana, +12,50 pt en dos restricciones (k=2) sobre el conjunto sellado suite_test_v3 y +13,75 pt en suite_dev_v3, manteniendo capacidades generales razonables (JamC-QA 51,06%, JMMLU 79,76%, HumanEval 92,68%).

Se distribuye bajo licencia Apache 2.0 con un repositorio de 5,3 GB, y el autor reporta unos 82 tok/s en una RTX 4070 con el formato Q4_K_M (~4,94 GiB), lo que lo sitúa en el rango de modelos ejecutables en GPU de consumo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no disponible el detalle interno; base llm-jp-4.2-8b-thinking) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de referencia; no se documenta el máximo del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (imatrix); no se listan otras cuantizaciones en la información disponible |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de llm-jp/llm-jp-4.2-8b-thinking, un modelo de 8,6 B parámetros con modo de razonamiento ("thinking"). Sobre ese modelo base, youshinh aplica un fine-tuning de ajuste de instrucciones mediante GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR), según las etiquetas de la ficha. El entrenamiento se centra en recompensas deterministas de cumplimiento de restricciones: terminaciones de frase correctas, furigana sin errores y ausencia de palabras prohibidas.

La versión evaluada en los ejemplos es la variante v5_grpo2c_a075. El modelo incorpora la plantilla de razonamiento llm-jp-harmony-v1 de forma embebida, y el autor recomienda ejecutarlo con `reasoning_effort="low"` y con `repeat_penalty=1.0`, ya que el valor por defecto de 1,1 provoca bucles de repetición y degrada el cumplimiento de restricciones.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RLVR más allá de los nombres GRPO y RLVR.

## Capacidades

- Generación de texto en japonés e inglés con control fino de estilo y estructura de salida.
- Unificación de terminaciones de frase (por ejemplo, 〜でしょう。, 〜である。, 〜ます。) sin sufijos forzados ni terminaciones añadidas incorrectamente.
- Anotación automática de furigana con el formato 漢字（ひらがな）, sin corromper palabras ni anotar kana redundante.
- Cumplimiento simultáneo de dos restricciones compuestas (k=2): reglas de estilo o estructura junto con listas de palabras prohibidas.
- Razonamiento en modo "thinking" con etiquetas think, mediante la plantilla llm-jp-harmony-v1 y `reasoning_effort` configurable.
- Capacidades generales de conocimiento del mundo en japonés (JamC-QA 51,06%) y de preguntas multidisciplinares (JMMLU 79,76%).
- Generación de Markdown y contenidos prácticos en japonés (eval_60_v3 100,00%).
- Generación de código Python (HumanEval 92,68%).
- Formato conversacional compatible con plantilla de chat estilo OpenAI (endpoints_compatible).
- Ejecución local y offline con llama.cpp, llama-server y LM Studio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de material educativo infantojuvenil con furigana: el modelo produce texto japonés con anotación 漢字（ひらがな） consistente y sin errores de lectura, adecuado para libros escolares, fichas de lectura o contenido accesible para lectores tempranos.
- Contenido editorial con estilo forzado: redacción de artículos, notas de prensa o manuales donde todas las frases deben terminar con una forma fija (〜である。, 〜ましょう。, 〜でしょう。), por ejemplo para homogeneizar la voz de marca o cumplir guías editoriales estrictas.
- Prompts con listas de palabras prohibidas: generación de descripciones de producto, resúmenes legales o comunicados que deben evitar términos concretos (glosarios de compliance, palabras sensibles o jerga interna), cosa que el modelo cumple simultáneamente con reglas de formato.
- Atención al cliente en japonés con tono uniforme: respuestas multi-turno con estilo respetuoso y terminaciones consistentes, gestionables de forma local y sin enviar datos de clientes a terceros gracias a la ejecución offline.
- Asistentes personales y aplicaciones de escritorio fuera de línea: integración en aplicaciones locales con llama-server o LM Studio, aprovechando el formato conversacional y el rendimiento de ~82 tok/s en una RTX 4070.
- Generación de código Python en entornos privados: automatización de tareas de scripting o generación de snippets en herramientas internas, con HumanEval de 92,68% y sin exponer el código a servicios en la nube.
- Anotación y revisión de textos japoneses en pipelines de datos: normalización de terminaciones de frase y añadido masivo de furigana en corpus para entrenamiento o publicación.
- Evaluación y pruebas de prompts con restricciones: banco de pruebas local para comparar cómo distintos instructivos de formato se cumplen de forma determinista con temperatura 0,0.

## Benchmarks y rendimiento

| Benchmark | llm-jp-4.2-8b-thinking (Q4_K_M) | syki-small (Q4_K_M) | Diferencia |
|---|---|---|---|
| sentence_unified_end (suite) | no disponible | no disponible | +38,5 pt |
| furigana (suite) | no disponible | no disponible | +13,3 pt |
| suite_test_v3, k=2 (sellado) | no disponible | no disponible | +12,50 pt |
| suite_dev_v3, k=2 | no disponible | no disponible | +13,75 pt |
| JamC-QA | no disponible | 51,06% | no disponible |
| JMMLU | no disponible | 79,76% | no disponible |
| eval_60_v3 | no disponible | 100,00% | no disponible |
| HumanEval | no disponible | 92,68% | no disponible |
| Throughput (RTX 4070, Q4_K_M) | 80,6–82,2 tok/s (ejemplos) | 83,5–84,8 tok/s (ejemplos) | no disponible |

Las diferencias en cumplimiento de restricciones se midieron de forma determinista con temperatura 0,0, repeat_penalty 1,0, reasoning_effort "low" y máximo de 4096 tokens, comparando el modelo parental y syki-small bajo las mismas condiciones de llama-server (b12818, Vulkan, RTX 4070, -ngl 99, -c 8192). Para los conjuntos de restricciones no se publican las puntuaciones absolutas del modelo parental ni del fine-tuning, solo las diferencias.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,94 GiB con la cuantización Q4_K_M; el repositorio ocupa 5,3 GB en disco.
- GPU recomendadas: RTX 4070 (validada por el autor a ~82 tok/s con Q4_K_M) y, por requisito de memoria, cualquier GPU consumer con al menos 6–8 GB de VRAM; no se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con una tarjeta de al menos 6 GB de VRAM dedicados al modelo (margen recomendado de 8 GB para contexto de 8192 tokens y overhead).
- Opciones de despliegue: llama.cpp y llama-server (recomendado por el autor, con `--reasoning auto --reasoning-format deepseek`), LM Studio con backend llama.cpp. vLLM, Ollama y TGI no aparecen en la información disponible.
- Latencia y throughput: ~1,53–14,12 s por petición según longitud de salida, con 80,6–84,8 tok/s en RTX 4070 con Q4_K_M, temperatura 0,0 y max_tokens 4096.
- Ajuste de inferencia imprescindible: `repeat_penalty=1.0`; el autor advierte de que 1,1 provoca bucles de repetición y degrada el cumplimiento de restricciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-small (youshinh) | 8,59 B | 8192 tokens (config. de referencia) | JamC-QA 51,06%, JMMLU 79,76%, HumanEval 92,68%; +38,5 pt en unified_end y +13,3 pt en furigana respecto al parental | Apache 2.0 | GGUF en Hugging Face |
| llm-jp-4.2-8b-thinking (modelo base) | ~8,6 B (no detallado en la ficha) | no disponible | Puntuaciones absolutas no disponibles; falla en los tres ejemplos de restricciones frente a syki-small | no disponible | Disponible como base model; no se documenta su cuantización en esta ficha |
| Otros modelos japoneses de ~7–9 B para control de formato | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la única comparación cuantificada es contra el modelo parental llm-jp-4.2-8b-thinking en las tareas de cumplimiento de restricciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se centra en japonés e inglés, por lo que la calidad fuera de esos idiomas no está garantizada.
- Riesgo de alucinación: no se ha evaluado de forma específica en la información disponible; el RLVR sobre restricciones de formato no reduce por sí mismo el riesgo de afirmaciones incorrectas en conocimiento factual.
- Limitaciones de contexto e idioma: el contexto de referencia es de 8192 tokens; no se documenta el máximo real del modelo base. Los benchmarks de conocimiento en japonés son moderados (JamC-QA 51,06%).
- Riesgo de repetición: con `repeat_penalty=1.1` (valor por defecto común en muchos clientes) el autor reporta bucles de repetición y degradación de las restricciones.
- Dependencia de la plantilla: requiere un runtime que parsee la plantilla de razonamiento embebida llm-jp-harmony-v1 (llama-server b12818 o superior, LM Studio con backend llama.cpp, o la herramienta syki); en otros runtimes las etiquetas think pueden filtrarse a la salida.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base llm-jp-4.2-8b-thinking no se detalla en la información disponible; conviene verificarla antes de redistribuir.
- Caveats de producción: el modelo solo se distribuye en Q4_K_M; las métricas de rendimiento se han medido con temperatura 0,0 y una sola GPU (RTX 4070), sin datos de concurrencia ni de despliegue en servidores.
- Popularidad baja: 1 like y 1.879 descargas en el Hub en el momento de la consulta, lo que implica poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/youshinh/syki-small
- README en japonés: https://huggingface.co/youshinh/syki-small/blob/main/README.ja.md
- Repositorio del autor: https://github.com/youshinh/syki
- Modelo base: llm-jp/llm-jp-4.2-8b-thinking (en Hugging Face)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
