# sl-hapy/Salist-Pocket-2B

## Resumen

Salist Pocket 2B es un modelo multimodal de 2.200 millones de parámetros desarrollado por sl-hapy (Salist Labs), diseñado específicamente para ejecución totalmente offline en dispositivos móviles Android mediante el formato LiteRT-LM de Google. Su foco principal es el idioma persa (farsi), con soporte secundario de inglés, y combina comprensión de texto e imagen en un único paquete INT8 de 2,12 GiB.

El modelo emplea una arquitectura híbrida de 24 capas en la que 18 capas usan Gated DeltaNet (atención lineal con estado recurrente de tamaño constante) y 6 capas usan atención completa con GQA. Esta combinación 3:1 permite mantener un consumo de memoria O(1) a medida que crece la conversación, lo que resulta crítico en hardware móvil. Declara una ventana de contexto de 262.144 tokens y un vocabulario BPE de 248.320 tokens optimizado para persa.

Su relevancia radica en ser, según el autor, el primer modelo persa multimodal empaquetado en LiteRT-LM para móvil, con capacidades de tool calling, modo de razonamiento controlable y visión 512×512. La licencia Polyform Strict 1.0.0 limita severamente el uso comercial, lo que condiciona su aplicabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas Gated DeltaNet (atención lineal) + 6 capas de atención completa con GQA |
| Parametros totales | 2.2B (aproximadamente 2.278 millones según el tamaño del paquete) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | INT8 (texto y visionero); no se documentan otras cuantizaciones |
| Idiomas soportados | Persa (fa), inglés (en) |
| Licencia | Polyform Strict 1.0.0 (license_name: polyform-strict-1.0.0) |
| Formato de pesos | LiteRT-LM (`.litertlm`), archivo único `Salist-Pocket-vl-int8.litertlm` de 2,12 GiB |

## Arquitectura y entrenamiento

La arquitectura consta de 24 capas: 18 capas de Gated DeltaNet con atención lineal de estado recurrente fijo (gates de entrada, olvido y salida, convolución causal depthwise con kernel=4, 16 cabezas de clave y valor con head_dim=128) y 6 capas de atención completa en las posiciones 4, 8, 12, 16, 20 y 24. La atención completa usa GQA con 8 cabezas de consulta sobre 2 cabezas KV de dimensión 256, reduciendo el KV cache aproximadamente 4×, con embeddings rotatorios parciales (25% de las dimensiones, theta=10.000.000). La red feed-forward es SwiGLU (2.048 → 6.144 → 2.048 con SiLU) con pre-normalización RMSNorm (eps=1e-6) para estabilidad en INT8, e incluye una capa de predicción multi-token (MTP).

El vocabulario es BPE de 248.320 tokens con embedding compartido entrada/salida. El visionero procesa imágenes de 512×512 píxeles, las divide en parches y las comprime en 196 tokens visuales que se inyectan directamente en el modelo de lenguaje. El entrenamiento consistió en preentrenamiento continuado y ajuste fino sobre persa e inglés; la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Sí se menciona un dataset de benchmarks persa propio de 150 prompts.

## Capacidades

- Generación de texto en persa e inglés con soporte de modo de razonamiento controlable (etiquetas think).
- Comprensión de imágenes 512×512: OCR en persa, análisis de gráficos y comprensión de escenas.
- Tool calling / function calling estructurado, con salidas en formato estructurado.
- Razonamiento multi-paso orientado a agentes.
- Ejecución totalmente offline en dispositivo, sin cuenta, sin API key y sin conexión.
- Contexto largo de 262.144 tokens con consumo de memoria constante gracias a las capas lineales.
- Capacidades multilingües limitadas a persa e inglés.

## Casos de uso

- Asistente móvil offline en persa: el modelo se ejecuta dentro de Google AI Edge Gallery en Android, gestionando conversaciones multi-turno sin salir del dispositivo, lo que protege la privacidad de prompts, imágenes y documentos.
- OCR y digitalización de documentos persas: con visión 512×512 y 196 tokens visuales por imagen, puede extraer texto de capturas o fotos en el propio teléfono, útil en entornos sin conectividad.
- Automatización de tareas con tool calling: los resultados reportados (97,1% de ejecución correcta de herramientas en el benchmark persa) lo hacen adecuado para flujos que invocan funciones locales (calendario, contactos, APIs del sistema) en apps Android.
- Análisis de gráficos y capturas financieras: la comprensión de imagen permite interpretar gráficos y tablas en persa para resúmenes locales.
- Atención al cliente en persa con contexto largo: la ventana de 262.144 tokens y el estado O(1) permiten mantener historiales extensos de conversación con memoria acotada en dispositivos de gama media.
- Educación y tutoría cultural: el benchmark de razonamiento y cultura persa (60%) y de refranes e idiomas (40%) lo orientan a asistencia educativa local sobre cultura y lenguaje persas.
- Procesamiento de documentos privados en campo: investigadores o periodistas pueden analizar imágenes y textos sensibles sin conexión ni servidores externos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto propio de 150 prompts persas, comparado con Qwen3.5 2B, Diba-mini y LFM3 2B en condiciones idénticas:

| Benchmark | Salist Pocket (2.2B) | Qwen3.5 2B | Diba-mini (~2B) | LFM3 2B |
|---|---|---|---|---|
| Puntuación total (150 prompts) | 74,7% | 56,0% | 22,0% | 15,3% |
| Seguimiento de instrucciones persa (50) | 70,0% | 80,0% | 18,0% | 10,0% |
| Conjunto de herramientas persa (50) | 94,0% | 30,0% | 30,0% | 30,0% |
| ↳ Ejecución correcta de herramientas (35) | 97,1% | 0,0% | 0,0% | 0,0% |
| ↳ Autocontrol sin herramienta (15) | 86,7% | 100,0% | 100,0% | 100,0% |
| Razonamiento y cultura persa (50) | 60,0% | 58,0% | 18,0% | 6,0% |
| ↳ Matemáticas y lógica persa (15) | 80,0% | 86,7% | 46,7% | 0,0% |
| ↳ Refranes e idiomas (15) | 40,0% | 40,0% | 0,0% | 6,7% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el paquete INT8 ocupa 2,12 GiB; en móvil requiere aproximadamente esa cantidad de RAM libre para el modelo más el estado recurrente y el KV cache de las 6 capas de atención completa.
- GPU recomendadas: no aplica para el despliegue principal (móvil); para inferencia en servidor no se documentan requisitos.
- Cabe en GPU de consumo: el tamaño (2,12 GiB INT8) es compatible con GPUs de consumo, aunque el formato LiteRT-LM está orientado a Android y no se documenta despliegue en GPU de escritorio.
- Opciones de despliegue: Google AI Edge Gallery en Android (método oficial); el formato `.litertlm` no es compatible directamente con vLLM, llama.cpp, Ollama o TGI según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación benchmark persa (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salist Pocket 2B | 2.2B | 262.144 | 74,7% | Polyform Strict 1.0.0 | Hugging Face (LiteRT-LM) |
| Qwen3.5 2B | 2.2B | no disponible | 56,0% | no disponible | no disponible |
| Diba-mini | ~2B | no disponible | 22,0% | no disponible | no disponible |
| LFM3 2B | 2B | no disponible | 15,3% | no disponible | no disponible |

La comparativa se basa exclusivamente en el benchmark propio del autor; no hay datos independientes que permitan validar estos resultados.

## Limitaciones y advertencias

- La licencia Polyform Strict 1.0.0 restringe severamente el uso comercial; es imprescindible revisar los términos antes de cualquier despliegue en producción.
- El benchmark es propio del autor (150 prompts persas) y no ha sido validado de forma independiente; los resultados pueden estar sesgados hacia las capacidades entrenadas.
- El seguimiento de instrucciones en persa (70%) queda por debajo de Qwen3.5 2B (80%), y el autocontrol sin herramienta (86,7%) también es inferior al 100% de los competidores.
- El rendimiento en refranes e idiomas persas es bajo (40%), lo que limita su uso en tareas culturales finas.
- Riesgo de alucinación no cuantificado; no se documentan evaluaciones de factualidad.
- Idiomas limitados a persa e inglés; no hay soporte documentado de castellano ni de otras lenguas.
- El formato LiteRT-LM limita el despliegue a Android mediante Google AI Edge Gallery; no se documentan alternativas de servidor.
- No se detallan sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO).
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B
- Dataset de benchmarks persa: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Repositorio GitHub y web: https://github.com/sl-HapY/salist-pocket
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
