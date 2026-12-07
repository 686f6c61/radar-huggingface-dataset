# superMohammad/Jameel-101M-Chat-ONNX

## Resumen

Jameel-101M-Chat-ONNX es la exportación a formato ONNX del modelo Jameel-101M-Chat, un modelo conversacional bilingüe árabe-inglés de 100,7 millones de parámetros entrenado desde cero por Mohammad Almalke. El modelo sigue una arquitectura de decodificador estilo Qwen3 y ha sido entrenado con un pipeline completo de preentrenamiento (2.000 millones de tokens), ajuste supervisado (317.000 conversaciones) y optimización por preferencias directas (DPO, 41.000 pares). Esta versión ONNX está específicamente empaquetada para Transformers.js, lo que permite ejecutar el modelo localmente en CPU tanto en Node.js como en el navegador, sin necesidad de servidor.

La relevancia de esta ficha reside en su orientación a entornos de borde (edge): con solo 102 MB en cuantización de 8 bits, el modelo es capaz de generar entre 170 y 240 tokens por segundo en CPU de escritorio, lo que lo convierte en una opción viable para aplicaciones web que requieran generación de texto bilingüe sin depender de infraestructura en la nube. El modelo incluye caché de clave/valor (key/value cache) en ambos archivos ONNX y plantilla de chat ChatML en el tokenizer.

Se trata, no obstante, de un modelo de investigación y educación: con 101 millones de parámetros, su conocimiento del mundo es limitado y el propio autor advierte de que frecuentemente produce hechos incorrectos. No debe emplearse como fuente fiable de información en producción sin supervisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Qwen3 (transformer denso) |
| Parametros totales | 100,7 M |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | float32 (fp32) y 8 bits dinámica sin signo por canal (q8) |
| Idiomas soportados | Árabe (árabe estándar moderno) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx fp32, model_quantized.onnx q8) |
| Capas | 12 |
| Tamano oculto | 768 |
| Atencion | GQA (12 cabezas de consulta / 4 cabezas KV) |
| FFN | SwiGLU con dimensión 2.048 |
| Vocabulario | 16.384 (BPE a nivel de byte) |
| Tamano del repo | 0,5 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de decodificador transformer denso de estilo Qwen3, con 12 capas, tamaño oculto de 768, atención con consultas agrupadas (GQA) de 12 cabezas de consulta y 4 cabezas de clave/valor, y una capa feed-forward SwiGLU de dimensión 2.048. El vocabulario es de 16.384 tokens con tokenización BPE a nivel de byte. El entrenamiento se realizó con MaxText sobre una única GPU RTX 3090, en tres fases: preentrenamiento con 2.000 millones de tokens, ajuste supervisado con 317.000 conversaciones y DPO con 41.000 pares de preferencias. El checkpoint final en JAX (MaxText) se convirtió a `Qwen3ForCausalLM` en float32 y posteriormente se exportó a ONNX con Optimum usando la tarea `text-generation-with-past`, lo que incorpora caché de clave/valor para evitar recalcular el prompt en cada token.

La innovación técnica más destacable de esta ficha es el proceso de cuantización: se empleó cuantización dinámica de ONNX Runtime con pesos de 8 bits sin signo (QUInt8) y una escala por canal de salida. El autor documenta que la cuantización con 8 bits con signo (el preset `optimum-cli onnxruntime quantize --avx2`) provocaba desbordamiento en los kernels enteros AVX2 y empeoraba el bits por byte en inglés alrededor de un 16 %, mientras que la configuración sin signo por canal solo cuesta aproximadamente un 2 %. Las herramientas utilizadas fueron Optimum ONNX 0.1.0, ONNX Runtime 1.32.0, ONNX 1.23.2 y Transformers.js 4.3.2.

## Capacidades

- Generación de texto conversacional multi-turno en árabe e inglés, con plantilla de chat ChatML.
- Comprensión y generación en árabe estándar moderno e inglés; cobertura limitada de dialectos árabes.
- Ejecución local en CPU en Node.js y en el navegador mediante Transformers.js, sin servidor.
- Inferencia con caché de clave/valor (`text-generation-with-past`), lo que acelera la generación token a token.
- Decodificación greedy recomendada con `repetition_penalty: 1.2` para mitigar la repetición; parada en `<|im_end|>`.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- No incluye ajuste de seguridad (safety tuning).

## Casos de uso

- Asistentes conversacionales embebidos en páginas web: el modelo se carga directamente en el navegador vía CDN de Transformers.js y responde en árabe o inglés sin enviar datos a un servidor, lo que resulta adecuado para demos interactivas y prototipos de chat.
- Aplicaciones de escritorio o CLI en Node.js: con 102 MB en q8 y 170–240 tokens/s en CPU, puede integrarse en herramientas de línea de comandos o apps de escritorio que requieran generación de texto bilingüe sin GPU.
- Educación y experimentación con modelos de lenguaje: su tamaño reducido y su licencia Apache 2.0 lo hacen idóneo para cursos, talleres y pruebas de concepto sobre entrenamiento, cuantización y despliegue en el borde.
- Generación de respuestas cortas en árabe estándar: para tareas de formato conversacional (consejos breves, plantillas de texto, respuestas guiadas) donde no se requiera precisión factual.
- Prototipado de interfaces de chat bilingües: permite validar UX y flujos conversacionales en árabe e inglés antes de migrar a un modelo mayor.
- Filtrado o clasificación ligera por generación: puede emplearse para producir etiquetas o resúmenes muy cortos en entornos con recursos limitados, siempre con validación humana.
- Pruebas de cuantización y comparación fp32 vs q8: el repositorio documenta métricas de bits por byte que sirven como referencia para evaluar el impacto de la cuantización en modelos pequeños.

## Benchmarks y rendimiento

El autor publica métricas de bits por byte sobre 200 conversaciones reservadas por idioma (prompt + respuesta preferida, ventanas de 512 tokens; menor es mejor). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Modelo | Árabe | Inglés |
|---|---|---|
| Original (MaxText, GPU) | 0,950 | 1,219 |
| ONNX fp32 (Transformers.js, CPU) | 0,945 | 1,220 |
| ONNX q8 (Transformers.js, CPU) | 0,960 | 1,250 |

El modelo fp32 ONNX coincide con el original MaxText, lo que confirma la corrección de la exportación; la cuantización de 8 bits supone un coste de aproximadamente 1,5–2,5 %. En cuanto a velocidad, se reportan unos 170–240 tokens nuevos por segundo con q8 en Node.js sobre un AMD Ryzen 9 5950X (solo CPU, tamaño de lote 1).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para inferencia en CPU.
- Memoria RAM: el archivo q8 ocupa 102 MB y el fp32 403 MB; con overhead de runtime, basta con menos de 1 GB de RAM para q8.
- GPU recomendadas: no aplica; el autor lo ejecutó en CPU (AMD Ryzen 9 5950X). Cualquier GPU compatible con ONNX Runtime podría usarse, pero no se documentan requisitos ni rendimiento en GPU.
- Cabe en cualquier equipo de consumo: portátiles, navegadores y dispositivos con Node.js.
- Opciones de despliegue: Transformers.js (Node.js y navegador vía CDN), ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 170–240 tokens/s con q8 en CPU de escritorio (Ryzen 9 5950X, lote 1); no se publican datos para otros procesadores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. A continuación se comparan características técnicas con alternativas de tamaño similar, indicando cuando un dato no está disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Jameel-101M-Chat-ONNX | 100,7 M | 2.048 | Árabe, inglés | Apache 2.0 | ONNX |
| Qwen2.5-0.5B | 0,5 B | 32.768 | Multilingüe | Apache 2.0 | safetensors, GGUF, ONNX |
| SmolLM2-135M | 135 M | 8.192 | Inglés (principalmente) | Apache 2.0 | safetensors, GGUF, ONNX |
| TinyLlama-1.1B | 1,1 B | 2.048 | Inglés (principalmente) | Apache 2.0 | safetensors, GGUF |

Los datos de rendimiento comparativo (MMLU, HumanEval, etc.) no están disponibles en la información proporcionada para Jameel-101M-Chat-ONNX.

## Limitaciones y advertencias

- Alucinación de hechos: el autor advierte explícitamente de que el modelo afirma con frecuencia datos incorrectos; no debe usarse como fuente fiable.
- Aritmética y traducción débiles: rendimiento limitado en cálculo y en traducción entre idiomas.
- Repetición sin penalización: sin `repetition_penalty` el modelo tiende a repetirse, por lo que se recomienda decodificación greedy con penalización 1.2.
- Contexto corto: ventana de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Cobertura limitada de dialectos árabes: solo árabe estándar moderno; los dialectos regionales no están bien cubiertos.
- Sin ajuste de seguridad: no se ha aplicado safety tuning, por lo que puede generar contenido inapropiado.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo pequeño entrenado con datos no detallados en esta ficha, pueden aparecer sesgos de los corpus de preentrenamiento y SFT.
- Cuantización q8 ligeramente menos precisa que fp32 (coste de aproximadamente 1,5–2,5 % en bits por byte).
- Licencia Apache 2.0 permite uso comercial, pero el autor lo describe como modelo de investigación y educación; el uso en producción requiere validación adicional.
- No soporta tool calling, agentes, visión ni audio.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/superMohammad/Jameel-101M-Chat-ONNX
- Modelo base: https://huggingface.co/superMohammad/Jameel-101M-Chat
- GitHub del autor: https://github.com/superMohammad
- LinkedIn del autor: https://www.linkedin.com/in/mohammad-almalke
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
