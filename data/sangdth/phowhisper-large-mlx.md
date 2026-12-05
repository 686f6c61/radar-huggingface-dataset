# sangdth/phowhisper-large-mlx

## Resumen

PhoWhisper-large (MLX) es una conversión del modelo de reconocimiento automático de voz PhoWhisper-large, desarrollado originalmente por VinAI Research, al formato MLX para su ejecución nativa en Apple Silicon mediante la librería `mlx-whisper`. El modelo base es una adaptación de Whisper large de OpenAI al vietnamita, y esta versión mantiene los pesos sin modificar, almacenados en float16.

El modelo resuelve la transcripción de audio a texto en vietnamita, un idioma con menos cobertura en los sistemas ASR multilingües genéricos. Al estar empaquetado en MLX, permite ejecutar inferencia local en equipos Mac con chip de la serie M, sin necesidad de GPU dedicada ni de servicios en la nube.

La relevancia de esta ficha es acotada: se trata de una conversión de formato, no de un modelo nuevo. El trabajo técnico consiste en aplicar el script `convert.py` de `ml-explore/mlx-examples` sobre el checkpoint original de VinAI y renombrar el fichero de pesos para que `mlx-whisper` lo cargue correctamente. Todo el mérito del modelo subyacente corresponde a VinAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large) |
| Parametros totales | no disponible (repo de 3,1 GB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la informacion) |
| Tipos de cuantizacion | float16 (unico formato publicado en este repo) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD 3-Clause, Copyright (c) 2024 VinAI |
| Formato de pesos | safetensors (renombrado a `weights.safetensors` para mlx-whisper) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo Whisper large de OpenAI, un transformer encoder-decoder diseñado para reconocimiento automático de voz. El encoder procesa espectrogramas mel del audio de entrada y el decoder genera la transcripción de forma autorregresiva. Esta conversión no altera la arquitectura ni los pesos: únicamente transforma el checkpoint de PyTorch al formato MLX, manteniendo precisión float16.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original de PhoWhisper, el número de tokens o el proceso de ajuste (fine-tuning) desde Whisper large. El modelo card de esta conversión remite a la página oficial de PhoWhisper y al paper de ICLR 2024 Tiny Papers para esos datos. La innovación técnica de este repositorio es exclusivamente la conversión a MLX para Apple Silicon.

## Capacidades

- Reconocimiento automático de voz (ASR) en vietnamita, con salida de texto plano.
- Transcripción de ficheros de audio mediante `mlx_whisper.transcribe`, con parámetro de idioma (`language="vi"`).
- Ejecución local en Apple Silicon mediante la librería `mlx-whisper`.
- No se documentan en la información disponible capacidades de traducción, diarización de hablantes, tool calling, agentes ni multilingüismo más allá del vietnamita.
- No se documentan modos especiales (thinking, visión, audio adicional) distintos del propio pipeline ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en vietnamita en equipos Mac: el modelo permite procesar audio localmente con `mlx-whisper`, sin enviar datos a servicios externos, adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo en vietnamita: se puede integrar en un pipeline que extraiga el audio, llame a `mlx_whisper.transcribe` y genere ficheros de subtítulos para publicar contenido en vietnamita.
- Investigación lingüística sobre vietnamita: útil para crear corpus transcritos a partir de grabaciones, aprovechando que el modelo está ajustado específicamente a ese idioma.
- Prototipado rápido en macOS: al ejecutarse sobre MLX, permite validar flujos ASR en un portátil Apple Silicon sin configurar CUDA ni GPUs dedicadas.
- Atención al cliente con voz en vietnamita: transcripción de llamadas grabadas para análisis de calidad o búsqueda posterior sobre el texto generado.
- Archivado y accesibilidad de contenido audiovisual: generación de transcripciones de material en vietnamita para hacerlo accesible o indexable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 3,1 GB en float16, por lo que se requiere memoria unificada suficiente para cargar los pesos y procesar el audio.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo está pensado para Apple Silicon (chips de la serie M) mediante MLX.
- Cabe en consumer GPU: no está orientado a GPUs NVIDIA; su destino es hardware Apple con memoria unificada.
- Opciones de despliegue: `mlx-whisper` (librería indicada en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| sangdth/phowhisper-large-mlx | no disponible (repo 3,1 GB fp16) | no disponible | vietnamita | BSD 3-Clause | MLX safetensors |
| vinai/PhoWhisper-large | no disponible en la informacion | no disponible | vietnamita | BSD 3-Clause | PyTorch (checkpoint original) |
| Whisper large (OpenAI) | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | PyTorch, entre otros |

La comparación se limita a lo que consta en la información proporcionada; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en vietnamita; no debe esperarse un rendimiento adecuado en otros idiomas.
- Al ser una conversión de pesos, hereda cualquier sesgo o limitación del PhoWhisper-large original, que no se detalla en esta información.
- Riesgo de alucinación y errores de transcripción inherentes a los sistemas ASR, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- La licencia BSD 3-Clause permite uso comercial, pero conviene revisar el texto completo de la licencia y las condiciones del modelo base de VinAI.
- El repositorio está pensado para `mlx-whisper` en Apple Silicon; no es directamente utilizable en otros entornos sin conversión adicional.
- El nombre del repositorio referenciado en el ejemplo de código (`sangdth/phowhisper-large-mlx-16bit`) difiere del ID del repositorio (`sangdth/phowhisper-large-mlx`), lo que puede provocar confusión al cargar el modelo.
- No se documentan garantías de mantenimiento ni actualizaciones por parte del autor de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sangdth/phowhisper-large-mlx
- Modelo base: https://huggingface.co/vinai/PhoWhisper-large
- Página oficial de PhoWhisper: https://github.com/VinAIResearch/PhoWhisper
- Librería mlx-whisper: https://pypi.org/project/mlx-whisper/
- Script de conversión (mlx-examples): https://github.com/ml-explore/mlx-examples/tree/main/whisper
