# sandboxinit/owr2

## Resumen

owr2 es una cuantización GGUF en formato IQ4_XS del modelo multimodal Qwen3.5-2B, publicada por el usuario sandboxinit. Se trata de una redistribución del modelo base de Qwen (familia Qwen3.5) orientada a ejecución local en CPU mediante llama.cpp, con soporte de entrada de texto, imagen y vídeo a través de un proyector de visión separado (mmproj). El repositorio contiene dos ficheros: el modelo de lenguaje cuantizado (~1,2 GB) y el proyector de visión en F16 (668 MB), con un tamaño total de repo de 1,9 GB.

El modelo conserva las características del Qwen3.5-2B original: arquitectura híbrida Gated DeltaNet + Gated Attention (`qwen35`), unos 2B de parámetros, contexto nativo de 262.144 tokens, soporte de más de 100 idiomas y modos de razonamiento thinking y non-thinking. La cuantización IQ4_XS (~4,25 bits por peso) con calibración mediante matriz de importancia (imatrix) permite desplegar el modelo en equipos con recursos limitados, a costa de la pérdida de precisión inherente a la cuantización de 4 bits.

Es relevante ahora porque Qwen3.5 incorpora una arquitectura híbrida de atención lineal (Gated DeltaNet) que reduce el coste del KV cache frente a transformers puros, y porque la cuantización con imatrix sobre un modelo multimodal de 2B facilita el uso local con visión en hardware de consumo. La licencia Apache 2.0, heredada del modelo base, permite uso comercial y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen35 (híbrida Gated DeltaNet + Gated Attention) |
| Parametros totales | ~2B (1.881.825.088 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | IQ4_XS (~4,25 bpw, calibrada con imatrix); proyector de visión en F16 |
| Idiomas soportados | 100+ idiomas (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (owr2-IQ4_XS.gguf ~1,2 GB; owr2-mmproj-F16.gguf 668 MB) |

## Arquitectura y entrenamiento

owr2 no es un modelo entrenado desde cero, sino una cuantización del Qwen3.5-2B de Qwen. La arquitectura es `qwen35`, una arquitectura híbrida que combina Gated DeltaNet (atención lineal con estado recurrente) y Gated Attention (atención completa), lo que reduce el coste de memoria del contexto largo respecto a un transformer denso convencional. El modelo base tiene unos 2B de parámetros y un contexto nativo de 262.144 tokens.

El proceso de construcción documentado por el autor es el siguiente: se parte del fichero `Qwen3.5-2B-BF16.gguf` de `unsloth/Qwen3.5-2B-GGUF` (conversión BF16 de los pesos originales de `Qwen/Qwen3.5-2B`); se calcula una matriz de importancia con `llama-imatrix` (build b13368 de llama.cpp) sobre ~39.000 tokens de wikitext-2-raw muestreados de forma uniforme y diversa en temática; y finalmente se cuantiza con `llama-quantize --imatrix ... IQ4_XS`. No se modifica ninguno de los metadatos internos salvo el nombre visible, que se establece como `owr2`. No hay datos sobre entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Entrada multimodal: texto, imagen y vídeo, mediante el fichero `owr2-mmproj-F16.gguf` (requerido para entrada de imagen).
- Doble modo de operación: thinking y non-thinking (etiquetas think del modelo base Qwen3.5).
- Soporte de más de 100 idiomas.
- Razonamiento y matemáticas: capacidades heredadas del modelo base Qwen3.5-2B (no se detallan cifras en la información disponible).
- Ejecución en CPU mediante llama.cpp y en runtimes GGUF compatibles con la arquitectura `qwen35` (Ollama, LM Studio, llama-server).
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del Hub).
- No se documenta en la información proporcionada soporte explícito de tool calling/function calling ni de agentes; debe verificarse contra la documentación del modelo base Qwen3.5-2B.

## Casos de uso

- Asistente local multimodal en CPU: ejecutar `llama-server` con el modelo y el mmproj para responder preguntas sobre imágenes o clips de vídeo en un equipo sin GPU, aprovechando el formato IQ4_XS (~1,2 GB) y los 262K tokens de contexto.
- Procesamiento de documentos escaneados: enviar páginas de facturas, formularios o recibos como imagen y extraer texto o campos estructurados en conversaciones multi-turno con contexto largo.
- Análisis de grandes corpus textuales en local: con 262.144 tokens de contexto nativo, resumir, buscar y razonar sobre documentos extensos sin dividirlos en trozos, usando el modo thinking para tareas de razonamiento.
- Prototipado rápido de aplicaciones visión-lenguaje: el bajo tamaño del repo (1,9 GB) y la licencia Apache 2.0 permiten iterar en un portátil con llama.cpp o LM Studio antes de escalar a un modelo mayor.
- Traducción y atención multilingüe: el soporte de 100+ idiomas permite construir un asistente de traducción o de atención al cliente en varios idiomas con un único modelo local.
- Evaluación de cuantizaciones: como referencia IQ4_XS calibrada con imatrix, sirve para medir la pérdida de calidad frente al BF16 de `unsloth/Qwen3.5-2B-GGUF` en tareas de visión y texto.
- Automatización en entornos con restricciones de red o privacidad: al ejecutarse íntegramente en local con pesos descargados, encaja en escenarios donde los datos no pueden salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluación multimodal, ni comparaciones cuantitativas frente al modelo base BF16.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~1,2 GB para los pesos del modelo IQ4_XS más ~668 MB del proyector de visión F16; el KV cache depende del contexto configurado y, según advierte el autor, es grande para los 262K tokens nativos.
- Cabe en CPU: el autor indica explícitamente que funciona en CPU con llama.cpp; con `-c 8192` como ejemplo de configuración.
- GPU recomendadas: no especificadas en la información disponible; cualquier GPU con ~4-6 GB de VRAM debería poder alojar los pesos y un contexto moderado, aunque no hay datos oficiales al respecto.
- Consumer GPU: no disponible de forma explícita; por tamaño de pesos (1,2 GB + 0,67 GB) es compatible con tarjetas de gama media, pero no se documentan pruebas concretas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio y otros runtimes GGUF compatibles con la arquitectura `qwen35`.
- Latencia y throughput: no disponible.
- Ejemplo de comandos del autor:
  - Texto: `llama-cli -hf sandboxinit/owr2:IQ4_XS -c 8192`
  - Multimodal: `llama-server -m owr2-IQ4_XS.gguf --mmproj owr2-mmproj-F16.gguf`

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| owr2 (este) | ~2B | 262.144 | GGUF IQ4_XS + mmproj F16 | Apache 2.0 | Cuantización redistribuida de Qwen3.5-2B por sandboxinit |
| Qwen/Qwen3.5-2B | ~2B | 262.144 | safetensors (BF16) | Apache 2.0 | Modelo base original de Qwen; referencia de calidad sin cuantizar |
| unsloth/Qwen3.5-2B-GGUF | ~2B | 262.144 | GGUF BF16 (y otras cuantizaciones) | Apache 2.0 | Fuente BF16 GGUF usada por owr2; incluye conversiones cuantizadas |
| Otras cuantizaciones IQ4_XS de Qwen3.5-2B | ~2B | 262.144 | GGUF | Apache 2.0 | no disponible (no se listan en la información) |

La comparativa con modelos de arquitectura o tamaño distinto (por ejemplo, otros modelos multimodales de 2B) no está disponible en la información proporcionada. La diferencia principal de owr2 frente al base es exclusivamente la cuantización IQ4_XS calibrada con imatrix sobre ~39K tokens de wikitext-2-raw; no aporta capacidades nuevas.

## Limitaciones y advertencias

- Es una cuantización de 4 bits (~4,25 bpw): previsible pérdida de precisión frente al BF16 original, especialmente en tareas sensibles como matemáticas, código o reconocimiento fino de imagen.
- La imatrix se calibró sobre wikitext-2-raw (~39K tokens), un corpus de texto enciclopédico en inglés; no incluye datos de imagen, lo que puede afectar de forma desigual a la calidad de la rama de visión.
- Riesgo de alucinación propio de un modelo de 2B: no se han publicado evaluaciones que cuantifiquen este riesgo.
- La model card no documenta sesgos conocidos; deben asumirse los del modelo base Qwen3.5-2B.
- El proyector de visión está en F16 (668 MB) y es obligatorio para entrada de imagen; sin él, el modelo solo procesa texto.
- El KV cache para el contexto nativo de 262.144 tokens es grande; el propio autor recomienda reducir `-c` en máquinas con RAM limitada.
- Requiere un runtime GGUF que soporte la arquitectura `qwen35`; llama.cpp build b13368 se cita como la versión usada para la cuantización.
- Licencia Apache 2.0 heredada del base: permite uso comercial con atribución; conservar el aviso de licencia y la atribución a Qwen y a unsloth.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia comunitaria de validación ni de reproducibilidad fuera del autor.

## Enlaces

- Hugging Face: https://huggingface.co/sandboxinit/owr2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
- Fuente BF16 GGUF: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
