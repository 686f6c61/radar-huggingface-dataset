# wwydmanski/speechless-flare-large-pl

## Resumen

Speechless FLARE Large Polish (`speechless-flare-large-pl`) es un paquete de reconocimiento visual del habla (lectura labial silenciosa) para polaco, desarrollado por wwydmanski como adaptación experimental del proyecto Speechless. El modelo combina un codificador visual dual-stream FLARE Large (rama de labios 3D-ConvNeXt más rama facial y un Conformer de 18 capas) con un decodificador tipo Transformer de 6 capas que trabaja sobre un vocabulario SentencePiece de 512 tokens, entrenado con pérdida conjunta CTC y atención.

El paquete está pensado para funcionar de forma completamente offline con Speechless PL (localización polaca de andytyler/speechless) y se distribuye como bundle autocontenido: pesos encoder/decoder en FP16, vocabulario, modelo de landmarks faciales de MediaPipe y modelo ONNX de puntuación y truecasing. El autor lo publica explícitamente como **prototipo de investigación temprano, no listo para producción**: frente a las más de 1.700 horas de vídeo del FLARE inglés original, este checkpoint polaco se ha afinado con unos 13,2 horas de vídeo polaco (webcams caseras y discursos parlamentarios).

Es relevante ahora porque cubre un nicho poco servido —reconocimiento visual del habla en polaco, sin audio— y lo hace con una licencia MIT y pesos abiertos, sirviendo como línea base reproducible para escalar datos y para fine-tuning comunitario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual dual-stream FLARE Large (3D-ConvNeXt labial + rama facial + Conformer de 18 capas) + decodificador Transformer de 6 capas (`SmallDecoder`) con CTC + atención |
| Parametros totales | no disponible (el repo ocupa 1,8 GB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo de contexto largo; secuencia de vídeo con vocabulario de 512 tokens) |
| Tipos de cuantizacion | FP16 (safetensors); componentes auxiliares en ONNX y float16 (MediaPipe); no se documentan cuantizaciones GGUF/INT8 del encoder/decoder |
| Idiomas soportados | polaco (pl) |
| Licencia | MIT |
| Formato de pesos | safetensors (encoder.safetensors, decoder.safetensors), ONNX (polish.onnx) y MediaPipe task (landmarks.task) |

## Arquitectura y entrenamiento

El modelo sigue el esquema FLARE (Fast Lip-reading with Articulated Representation Encoder): dos corrientes visuales paralelas —una centrada en la boca con 3D-ConvNeXt y otra sobre el rostro completo— fusionadas en un Conformer de 18 capas que produce representaciones espacio-temporales del habla visual. El codificador se inicializó desde `Anony94/FLARE-checkpoints` (MIT) y se afinó sobre aproximadamente 13,2 horas de vídeo polaco que combinan webcams caseras en primer plano y discursos parlamentarios (Sejm).

El decodificador es un `SmallDecoder` de 6 capas entrenado con un vocabulario SentencePiece de 512 tokens que cubre las 35 letras polacas (`a-z` más `ąćęłńóśźż`), optimizado con una combinación de pérdidas CTC y atención. El postprocesado se apoya en el modelo ONNX `1-800-BAD-CODE/punct_cap_seg_47_language` para puntuación y capitalización, y en MediaPipe FaceLandmarker para la detección de puntos faciales. No se documenta uso de RLHF ni DPO; el entrenamiento es supervisado sobre transcripciones (entrenamiento con pérdida CTC + atención).

## Capacidades

- Reconocimiento visual del habla (lectura labial) en polaco a partir de vídeo, sin usar audio.
- Segmentación y puntuación automática de la salida mediante un modelo ONNX auxiliar con soporte nativo de polaco.
- Detección de landmarks faciales integrada en el bundle (MediaPipe FaceLandmarker).
- Funcionamiento offline y autocontenido: todos los artefactos necesarios (pesos, vocabulario, modelos auxiliares, manifiesto y checksums SHA-256) están en el repositorio.
- Soporte de las 35 letras del alfabeto polaco en el vocabulario de salida.
- No dispone de tool calling, razonamiento multi-paso, visión general ni generación de código: la tarea es exclusivamente ASR visual.

## Casos de uso

- Subtitulado accesible de vídeo sin audio: en grabaciones donde el audio está ausente, corrupto o silenciado (por ejemplo, directos con música de fondo), el modelo puede generar transcripciones aproximadas a partir del movimiento labial, adecuado por su vocabulario polaco completo y su pipeline de puntuación incluido.
- Investigación en ASR visual polaco: sirve como línea base pública y reproducible con licencia MIT para comparar métodos de lectura labial en polaco y para desarrollar nuevos datasets.
- Prototipado de interfaces de accesibilidad en macOS: el bundle se integra con Speechless PL mediante el script de instalación documentado, permitiendo experimentar con dictado silencioso y comandos por voz en entornos sin micrófono.
- Fine-tuning comunitario: el autor lo publica como punto de partida para escalar con más horas de vídeo; los pesos en FP16 y la licencia MIT facilitan el ajuste por terceros.
- Análisis de discursos parlamentarios: en el dominio formal del Sejm el modelo alcanza un CER del 13,17% sobre hablantes no vistos, por lo que puede emplearse para transcripción asistida de plenos y comparecencias con revisión humana posterior.
- Procesamiento de archivo en lote: al ser un bundle offline sin dependencias de red, encaja en pipelines batch de transcripción de grabaciones de webcam antiguas o almacenadas en local.
- Evaluación de sistemas multimodales: utilizable como componente de un sistema que combine lectura labial con audio para comprobar si mejora la robustez en entornos ruidosos.

## Benchmarks y rendimiento

Evaluación del autor con `beam=10`, sin audio y sobre hablantes no vistos (200 clips por dominio):

| Dominio | Clips | CER | WER |
|---|---:|---:|---:|
| Habla polaca formal y clara (Sejm) | 200 | 13,17% | 34,15% |
| Webcams caseras de habla coloquial (IRL) | 200 | 50,23% | 79,28% |

Ejemplos de predicción silenciosa sobre hablantes no vistos (referencia frente a hipótesis):

- `REF: te statystyki mogłyby być inne gdybyśmy wprowadzili rozwiązanie które dotyczyłoby wszystkich dróg` / `HYP: te statystyki mogłyby być inne dybyśmy wprowadzili rozwiązane które dotyczyłoby wszystkich dług`
- `REF: zechce podnieść rękę i nacisnąć przycisk` / `HYP: zechce podnieść rękę i nacisnąć przycisk`
- `REF: patrzcie idzie dzisiaj huda beauty` / `HYP: patrzcie idzie jakoś kunapiusz`
- `REF: no właśnie jest przypał z tymi lampkami` / `HYP: no właśnie kiedyś przyjebał ze lampisał`

No se han publicado resultados de benchmarks comparativos (MMLU, GSM8K u otros) en la información disponible; los únicos datos son los CER/WER anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,8 GB y los pesos del encoder y decoder están en FP16, por lo que la huella en memoria se sitúa en el orden de unos pocos GB, más el coste del modelo de landmarks.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090; también en A100/H100 si se integra en flujos de investigación.
- Cabe en GPU consumer: sí (pesos FP16 de 1,8 GB en el repositorio).
- Opciones de despliegue: el bundle está pensado para Speechless PL en macOS, con instalación mediante `script/setup_runtime.sh` y `hf download`. Ejecución offline local; los componentes auxiliares en ONNX (puntuación) funcionan en CPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Datos de entrenamiento | CER (Sejm) | WER (Sejm) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| speechless-flare-large-pl (este) | Polaco | ~13,2 h | 13,17% | 34,15% | MIT | HF, prototipo experimental |
| FLARE original (inglés) | Inglés | >1.700 h de vídeo | no disponible | no disponible | MIT (según model card) | Público |
| Anony94/FLARE-checkpoints | Inglés | no disponible | no disponible | no disponible | MIT | HF (checkpoints base) |

No se han identificado en la información disponible otros modelos comparables de lectura labial en polaco con pesos abiertos.

## Limitaciones y advertencias

- Prototipo experimental muy temprano: el propio autor advierte de que no está listo para uso cotidiano ni para producción.
- Rendimiento muy degradado en habla coloquial de webcam: CER del 50,23% y WER del 79,28% sobre hablantes no vistos, con errores frecuentes en articulación rápida o no frontal.
- Sesgo de dominio: entrenamiento concentrado en discursos parlamentarios y webcams en primer plano; fuera de esos encuadres el rendimiento puede caer drásticamente.
- Datasets reducidos (~13,2 h frente a >1.700 h del modelo inglés), lo que limita la generalización a nuevos hablantes, acentos y condiciones de iluminación.
- Riesgo alto de alucinación de palabras: los ejemplos muestran sustituciones y palabras inventadas, por lo que cualquier salida debe revisarse manualmente antes de usarse.
- Dependencia de landmarks faciales: caras ocluidas, giros de cabeza o vídeo de baja calidad pueden degradar la detección de puntos faciales y, con ello, la transcripción.
- Licencia MIT: permite uso comercial, pero el autor no garantiza idoneidad para producción; se debe verificar el aviso de terceros en `THIRD_PARTY.md` (MediaPipe FaceLandmarker, modelo ONNX de puntuación).
- Cobertura lingüística restringida al polaco; no soporta otros idiomas.

## Enlaces

- [Hugging Face: wwydmanski/speechless-flare-large-pl](https://huggingface.co/wwydmanski/speechless-flare-large-pl)
- [Repositorio Speechless PL](https://github.com/wwydmanski/speechless-pl)
- [Repositorio Speechless original (andytyler)](https://github.com/andytyler/speechless)
- [Checkpoints base: Anony94/FLARE-checkpoints](https://huggingface.co/Anony94/FLARE-checkpoints)
- [Aviso de terceros](https://github.com/wwydmanski/speechless-pl/blob/main/THIRD_PARTY.md)
