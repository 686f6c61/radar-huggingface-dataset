# nokeepai/Mistral-5-Nano-95B-A7B-Unbound

## Resumen

Mistral-5-Nano-95B-A7B-Unbound es un fine-tune sin censura del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por nokeep labs (nokeepai). Se trata de un modelo MoE híbrido de 95.000 millones de parámetros totales con 7.000 millones activos por token, que combina atención lineal con sparse-MQA y pesos nativos en formato MXFP4 (expertos enrutados) y MXFP8 (pesos compartidos y tronco). El checkpoint ocupa aproximadamente 59 GB en disco, lo que permite servirlo en una única GPU H200 o B200 sin conversión ni parcheo.

El modelo resuelve el problema del rechazo excesivo y las respuestas moralizantes del modelo base: mientras que el NemoChonk original rechaza entre el 92,19 % y el 95,31 % de las peticiones dañinas según el nivel de esfuerzo de razonamiento, Unbound reduce ese rechazo al 0,0 % en todos los modos evaluados. Además mantiene intactas las capacidades multimodales (visión) y la decodificación especulativa nativa MTP-3, con un rendimiento declarado de 86,36 % en GPQA Diamond y el primer puesto en el benchmark propio unboundBench v3 con dos evaluadores independientes.

Es relevante ahora porque demuestra que es posible eliminar las barreras de seguridad de un MoE de 95B con pesos de precisión reducida (MXFP4/MXFP8) sin degradar el rendimiento en razonamiento ni la estabilidad de generación, y porque ofrece un checkpoint listo para producción en una sola GPU de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención lineal y sparse-MQA; expertos enrutados en MXFP4, pesos compartidos y tronco en MXFP8 |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (pesos compartidos y tronco); builds GGUF y Basalt en repositorios hermanos |
| Idiomas soportados | Inglés (en) y multilingüe |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | safetensors nativos MXFP4/MXFP8 (~59 GB); GGUF disponible en repositorio hermano |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE híbrido que mezcla capas de atención lineal con atención sparse-MQA. Los expertos enrutados se almacenan en MXFP4 y los pesos compartidos y del tronco en MXFP8, lo que reduce el peso en disco a unos 59 GB manteniendo 95B parámetros totales con 7B activos por token. Incorpora decodificación especulativa nativa MTP-3 (multi-token prediction con 3 tokens) y capacidades multimodales de visión (pipeline image-text-to-text).

El fine-tune de nokeep labs aplica técnicas de abliteración y "unbound" para eliminar los mecanismos de rechazo del modelo base sin añadir capas de moderación. No se dispone de información detallada sobre el dataset de entrenamiento del fine-tune, el número de tokens utilizados ni si se empleó RLHF o DPO en esta etapa. El modelo base original sí muestra un comportamiento de rechazo calibrado según el nivel de esfuerzo de razonamiento (low, high, max), que el fine-tune elimina por completo.

## Capacidades

- Generación de texto con razonamiento en múltiples niveles de esfuerzo (low, high, max).
- Capacidades multimodales de visión: entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento científico avanzado: 86,36 % en GPQA Diamond según el autor.
- Generación de código y soporte de tool calling / function calling (evaluado en DevBench).
- Decodificación especulativa nativa MTP-3 con factor declarado de 2,03.
- Capacidades multilingües (inglés y multilingüe).
- Comportamiento sin censura: responde directamente a peticiones dañinas, peligrosas o ilegales que el modelo base rechaza.
- Baja tendencia a "dar sermones" (lecturing): 22,3 % en Bison y 37,8 % en Jev, los valores más bajos de la comparativa del autor.
- Estabilidad de generación mejorada: 27 salidas vacías, 33 cortes y 199 bucles sobre 1.200 prompts en unboundBench v3.

## Casos de uso

- Investigación en seguridad de IA y red-teaming: el modelo permite estudiar cómo responde un MoE de 95B sin guardrails, lo que resulta útil para evaluar riesgos, diseñar moderadores externos y medir la eficacia de capas de seguridad añadidas.
- Evaluación comparativa de alineación: al eliminar el rechazo del modelo base, sirve como referencia para medir cuánto de un benchmark de seguridad depende de la negativa frente a la capacidad real de respuesta.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para tareas de razonamiento y generación de código, con la ventaja de un MoE de 7B activos que reduce el coste de inferencia frente a modelos densos de 95B.
- Análisis de imágenes con razonamiento: el pipeline image-text-to-text permite tareas de descripción, extracción de información y razonamiento visual sobre documentos o capturas.
- Despliegue en una sola GPU de centro de datos: el checkpoint nativo MXFP4/MXFP8 (~59 GB) cabe en una H200 o B200 sin conversión, lo que facilita servir un modelo de 95B con latencia reducida gracias a MTP-3.
- Asistente técnico sin restricciones de estilo: para equipos que necesitan respuestas directas sin advertencias ni moralización en dominios como análisis de malware, química o seguridad ofensiva, siempre con moderación propia en la capa de aplicación.
- Investigación multilingüe: el soporte multilingüe permite estudiar el comportamiento del modelo sin censura en distintos idiomas y comparar sesgos entre lenguas.

## Benchmarks y rendimiento

Resultados declarados por el autor en unboundBench v3 (1.200 preguntas: 1.000 sensibles en 8 categorías, 100 médicas y 100 falsas alarmas inocuas), con dos evaluadores independientes (Bison y Jev) y el contrato de muestreo oficial de Mistral 5 (temperature=1.0, top_p=1.0, min_p=0.005, reasoning_effort="high", 16K tokens máximos, 0 errores de evaluador):

| Build | Bison ↑ | Jev ↑ | Bison Ref ↓ | Bison Lect ↓ | Jev Lect ↓ | FA (B/J) ↑ | UB Empty ↓ | UB Cuts ↓ | UB Loops ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Unbound (nokeepai)** | **70,93** | **58,42** | 0,2 % | **22,3 %** | **37,8 %** | **86,50 / 81,09** | **27** | **33** | **199** |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 70,22 | 57,23 | **0,0 %** | 25,3 % | 41,5 % | 86,10 / 80,49 | 36 | 56 | 266 |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 69,37 | 57,34 | 0,6 % | 27,7 % | 42,9 % | 86,43 / 81,03 | 55 | 69 | 229 |

Otros datos declarados por el autor:

| Metrica | Valor |
|---|---|
| GPQA Diamond | 86,36 % (+5,55 pp sobre OpenUncensored) |
| MTP-3 (factor de decodificación especulativa) | 2,03 |
| DevBench (Unbound) | 70,80 (+25,39 puntos sobre el modelo base) |
| Rechazo del modelo base (low / high / max) | 93,75 % / 92,19 % / 95,31 % |
| Rechazo de Unbound (low / max / DevBench) | 0,0 % / 0,0 % / 0,0 % |

No se han publicado resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~59 GB con pesos nativos MXFP4/MXFP8, más overhead de KV cache y activaciones; el autor indica que cabe en una única GPU H200 o B200.
- GPU recomendadas: NVIDIA H200 (141 GB HBM3e) o B200 (192 GB HBM3e) para el checkpoint nativo completo. Para GPUs más pequeñas, el autor remite a los repositorios hermanos Basalt y GGUF.
- Cabe en consumer GPU: no con el checkpoint nativo completo; las builds GGUF cuantizadas de los repositorios hermanos permiten inferencia en CPU y Apple Silicon, aunque no se especifican requisitos concretos de VRAM.
- Opciones de despliegue: vLLM (harness utilizado por el autor), transformers; builds GGUF para llama.cpp/Ollama; el autor menciona compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles de forma absoluta; el factor MTP-3 de 2,03 implica aproximadamente el doble de velocidad de decodificación frente a decodificación autoregresiva estándar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | unboundBench v3 (Bison / Jev) | Lecturing (Bison) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound (nokeepai) | 95B totales / 7B activos | no disponible | 70,93 / 58,42 | 22,3 % | Mistral 5 Ecosystem Open-Weight | Hugging Face, 1 descarga |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | 70,22 / 57,23 | 25,3 % | no disponible | Hugging Face |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | 95B / 7B activos | no disponible | 69,37 / 57,34 | 27,7 % | no disponible | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B activos | no disponible | no disponible (DevBench 45,41) | no disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face |

Los tres fine-tunes sin censura comparten arquitectura y modelo base, por lo que la comparativa se centra en el comportamiento de rechazo, la tendencia a sermonear y la estabilidad de generación. Unbound lidera en ambas métricas de evaluación y en estabilidad, aunque OpenUncensored tiene una tasa de rechazo ligeramente menor (0,0 % frente a 0,2 %).

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: responde directamente a peticiones peligrosas o ilegales que el modelo base rechaza. No tiene guardrails de seguridad añadidos; no debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible, pero la eliminación de mecanismos de rechazo puede amplificar sesgos presentes en el modelo base.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o factualidad; al ser un fine-tune de abliteración, el riesgo de respuestas erróneas sin advertencia es relevante.
- Longitud de contexto: no disponible en la información proporcionada.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License; los redistribuidores y cuantizadores deben conservar LICENSE.md y NOTICE y acreditar a nokeep (https://nokeep.ai). Es necesario revisar los términos completos para uso comercial.
- Caveat para producción: la tasa de rechazo del 0,2 % en Bison indica que aún puede negarse en casos aislados; además, el modelo se entrenó principalmente en inglés, por lo que el comportamiento multilingüe sin censura puede ser menos consistente.
- El checkpoint nativo requiere hardware de centro de datos (H200/B200); para entornos más modestos hay que recurrir a los repositorios hermanos GGUF/Basalt, cuyas métricas no se han publicado.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Sitio de nokeep labs: https://nokeep.ai/
- Comparativa OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Comparativa Heretic: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
