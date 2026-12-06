# y0mes/Noahs-Ark-Router-126M

## Resumen

Noah's Ark Router 126M es un modelo de lenguaje pequeno (SLM) de 125.856.512 parametros desarrollado por el usuario y0mes bajo el paraguas del proyecto Noah's Ark. Se trata de un modelo entrenado desde cero —no es un fine-tuning de un modelo existente— sobre una arquitectura compatible con Qwen3 (GQA, QK-Norm, SwiGLU y RoPE), con un tokenizador BPE propio de 32.768 entradas y una ventana de contexto de 2.048 tokens.

Su proposito no es la generacion generalista, sino actuar como enrutador de intenciones de cuatro clases (chat, code, rag, agent) que devuelve una unica linea de JSON con la ruta asignada. Esta pensado como "Tier 2" dentro de una arquitectura local de tres niveles en la aplicacion LLM Desktop, donde convive con un modelo principal de 9B en una GPU de 11 GB o incluso funciona integramente en CPU sin consumir VRAM.

Es relevante ahora porque demuestra que un modelo de apenas 126M de parametros, entrenado con solo 175M de tokens, puede alcanzar un 96,7% de acierto en una tarea de clasificacion acotada con latencias de unos 20 ms en GPU y 73,5 ms en CPU. Es un ejemplo de especializacion extrema frente a la tendencia de modelos generalistas cada vez mas grandes, y resulta util para pipelines de enrutamiento de bajo coste en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compatible con Qwen3 (GQA + QK-Norm + SwiGLU + RoPE) |
| Parametros totales | 125.856.512 (125,86M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 (241,4 MB) y Q8_0 (128,9 MB) en GGUF |
| Idiomas soportados | japones e ingles (mas codigo en Rust, Python, TypeScript y C++) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el repo incluye pesos safetensors de origen |
| Dimension del embedding (n_embd) | 768 |
| Vocabulario | 32.768 (BPE propio) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa compatible con Qwen3, con atencion de consultas agrupadas (GQA), normalizacion QK-Norm, activacion SwiGLU y embeddings posicionales rotatorios (RoPE). Cuenta con un embedding de 768 dimensiones y una ventana de contexto de 2.048 tokens. El tokenizador es un BPE propio de 32.768 entradas, con equivalencia verificada al 100% entre los token-ID de Hugging Face y GGUF, tanto en tokenizacion como en detokenizacion.

El preentrenamiento se realizo desde cero sobre un corpus abierto de aproximadamente 709 MiB (unos 177,5M tokens) que combina Wikipedia en japones (`wikimedia/wikipedia`, `20231101.ja`), codigo en Rust, Python, TypeScript y C++ (`bigcode/the-stack-smol-xl`), y material educativo en ingles (`HuggingFaceTB/cosmopedia-100k` y `roneneldan/TinyStories`). Posteriormente se aplico un SFT (supervised fine-tuning) con dialogos multi-turno, pares contrastivos de codigo en los cuatro lenguajes, documentos cortos de RAG etiquetados con `local_document` y ejemplos de clasificacion de intenciones en cuatro clases, con separacion estricta respecto al conjunto de evaluacion de 60 preguntas para evitar fuga de datos.

## Capacidades

- Clasificacion de intenciones en cuatro rutas (chat, code, rag, agent) con salida JSON de una sola linea.
- Generacion de texto breve y asistencia ligera en japones, ingles y codigo.
- Soporte de conversaciones multi-turno de corta longitud (hasta 2.048 tokens de contexto).
- Manejo de documentos cortos de RAG mediante la etiqueta `local_document`.
- Diferenciacion de lenguajes de programacion en pares contrastivos (Rust, Python, TypeScript, C++).
- Salida estructurada fiable: 100% de JSON valido en el conjunto de validacion de 60 preguntas.
- No dispone de tool calling nativo, ni de modo de razonamiento extendido, ni de vision o audio.
- No es un modelo de agentes: enruta hacia la ruta "agent", pero no ejecuta razonamiento multi-paso por si mismo.

## Casos de uso

- Enrutamiento de peticiones en aplicaciones LLM locales: el modelo clasifica cada consulta del usuario en chat, code, rag o agent antes de derivarla al modelo principal (por ejemplo, un 9B), reduciendo el coste de decidir la ruta con un modelo grande. Su latencia de ~20 ms en GPU lo hace transparente para el usuario.
- Despliegue en CPU sin GPU: con `-ngl 0 --device none` funciona con 0 MiB de VRAM y una latencia mediana de ~73,5 ms, ideal para portatiles sin GPU dedicada o entornos con recursos muy limitados.
- Prefiltrado en pipelines RAG: detecta si una consulta requiere recuperacion de documentos (ruta "rag") antes de lanzar la busqueda vectorial, evitando costes innecesarios en consultas conversacionales.
- Clasificacion de codigo en asistentes de programacion: identifica consultas de programacion y las enruta a un modelo especializado en codigo, con soporte para distinguir Rust, Python, TypeScript y C++ en el SFT.
- Enrutamiento en asistentes conversacionales multi-turno: gestiona el contexto de la conversacion dentro de sus 2.048 tokens para mantener coherencia en la clasificacion a lo largo de varios turnos.
- Componente de bajo coste en sistemas de tres niveles: encaja como "Tier 2" junto a un modelo principal de 9B en una GPU de 11 GB, ocupando solo 241,4 MB en F16 y liberando VRAM para el modelo grande.
- Prototipado e investigacion: al ser entrenado desde cero con licencia MIT, sirve como banco de pruebas reproducible para estudiar el efecto del SFT contrastivo y el enrutamiento de intenciones en modelos muy pequenos.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la validacion del enrutador sobre 60 preguntas retenidas y a metricas de latencia medidas en una RTX 2080 Ti:

| Metrica | F16 | Q8_0 |
|---|---|---|
| Acierto del enrutador (60 preguntas) | 96,7% (58/60) | 95,0% (57/60) |
| JSON valido | 100,0% | 100,0% |
| Latencia mediana (RTX 2080 Ti) | 20,7 ms | 21,8 ms |
| TTFT | 24,8 ms | 21,2 ms |
| Velocidad | 437,5 tok/s | 515,2 tok/s |
| Tamano del fichero | 241,4 MB | 128,9 MB |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible. La latencia en CPU indicada por el autor es de ~73,5 ms de mediana en modo solo CPU.

## Requisitos de hardware

- VRAM estimada: practicamente nula en modo CPU (0 MiB); en GPU, el modelo F16 ocupa 241,4 MB y el Q8_0 unos 128,9 MB, por lo que cabe en cualquier GPU con al menos ~0,5 GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 2080 Ti, RTX 3060, RTX 4090, etc.) sirve; el autor midio latencias en una RTX 2080 Ti. En GPUs de gama alta el cuello de botella sera el lanzamiento de kernel, no el computo.
- Cabe en GPU consumer: si, en todas las GPU con al menos 1 GB de VRAM, e incluso en CPU integrada.
- Opciones de despliegue: llama.cpp (`llama-server`), y por extension cualquier runtime compatible con GGUF (Ollama, LM Studio). El autor documenta el arranque con `llama-server` en modo GPU (`-ngl 99`) y en modo CPU (`-ngl 0 --device none`).
- Latencia y throughput estimados: ~20,7 ms de mediana y 437,5 tok/s en F16 sobre RTX 2080 Ti; ~73,5 ms de mediana en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de terceros para una comparacion rigurosa. A modo orientativo, se compara con alternativas de enrutamiento o de modelos pequenos:

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noah's Ark Router 126M | 125,86M | 2.048 | Enrutamiento de 4 clases + asistencia ligera | MIT | GGUF en Hugging Face |
| Qwen3-0.6B | ~600M | no disponible | Generacion generalista multilingue | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | no disponible | Generacion generalista en ingles | Apache 2.0 | Hugging Face |
| Modelos de enrutamiento basados en clasificadores (p. ej. MiniLM) | ~20-120M | no disponible | Clasificacion de texto | variable | Hugging Face |

La ventaja diferencial del modelo de y0mes es su especializacion: un clasificador transformer generico no produce JSON de ruta de forma nativa, mientras que este modelo esta entrenado especificamente para ello con un 96,7% de acierto y una latencia de ~20 ms.

## Limitaciones y advertencias

- Conocimiento general minimo: 126M de parametros y 175M de tokens de preentrenamiento implican un conocimiento del mundo intencionadamente escaso. No debe usarse como modelo de proposito general.
- Riesgo de alucinacion en generacion libre: fuera de la tarea de enrutamiento, sus respuestas pueden ser incorrectas o inventadas.
- Dependencia del prompt de sistema: el 96,7% de acierto se alcanza solo si el prompt de sistema coincide exactamente con el especificado en la model card; variaciones pueden degradar la precision.
- Contexto corto: 2.048 tokens limitan las conversaciones multi-turno y los documentos RAG a fragmentos muy breves.
- Cobertura limitada de idiomas: solo japones e ingles (mas codigo); no hay soporte declarado de castellano.
- Sin tool calling ni razonamiento multi-paso: enruta hacia "agent" pero no ejecuta tareas de agente por si mismo.
- Sin datos de sesgo publicados: no se han documentado evaluaciones de sesgo, toxicidad o robustez adversarial.
- Licencia MIT: permite uso comercial y modificacion sin restricciones, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de validacion.
- Fecha de creacion futura (2026-12-06): conviene verificar la procedencia y vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y0mes/Noahs-Ark-Router-126M
- Licencia MIT: https://huggingface.co/y0mes/Noahs-Ark-Router-126M/blob/main/LICENSE
- Corpus de preentrenamiento japones: https://huggingface.co/datasets/wikimedia/wikipedia
- Corpus de codigo: https://huggingface.co/datasets/bigcode/the-stack-smol-xl
- Corpus educativo en ingles: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-100k
- Corpus de historias: https://huggingface.co/datasets/roneneldan/TinyStories
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
