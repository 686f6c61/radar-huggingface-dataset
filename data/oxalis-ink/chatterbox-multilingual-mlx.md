# oxalis-ink/chatterbox-multilingual-mlx

## Resumen
`oxalis-ink/chatterbox-multilingual-mlx` es una exportación comunitaria para MLX del sistema de síntesis de voz (text-to-speech) Chatterbox Multilingual de Resemble AI, adaptada para inferencia local en Apple Silicon. El paquete combina el módulo T3 multilingüe v2 de `ResembleAI/chatterbox` (cuantizado a 4 bits en sus 30 capas transformer) con el módulo S3Gen de `ResembleAI/chatterbox-turbo`, un generador MeanFlow de 2 pasos en `float16`.

El repositorio ocupa 0,6 GB y está pensado para ejecutar TTS multilingüe (inglés, japonés, coreano y chino) en equipos con chips Apple mediante la librería MLX, sin depender de una GPU dedicada. Es relevante para desarrolladores que quieran integrar síntesis de voz en aplicaciones macOS o iOS con requisitos de privacidad y latencia local.

Se publicó el 28 de diciembre de 2026 con licencia MIT y, en el momento de la consulta, registra 0 descargas y 0 likes en Hugging Face, por lo que debe considerarse un artefacto recién publicado y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 transformer multilingüe (30 capas, cuantización MLX affine 4-bit con `group_size=64`) + S3Gen MeanFlow de 2 pasos en `float16` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine en capas transformer de T3; embeddings, norms y `speech_head` en `bfloat16`; S3Gen en `float16` |
| Idiomas soportados | en, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (`t3_q4.safetensors`, `s3gen_fp16.safetensors`) + `tokenizer.json` y `Cangjie5_TC.json` |

## Arquitectura y entrenamiento
La arquitectura se compone de dos módulos encadenados. El primero es T3 multilingual v2, un transformer de 30 capas procedente de `ResembleAI/chatterbox` (commit `5bb1f6ee58e5`), donde las capas transformer se han cuantizado a 4 bits con cuantización affine de MLX (`group_size=64`) mientras que embeddings, normalizaciones y `speech_head` se mantienen en `bfloat16`. Se han eliminado componentes no usados en inferencia (`text_head`, `lm_head`, `perceiver` y `spkr_enc`). El segundo es S3Gen de `ResembleAI/chatterbox-turbo` (commit `749d1c1a46eb`), un generador MeanFlow de 2 pasos convertido a `float16`, con weight-norm plegada y sin `speaker_encoder` ni `tokenizer`.

El tokenizador (`tokenizer.json`) y el fichero `Cangjie5_TC.json` se copian literalmente de `onnx-community/chatterbox-multilingual-ONNX` (commit `452d3f434aa5`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en los modelos base. La innovación destacable de esta exportación es la combinación de un T3 cuantizado a 4 bits con un S3Gen MeanFlow de 2 pasos, lo que reduce el número de pasos de decodificación del vocoder y el peso total del paquete a 0,6 GB.

## Capacidades
- Síntesis de voz (text-to-speech) multilingüe en inglés, japonés, coreano y chino.
- Generación de audio a partir de texto mediante la librería MLX en Apple Silicon.
- Decodificación eficiente del vocoder gracias al S3Gen MeanFlow de 2 pasos.
- Inferencia local sin conexión y sin GPU dedicada en equipos Apple.
- No se documentan capacidades de clonación de voz, tool calling, agentes, visión ni audio de entrada.

## Casos de uso
- Narración de artículos y contenidos en inglés, japonés, coreano o chino dentro de aplicaciones macOS: el paquete MLX permite generar audio en local sin enviar el texto a servicios externos, lo que resulta adecuado para productos con requisitos de privacidad.
- Asistentes de voz embebidos en apps iOS o macOS: al ejecutarse sobre MLX en Apple Silicon, se puede integrar como capa de salida de voz en asistentes locales que ya procesan texto en el dispositivo.
- Accesibilidad: lectura en voz alta de documentos y notificaciones en cuatro idiomas para usuarios con discapacidad visual, aprovechando el tamaño reducido del paquete (0,6 GB) y la ausencia de dependencias de red.
- Prototipado rápido de interfaces conversacionales: un desarrollador puede validar la calidad de la voz y la fluidez de los cuatro idiomas antes de escalar a un servicio TTS en producción con GPU.
- Generación de audio para vídeos y demostraciones internas multilingües: el modelo permite producir pistas de voz en varios idiomas desde un mismo flujo local, útil para equipos que preparan material en inglés, japonés, coreano y chino.
- Evaluación comparativa de cuantización en MLX: al estar T3 en 4 bits y S3Gen en `float16`, el repositorio sirve como referencia para medir el impacto de la cuantización 4-bit en calidad de voz y latencia dentro del ecosistema MLX.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia orientada a Apple Silicon mediante la librería MLX; no se documentan requisitos de VRAM para GPU CUDA.
- Tamaño del repositorio: 0,6 GB, lo que sugiere un uso de memoria moderado en chips Apple con memoria unificada de 8 GB o superior, aunque el autor no publica cifras exactas.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) porque el formato MLX está pensado para chips Apple (series M).
- Opciones de despliegue: MLX en macOS; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el uso de S3Gen MeanFlow de 2 pasos apunta a una decodificación reducida, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| oxalis-ink/chatterbox-multilingual-mlx | no disponible | no disponible | en, ja, ko, zh | MIT | safetensors (MLX) | Hugging Face, 0 descargas |
| ResembleAI/chatterbox | no disponible | no disponible | multilingüe (modelo base) | MIT | no disponible en la información | Hugging Face (upstream) |
| ResembleAI/chatterbox-turbo | no disponible | no disponible | no disponible | MIT (según upstream) | no disponible en la información | Hugging Face (upstream) |
| onnx-community/chatterbox-multilingual-ONNX | no disponible | no disponible | multilingüe | no disponible | ONNX | Hugging Face |

Los tres modelos comparables son la fuente directa de la exportación; no se dispone de datos de parámetros, contexto ni benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias
- Repositorio recién publicado (28 de diciembre de 2026) con 0 descargas y 0 likes: no hay validación comunitaria ni informes de calidad.
- No se documentan sesgos conocidos, pero al ser un modelo TTS multilingüe hereda los posibles sesgos de los modelos base de Resemble AI.
- Riesgo de alucinación en el sentido de pronunciación incorrecta, entonación anómala o artefactos de audio, especialmente al estar T3 cuantizado a 4 bits; no hay evaluaciones publicadas.
- Cobertura lingüística limitada a inglés, japonés, coreano y chino; no se declara soporte para castellano.
- La licencia MIT permite uso comercial, pero el usuario debe verificar que los modelos base (`ResembleAI/chatterbox` y `ResembleAI/chatterbox-turbo`) mantienen condiciones compatibles.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no es desplegable directamente en servidores con GPU NVIDIA sin conversión adicional.
- El paquete elimina componentes como `speaker_encoder`, `perceiver` y `spkr_enc`, por lo que no se debe asumir soporte de clonación de voz ni de características presentes en los modelos base completos.

## Enlaces
- Hugging Face: https://huggingface.co/oxalis-ink/chatterbox-multilingual-mlx
- Modelo base T3: https://huggingface.co/ResembleAI/chatterbox
- Modelo base S3Gen turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Tokenizador de referencia: https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX
