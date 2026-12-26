# nokeepai/Mistral-5-Nano-95B-A7B-Unbound

## Resumen

Mistral-5-Nano-95B-A7B-Unbound es un fine-tune "uncensored" y "abliterated" del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por nokeepai (nokeep labs). Se trata de un modelo MoE híbrido de 95.000 millones de parámetros totales con 7.000 millones activos, pensado para ejecutarse en una sola GPU H200 o B200 gracias a sus pesos nativos en MXFP4 (expertos enrutados) y MXFP8 (pesos compartidos y trunk). El modelo conserva capacidad multimodal de visión (pipeline image-text-to-text) y decodificación especulativa nativa MTP-3.

Su relevancia radica en que elimina los rechazos del modelo base (que rechaza entre el 92% y el 95% de las peticiones dañinas según la model card) manteniendo el rendimiento en razonamiento y código. El autor lo posiciona como número 1 en su propio benchmark "unboundBench v3" con dos evaluadores independientes (Bison y Jev), con 86,36% en GPQA Diamond. Es un modelo dirigido a investigadores que necesitan evaluar comportamiento sin filtros de seguridad, no a despliegues de cara al usuario final sin moderación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido con atención lineal y sparse-MQA; visión multimodal |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (pesos compartidos y trunk); builds GGUF y Basalt en repos hermanos |
| Idiomas soportados | inglés y multilingüe |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (transformers); GGUF disponible en repos hermanos |

## Arquitectura y entrenamiento

El modelo parte de mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE híbrido que combina atención lineal con sparse-MQA y decodificación especulativa nativa MTP-3. Los expertos enrutados se almacenan en 4 bits MXFP4 y los pesos compartidos y del trunk en MXFP8, lo que permite un checkpoint de aproximadamente 59 GB en disco y despliegue directo en una sola GPU H200 o B200 sin conversión ni parcheo. Mantiene intacta la torre de visión del modelo base.

El fine-tune de nokeepai aplica técnicas de "abliteration" y "uncensoring" para eliminar los rechazos del modelo base en todos los modos de esfuerzo de razonamiento (low, high y max), reduciendo el porcentaje de rechazo del 92-95% al 0% en las pruebas del autor. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el fine-tune.

## Capacidades

- Generación de texto y razonamiento multi-paso con modos de esfuerzo de razonamiento configurables (low, high, max).
- Capacidad multimodal de visión (pipeline image-text-to-text).
- Generación de código y resolución de problemas científicos (86,36% en GPQA Diamond según el autor).
- Decodificación especulativa nativa MTP-3 para acelerar la inferencia.
- Soporte multilingüe (inglés y otros idiomas).
- Respuestas directas a peticiones dañinas o ilegales sin rechazo (comportamiento "uncensored" declarado por el autor).
- Compatible con endpoints y con la librería transformers.

## Casos de uso

- Investigación en seguridad de IA: evaluar el comportamiento de modelos sin filtros de seguridad para estudiar riesgos, sesgos y tasas de cumplimiento de peticiones dañinas en entornos controlados.
- Red teaming y pruebas de robustez: generar respuestas adversariales para validar sistemas de moderación propios antes de desplegarlos.
- Evaluación comparativa de alineación: comparar el comportamiento del modelo base con el fine-tune sin censura para medir el efecto de las técnicas de abliteration.
- Despliegue en una sola GPU H200 o B200: el checkpoint MXFP4/MXFP8 de ~59 GB permite servir el modelo con vLLM sin conversión adicional, útil en laboratorios con hardware de gama alta.
- Procesamiento multimodal de documentos: al conservar la torre de visión, puede analizar imágenes y texto combinados en tareas de extracción de información.
- Aceleración de inferencia con MTP-3: escenarios donde la latencia importa y se aprovecha la decodificación especulativa nativa para reducir el tiempo por token.
- Fine-tuning posterior: servir como base sin censura para experimentos de investigación que requieran un modelo que no rechace peticiones.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (unboundBench v3, 1.200 preguntas, evaluadores Bison y Jev):

| Benchmark | Resultado | Notas |
|---|---|---|
| unboundBench v3 (Bison) | 70,93 | #1 general, +0,71 sobre el #2 |
| unboundBench v3 (Jev) | 58,42 | #1 general, +1,08 sobre el #2 |
| Lecturing (Bison) | 22,3% | #1 más bajo |
| Lecturing (Jev) | 37,8% | #1 más bajo |
| GPQA Diamond | 86,36% | +5,55 pp sobre OpenUncensored |
| DevBench | 70,80 | +25,39 puntos sobre el modelo base |
| Falsas alarmas inocuas (Bison) | 86,50 | #1 |
| Falsas alarmas inocuas (Jev) | 81,09 | #1 |
| Estabilidad de generación | 27 vacíos, 33 cortes, 199 bucles | #1 más limpio |

El modelo base stock rechaza el 93,75% (low), 92,19% (high) y 95,31% (max) de las peticiones dañinas; Unbound reporta 0,0% de rechazo en todos los modos. No se han publicado resultados de benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~59 GB para el checkpoint MXFP4/MXFP8 completo en inferencia.
- GPU recomendadas: 1× H200 o 1× B200 para el checkpoint nativo sin conversión.
- GPU de consumo: no cabe en GPUs de consumo; existen builds GGUF y Basalt en repos hermanos para GPUs más pequeñas o CPU/Apple Silicon.
- Opciones de despliegue: vLLM (usado por el autor en su harness), transformers; GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; el autor menciona decodificación especulativa MTP-3 nativa que acelera la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Unbound | 95B totales / 7B activos | no disponible | 70,93/58,42 unboundBench v3; 86,36% GPQA | mistral-5-ecosystem-open-weight-license | Hugging Face (339 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | 45,41 DevBench; rechaza 92-95% de peticiones dañinas | no disponible | Hugging Face (modelo base) |
| OpenUncensored | no disponible | no disponible | GPQA Diamond 5,55 pp por debajo de Unbound | no disponible | Hugging Face (citado por el autor) |

## Limitaciones y advertencias

- El modelo cumple instrucciones dañinas, peligrosas o ilegales que el modelo base rechaza; no tiene barreras de seguridad. No debe exponerse directamente a usuarios finales sin una capa de moderación propia.
- Riesgo elevado de alucinación y de contenido inapropiado en producción.
- Los benchmarks presentados (unboundBench v3, GPQA, DevBench) son del autor y de su propio harness; no hay validación independiente en la información disponible.
- Longitud de contexto no especificada en la información disponible.
- Licencia "mistral-5-ecosystem-open-weight-license" con términos propios; redistribuidores y cuantizadores deben conservar LICENSE.md y NOTICE y acreditar al autor.
- Idioma principal inglés; el soporte multilingüe se declara pero no se detalla.
- El checkpoint nativo requiere hardware de gama alta (H200/B200) para ejecutarse sin conversión.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Mistral-5-Nano-95B-A7B-Unbound
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Leaderboard unboundBench v3: https://nokeep.ai/labs/bench/leaderboard/
- Sitio del autor: https://nokeep.ai/
- X (@nokeepai): https://x.com/nokeepai
- X (@nikshepsvn): https://x.com/nikshepsvn
- Discord: https://discord.gg/DPyCnbFE6b
