# wwydmanski/speechless-flare-large-pl

## Resumen

Speechless FLARE Large — Polish (`wwydmanski/speechless-flare-large-pl`) es un paquete de modelos para reconocimiento visual del habla (lectura de labios silenciosa) en polaco, desarrollado por wwydmanski como localización y adaptación al polaco del proyecto `andytyler/speechless`. El repositorio no contiene un modelo de lenguaje generativo, sino un conjunto autocontenido de artefactos offline que incluye un codificador visual dual-stream FLARE Large, un decodificador de 6 capas, vocabulario SentencePiece de 512 tokens, el modelo de landmarks faciales de MediaPipe y un modelo ONNX de puntuación y capitalización para polaco.

El modelo parte de los checkpoints MIT `Anony94/FLARE-checkpoints` y se ha ajustado (fine-tuning) sobre aproximadamente 8,6 horas de vídeo polaco de cabezas parlantes. La evaluación sobre 200 clips de hablantes no vistos, sin audio y con `beam=10`, arroja un CER del 41,95 % y un WER del 73,20 %. Es relevante ahora porque demuestra que es posible construir pipelines de lip-reading en idiomas distintos del inglés con recursos abiertos y un bundle reproducible, aunque el rendimiento actual lo sitúa en un rango experimental más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual dual-stream FLARE Large (3D-ConvNeXt para labios y rostro + Conformer de 18 capas) y decodificador `SmallDecoder` de 6 capas con pérdida conjunta CTC + Attention |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia visual; vocabulario de 512 tokens SentencePiece) |
| Tipos de cuantizacion | FP16 en los pesos safetensors; el modelo de landmarks se distribuye en float16; el modelo de puntuación en ONNX (CPU) |
| Idiomas soportados | Polaco (`pl`), cubriendo las 35 letras polacas (`a-z` + `ąćęłńóśźż`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`encoder.safetensors`, `decoder.safetensors`) y ONNX (`polish.onnx`) |
| Modelo base | `Anony94/FLARE-checkpoints` |
| Tamano del repositorio | 1,0 GB |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

El componente principal es un codificador visual FLARE Large de doble flujo: una rama 3D-ConvNeXt procesa la región de labios y otra procesa el rostro completo, y la salida se pasa por un Conformer de 18 capas. Sobre esa representación actúa un decodificador `SmallDecoder` de 6 capas entrenado con una pérdida conjunta CTC + Attention sobre un vocabulario SentencePiece de 512 tokens en polaco (`dict.wrd.txt`). El bundle incluye además el FaceLandmarker de MediaPipe en float16 para la extracción de landmarks y el modelo ONNX `1-800-BAD-CODE/punct_cap_seg_47_language` para puntuación y truecasing en CPU.

El ajuste se realizó en dos etapas sobre aproximadamente 8,6 horas de vídeo polaco de cabezas parlantes, partiendo de los checkpoints MIT de `Anony94/FLARE-checkpoints`. No se dispone de información sobre la composición detallada del dataset, el número de tokens de entrenamiento, ni sobre el uso de técnicas de alineación o refinamiento posteriores. El repositorio incluye `manifest.json` y `flare.sha256` con metadatos de preprocesado y sumas de verificación SHA-256.

## Capacidades

- Reconocimiento visual del habla (lip-reading) en polaco a partir de vídeo silencioso, sin pista de audio.
- Extracción de landmarks faciales mediante MediaPipe FaceLandmarker incluido en el bundle.
- Puntuación y capitalización automática de la transcripción mediante el modelo ONNX en CPU.
- Procesamiento de vocabulario polaco completo con las 35 letras del alfabeto.
- Decodificación con búsqueda por haz (`beam=10` en la evaluación reportada).
- Ejecución offline y autocontenida: el bundle no requiere descargas adicionales durante la inferencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni generación de texto libre; es un modelo especializado de transcripción visual.

## Casos de uso

- Transcripción de vídeos sin audio para accesibilidad: el modelo permite generar subtítulos en polaco a partir de grabaciones donde la pista de sonido se ha perdido o está corrupta, usando únicamente la información visual de los labios.
- Archivística y recuperación de material histórico: digitalización de grabaciones mudas o deterioradas en archivos polacos, donde el lip-reading es la única vía para recuperar el contenido hablado.
- Investigación en reconocimiento visual del habla: base reproducible para comparar arquitecturas FLARE frente a alternativas en un idioma distinto del inglés, con métricas CER/WER publicadas sobre hablantes no vistos.
- Evaluación de pipelines de preprocesado: el bundle incluye landmarks, vocabulario y checksums, lo que facilita validar etapas intermedias (detección facial, alineamiento, tokenización) de forma aislada.
- Prototipado en macOS: el repositorio `speechless-pl` proporciona scripts de configuración y compilación para ejecutar el pipeline completo en local, útil para demos y pruebas de concepto.
- Análisis forense o de vigilancia con restricciones legales: en escenarios donde solo se dispone de vídeo sin audio y se necesita una transcripción aproximada, el modelo ofrece una primera pasada que luego puede revisarse manualmente.
- Docencia y divulgación: ejemplo práctico de adaptación de un modelo de lip-reading a un nuevo idioma con recursos abiertos y licencia MIT.

## Benchmarks y rendimiento

Evaluación sobre 200 clips de hablantes polacos no vistos, con `beam=10`, sin audio y solo vídeo silencioso, tras entrenamiento en dos etapas sobre ~8,6 horas de vídeo:

| Metrica | Valor |
|---|---|
| CER | 41,95 % |
| WER | 73,20 % |

Ejemplos de predicciones sobre hablantes no vistos:

| Referencia | Hipotesis |
|---|---|
| `na celu zapewnienie bezpieczeństwa energetycznego i bezpieczeństwa polaków` | `celu zapewnienie bezpieczeństwa energetycznego i bezpieczeństwa polaków` |
| `więc te wszystkie działania które podejmujemy mają na celu obniżenie cen` | `więc te wszystkie działania które podejmujemy mają na celu obniżenia celu` |

No se han publicado resultados comparativos frente a otros modelos de lip-reading en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB en disco y los pesos del codificador y decodificador se distribuyen en FP16, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; el proyecto de referencia (`speechless-pl`) está orientado a macOS, lo que sugiere ejecución en Apple Silicon (M-series) mediante Metal/Core ML.
- Cabe en GPU de consumo: sí, por el tamaño del bundle (1,0 GB) y el uso de FP16; no se especifican modelos concretos.
- Opciones de despliegue: el bundle se usa con el repositorio `speechless-pl` (scripts `setup_runtime.sh` y `build_and_run.sh`); el componente de puntuación se ejecuta en CPU vía ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se apoya en `Anony94/FLARE-checkpoints` (mismo codificador base, sin adaptación al polaco) y en el proyecto original `andytyler/speechless` (orientado al inglés). No hay cifras públicas de CER/WER de esos proyectos en la información disponible para establecer una comparación cuantitativa.

| Modelo | Idioma | Arquitectura | Licencia | CER/WER publicados |
|---|---|---|---|---|
| `wwydmanski/speechless-flare-large-pl` | Polaco | FLARE Large + SmallDecoder | MIT | CER 41,95 % / WER 73,20 % |
| `Anony94/FLARE-checkpoints` | no disponible | FLARE | MIT | no disponible |
| `andytyler/speechless` | Inglés | Speechless | no disponible | no disponible |

## Limitaciones y advertencias

- El WER del 73,20 % y el CER del 41,95 % indican un rendimiento experimental: las transcripciones requieren revisión humana y no son aptas para producción sin post-procesado.
- Entrenado con solo ~8,6 horas de vídeo polaco, lo que limita la generalización a acentos, condiciones de iluminación, ángulos de cámara y calidad de vídeo distintos de los del conjunto de entrenamiento.
- Depende de la detección de landmarks faciales; rostros ocluidos, de perfil o con mala resolución degradan la calidad de la transcripción.
- El vocabulario de 512 tokens SentencePiece es reducido y puede limitar la cobertura léxica en dominios especializados.
- No procesa audio: no es un modelo de ASR y no debe usarse como sustituto de un sistema de reconocimiento de voz cuando hay pista sonora disponible.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con vídeo de cabezas parlantes, puede verse afectado por sesgos de género, edad o etnia presentes en el dataset.
- Riesgo de alucinación: como todo modelo generativo secuencial, puede producir palabras plausibles no pronunciadas, especialmente en segmentos con baja información visual.
- Licencia MIT: permite uso comercial, pero deben respetarse los avisos de terceros recogidos en `THIRD_PARTY.md` del repositorio `speechless-pl` (MediaPipe, modelo de puntuación ONNX, etc.).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wwydmanski/speechless-flare-large-pl
- Repositorio Speechless PL: https://github.com/wwydmanski/speechless-pl
- Proyecto original Speechless: https://github.com/andytyler/speechless
- Checkpoints base FLARE: https://huggingface.co/Anony94/FLARE-checkpoints
- Avisos de terceros: https://github.com/wwydmanski/speechless-pl/blob/main/THIRD_PARTY.md
