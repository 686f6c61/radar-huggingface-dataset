# Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp-MLX-8bit

## Resumen

Qwen3.5-0.8B-Japanese-Exp-MLX-8bit es una cuantización de 8 bits en formato MLX de un modelo experimental de visión y lenguaje de la familia Qwen3.5, publicado por Yukito-LMlab. El modelo base ha sido sometido a preentrenamiento continuado y ajuste conversacional en japonés, y esta variante empaqueta los pesos en un único archivo MLX pensado para ejecutarse en Apple Silicon mediante la librería mlx-vlm. Se trata de un modelo de tipo image-text-to-text que acepta tanto texto como imágenes como entrada.

Con 852.985.920 parámetros totales, es un modelo de escala reducida (sub-1000 millones) orientado explícitamente a experimentación e investigación, no a producción. La model card advierte de que persisten respuestas erróneas, expresiones poco naturales y repeticiones, y desaconseja su uso en ámbitos de alta exigencia de seguridad o exactitud factual (médico, legal, financiero, emergencias). Su relevancia actual es la de servir como banco de pruebas ligero de un modelo multimodal japonés-inglés ejecutable en hardware de consumo Apple.

La licencia es Apache 2.0, los idiomas declarados son japonés e inglés, y la cuantización es de tipo afín de 8 bits con group size 64, aplicada sobre la parte lingüística mientras el codificador visual y la proyección se mantienen en coma flotante dentro del modelo integrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje) de la familia Qwen3.5; arquitectura exacta no disponible |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afín de 8 bits, group size 64 (solo parte lingüística; codificador visual y proyección en coma flotante) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); archivo model.safetensors de 1.001.181.848 bytes (954,80 MiB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de la familia Qwen3.5 con capacidad de visión y lenguaje, empaquetado para MLX con la librería mlx-vlm. El modelo base incorpora preentrenamiento continuado en japonés y ajuste conversacional, según la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable de esta variante es el proceso de cuantización: se aplica cuantización afín de 8 bits con group size 64 sobre la parte lingüística, mientras que el codificador visual y la proyección se conservan como pesos en coma flotante dentro del modelo integrado. Los 36 tensores originales en FP32 (coeficientes de decaimiento y pesos de normalización de atención lineal) se mantienen en F32 con coincidencia exacta verificada, y el resto de pesos normales se convirtieron desde BF16. El paquete incluye tokenizer, plantilla de chat y configuración de preprocesado de imagen, de modo que no se requiere un fichero separado de proyector visual. No se incluye cabeza de predicción adicional para decodificación especulativa.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Comprensión de imágenes y respuesta en formato texto (image-text-to-text).
- Modo de razonamiento o "thinking" activable mediante `--enable-thinking`; el modo estándar es sin thinking.
- Descripción de imágenes (color, forma) en japonés, según las pruebas de humo publicadas.
- Cálculo aritmético con etiquetas think y respuesta final.
- Control de formato de respuesta (estilo, listas, ausencia de Markdown) en parte de los casos probados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en japonés sobre Mac: el modelo puede mantener diálogos multi-turno en japonés con un consumo de memoria moderado en Apple Silicon, adecuado para validar flujos antes de migrar a modelos mayores.
- Investigación en cuantización MLX: sirve como caso de estudio reproducible de cuantización afín 8 bits con group size 64 y conservación selectiva de tensores en FP32, útil para analizar el impacto de la cuantización en modelos multimodales pequeños.
- Descripción de imágenes sencillas en japonés: tareas de etiquetado o descripción de color y forma de imágenes sintéticas, como se verificó en las pruebas de humo con un cuadrado rojo.
- Evaluación de modelos multimodales de bajo coste: permite comparar el comportamiento de un modelo de 0,85B frente a alternativas mayores en tareas de formato y seguimiento de instrucciones, sin requerir GPU dedicada.
- Docencia y demostraciones: su tamaño reducido y su ejecución en Apple Silicon lo hacen apto para talleres sobre modelos de visión-lenguaje y despliegue local.
- Pruebas de formato y estilo controlado: útil para experimentar con instrucciones de formato (una sola frase, sin Markdown, listas) y medir la tasa de cumplimiento en un modelo pequeño, aunque con limitaciones documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta una prueba de humo cualitativa realizada el 2026-12-07 con decodificación greedy sobre 11 preguntas (5 de conversación en japonés, 3 de estilo y formato, 2 de razonamiento y 1 con imagen sintética de un cuadrado rojo):

| Prueba de humo | Resultado |
|---|---|
| Ejecución correcta (sin cuelgues ni repeticiones descontroladas) | 11/11 PASS |
| Calidad e instrucciones (PASS / WARN) | 7 PASS / 4 WARN |
| Finalización natural con EOS | 11/11 |
| Respuesta de una frase en keigo sobre la capital | PASS |
| Respuesta solo con el término solicitado | PASS |
| Respuesta sin Markdown | PASS |
| Etiqueta de fin de razonamiento y respuesta final en cálculo | 2/2 PASS |
| Descripción de color y forma de imagen | 1/1 PASS (en término suelto, no en una frase) |

La propia model card advierte de que estas 11 pruebas no constituyen un benchmark de calidad y no permiten inferir superioridad entre formatos ni garantizar comportamiento en entradas no vistas. Los valores de evaluación del modelo original no se heredan como evaluación de esta versión cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de pesos ocupa 954,80 MiB; el consumo real en ejecución es superior y no está cuantificado en la información disponible.
- Hardware objetivo: Apple Silicon (chips M-series), dado que el formato es MLX y la librería es mlx-vlm.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas de forma nativa por este paquete MLX.
- Cabe en equipos Apple Silicon de gama consumer con memoria unificada suficiente; el requisito exacto de memoria no está especificado.
- Despliegue: mlx-vlm (versión de referencia 0.8.3) con mlx 0.32.5 y transformers 5.26.0. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. Se ofrece una comparación limitada a los datos disponibles:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Japanese-Exp-MLX-8bit | 852.985.920 | No disponible | Apache 2.0 | safetensors MLX 8-bit | Experimental, japonés/inglés, visión |
| Modelo base Qwen3.5-0.8B-Japanese-Exp | No disponible | No disponible | Apache 2.0 (según herencia) | No disponible | Preentrenamiento continuado y ajuste conversacional en japonés |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- Modelo explícitamente experimental y de investigación; la model card no garantiza seguridad, exactitud factual ni exhaustividad.
- Desaconsejado para decisiones prácticas en medicina, derecho, finanzas o emergencias, y para servicios en producción con altos requisitos de seguridad o veracidad.
- Persisten respuestas erróneas, expresiones poco naturales y generación repetitiva según el autor.
- En la prueba de humo se observaron incumplimientos de formato: respuestas de varias frases cuando se pedía una, listas en estilo informal no solicitado y contradicciones en un mensaje sobre llegar tarde.
- La respuesta de imagen se devolvió como término suelto, sin cumplir la instrucción de una sola frase.
- Idiomas limitados a japonés e inglés; no se declara soporte de castellano.
- Longitud de contexto no documentada, lo que impide planificar usos con contexto largo.
- La cuantización de 8 bits no equivale a todos los tensores en 8 bits: el codificador visual y la proyección se mantienen en coma flotante.
- El tamaño del archivo no equivale al uso de memoria en ejecución.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre calidad desaconsejan su uso en producción.
- No incluye cabeza de predicción para decodificación especulativa, por lo que no se beneficia de esa aceleración.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp-MLX-8bit
- Modelo base: https://huggingface.co/Yukito-LMlab/Qwen3.5-0.8B-Japanese-Exp
- Resultados de la prueba de humo: archivo `smoke_results.json` en el repositorio del modelo
- Hashes de los archivos distribuidos: archivo `SHA256SUMS` en el repositorio del modelo
- Librería mlx-vlm: no disponible enlace directo en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
