# oxalis-ink/chatterbox-multilingual-mlx

## Resumen

`oxalis-ink/chatterbox-multilingual-mlx` es una exportación a MLX del modelo de síntesis de voz Chatterbox Multilingual de Resemble AI, empaquetada para inferencia local en Apple Silicon. Combina dos componentes: el modelo de texto a tokens T3 (23 idiomas, 30 capas transformer cuantizadas a 4 bits) y el S3Gen Turbo de dos pasos con MeanFlow en float16 para la generación de la forma de onda. El resultado es un pipeline de text-to-speech completo que cabe en un repositorio de aproximadamente 1,0 GB.

La relevancia de esta ficha radica en que permite ejecutar un TTS multilingüe de calidad en portátiles y equipos Mac sin GPU dedicada, aprovechando el backend MLX de Apple. El autor ha realizado ajustes específicos de tamaño: cuantización affine de 4 bits con `group_size=64` en las capas del transformer, fusión de la normalización de pesos en S3Gen y eliminación de cabezas y módulos no utilizados (`text_head`, `lm_head`, `perceiver`, `spkr_enc`, `speaker_encoder`, `tokenizer`). El modelo soporta inglés, japonés, coreano y chino, y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T3 (30 capas transformer) + S3Gen Turbo 2-step MeanFlow |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (`group_size=64`) en T3; float16 en S3Gen, embeddings, norms y `speech_head` |
| Idiomas soportados | en, ja, ko, zh (según etiquetas del repo); T3 base entrenado para 23 idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), tokenizer.json |

## Arquitectura y entrenamiento

El modelo es un pipeline de dos etapas. La primera, T3, es un transformer de 30 capas que convierte texto en tokens de voz; proviene de `t3_23lang.safetensors` de `ResembleAI/chatterbox` (commit `5bb1f6ee58e5`) y mantiene compatibilidad con los embeddings de voz de `onnx-community/chatterbox-multilingual-ONNX`. En esta exportación las capas transformer están cuantizadas a 4 bits con cuantización affine de MLX (`group_size=64`), mientras que embeddings, normalizaciones, `speech_head` y escalas se conservan en float16. Se han eliminado `text_head`, `lm_head`, `perceiver` y `spkr_enc`, no necesarios para la inferencia de TTS.

La segunda etapa, S3Gen, es la variante Turbo con MeanFlow de dos pasos de `ResembleAI/chatterbox-turbo` (commit `749d1c1a46eb`), en float16, con la normalización de pesos fusionada y sin `speaker_encoder` ni `tokenizer`. El tokenizador y el mapa `Cangjie5_TC.json` se copian verbatim de `onnx-community/chatterbox-multilingual-ONNX` (commit `452d3f434aa5`). No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni sobre si hubo RLHF o DPO; esos datos corresponden al modelo original de Resemble AI y no se detallan en la model card.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés, japonés, coreano y chino.
- Clonación de voz condicionada por embeddings de voz compatibles con el formato de Chatterbox Multilingual (`onnx-community/chatterbox-multilingual-ONNX`).
- Generación de audio en dos pasos mediante S3Gen Turbo con MeanFlow, lo que reduce el número de pasos de muestreo frente a la versión no Turbo.
- Inferencia local en Apple Silicon usando el backend MLX.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Audiolibros y narración en Mac: el pipeline completo cabe en 1,0 GB y se ejecuta sobre MLX en Apple Silicon, lo que permite generar narraciones en inglés, japonés, coreano o chino sin depender de servicios en la nube.
- Clonación de voz para doblaje de contenido corto: usando los embeddings de voz compatibles con Chatterbox Multilingual, se puede replicar una voz concreta para vídeos o pódcast en los cuatro idiomas soportados.
- Asistentes de voz locales en aplicaciones macOS: el modelo puede integrarse en apps nativas que necesiten síntesis de voz sin conexión y con baja huella de memoria (aproximadamente 1 GB de pesos).
- Accesibilidad y lectura de pantalla: generación de voz en tiempo casi real para lectores de pantalla en varios idiomas, aprovechando la versión Turbo de dos pasos para reducir la latencia.
- Prototipado de interfaces conversacionales: los desarrolladores pueden iterar localmente con un TTS multilingüe antes de escalar a un servicio en producción.
- Generación de voces para videojuegos indie: producción de voces de personajes en múltiples idiomas sin infraestructura de GPU dedicada, gracias a la licencia MIT y al formato MLX.
- Investigación en TTS: base cuantizada y reducida para experimentos de ajuste fino o evaluación de metodologías MeanFlow en entornos de desarrollo con Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1 GB de pesos en disco; en memoria se espera un consumo algo superior durante la inferencia por los buffers intermedios. No se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon mediante MLX.
- Compatibilidad con GPU de consumo: al estar empaquetado para MLX, está pensado para chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; no se documenta ejecución en GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (librería `mlx` de Apple); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Backend | Disponibilidad |
|---|---|---|---|---|---|---|
| oxalis-ink/chatterbox-multilingual-mlx | no disponible (repo ~1 GB) | no disponible | en, ja, ko, zh | MIT | MLX (Apple Silicon) | Hugging Face |
| ResembleAI/chatterbox | no disponible | no disponible | 23 idiomas en T3 | MIT | PyTorch | Hugging Face |
| ResembleAI/chatterbox-turbo | no disponible | no disponible | no disponible | MIT | PyTorch | Hugging Face |
| onnx-community/chatterbox-multilingual-ONNX | no disponible | no disponible | multilingüe | MIT | ONNX Runtime | Hugging Face |

La diferencia principal de esta exportación es el backend MLX y la cuantización 4-bit de T3, orientada a Apple Silicon, frente a las versiones PyTorch y ONNX de los modelos base.

## Limitaciones y advertencias

- El modelo es una exportación cuantizada de un modelo base; la cuantización 4-bit de T3 puede introducir degradación en la calidad de la voz respecto al modelo original en float16 o float32.
- La lista de idiomas etiquetados en el repo es en, ja, ko y zh, aunque el T3 proviene de una versión de 23 idiomas; no se garantiza el soporte de otros idiomas en esta exportación concreta.
- No hay datos de benchmarks ni de calidad subjetiva (MOS) en la información disponible.
- Riesgo de alucinación o artefactos de audio no evaluado en el material proporcionado.
- La licencia MIT permite uso comercial, pero los modelos base de Resemble AI también son MIT según la model card; conviene verificar siempre la licencia del modelo base.
- El despliegue está restringido a entornos MLX (Apple Silicon); no se documenta compatibilidad con otros backends.
- El repo tiene un número muy bajo de descargas (0) y fue creado el 2026-12-28, por lo que la madurez y el soporte comunitario son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/oxalis-ink/chatterbox-multilingual-mlx
- Modelo base ResembleAI/chatterbox: https://huggingface.co/ResembleAI/chatterbox
- Modelo base ResembleAI/chatterbox-turbo: https://huggingface.co/ResembleAI/chatterbox-turbo
- Referencia de embeddings de voz: https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX
