# QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF

## Resumen

`QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF` es una cuantizacion en formato GGUF a 4 bits (Q4_0) del modelo multimodal `google/gemma-4-12B-it`, publicada por QUASAR-QAT. El modelo base es un Gemma 4 de 12B parametros (11.907.350.576 pesos segun los metadatos del Hub) con capacidades de vision, audio, razonamiento con etiquetas think, function calling y contexto largo. La cuantizacion se ha obtenido mediante quantizacion-aware training (QAT) nativo, no mediante cuantizacion post-entrenamiento clasica.

La relevancia de esta ficha radica en que el autor reporta una fidelidad al modelo BF16 superior a las alternativas populares de 4 bits: un KL de 0,048 frente a 0,069 de la Q4_0 QAT oficial de Google, 0,108 de la Q4_0 con imatrix de Unsloth y 0,156 de una Q4_0 estandar generada con `llama-quantize`. Todo ello sin aumentar el tamano del fichero respecto a la version de Google y manteniendo compatibilidad con el runtime estandar de Q4_0 en `llama.cpp`, Ollama y LM Studio. El repositorio ocupa 7,2 GB y esta publicado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; la model card no detalla arquitectura) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona "long-context" en tags, sin cifra) |
| Tipos de cuantizacion | Q4_0, 4 bits, weight-only, con QAT nativo |
| Idiomas soportados | Ingles y multilingue (`en`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-12B-it`, un modelo instruido de la familia Gemma 4 de Google con capacidades multimodales (texto, imagen y audio segun los tags del repositorio) y pipeline declarado `image-text-to-text`. La model card no desglosa la arquitectura del base, por lo que se indica como no disponible.

La innovacion de esta distribucion es el proceso de cuantizacion: QUASAR-QAT ha realizado QAT nativo sobre el modelo, entrenando los codigos INT4 directamente y preservandolos en el GGUF final, en lugar de aplicar una conversion posterior sin entrenamiento. El autor reporta que la fidelidad al BF16 se mide con KL y con la tasa de acuerdo top-1 sobre prompts de chat reservados, usando el mismo harness y backend de `llama.cpp` para todas las comparaciones y la misma referencia BF16. Existe un paper del metodo (arXiv:2608.13966) y un gemelo W4A16 (`QUASAR-W4A16-G64`) que comparte los codigos entrenados y sirve para medir bajo transformers.

## Capacidades

- Generacion de texto conversacional e instruida (pipeline `image-text-to-text`).
- Razonamiento explicito mediante etiquetas think.
- Vision: procesamiento de imagen y texto combinados.
- Audio: los tags incluyen `audio`, aunque la model card no detalla la interfaz.
- Function calling y tool calling.
- Flujos agenticos y comportamiento multi-paso (tag `agentic`).
- Contexto largo (tag `long-context`, sin cifra concreta).
- Multilingue, con ingles como idioma principal.
- Compatible con Ollama, llama.cpp y LM Studio.
- Ejecutable con un unico comando: `ollama run hf.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF` o `llama-cli -hf QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF`.

## Casos de uso

- Despliegue local de un asistente multimodal: al ocupar 7,2 GB en disco, el modelo cabe en GPUs de consumo con 8-12 GB de VRAM y puede ejecutarse con llama.cpp u Ollama para consultas sobre imagenes y audio sin salida a la nube.
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno y tool calling para consultar sistemas internos, y su cuantizacion QAT mantiene alta fidelidad al BF16 en contexto largo y flujos agenticos.
- Generacion de codigo asistida en entornos restringidos: al ser Apache 2.0 y ejecutarse en local, puede integrarse en pipelines internos con function calling para invocar herramientas de compilacion o tests.
- Analisis de documentos con vision: el pipeline `image-text-to-text` permite incorporar capturas, escaneos y paginas renderizadas en el razonamiento antes de responder.
- Agentes multi-paso con herramientas: la combinacion de tool calling, razonamiento con etiquetas think y contexto largo permite construir bucles de planeacion-ejecucion en un unico modelo local.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un harness reproducible en `EVAL.md`, por lo que sirve como referencia para medir KL frente a BF16 en nuevos despliegues.
- Prototipado de asistentes por voz: el tag `audio` sugiere capacidad de entrada de audio; conviene validar el soporte real antes de produccion porque la model card no detalla la interfaz.

## Benchmarks y rendimiento

Los datos siguientes son declarados por el autor (no verificados en el model-index). La comparacion de KL se ha realizado con el mismo harness, prompts, build de llama.cpp y backend sobre el modelo BF16.

Fidelidad al BF16 (Q4_0, llama.cpp):

| Modelo | KL(BF16 ‖ modelo) ↓ | Acuerdo top-1 ↑ |
|---|---:|---:|
| QUASAR Q4_0 | 0,048 | 94,3 % |
| Google QAT Q4_0 | 0,069 | 93,5 % |
| Unsloth Q4_0 (imatrix) | 0,108 | 91,6 % |
| Q4_0 estandar (llama-quantize, sin imatrix) | 0,156 | 89,8 % |

Comparacion con repacks y formatos mixtos:

| GGUF | KL(BF16 ‖ modelo) ↓ |
|---|---:|
| QUASAR Q4_0 | 0,048 |
| Repack de la QAT de Google por Unsloth (Q4_0) | 0,053 |
| LM Studio Q4_K_M | 0,110 |

Gemelo W4A16 bajo transformers:

| Modelo (W4A16) | KL(BF16 ‖ modelo) ↓ | Acuerdo top-1 ↑ |
|---|---:|---:|
| QUASAR W4A16-G64 | 0,034 | 95,5 % |
| Google QAT W4A16-CT | 0,044 | 94,8 % |

Benchmarks aguas abajo (medidos sobre el gemelo W4A16-G64, con los mismos codigos entrenados):

| Benchmark | QUASAR | Google QAT |
|---|---:|---:|
| MMLU | 70,4 | 67,8 |
| IFEval | 87,6 | 87,3 |
| ARC-Challenge | 51,3 | 50,1 |
| AGIEval | 24,2 | 22,6 |
| Media | 58,4 | 57,0 |

El autor indica que la diferencia en MMLU (+2,6 puntos) es estadisticamente robusta, con intervalo de confianza al 95 % de [+2,0, +3,2] obtenido mediante bootstrap emparejado sobre 14.042 preguntas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 7,2 GB; la carga en GPU requiere aproximadamente 7,5-9 GB de VRAM segun el contexto y la cache de KV.
- GPU recomendadas: no se han publicado recomendaciones en la informacion disponible. Por tamano, el modelo es apto para GPUs de 12 GB o superiores; en el caso de los gemelos del ecosistema del autor (Qwen4-35B-A3B, 7,8 a 27,8 GB) se menciona que corren por completo en GPU, incluido Mac, pero no se afirma lo mismo para este fichero.
- Cabe en GPU de consumo: si, en el rango de 8 GB con contexto corto y en 12 GB o mas con contexto largo; no hay datos oficiales por modelo concreto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (`ollama run hf.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF`) y LM Studio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | KL al BF16 ↓ | Licencia | Estado |
|---|---|---:|---|---:|---|---|
| QUASAR Q4_0 (esta ficha) | 11,9 B | no disponible | GGUF Q4_0 | 0,048 | Apache 2.0 | Publicado |
| Google QAT Q4_0 | 11,9 B | no disponible | GGUF Q4_0 | 0,069 | Apache 2.0 | Publicado |
| Unsloth Q4_0 (imatrix) | 11,9 B | no disponible | GGUF Q4_0 | 0,108 | Apache 2.0 | Publicado |
| LM Studio Q4_K_M | 11,9 B | no disponible | GGUF Q4_K_M | 0,110 | Apache 2.0 | Publicado |

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor, con la marca `verified: false` en el model-index; conviene reproducirlos con `EVAL.md` antes de basar decisiones de produccion en ellos.
- Los benchmarks aguas abajo se han medido sobre el gemelo W4A16-G64, no sobre este GGUF Q4_0; el autor asume que comparten codigos entrenados, pero la evaluacion directa del Q4_0 solo cubre KL y acuerdo top-1.
- Riesgo de alucinacion inherente a un modelo de 12B cuantizado a 4 bits; los datos de fidelidad reducen el desplazamiento respecto al BF16 pero no lo eliminan.
- La model card no aporta datos de sesgo, composicion del dataset de entrenamiento ni evaluaciones de seguridad; no hay informacion disponible sobre estos puntos.
- La longitud de contexto no se especifica numericamente; el tag `long-context` no permite planificar la memoria de KV en produccion sin medir.
- La interfaz de audio se menciona solo mediante tags; el soporte real en `llama.cpp` u Ollama no esta documentado.
- La licencia declarada es Apache 2.0, pero el enlace de licencia apunta al repositorio del modelo base en Google; conviene verificar las condiciones aplicables al uso comercial antes de desplegar.
- Los resultados de KL dependen de la build de `llama.cpp` y del backend; reproducciones con otras builds pueden variar y no invalidan los datos del autor automaticamente.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Evaluacion: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-Q4_0-GGUF/blob/main/EVAL.md
- Paper: https://arxiv.org/abs/2608.13966
- Proyecto: https://quasar-qat.github.io/
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Coleccion Gemma 4 4-bit QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Gemelo W4A16: https://huggingface.co/QUASAR-QAT/gemma-4-12B-it-QUASAR-W4A16-G64
- Kit Qwen4-35B-A3B: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Swift-Qwen4 GGUF v2: https://huggingface.co/QUASAR-QAT/Swift-Qwen4-35B-A3B-GGUF
- MLX 4-bit: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-MLX-4bit
- NVFP4: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-NVFP4
- W4A16-G128: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-QUASAR-W4A16-G128
- Coleccion Qwen4: https://huggingface.co/collections/QUASAR-QAT/qwen4-35b-a3b-gguf-quasar-qat-6b1c74d3317a016b75dc527d
- Inkling 2 Mini GGUF: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Comparativa de referencia (Google): https://huggingface.co/google/gemma-4-12B-it-qat-q4_0-gguf
- Comparativa de referencia (Google W4A16): https://huggingface.co/google/gemma-4-12B-it-qat-w4a16-ct
- Alternativa (Unsloth Q4_0): https://huggingface.co/unsloth/gemma-4-12b-it-GGUF
- Alternativa (Unsloth QAT repack): https://huggingface.co/unsloth/gemma-4-12B-it-qat-GGUF
- Alternativa (LM Studio Q4_K_M): https://huggingface.co/lmstudio-community/gemma-4-12B-it-GGUF
