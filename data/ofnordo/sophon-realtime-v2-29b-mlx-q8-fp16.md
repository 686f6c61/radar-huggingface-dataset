# ofnordo/Sophon-Realtime-v2-29B-MLX-Q8-FP16

## Resumen

Sophon-Realtime-v2-29B-MLX-Q8-FP16 es una compilación cuantizada a 8 bits (group_size=64) en formato MLX del modelo de voz full-duplex Sophon-Realtime-v2-29B, desarrollado por adventists-ai. El modelo base resuelve el problema de la conversación por voz en tiempo real: es un modelo audio-a-audio que empieza a responder aproximadamente medio segundo después de que el usuario deje de hablar, mientras un flujo de razonamiento paralelo ("thinker") sigue pensando y guiando cada frase emitida. Esta variante concreta, publicada por el usuario ofnordo, está pensada para Apple Silicon (M1, M2, M3 y M4) y corrige la falta de cómputo nativo en bfloat16 de las GPU Metal anteriores a M3.

El modelo base tiene 29B parámetros (con un componente thinker de 27B) y está publicado bajo licencia Apache-2.0, lo que lo hace apto para uso comercial. Esta build MLX mantiene en FP16 las escalas, sesgos, normas y embeddings, y conserva `A_log` en FP32, de modo que en M1/M2 el rendimiento en prefill y time-to-first-audio supera al build upstream Q4-BF16 pese a ocupar el doble en disco (28,58 GB para el thinker, 35,8 GB de pico en RAM en full-duplex).

Es relevante ahora porque demuestra que un modelo de voz full-duplex de 29B con razonamiento integrado puede ejecutarse en un Mac de consumo con 48-64 GB de RAM unificada, sin GPU dedicada, manteniendo latencias de primera respuesta de audio en torno a 1,4-1,6 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; el modelo base es un modelo de voz full-duplex con un componente thinker de 27B y kernels GatedDeltaNet (hibrido transformer/SSM segun los nombres de kernel citados) |
| Parametros totales | 29B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Esta build: 8 bits con group_size=64 (MLX), escalas/sesgos/normas/embeddings en FP16, `A_log` en FP32. Existen builds del autor base en 4 bits (BF16 y FP16) y GGUF |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, it, pt, vi, th, ar, yue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); existe build GGUF del modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La model card menciona un componente "thinker" de 27B que opera como flujo de razonamiento paralelo al flujo de voz, y kernels denominados GatedDeltaNet, lo que sugiere una arquitectura hibrida con atencion lineal o mecanismos de estado recurrente junto a componentes transformer. El pipeline declarado es audio-to-audio y el modelo esta disenado para operacion full-duplex: escucha y habla de forma simultanea, con un mecanismo de "turn checking" que decide cuando tomar la palabra.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es el desacoplamiento entre el flujo de pensamiento (thinker) y el flujo de emision de voz, que permite que el modelo razone mientras habla y ajuste cada frase en funcion del razonamiento en curso. Esta build MLX anade una capa de optimizacion para Apple Silicon: seleccion automatica de FP16 en M1/M2 y BF16 en M3+ mediante la variable `SOPHON_DTYPE`, y correccion del casting de entradas mel en `mlx_ear.py` para evitar promocion silenciosa a FP32.

## Capacidades

- Conversacion de voz full-duplex en tiempo real: escucha y habla simultaneamente, con deteccion de turno integrada.
- Razonamiento paralelo ("thinks while it talks"): un flujo thinker de 27B razona y guia la emision de voz.
- Comprension paralinguistica: segun la model card, obtiene 51,5 en esta metrica, por delante de GPT-audio-1.5 (40,9) y GPT-Realtime-2.
- Generacion de voz a partir de audio de entrada (audio-to-audio), sin pipeline separado de ASR y TTS.
- Soporte multilingue en 14 idiomas: ingles, chino, japones, coreano, aleman, frances, espanol, ruso, italiano, portugues, vietnamita, tailandes, arabe y cantonés.
- Capacidad de conversacion multi-turno con contexto gestionado por el motor full-duplex.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision ni audio de entrada mas alla de la propia conversacion de voz.

## Casos de uso

- Agentes de voz para atencion al cliente: el modelo gestiona conversaciones habladas multi-turno con deteccion de turno nativa y primera respuesta de audio en torno a 1,5 s, adecuado para sustitucion de IVR tradicionales.
- Entrevistas y podcasts automatizados: el demo oficial muestra una entrevista tipo podcast con ocho preguntas respondidas a medida que llegan, lo que ilustra su uso en generacion de contenido conversacional.
- Asistentes personales en local para Mac: al ejecutarse en Apple Silicon con 48-64 GB de RAM unificada, permite un asistente de voz privado sin enviar audio a la nube.
- Prototipado de interfaces de voz full-duplex: util para investigacion en interaccion humano-maquina donde la latencia y la simultaneidad de escucha/habla son criticas.
- Traduccion e interpretacion conversacional: con 14 idiomas soportados, puede emplearse en escenarios de conversacion multilingue en tiempo real.
- Evaluacion comparativa de modelos de voz: su puntuacion de 97,1 en Big Bench Audio lo convierte en referencia para benchmarking de sistemas full-duplex open source.
- Moderacion o acompanamiento en entornos de baja latencia: la deteccion de turno en 0,593 s y la respuesta a silencio en 1,638 s permiten interacciones fluidas en dominios como educacion o soporte tecnico guiado.

## Benchmarks y rendimiento

Resultados publicados en la model card para Apple M2 Max (GPU de 30 nucleos, 64 GB, MLX 0.32.5):

| Metrica | Q4-BF16 (upstream) | Q4-FP16 (fork M1-M2) | Q8-FP16 (este repo) |
|---|---:|---:|---:|
| Tamano del thinker | 14,0 GB | 14,0 GB | 28,58 GB |
| RAM pico full-duplex (`sim.py`) | 22,4 GB | 22,4 GB | 35,8 GB |
| Prefill thinker 27B (128 tok) | 1228 ms (104,2 tok/s) | 885 ms (144,6 tok/s) | 926 ms (138,2 tok/s) |
| Prefill thinker 27B (512 tok) | 4704 ms (108,8 tok/s) | 3312 ms (154,6 tok/s) | 3398 ms (150,7 tok/s) |
| Decode thinker 27B (32 tok) | 1796 ms (17,8 tok/s) | 1717 ms (18,6 tok/s) | 3151 ms (10,2 tok/s) |
| `hear_s` (audio de 4,9 s) | 0,533 s | 0,389 s | 0,281 s |
| `turn_check` | 0,924 s | 0,668 s | 0,593 s |
| Primer audio tras silencio | 1,788 s | 1,435 s | 1,638 s |
| Carga + warmup | 12,7 s | 15,7 s | 17,2 s |

Calidad del modelo base segun la model card:

| Benchmark | Sophon-Realtime v2 | Referencia |
|---|---:|---|
| Big Bench Audio | 97,1 | GPT-Realtime-2 (High) 96,6; GPT-Realtime-2.1 (High) 95,8; GPT-Live-1 90,1; mejor full-duplex open previo 86,0; Sophon-Realtime v1 81,8 |
| Comprension paralinguistica | 51,5 | GPT-audio-1.5 40,9 |

## Requisitos de hardware

- RAM: aproximadamente 35,8 GB de pico en modo full-duplex; se recomienda Mac con 48 GB o 64 GB de memoria unificada. Para Mac de 32 GB existe el build de 4 bits `ofnordo/Sophon-Realtime-v2-29B-MLX-M1-M2`.
- GPU: Apple Silicon M1, M2, M3 y M4. Optimizado especialmente para M1 (Apple7) y M2 (Apple8), que carecen de bfloat16 nativo en Metal; en M3+ se selecciona BF16 automaticamente.
- Almacenamiento: el repositorio ocupa 49,1 GB; el componente thinker pesa 28,58 GB.
- Sistema: macOS 14 o superior.
- Despliegue: MLX 0.32.5, mlx-lm 0.32.2, mlx-audio 0.6.9, mlx-whisper, transformers, soundfile, numpy, scipy, sounddevice y livekit. El modelo base dispone ademas de builds GGUF para llama.cpp y una build de 4 bits para GPU de 32 GB.
- Latencia en M2 Max: primer audio tras silencio 1,638 s; turn_check 0,593 s; hear_s 0,281 s para audio de 4,9 s; prefill de 512 tokens a 150,7 tok/s; decode de 32 tokens a 10,2 tok/s.
- No se documenta en la informacion disponible despliegue con vLLM ni TGI; el ecosistema soportado es MLX y, para el modelo base, llama.cpp via GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Full-duplex | Licencia | Big Bench Audio | Disponibilidad |
|---|---|---:|---|---:|---|
| Sophon-Realtime v2 29B | 29B | Si | Apache-2.0 | 97,1 | HF, ModelScope, builds MLX/GGUF/4-bit |
| GPT-Realtime-2 (High) | No disponible | Si | Propietaria | 96,6 | API de OpenAI |
| GPT-Realtime-2.1 (High) | No disponible | Si | Propietaria | 95,8 | API de OpenAI |
| GPT-Live-1 | No disponible | Si | Propietaria | 90,1 | API de OpenAI |
| Sophon-Realtime v1 | No disponible | Si | No disponible | 81,8 | HF |

No se dispone en la informacion proporcionada de datos de contexto, parametros ni benchmarks de otros modelos open source comparables de la misma categoria, salvo el predecesor Sophon-Realtime v1.

## Limitaciones y advertencias

- No se documentan en la informacion disponible sesgos conocidos del modelo; al ser un modelo de voz multilingue, es previsible que herede sesgos de sus datos de entrenamiento, no especificados.
- Riesgo de alucinacion en el contenido hablado, especialmente en el flujo de razonamiento thinker; la model card no cuantifica este riesgo.
- La longitud de contexto no esta publicada, lo que dificulta planificar conversaciones muy largas o documentos extensos.
- El decode del thinker es notablemente mas lento en esta build Q8-FP16 (10,2 tok/s frente a 17,8 tok/s del Q4-BF16), lo que puede penalizar escenarios con mucho razonamiento por turno.
- Requiere macOS 14+ y Apple Silicon; no es desplegable en GPU NVIDIA/AMD en este formato. Para otras plataformas hay que recurrir al modelo base o a sus builds GGUF/4-bit.
- El pico de 35,8 GB de RAM deja fuera a Macs de 32 GB, que deben usar el build de 4 bits.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de los pesos originales antes de un despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/ofnordo/Sophon-Realtime-v2-29B-MLX-Q8-FP16
- Modelo base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B
- Build MLX del autor base: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-MLX
- Build de 4 bits para 32 GB: https://huggingface.co/ofnordo/Sophon-Realtime-v2-29B-MLX-M1-M2
- Build de 4 bits para GPU de 32 GB: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-4bit
- Build GGUF para llama.cpp: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/adventists-ai/Sophon-Realtime-v2
- Repositorio GitHub: https://github.com/adventists-ai/sophon-realtime
- ModelScope: https://www.modelscope.cn/models/AdventistsAI/Sophon-Realtime-v2-29B
- Video demo: https://huggingface.co/adventists-ai/Sophon-Realtime-v2-29B/resolve/main/assets/Sophon-Realtime-v2_demo_en.mp4
