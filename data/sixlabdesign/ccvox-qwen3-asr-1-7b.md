# SIXlabdesign/ccvox-qwen3-asr-1.7b

## Resumen

ccvox-qwen3-asr-1.7b es un espejo cuantizado del modelo Qwen3-ASR-1.7B desarrollado por el equipo Qwen (Alibaba Cloud, Tongyi Lab), adaptado por SIXlabdesign para su uso en ccVox, una aplicación nativa de dictado para macOS. El modelo combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripción directamente, con puntuación incluida, en 30 idiomas y 22 dialectos chinos.

La relevancia de esta variante concreta reside en su formato: los pesos se distribuyen en MLX, el framework de Apple para computación en silicio propio, lo que permite ejecutar el reconocimiento de voz en local sobre Macs con chips Apple Silicon sin depender de servicios en la nube. Se ofrecen dos versiones, una bfloat16 sin modificar y otra cuantizada a 8 bits, con el objetivo de reducir el espacio en disco y mejorar la latencia.

El modelo base tiene 1.7 mil millones de parámetros y está pensado para dictado de alta calidad con soporte de contexto libre (listas de nombres y términos) que el modelo utiliza durante la transcripción. Destaca por su manejo de habla mixta chino-inglés, un escenario habitual en entornos profesionales bilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (transformer) |
| Parámetros totales | 1,7 mil millones |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 (original), 8 bits MLX con grupos de 64 (variante 8bit); se probó 4 bits y se descartó |
| Idiomas soportados | 30 idiomas (incluye chino e inglés) y 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), dos carpetas: `original/` y `8bit/` |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos etapas: un codificador de audio que extrae características tipo Whisper (128 bins log-mel, ventana de 25 ms, salto de 10 ms) y un modelo de lenguaje Qwen3 que recibe esas características y genera la transcripción como texto. El prompt utiliza la plantilla de chat de Qwen, con el contexto opcional en el turno de sistema y el audio en el turno de usuario; la salida sigue el formato `language Chinese<asr_text>…`. Los pesos originales usan los nombres de clave de Qwen (prefijo `thinker.`, convoluciones en disposición PyTorch), mientras que la variante 8bit emplea los nombres de MLX (sin prefijo, convoluciones channels-last, capa de salida ligada a las embeddings).

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del espejo no detalla el proceso de entrenamiento del modelo base, solo el proceso de cuantización: cuantización afín de MLX sobre todas las capas lineales y de embeddings con grupos de 64, implementada en `Tools/qwen3-asr/quantize.py` del repositorio ccVox. La implementación en Swift fue validada contra la implementación de referencia `mlx-qwen3-asr`, obteniendo texto idéntico en las frases de prueba para ambas variantes.

## Capacidades

- Reconocimiento automático de voz con transcripción directa y puntuada, sin etapa separada de puntuación.
- Soporte de 30 idiomas y 22 dialectos chinos, con buen rendimiento en habla mixta chino-inglés.
- Contexto libre en texto: acepta listas de nombres y términos que el modelo consulta mientras transcribe, útil para vocabulario específico de dominio.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de API externa.
- Dos variantes de precisión (bfloat16 y 8 bits) para equilibrar tamaño y velocidad.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en macOS: la aplicación ccVox integra el modelo para transcribir voz a texto en local, aprovechando MLX para ejecutarse en chips Apple Silicon sin enviar audio a la nube.
- Transcripción de reuniones bilingües chino-inglés: el modelo maneja bien el cambio de idioma dentro de una misma frase, adecuado para equipos con personal mixto.
- Vocabulario especializado: pasar como contexto listas de nombres propios, términos técnicos o marcas mejora la precisión en dominios como medicina, legal o ingeniería.
- Subtitulado y notas de voz: la salida ya incluye puntuación, lo que reduce el postprocesado necesario para generar subtítulos o actas.
- Prototipado de asistentes de voz en local: al ser Apache 2.0 y ejecutarse con MLX, sirve para experimentar con ASR en dispositivos Apple sin coste de API.
- Investigación en ASR multilingüe: el soporte de 22 dialectos chinos lo hace útil para estudios de robustez dialectal.
- Aplicaciones de accesibilidad: dictado por voz en Mac para usuarios con movilidad reducida, con procesamiento local que preserva la privacidad.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones internas de ccVox sobre 10 frases en chino y 10 frases mixtas chino-inglés, con un hablante, en un Apple M3, usando el vocabulario como contexto y activaciones float16. Con solo 10 frases, un carácter de diferencia mueve la tasa de error unos 0,8 puntos, por lo que las dos variantes se consideran aproximadamente equivalentes en precisión.

| Variante | CER chino | CER mixto | Tiempo por frase (4–8 s de voz) |
|---|---|---|---|
| `original/` (bfloat16) | 0,5 % | 1,6 % | 1,14 s |
| `8bit/` | 0,5 % | 2,4 % | 740 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni conjuntos ASR como LibriSpeech o Common Voice) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante bfloat16 ocupa unos 4,7 GB en disco; la 8bit, unos 2,2 GB. La memoria unificada necesaria en Apple Silicon será del orden de esas cifras más el overhead de activaciones.
- GPU recomendadas: el modelo está empaquetado para MLX, por lo que el hardware objetivo son chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No se documenta soporte para GPU NVIDIA ni CUDA en esta variante.
- Cabe en consumer GPU: sí, en equipos Apple con memoria unificada suficiente (las mediciones se hicieron en un M3).
- Opciones de despliegue: MLX (librería `mlx`), implementación Swift incluida en el repositorio ccVox (`Packages/Qwen3ASR`) y la implementación de referencia `mlx-qwen3-asr`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,14 s por frase de 4–8 s en bfloat16 y 740 ms en 8 bits, medidos en un Apple M3 con un hablante.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ccvox-qwen3-asr-1.7b | 1,7 B | 30 idiomas + 22 dialectos chinos | MLX safetensors | Apache 2.0 | Espejo cuantizado para macOS |
| ccvox-qwen3-asr-0.6b | 0,6 B | no disponible | MLX safetensors | Apache 2.0 | Variante menor del mismo autor |
| Qwen3-ASR-1.7B (original) | 1,7 B | 30 idiomas + 22 dialectos chinos | safetensors (PyTorch) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de benchmarks comparativos con otros sistemas ASR en la información proporcionada.

## Limitaciones y advertencias

- Las mediciones de precisión se basan en solo 10 frases por categoría y un único hablante, por lo que la variabilidad estadística es alta (un carácter equivale a ~0,8 puntos de CER).
- La cuantización a 4 bits se descartó porque el modelo a veces respondía en inglés en lugar de transcribir el chino escuchado; no se ofrece esa variante.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no hay pesos para CUDA, lo que limita su uso en servidores con GPU NVIDIA.
- Solo se listan chino e inglés como idiomas en los metadatos de Hugging Face, aunque la model card menciona 30 idiomas y 22 dialectos; no se detalla la lista completa ni la calidad por idioma.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado principalmente con datos chinos e ingleses, es probable un rendimiento inferior en otras lenguas.
- Riesgo de alucinación: como modelo generativo, puede producir texto no presente en el audio, especialmente en pasajes ruidosos o con vocabulario fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es obra del equipo Qwen; conviene revisar las condiciones del repositorio original.
- No se especifica la longitud máxima de audio procesable ni la ventana de contexto del modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Variante 0.6B del mismo autor: https://huggingface.co/SIXlabdesign/ccvox-qwen3-asr-0.6b
- Implementación de referencia MLX: `mlx-qwen3-asr` (referenciada en la model card, sin URL directa)
- Repositorio ccVox (contiene `Tools/qwen3-asr/quantize.py` y `Packages/Qwen3ASR`): no disponible como URL en la información proporcionada
