# roman220220/gemma-4-E4B-it-gptq-mlx-jang

## Resumen

Gemma 4 E4B es un modelo multimodal de Google (familia Gemma 4) que procesa texto, imagen y audio, publicado originalmente con entrenamiento consciente de cuantizacion (QAT) sobre la rejilla q4_0 de llama.cpp. Esta ficha describe la conversion a MLX realizada por el usuario roman220220, que reproduce exactamente esa rejilla de cuantizacion para ejecucion nativa en Apple Silicon, en lugar de recuantizar con los metodos habituales de `mlx_lm.convert`.

El modelo parte de los pesos maestros `google/gemma-4-E4B-it-qat-q4_0-unquantized` y conserva los codigos de 4 bits del GGUF oficial de Google bloque a bloque, con un total de 10.403.616.074 parametros y un repositorio de 6,0 GB. La relevancia de esta version radica en que mantiene la fidelidad al checkpoint QAT (KL de 0,026 y 92,5 % de acuerdo top-1 frente a los pesos maestros en bf16) mientras reduce el tamano a 5,95 GB y mejora el throughput de decodificacion en un 34 % respecto a la build QAT de mlx-community.

La licencia es Apache 2.0 y el formato de pesos es safetensors en la libreria MLX. El modelo esta pensado para despliegue local en macOS sobre Apple Silicon, con soporte de chat, vision y transcripcion de audio a traves del runtime mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder de texto con torres de vision y audio); detalles de capas no disponibles |
| Parametros totales | 10.403.616.074 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afines grupo 32 en 228 lineales del decoder de texto (rejilla q4_0), 8 bits en 114 lineales seleccionados por sensibilidad, embeddings a 6 bits, torres de vision y audio a 8 bits, normas sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 E4B instruct entrenado por Google con quantization-aware training especificamente para la rejilla q4_0 de llama.cpp. La conversion a MLX aprovecha que la cuantizacion afine de 4 bits con grupo 32 de MLX almacena `scale·q + bias`; fijando `scale = d` y `bias = -8d` se obtiene exactamente la rejilla de q4_0. De este modo, los 228 lineales del decoder de texto conservan los mismos codigos y escalas que el GGUF oficial, con la unica diferencia de redondear la escala de fp16 a bf16 (el tipo de escala de MLX), lo que supone menos de 1/64 de paso por peso.

Sobre esa base, el autor elevo a 8 bits 114 lineales del texto seleccionados por medicion: cada uno se puntuo por la divergencia KL que elimina frente a los pesos maestros bf16 por MB anadido, y los mejores 114 caben en +100 MB (principalmente puertas de entrada y proyecciones por capa, 60, y proyecciones de atencion, 53, mas un lineal MLP). El resto sigue el reparto de Google: embeddings a 6 bits (equivalente al Q6_K del GGUF), torres de vision y audio a 8 bits (no fueron entrenadas con QAT) y normas intactas. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat instruct.
- Comprension de imagenes: identificacion de objetos y descripcion de fotografias a traves de la torre de vision.
- Procesamiento de audio: transcripcion de voz mediante la torre de audio.
- Razonamiento y respuesta a preguntas generales en formato chat.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo responde en chat multi-turno dentro de la app LLMTray o via mlx-lm, sin enviar datos fuera del equipo, lo que encaja con requisitos de privacidad en entornos profesionales.
- Descripcion y etiquetado de imagenes en local: la torre de vision permite nombrar el contenido de una fotografia, util para organizar bibliotecas fotograficas o generar metadatos sin subir archivos a la nube.
- Transcripcion de audio offline: la torre de audio transcribe voz, adecuado para notas de reuniones o dictado en un MacBook sin conexion.
- Prototipado rapido de aplicaciones multimodales: al exponerse mediante una API compatible con OpenAI en LLMTray, sirve como backend de pruebas para pipelines de image-text-to-text antes de migrar a infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye scripts (`qat_aligned_convert.py`, `qat_sensitivity.py`, `qat_eval.py`) que permiten reproducir el proceso y comparar fidelidad frente a los pesos maestros, util para investigadores en compresion de modelos.
- Despliegue en portatiles con memoria unificada limitada: con 5,95 GB de pesos, cabe en equipos Apple Silicon de gama media, lo que habilita demos y herramientas internas sin GPU dedicada.
- Procesamiento por lotes de documentos con imagen y texto: combinando vision y generacion de texto se pueden resumir capturas o extraer informacion de imagenes en un flujo local.

## Benchmarks y rendimiento

Perplejidad sobre texto crudo en wikitext-2 (test), 128 ventanas de 512 tokens, BOS al inicio de cada ventana. La divergencia KL y el acuerdo top-1 se miden frente a los pesos maestros QAT en bf16.

| Modelo | Tamano | PPL | KL al maestro QAT | Acuerdo top-1 |
|---|---|---|---|---|
| Pesos maestros QAT bf16 (google/gemma-4-E4B-it-qat-q4_0-unquantized) | no disponible | 42,4 | — | — |
| Este modelo | 5,95 GB | 41,9 | 0,026 | 92,5 % |
| mlx-community/gemma-4-E4B-it-qat-4bit | 6,80 GB | 45,4 | 0,055 | 89,0 % |

Velocidad de decodificacion en MacBook Air M5 con mlx-lm:

| Build | tokens/s |
|---|---|
| Este modelo | 34,9 |
| mlx-community/gemma-4-E4B-it-qat-4bit | 26,0 |
| Build GPTQ JANG anterior del mismo autor | 33,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 5,95 GB de pesos; con overhead de runtime y cache KV, se recomienda un minimo de 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (serie M) mediante MLX; no esta pensado para CUDA. El benchmark se realizo en un MacBook Air M5.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; no aplica a GPU NVIDIA/AMD por depender de MLX.
- Opciones de despliegue: mlx-lm (fork `ipsupport-llc/mlx-lm`), app LLMTray con API compatible con OpenAI; no compatible directamente con vLLM, llama.cpp u Ollama en este formato.
- Latencia y throughput: 34,9 tokens/s en decodificacion sobre MacBook Air M5 con mlx-lm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (wikitext-2) | tokens/s (M5) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (MLX QAT q4_0) | 10,4 B | no disponible | 41,9 | 34,9 | Apache 2.0 | safetensors MLX |
| mlx-community/gemma-4-E4B-it-qat-4bit | no disponible | no disponible | 45,4 | 26,0 | no disponible | safetensors MLX |
| Build GPTQ JANG anterior (roman220220, reemplazada) | no disponible | no disponible | 82,3 | 33,6 | Apache 2.0 | safetensors MLX |
| google/gemma-4-E4B-it-qat-q4_0-gguf | no disponible | no disponible | no disponible | no disponible | no disponible | GGUF q4_0 |

## Limitaciones y advertencias

- Dependencia exclusiva de MLX y Apple Silicon: requiere el fork `ipsupport-llc/mlx-lm`; no funciona con llama.cpp, vLLM ni Ollama en este formato.
- La perplejidad ligeramente inferior a la de los pesos maestros (41,9 frente a 42,4) esta dentro del ruido del test de texto crudo y no debe interpretarse como una mejora real de calidad.
- El redondeo de escalas de fp16 a bf16 introduce un error pequeno pero no nulo (menos de 1/64 de paso por peso).
- Las torres de vision y audio no fueron entrenadas con QAT y se cuantizaron a 8 bits por decision del autor; su fidelidad no se ha medido con la misma profundidad que el decoder de texto.
- No hay informacion sobre sesgos, tasas de alucinacion ni cobertura idiomatica; se debe evaluar antes de produccion.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas sin validacion.
- La licencia Apache 2.0 del repositorio debe contrastarse con los terminos del modelo base de Google antes de uso comercial.
- El modelo tiene 46 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/roman220220/gemma-4-E4B-it-gptq-mlx-jang
- Modelo base (pesos maestros QAT): https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- GGUF oficial de Google: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-gguf
- Build de referencia de mlx-community: https://huggingface.co/mlx-community/gemma-4-E4B-it-qat-4bit
- Codigo y notas del metodo: https://github.com/rromenskyi/quant-ternary/tree/main/gemma4-quant
- Fork de mlx-lm usado: https://github.com/ipsupport-llc/mlx-lm
- App LLMTray: https://www.ipsupport.us/llmtray/
- Repositorio LLMTray: https://github.com/ipsupport-llc/llmtray
