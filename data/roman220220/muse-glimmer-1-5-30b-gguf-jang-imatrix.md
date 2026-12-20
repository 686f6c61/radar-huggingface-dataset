# roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix

## Resumen

Muse Glimmer 1.5 30B es un modelo multimodal de tipo image-text-to-text desarrollado por Meta, entrenado mediante destilación con conciencia de cuantización (QAD) directamente en 4 bits. Este repositorio, mantenido por el usuario roman220220, ofrece conversiones GGUF optimizadas para llama.cpp con cuantizaciones más agresivas que el Q4_K original de Meta, pensadas para GPUs de 16 GB y equipos donde el modelo base no cabe junto con el contexto.

La aportación principal es un conjunto de variantes IQ3_S e IQ3_XXS aplicadas selectivamente a las capas MLP, manteniendo el resto de tensores (atención, embeddings y cabeza de salida) byte a byte tal como los entrenó Meta. Además, incluye un mmproj de 8 bits para el codificador de visión (2,06 GB) que mejora la fidelidad respecto al mmproj de Meta, y la matriz de importancia (imatrix) utilizada en el proceso, para que el usuario pueda generar sus propias cuantizaciones.

El modelo pesa 27.854.794.240 parámetros y su repo ocupa 41,2 GB. Es relevante ahora porque permite ejecutar un modelo multimodal de 30B en hardware de consumo con pérdidas de perplejidad medidas y acotadas (entre +2,2 % y +5,8 % frente al Q4_K entrenado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con torre de visión; detalles del transformer no especificados) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (base Meta), IQ3_S, IQ3_XXS (MLP), Q8_0 (mmproj de visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md de Meta incluido) |
| Formato de pesos | GGUF (llama.cpp), mmproj GGUF para visión, imatrix GGUF |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, número de capas o dimensiones). Lo que sí se documenta es el proceso de entrenamiento: Meta entrenó Muse Glimmer 1.5 30B en 4 bits mediante destilación con conciencia de cuantización (quantization-aware distillation), de modo que los pesos Q4_K publicados en `meta-models/Muse-Glimmer-1.5-30B-GGUF` son los pesos entrenados sin pérdida adicional. La proyección visión-texto se entrenó con el modelo de lenguaje en 4 bits.

Las cuantizaciones de este repositorio se generaron con `llama-quantize --allow-requantize --pure Q4_K` aplicando overrides `--tensor-type` solo sobre las capas MLP, usando una matriz de importancia calculada sobre el Q4_K de Meta con wikitext-2 train más código Python (200 × 1024 tokens). El mmproj se convirtió desde la torre de visión de la release BF16 a Q8_0, combinada con el adaptador y la proyección visión-texto de la release INT4. Según el autor, esta torre de 8 bits se acerca más a la torre sin cuantizar que el mmproj post-entrenamiento de Meta (coseno 0,998–0,9995 frente a 0,953–0,992 en tres imágenes de prueba). Se menciona un drafter DFlash de Meta en su repo, aunque no se probó con estos archivos.

## Capacidades

- Generación de texto conversacional (pipeline conversational).
- Comprensión de imágenes: entrada image-text-to-text mediante el mmproj de visión.
- Transcripción de texto en imágenes: el autor verificó transcripción exacta de dos imágenes sintéticas (1400×300 y 360×1100) tanto con el Q4_K de Meta como con IQ3_S-mlp.
- Descripción de fotografías: verificado correctamente en una imagen de prueba.
- Procesamiento de vídeo: no probado según el autor.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en el Hub.

## Casos de uso

- Inferencia local multimodal en GPU de 16 GB: las variantes IQ3_S-mlp (12,93 GB) e IQ3_XXS-mlp (12,28 GB) permiten cargar el modelo completo más el mmproj Q8_0 (2,06 GB) y dejar margen para contexto en tarjetas de 16 GB, algo inviable con el Q4_K de 15,7 GB.
- Transcripción de documentos escaneados o capturas: el modelo transcribe texto en imágenes con exactitud verificada por el autor en imágenes sintéticas, adecuado para digitalizar formularios, capturas de pantalla o tickets.
- Descripción y etiquetado de imágenes en pipelines locales: con el mmproj Q8_0 se pueden generar descripciones de fotos sin enviar datos a la nube, útil en flujos con requisitos de privacidad.
- Servidor OpenAI-compatible local: mediante `llama-server` con `--jinja` y `-fa on`, se expone una API compatible con OpenAI para conectar agentes de código y aplicaciones, según la documentación de LLMTray.
- Asistente de código con visión: la imatrix se calculó incluyendo código Python, y el modelo puede integrarse en herramientas de desarrollo que reciben capturas de errores o diagramas junto con texto.
- Evaluación y experimentación con cuantizaciones: el repositorio incluye la imatrix (27 MB) para que investigadores generen sus propias cuantizaciones y comparen curvas de perplejidad y divergencia KL frente al Q4_K entrenado.
- Despliegue en Windows y macOS: compatible con LLMTray (x64 y ARM64) y con llama.cpp; para Mac existe la variante MLX del mismo autor.

## Benchmarks y rendimiento

El autor publica mediciones de `llama-perplexity` (40 × 1024 tokens) frente al Q4_K entrenado de Meta:

| Archivo | PPL vs Q4_K, wikitext / código | Divergencia KL, wikitext / código | Mismo token top, wikitext / código |
|---|---|---|---|
| IQ3_S-upgate | +2,2 % / +2,2 % | 0,028 / 0,029 | 93,4 % / 95,8 % |
| IQ3_S-mlp | +3,3 % / +3,7 % | 0,043 / 0,046 | 91,6 % / 94,5 % |
| IQ3_XXS-mlp | +4,3 % / +5,8 % | 0,061 / 0,067 | 90,0 % / 93,4 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_S-upgate 13,85 GB; IQ3_S-mlp 12,93 GB; IQ3_XXS-mlp 12,28 GB; mmproj Q8_0 2,06 GB adicionales para visión; Q4_K de Meta 15,7 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que las variantes pequeñas están pensadas para GPUs de 16 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (por ejemplo, gama RTX 4080/4060 Ti 16 GB) con las variantes IQ3; el Q4_K de 15,7 GB más contexto y mmproj no entra cómodamente.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`, `-ngl 99`, `--jinja`, `-fa on`), LLMTray para Windows (x64 y ARM64) y macOS, Ollama (etiqueta gguf), y variante MLX para Apple Silicon.
- Requisito de versión: llama.cpp con soporte de visión de Muse Glimmer 1.5 (PR #35153, diciembre de 2026).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF-jang-imatrix (este repo) | 27,85B | no disponible | IQ3_S / IQ3_XXS MLP + Q4_K resto, mmproj Q8_0 | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | 27,85B | no disponible | Q4_K entrenado (15,7 GB) | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 27,85B | no disponible | INT4 (modelo base) | Apache 2.0 | Hugging Face |
| roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang | 27,85B | no disponible | MLX (Apple Silicon) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a modelos generativos; no se documentan evaluaciones específicas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el modelo card no los especifica.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, pero se incluye el USAGE_POLICY.md de Meta, que debe revisarse para uso comercial.
- Calidad de las cuantizaciones IQ3: las pérdidas de perplejidad son medibles (+2,2 % a +5,8 %) y la coincidencia de token top baja hasta el 90,0 % en IQ3_XXS-mlp; para tareas sensibles conviene usar IQ3_S-upgate o el Q4_K original.
- Visión: el vídeo no se ha probado; solo se verificaron imágenes.
- Compatibilidad: requiere una versión reciente de llama.cpp (PR #35153) y `--jinja` para la plantilla de chat; el drafter DFlash de Meta no se probó con estos archivos.
- Descargo del autor: el repositorio es una conversión de terceros proporcionada "tal cual", sin garantías; IPSupport LLC no entrenó el modelo ni se responsabiliza de sus salidas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-GGUF-jang-imatrix
- Modelo base GGUF de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Variante MLX del mismo autor: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang
- LLMTray (Windows): https://github.com/ipsupport-llc/llmtray-windows
- LLMTray (página oficial): https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- PR de llama.cpp con visión Muse Glimmer 1.5: #35153 (diciembre 2026)
