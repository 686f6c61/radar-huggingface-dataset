# Omega-Factory/Qwen3.8-27B-Turbo-GGUF

## Resumen

Qwen3.8-27B-Turbo-GGUF es una compilación cuantizada y estructuralmente podada del modelo denso multimodal Qwen/Qwen3.8-27B, publicada por Omega-Factory. El modelo original parte de 27.320.697.856 parámetros y, tras eliminar 2,94 mil millones de parámetros de las capas feed-forward, queda en 24.379.416.064 parámetros (una reducción del 10,8%). El resultado se distribuye en formato GGUF con tres niveles de cuantización (Q8_0, Q4_K_M y Q2_K) más un proyector visual BF16 independiente (mmproj), lo que permite ejecutar un modelo de visión-lenguaje de casi 24 mil millones de parámetros en GPU de consumo.

La relevancia de esta ficha radica en su propuesta de compresión agresiva: reduce la huella en disco de 54,66 GB a 18,03 GB (un 67% menos) en el nivel recomendado Q4_K_M, manteniendo una ventana de contexto nativa de 262.144 tokens. Omega-Factory acompaña cada cuantización con evaluaciones pareadas a nivel de ítem (pruebas de McNemar) contra el modelo base en BF16, lo que permite cuantificar la degradación real por cuantización en lugar de estimarla.

La arquitectura subyacente es un híbrido denso de visión-lenguaje (Qwen3_5ForConditionalGeneration) con 64 capas de texto, de las cuales 48 usan atención lineal Gated DeltaNet y 16 usan atención completa. El modelo se publica bajo licencia Apache 2.0 y está etiquetado únicamente para inglés, aunque hereda el tokenizador y la plantilla ChatML de la familia Qwen3.5.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrido denso visión-lenguaje (Qwen3_5ForConditionalGeneration); 64 capas de texto (48 Gated DeltaNet de atención lineal + 16 de atención completa) |
| Parámetros totales | 24.379.416.064 (tras poda; original 27.320.697.856, -10,8%) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | Q8_0, Q4_K_M (recomendada), Q2_K; proyector visual en BF16 (mmproj) |
| Idiomas soportados | inglés (etiqueta oficial); no se documentan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj BF16 separado para visión); repo de 59,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de transformer denso con dos tipos de capas de atención: 48 capas de atención lineal Gated DeltaNet y 16 capas de atención completa, distribuidas en 64 capas de texto. Esta combinación busca reducir el coste computacional del contexto largo manteniendo la capacidad de recuperación exacta en las capas de atención completa. El componente multimodal es un proyector visual de 27 capas que se distribuye como GGUF BF16 independiente y se carga junto al modelo de texto mediante `llama-mtmd-cli`.

La intervención de Omega-Factory sobre el modelo original consiste en una poda estructural de 2,94 mil millones de parámetros en las capas feed-forward, seguida de cuantización con calibración imatrix. No se documentan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF o DPO). La model card menciona que la plantilla de chat soporta los controles `enable_thinking` y `reasoning_effort` (xhigh, medium, low), lo que indica que el modelo base incorpora un modo de razonamiento configurable, pero no se detalla el proceso de alineación.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 262.144 tokens.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text) mediante el proyector visual BF16.
- Razonamiento configurable con `enable_thinking` y `reasoning_effort` en tres niveles (xhigh, medium, low).
- Soporte de tool calling y function calling a través de la plantilla ChatML embebida de Qwen3.5.
- Capacidades matemáticas y de resolución de problemas evaluadas en GSM8K y MATH-500.
- Razonamiento de sentido común y conocimiento general evaluado en ARC-Challenge.
- Compatibilidad con endpoints OpenAI a través de `llama-server`.
- Capacidades multilingües: no documentadas; la etiqueta oficial de idioma es solo inglés.

## Casos de uso

- Asistente conversacional local con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones extensas o procesar documentos completos sin truncamiento, ejecutándose en una GPU de 24 GB con Q4_K_M.
- Análisis de documentos con imágenes: usando `llama-mtmd-cli` con el mmproj BF16, el modelo puede describir capturas, diagramas o páginas escaneadas combinadas con preguntas en texto.
- Automatización de soporte técnico en inglés: la plantilla ChatML con tool calling permite conectar el modelo a APIs internas mediante `llama-server` en modo compatible con OpenAI, sin depender de servicios en la nube.
- Procesamiento por lotes en hardware de consumo: el nivel Q2_K (14,34 GB) permite desplegar el modelo en GPU de 16 GB para tareas de clasificación o extracción donde la precisión matemática no es crítica.
- Evaluación de razonamiento en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con llama.cpp u Ollama, los datos no salen del equipo, lo que encaja en sectores regulados.
- Prototipado de agentes multi-paso: los controles `reasoning_effort` permiten ajustar el coste de razonamiento según la etapa del pipeline, reservando el nivel xhigh para pasos críticos y low para tareas rutinarias.
- Investigación sobre cuantización: los datos pareados de McNemar publicados por el autor permiten estudiar la degradación por cuantización a nivel de ítem en tres benchmarks, útil para trabajos sobre compresión de modelos.

## Benchmarks y rendimiento

Los datos publicados por el autor son evaluaciones pareadas sobre 200 ítems por benchmark, comparando cada cuantización contra el modelo base en BF16. El autor advierte que el tamaño de muestra es demasiado pequeño para producir una declaración de incertidumbre resuelta.

| Variante | Tamaño en disco | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|
| BF16 base | 54,66 GB | 96,00% | 86,00% | 53,00% |
| Q8_0 | 25,92 GB | 93,00% (-3,00 pp) | 82,50% (-3,50 pp) | 54,00% (+1,00 pp) |
| Q4_K_M (recomendada) | 18,03 GB | 95,50% (-0,50 pp) | 83,50% (-2,50 pp) | 49,50% (-3,50 pp) |
| Q2_K | 14,34 GB | 93,50% (-2,50 pp) | 87,00% (+1,00 pp) | 43,50% (-9,50 pp) |

No se han publicado resultados de benchmarks del modelo base frente a modelos de la competencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: en torno a 20 GB según la guía del autor (banda de referencia de 20-24 GB); el tamaño en disco es de 18,03 GB y no equivale al consumo real en tiempo de ejecución.
- VRAM estimada para el modelo base en BF16: en torno a 58 GB (banda de 2x48 GB u 80 GB).
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q4_K_M; GPU de 16 GB para Q2_K; A100 80 GB o dos GPU de 48 GB para BF16.
- Cabe en GPU de consumo: sí, en Q4_K_M con 24 GB y en Q2_K con 16 GB.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/Omega-Factory/Qwen3.8-27B-Turbo-GGUF`) y `llama-mtmd-cli` para el modo multimodal.
- Recomendaciones de ejecución: `-ngl 99 -fa on` para descargar todas las capas en GPU con flash attention activada; temperatura 0,0 para evaluación determinista y 0,6-0,7 con `min_p 0.01` para chat interactivo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Qwen3.8-27B-Turbo (este) | 24,38B (podado) | 262.144 | GGUF (Q8_0, Q4_K_M, Q2_K) | Apache 2.0 | Multimodal con mmproj BF16; benchmarks pareados publicados |
| Qwen/Qwen3.8-27B (base) | 27,32B | 262.144 | safetensors (BF16) | Apache 2.0 | Referencia de precisión completa; requiere ~58 GB de VRAM |
| Omega-Factory/Qwen3.8-27B-GGUF (v1) | 27,32B | 262.144 | GGUF | Apache 2.0 | Versión anterior sin poda; el autor reporta una caída de -25,5 pp en GSM8K en Q4_K_M que esta versión corrige |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La poda estructural de 2,94 mil millones de parámetros altera el modelo original; los benchmarks publicados se basan en 200 ítems por prueba, un tamaño que el propio autor califica de insuficiente para establecer incertidumbre resuelta.
- El nivel Q2_K muestra una caída de -9,50 pp en MATH-500, lo que lo desaconseja para tareas matemáticas o de razonamiento cuantitativo.
- El modelo está etiquetado únicamente para inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican evaluaciones de factualidad ni de tasa de alucinación.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la poda deben verificarse contra los términos del modelo original de Qwen.
- El tamaño en disco no equivale al consumo de VRAM; el autor recomienda perfilar el pico de memoria real según la longitud de contexto y el backend.
- La cuantización Q8_0 presenta una caída de -3,50 pp en GSM8K pese a su mayor tamaño, por lo que Q4_K_M resulta la opción recomendada por el autor en la relación precisión/tamaño.
- El modelo se distribuye sin garantías de verificación independiente; las verificaciones SHA-256 y los benchmarks proceden del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omega-Factory/Qwen3.8-27B-Turbo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Página de release y benchmarks del autor: https://omega-factory.ai/models/qwen3.8-27b-turbo-gguf-v1
- Versión anterior (v1): https://huggingface.co/Omega-Factory/Qwen3.8-27B-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
