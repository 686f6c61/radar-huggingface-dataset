# poma-ai/primecut-mac-models

## Resumen

`poma-ai/primecut-mac-models` no es un modelo entrenado por su autor, sino un repositorio empaquetado de artefactos de inferencia que la aplicacion POMA PrimeCut para Mac con Apple Silicon descarga en el primer arranque. El repositorio agrupa, en un unico espacio de 18,6 GB, varios modelos de terceros en formato GGUF y ONNX: un modelo de documentos basado en Qwen3.5-4B, dos lectores de pagina LightOnOCR (0,8B y 4B), un lector adicional PaddleOCR-VL-1.5, un detector de layout PP-DocLayoutV3, un modelo de voz a texto Parakeet TDT 0.6B v3, un detector de actividad vocal Silero VAD y faster-whisper-large-v3-turbo.

El interes practico del repositorio es que documenta una arquitectura de pipeline multimodal completa para procesamiento de documentos y audio en local sobre hardware de Apple: cada pieza cubre una etapa distinta (deteccion de layout, OCR con conciencia de layout, descripcion de imagenes, transcripcion de voz y segmentacion de audio) y todas se distribuyen en formatos consumibles por runtimes locales como llama.cpp, ONNX Runtime o faster-whisper. Cada archivo conserva su licencia upstream y se verifica contra un SHA-256 fijado antes de usarse.

Los metadatos del Hub indican 752.393.024 parametros de pesos totales, aunque esta cifra no refleja el conjunto completo del repositorio, que contiene varios modelos independientes de distintos tamanos. El repositorio no publica pipeline, idiomas ni resultados de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo de modelos: transformers multimodales (Qwen3.5-4B, LightOnOCR-3, PaddleOCR-VL-1.5), detector de layout ONNX (PP-DocLayoutV3), modelos de reconocimiento de voz (Parakeet TDT 0.6B v3, faster-whisper-large-v3-turbo) y VAD (Silero VAD) |
| Parametros totales | 752.393.024 segun metadatos del Hub (no representa el total del repositorio, que agrupa varios modelos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_XL (Qwen3.5-4B), BF16 y F16 (LightOnOCR), GGUF sin cuantizacion especificada (PaddleOCR-VL-1.5), ONNX (PP-DocLayoutV3, Parakeet, Silero VAD, faster-whisper) |
| Idiomas soportados | no disponible a nivel de repositorio; Parakeet TDT 0.6B v3 cubre 25 idiomas europeos y faster-whisper-large-v3-turbo es multilingue |
| Licencia | per-file (cada archivo mantiene su licencia upstream; textos en `LICENSES/`) |
| Formato de pesos | GGUF, ONNX, safetensors/BF16-F16 segun el artefacto |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un contenedor de distribucion. La model card detalla el origen y la transformacion de cada artefacto. Qwen3.5-4B se incluye sin cambios desde `unsloth/Qwen3.5-4B-GGUF` en cuantizacion UD-Q4_K_XL junto con su proyector multimodal `mmproj` en BF16, y se usa como modelo de documentos para estructura, encabezados y descripciones de imagenes. LightOnOCR-3 se ofrece en dos tamanos (0,8B para OCR con conciencia de layout y 4B para escritura manuscrita), convertidos a GGUF con llama.cpp a partir de los modelos originales de LightOnAI. PaddleOCR-VL-1.5 se incluye sin cambios como segundo lector para paginas dificiles.

La parte no generativa del pipeline se cubre con PP-DocLayoutV3 en ONNX para deteccion de layout, Parakeet TDT 0.6B v3 en ONNX para voz a texto en 25 idiomas europeos, Silero VAD en ONNX para deteccion de actividad vocal y faster-whisper-large-v3-turbo para transcripcion multilingue. No se documentan datos de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF/DPO) ni innovaciones propias, ya que el autor no modifica los pesos upstream.

## Capacidades

- Procesamiento de documentos: deteccion de layout, extraccion de estructura y encabezados, y descripcion de imagenes mediante Qwen3.5-4B y PP-DocLayoutV3.
- OCR con conciencia de layout en dos niveles de capacidad (LightOnOCR-3 0,8B y 4B), incluyendo reconocimiento de escritura manuscrita con el modelo de 4B.
- Segundo lector OCR para paginas de dificultad alta con PaddleOCR-VL-1.5.
- Voz a texto en 25 idiomas europeos con Parakeet TDT 0.6B v3.
- Transcripcion multilingue adicional con faster-whisper-large-v3-turbo.
- Deteccion de actividad vocal para segmentar audio antes de transcribir con Silero VAD.
- Verificacion de integridad: cada archivo se comprueba contra un SHA-256 fijado antes de su uso.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional segun los tags del Hub.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivo administrativo en Mac: el pipeline combina PP-DocLayoutV3 para segmentar la pagina, LightOnOCR-3 para extraer texto con estructura y Qwen3.5-4B para generar encabezados y descripciones de imagenes, todo en local sin enviar documentos a la nube.
- Procesamiento de manuscritos y formularios: LightOnOCR-3 4B esta orientado especificamente a escritura manuscrita, lo que permite transcribir notas de campo o formularios cumplimentados a mano en equipos Apple Silicon.
- Recuperacion de paginas degradadas: PaddleOCR-VL-1.5 actua como segundo lector cuando el OCR principal falla, lo que resulta util en escaneos de baja calidad o con tablas complejas.
- Transcripcion de reuniones y entrevistas: Parakeet TDT 0.6B v3 cubre 25 idiomas europeos y Silero VAD segmenta el audio por turnos de voz, permitiendo generar actas o subtitulos en local.
- Subtitulado multilingue de video: faster-whisper-large-v3-turbo aporta transcripcion multilingue con un runtime optimizado, adecuado para generar subtitulos en lotes sobre un Mac.
- Pipeline RAG documental: la salida estructurada de OCR y layout puede indexarse en un sistema de recuperacion local, con Qwen3.5-4B generando resumenes y descripciones de figuras como metadatos enriquecidos.
- Cumplimiento y confidencialidad: al ejecutarse integramente en el dispositivo y verificar SHA-256 por archivo, el conjunto es adecuado para entornos donde los documentos no pueden salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de OCR, WER de transcripcion ni evaluaciones del modelo de documentos.

## Requisitos de hardware

- Repositorio completo: 18,6 GB en disco; el espacio necesario en inferencia es menor si solo se descargan los artefactos usados por cada flujo.
- Qwen3.5-4B en Q4_K_XL: aproximadamente 2,5-3 GB de pesos mas el proyector multimodal BF16; cabe en Mac con 8 GB de memoria unificada.
- LightOnOCR-3 0,8B en BF16: en torno a 1,6 GB; LightOnOCR-3 4B en BF16: en torno a 8 GB, por lo que conviene un Mac con 16 GB o mas.
- PaddleOCR-VL-1.5 en GGUF: depende de la cuantizacion del archivo, no especificada en la model card.
- PP-DocLayoutV3 en ONNX: modelo de deteccion de layout, consumo moderado de CPU/GPU.
- Parakeet TDT 0.6B v3 y Silero VAD en ONNX: pueden ejecutarse en CPU; faster-whisper-large-v3-turbo se beneficia de aceleracion en GPU.
- GPU recomendadas: el paquete esta disenado para Apple Silicon (M1/M2/M3/M4) con memoria unificada; no se documentan requisitos para GPU NVIDIA.
- Opciones de despliegue: llama.cpp para los GGUF, ONNX Runtime para los modelos ONNX y faster-whisper para Whisper; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | primecut-mac-models | Pipeline OCR manual (Tesseract + LLM) | Suite de vision documental en la nube |
|---|---|---|---|
| Naturaleza | Repositorio empaquetado de modelos de terceros | Combinacion de herramientas independientes | API gestionada |
| Formatos | GGUF, ONNX, BF16/F16 | Variable | No aplica |
| Ejecucion local | Si, en Apple Silicon | Si | No |
| Integridad verificada | SHA-256 por archivo | No por defecto | No aplica |
| Licencia | Per-file (Apache-2.0, MIT, CC-BY-4.0) | Mixta | Comercial |
| Cobertura de audio | Si (Parakeet, Whisper, Silero VAD) | No | Variable |
| Benchmarks publicados | No disponibles | No disponibles | Si, del proveedor |

No se dispone de datos de rendimiento para comparar numericamente frente a alternativas.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier limitacion de Qwen3.5-4B, LightOnOCR-3, PaddleOCR-VL-1.5, Parakeet, Whisper o Silero VAD se hereda tal cual.
- La licencia es per-file; el uso comercial exige revisar cada licencia upstream en `LICENSES/`. Parakeet TDT 0.6B v3 esta bajo CC-BY-4.0, lo que implica obligaciones de atribucion a NVIDIA.
- La cifra de 752.393.024 parametros de los metadatos del Hub no representa el total del repositorio y puede inducir a error al estimar requisitos de memoria.
- No se documentan longitudes de contexto ni idiomas soportados a nivel de repositorio; hay que consultar cada modelo upstream.
- Riesgo de alucinacion en las etapas generativas (descripcion de imagenes con Qwen3.5-4B y OCR con modelos multimodales), especialmente en paginas de baja calidad.
- El repositorio esta orientado a Apple Silicon; no se documenta soporte para otras plataformas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- No se publican benchmarks ni evaluaciones de calidad, por lo que la idoneidad en produccion debe validarse con datos propios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/poma-ai/primecut-mac-models
- Licencias del repositorio: https://huggingface.co/poma-ai/primecut-mac-models/tree/main/LICENSES
- Sitio del producto: https://poma-ai.com
- Qwen3.5-4B (GGUF): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- LightOnOCR-3 0.8B: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- LightOnOCR-3 4B: https://huggingface.co/lightonai/LightOnOCR-3-4B
- PaddleOCR-VL-1.5 (GGUF): https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5-GGUF
- PP-DocLayoutV3: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3
- PP-DocLayoutV3 (ONNX): https://huggingface.co/alex-dinh/PP-DocLayoutV3-ONNX
- Parakeet TDT 0.6B v3 (ONNX): https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Silero VAD (ONNX): https://huggingface.co/istupakov/silero-vad-onnx
- Silero VAD: https://github.com/snakers4/silero-vad
- faster-whisper-large-v3-turbo: https://huggingface.co/dropbox-dash/faster-whisper-large-v3-turbo
- whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
