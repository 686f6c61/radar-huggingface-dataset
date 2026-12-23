# Nukthean/krama-asr-khmer

## Resumen

Krama Khmer ASR v3 (`krama-asr-khmer`) es un modelo de reconocimiento automático del habla (ASR) para jemer, desarrollado por el usuario Nukthean y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino de `google/embeddinggemma-2` (el encoder de audio del modelo base) al que se añaden un lector CTC bidireccional de 6 capas con RoPE y un decodificador causal de jemer de 3 capas, sumando 345 millones de parámetros totales y un vocabulario de 4.096 tokens.

El modelo resuelve la transcripción de voz en jemer en entornos con recursos limitados: está pensado para inferencia offline en CPU, GPU y navegador, con variantes en PyTorch (SafeTensors en `bfloat16`) y ONNX con cuantización dinámica INT8. Fue entrenado sobre 1.744 horas de audio en jemer procedente de corpus públicos y propios, depurados y deduplicados.

Su relevancia actual radica en que el jemer es un idioma con pocos recursos ASR de calidad y con muy poca cobertura en modelos multilingües generalistas. Krama v3 ofrece CER por debajo del 6 % en cuatro conjuntos de test públicos, incluyendo hablantes no vistos, y lo hace con un tamaño de repositorio de 1,4 GB y soporte de ejecución en navegador mediante WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio de `google/embeddinggemma-2` + lector CTC bidireccional de 6 capas con RoPE + decodificador causal de jemer de 3 capas (encoder-decoder con CTC) |
| Parametros totales | 347.097.824 (aproximadamente 345 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; el audio de más de 25 s se divide automáticamente en valles de silencio y se recompone |
| Tipos de cuantizacion | `bfloat16` en SafeTensors (repo principal); INT8 dinámico en la variante ONNX |
| Idiomas soportados | Jemer (`km`) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (PyTorch, `bfloat16`); ONNX (INT8 dinámico) en repositorio separado |
| Tamano del repositorio | 1,4 GB (pesos PyTorch de 662 MB; ONNX de 366 MB) |
| Vocabulario | 4.096 tokens de jemer |
| Pipeline | `automatic-speech-recognition` |

## Arquitectura y entrenamiento

El modelo parte del encoder de audio de `google/embeddinggemma-2` y le añade dos componentes: un lector CTC bidireccional de 6 capas con codificación posicional rotatoria (RoPE) y un decodificador causal de jemer de 3 capas. El resultado es una arquitectura híbrida encoder-decoder que combina decodificación CTC con re-scoring mediante el decodificador, lo que permite tres modos de decodificación: `joint` (por defecto, CTC paso a paso más decodificador de 3 capas), `beam5` (búsqueda por haz con re-scoring) y `greedy` (el más rápido).

El entrenamiento se realizó sobre 1.744 horas de audio en jemer, construidas a partir de un corpus propio depurado y deduplicado (`Nukthean/krama-asr-khmer-corpus`) que integra Digital Divide Data Khmer Speech, NTQAI NXKMER-TTS-450, Google FLEURS `km_kh`, sengtha iAny Khmer Voice, OpenSLR 42, seanghay MPWT y GRKPP Speech, además de unas 200 horas de audio conversacional y con cambio de código. Se aplicó aumento de datos con ruido MUSAN y respuestas a impulso de sala de OpenSLR. La model card no detalla si hubo etapas de RLHF o DPO ni el número exacto de tokens de audio procesados.

Una innovación destacable es el tratamiento de audio largo: los segmentos de más de 25 segundos se dividen automáticamente en valles de silencio y se recomponen de forma limpia, lo que evita truncamientos en grabaciones largas sin necesidad de un mecanismo de atención de contexto extendido.

## Capacidades

- Transcripción de voz a texto en jemer (`km`) con salida en escritura jemer.
- Tres modos de decodificación configurables (`joint`, `beam5`, `greedy`) que permiten intercambiar precisión por velocidad.
- Procesamiento de audio largo mediante segmentación automática en valles de silencio y recompuesto posterior.
- Inferencia offline en CPU, GPU y navegador (WASM), sin dependencia de servicios en la nube.
- Ejecución sin PyTorch mediante la variante ONNX con cuantización INT8 dinámica.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento. El modelo es exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en jemer: el modelo divide automáticamente el audio de más de 25 segundos en valles de silencio, por lo que puede procesar grabaciones largas sin truncar y con CER en torno al 3-5 % en condiciones limpias.
- Subtitulado y accesibilidad de contenido audiovisual en jemer: con modos `beam5` o `greedy` a 17-19 veces tiempo real en CPU, es viable generar subtítulos de forma offline para vídeos y podcasts sin infraestructura GPU.
- Atención al cliente y centros de llamadas: la variante ONNX INT8 de 366 MB permite desplegar transcripción en servidores CPU sin GPU, lo que reduce costes en entornos donde el jemer es el idioma principal.
- Aplicaciones web sin instalación: la demo en Space estático con WASM (~340 MB en caché) permite ofrecer transcripción en el navegador del usuario, útil para herramientas de dictado o formularios por voz.
- Investigación lingüística y corpus ASR: al ser Apache 2.0 y estar entrenado sobre corpus públicos documentados, sirve como base para fine-tuning en dominios específicos (médico, legal, agrícola) o para generar transcripciones de referencia.
- Sistemas de dictado offline en dispositivos: el tamaño de 662 MB en `bfloat16` y 366 MB en INT8 lo hace apto para portátiles y equipos de gama media sin GPU dedicada.
- Evaluación comparativa de ASR de bajos recursos: los cuatro conjuntos de test públicos (DDD, NXKMER, FLEURS, iAny) permiten reproducir la evaluación y comparar con otros sistemas de jemer.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (CER en %, menor es mejor; `verified: false` en el model-index):

| Modelo | DDD | NXKMER | FLEURS (no visto) | iAny (no visto) |
|---|---:|---:|---:|---:|
| Krama v3 (`joint`, por defecto) | 2,76 | 4,02 | 5,19 | 2,51 |
| Krama v3 (`beam5`, rápido) | 3,70 | 4,13 | 6,18 | 2,82 |
| Krama v3 (`greedy`, más rápido) | 4,34 | 4,40 | 6,53 | 2,92 |
| Krama v2 (`beam5`) | 3,20 | 4,12 | 6,12 | 2,69 |
| Sota-ASR-Khmer v4b (`beam5`) | 2,08 | 4,35 | 5,64 | 2,28 |

El model-index oficial recoge además un CER macro conjunto del 3,62 % sobre el conjunto `4-Public-Domain Clean` (765 clips) del corpus `Nukthean/krama-asr-khmer-corpus`.

Velocidad declarada en CPU por modo de decodificación:

| Modo | Velocidad (CPU) | CER FLEURS |
|---|---:|---:|
| `joint` (por defecto) | ~9× tiempo real | 5,19 % |
| `beam5` | ~17× tiempo real | 6,18 % |
| `greedy` | ~19× tiempo real | 6,53 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en `bfloat16` para los 662 MB de pesos más activaciones y buffers de audio; en la variante ONNX INT8 el peso es de 366 MB y la huella en RAM ronda 0,5-1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problemas, aunque el modelo no está optimizado para GPUs de gran escala.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM, y también en CPU sin GPU.
- Opciones de despliegue: PyTorch con `transformers` y `safetensors` (repo principal), `onnxruntime` con la variante ONNX INT8, navegador mediante WASM en el Space de demostración, y la CLI y aplicación web offline del repositorio de GitHub `NukThean/krama-asr-khmer`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo ASR de este tipo.
- Latencia y throughput estimados: en CPU, entre 9 y 19 veces tiempo real según el modo de decodificación (según el autor). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER medio en test públicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krama Khmer ASR v3 | 345 M | Segmentación automática >25 s | 2,51-5,19 % (según conjunto) | Apache 2.0 | Hugging Face (PyTorch, ONNX), Space WASM, GitHub |
| Krama Khmer ASR v2 | No disponible | No disponible | 2,69-6,12 % | No disponible | Hugging Face |
| Sota-ASR-Khmer v4b | No disponible | No disponible | 2,28-5,64 % | No disponible | No disponible |
| Modelos ASR multilingües generalistas (p. ej. Whisper) | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos incluidos en la model card del autor. No se dispone de datos de benchmarks de modelos ASR multilingües generalistas sobre jemer en la información proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en jemer (`km`); no soporta otros idiomas ni cambio de código fuera del jemer, aunque el corpus de entrenamiento incluyó audio con cambio de código.
- Los resultados de benchmarks están declarados por el autor con `verified: false` en el model-index; no han sido verificados de forma independiente.
- El modelo es un sistema ASR y no un modelo generativo general: no tiene capacidades de razonamiento, tool calling ni agentes, y no debe usarse para tareas fuera de la transcripción de voz.
- Riesgo de alucinación y errores de transcripción en audio con ruido, acento marcado, habla solapada o vocabulario técnico no representado en el corpus de entrenamiento.
- La segmentación automática de audio de más de 25 s depende de la detección de valles de silencio; en grabaciones con ruido continuo o música de fondo puede degradar la calidad de la transcripción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `google/embeddinggemma-2` puede tener sus propios términos de uso que conviene revisar antes de desplegar en producción.
- La variante ONNX INT8 introduce una pérdida de precisión adicional respecto a la versión `bfloat16`; no se han publicado métricas específicas de CER para la versión cuantizada.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nukthean/krama-asr-khmer
- Variante ONNX: https://huggingface.co/Nukthean/krama-asr-khmer-onnx
- Demo en navegador (Space): https://huggingface.co/spaces/Nukthean/krama-asr-khmer-demo
- Repositorio en GitHub: https://github.com/NukThean/krama-asr-khmer
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Corpus de entrenamiento: https://huggingface.co/datasets/Nukthean/krama-asr-khmer-corpus
- Digital Divide Data Khmer Speech: https://huggingface.co/datasets/Digital-Divide-Data/khmer-speech-dataset
- NTQAI NXKMER-TTS-450: https://huggingface.co/datasets/NTQAI/nxkmer-tts-450
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- sengtha iAny Khmer Voice: https://huggingface.co/datasets/sengtha/iany-khmer-voice
- seanghay MPWT Speech: https://huggingface.co/datasets/seanghay/khmer_mpwt_speech
- seanghay GRKPP Speech: https://huggingface.co/datasets/seanghay/khmer_grkpp_speech
- OpenSLR 42 Khmer: https://www.openslr.org/42/
- MUSAN (aumento de ruido): https://www.openslr.org/17/
- OpenSLR RIRs (respuestas a impulso de sala): https://www.openslr.org/28/
