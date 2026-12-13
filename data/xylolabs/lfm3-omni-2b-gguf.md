# Xylolabs/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la cuantizacion en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por Xylolabs. Se trata de un modelo de aproximadamente 1.728 millones de parametros que acepta entrada de texto, imagen, video y audio, y genera salida de texto. Esta pensado para ejecutarse en llama.cpp, lo que permite desplegarlo en hardware de consumo sin necesidad de GPUs de datacenter.

La relevancia de esta publicacion radica en que lleva un modelo omni-modal (cuatro modalidades de entrada) a un tamano y formato que cabe en memoria de consumo: las cuantizaciones van desde 0,487 GB (IQ1_S) hasta 1,846 GB (Q8_0), mas un proyector multimodal separado de 0,507 o 0,950 GB. Esto lo convierte en una opcion practica para prototipos locales de vision, transcripcion y analisis de video.

Xylolabs emplea una estrategia de cuantizacion mixta (MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, MIX-Q4_K_M) que asigna tipos de tensor distintos segun su sensibilidad, ademas de las cuantizaciones estandar de llama.cpp. El modelo base esta bajo licencia LFM Open 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-Omni-2B; familia LFM3) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MIX-Q2_K, MIX-Q3_K_M, MIX-IQ4_XS, Q4_K_S, MIX-Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | LFM Open 1.0 (other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base LiquidAI/LFM3-Omni-2B en la informacion proporcionada: no consta si es un transformer denso, un modelo hibrido o una arquitectura SSM, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO.

Lo que si se documenta es la parte multimodal: el repositorio incluye un proyector multimodal (`mmproj`) en dos variantes, BF16 (0,950 GB) y Q8_0 (0,507 GB), que se carga junto al modelo principal en llama.cpp para procesar imagen, video y audio. La model card indica que esta release cubre la salida de texto desde entrada de texto, imagen, video y audio con llama.cpp. Las cuantizaciones MIX aplican una asignacion diferenciada de tipos de tensor para preservar la precision en las capas mas sensibles, y se generaron usando una matriz de importancia (`imatrix.gguf`, 3,66 MB).

## Capacidades

- Generacion de texto a partir de entrada de texto.
- Comprension de imagen: descripcion de imagenes, respuesta a preguntas visuales.
- Comprension de video: analisis de contenido audiovisual (requiere llama.cpp b11960 o superior).
- Comprension de audio: transcripcion y respuesta a preguntas sobre audio.
- Salida exclusivamente de texto (el modelo no genera imagen, video ni audio).
- Conversacion multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio generativo adicional: no disponible.

## Casos de uso

- Descripcion de imagenes en local: cargando el modelo Q8_0 junto con el proyector BF16 en llama.cpp, se puede pasar una imagen y obtener una descripcion en texto. Adecuado para catalogacion de fotos o accesibilidad sin enviar datos a la nube.
- Transcripcion de audio: con `llama-mtmd-cli` y el flag `--audio`, el modelo transcribe archivos WAV. Util para actas de reuniones o subtitulado en entornos con requisitos de privacidad.
- Analisis de video: con llama.cpp b11960 o superior, el modelo puede procesar entrada de video y responder preguntas sobre su contenido, por ejemplo para revision de material grabado o moderacion.
- Asistente conversacional local: el modelo mantiene conversaciones multi-turno y cabe en menos de 2 GB en Q8_0, lo que permite desplegarlo en portatiles sin GPU dedicada.
- Prototipado rapido de pipelines multimodales: al estar en GGUF y ser compatible con endpoints, sirve para validar flujos de vision-lenguaje-audio antes de migrar a modelos mayores.
- Inferencia en dispositivos con memoria limitada: las cuantizaciones IQ1_S (0,487 GB) e IQ2_XXS (0,572 GB) permiten ejecutar el modelo en equipos con muy poca RAM o VRAM, a costa de precision.
- Educacion e investigacion: permite experimentar con un modelo omni-modal de 2B en un solo equipo, comparando el efecto de cada cuantizacion sobre la calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente metricas de fidelidad de cuantizacion frente a los pesos BF16 del modelo base, medidas sobre WikiText-2, un conjunto de chat y un conjunto de texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MIX-Q2_K | 0,750 GB | 0,416730 | 71,574% | 0,266619 | 79,157% | 0,348904 | 72,824% |
| MIX-Q3_K_M | 0,873 GB | 0,151519 | 81,779% | 0,091064 | 86,951% | 0,130535 | 82,961% |
| MIX-IQ4_XS | 0,972 GB | 0,075819 | 86,794% | 0,051856 | 90,324% | 0,066053 | 87,294% |
| Q4_K_S | 1,056 GB | 0,072354 | 87,490% | 0,043615 | 91,225% | 0,060388 | 88,029% |
| MIX-Q4_K_M | 1,071 GB | 0,049280 | 89,750% | 0,031278 | 92,667% | 0,041281 | 90,333% |
| Q5_K_M | 1,259 GB | 0,021820 | 92,902% | 0,013519 | 95,235% | 0,015880 | 93,951% |
| Q6_K | 1,428 GB | 0,008062 | 95,863% | 0,005255 | 96,971% | 0,007575 | 95,941% |
| Q8_0 | 1,846 GB | 0,002278 | 97,799% | 0,001543 | 98,431% | 0,002056 | 97,833% |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 0,487 GB (IQ1_S) y 1,846 GB (Q8_0) para el modelo, mas 0,507 GB (proyector Q8_0) o 0,950 GB (proyector BF16) si se usa entrada multimodal.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 2-4 GB de VRAM libre, e incluso en CPU.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU moderna (RTX 3060 en adelante) es suficiente. No requiere A100 ni H100.
- Opciones de despliegue: llama.cpp (requiere b11941 o superior para texto, imagen y audio; b11960 o superior para video) mediante `llama-cli` y `llama-mtmd-cli`. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo base LiquidAI/LFM3-Omni-2B seria el punto de comparacion directo (mismos parametros, pesos safetensors, sin cuantizar), y esta publicacion GGUF se distingue por ofrecer cuantizaciones desde 0,487 GB hasta 1,846 GB y soporte de entrada multimodal en llama.cpp.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Xylolabs/LFM3-Omni-2B-GGUF | 1.728.801.600 | no disponible | LFM Open 1.0 | GGUF |
| LiquidAI/LFM3-Omni-2B | 1.728.801.600 | no disponible | LFM Open 1.0 | safetensors |

## Limitaciones y advertencias

- Solo genera texto: no produce imagen, video ni audio.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_S, IQ3_XXS, IQ2_*, IQ1_*) estan marcadas como "pending" y pensadas para uso con memoria limitada, con perdida de precision considerable (por ejemplo, MIX-Q2_K baja el top-1 de WikiText-2 al 71,574%).
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- La licencia LFM Open 1.0 impone condiciones de uso comercial que deben revisarse en el archivo LICENSE antes de desplegar en produccion.
- Requiere versiones concretas de llama.cpp (b11941 para texto, imagen y audio; b11960 para video); versiones anteriores no soportan todas las modalidades.
- El contexto maximo no esta documentado en la informacion disponible, lo que impide planificar cargas de trabajo con ventanas largas.
- El proyector multimodal debe cargarse por separado; olvidarlo desactiva las capacidades de vision y audio.
- El modelo tiene 0 likes y una unica fuente de cuantizacion (Xylolabs), sin validacion independiente publicada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Licencia: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/LFM3-Omni-2B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp b11941: https://github.com/ggml-org/llama.cpp/releases/tag/b11941
- llama.cpp b11960: https://github.com/ggml-org/llama.cpp/releases/tag/b11960
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv 2612.00514): no disponible como enlace directo en la informacion proporcionada
