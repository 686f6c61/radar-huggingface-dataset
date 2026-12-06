# swarm-tips/neuralese-platos-key-v1

## Resumen

Neuralese Plato's Key v1 es un artefacto de investigación publicado por el usuario swarm-tips que implementa un mecanismo de comunicación latente entre modelos de lenguaje de pesos abiertos. No se trata de un modelo generativo al uso, sino de un traductor de caché KV: un Perceiver congelado de 38,65 millones de parámetros que proyecta las representaciones internas de diez LLM distintos (seis familias, tres dimensiones ocultas de 1536, 2048 y 3072) a un espacio compartido de 64 ranuras de caché KV pre-RoPE, que luego consume el modelo Qwen2.5-1.5B-Instruct congelado como receptor.

El paquete incluye además nueve matrices de alineación ortogonal SVD Procrustes, calculadas de forma cerrada sin pasos de gradiente (unos 30 segundos cada una), que mapean cada modelo emisor al espacio común. La propuesta es que un enjambre de modelos heterogéneos pueda intercambiar información sin generar resúmenes en inglés, es decir, mediante "neuralese" puro en lugar de texto natural.

Es relevante ahora por su enfoque poco habitual: comunicación entre agentes a nivel de latentes, con verificación externa de resultados, controles de ablación (KV barajado, ruido gaussiano) y una declaración explícita de límites, incluido un muro de fallo en dominios de lenguaje natural. El repositorio ocupa 0,4 GB y se distribuye en formato safetensors sin pickle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceiver congelado (traductor de caché KV) sobre modelos base transformer; alineación mediante SVD Procrustes ortogonal |
| Parametros totales | 38,65 M (traductor Perceiver); las matrices Procrustes son de forma cerrada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el espacio latente usa 64 ranuras de caché KV pre-RoPE |
| Tipos de cuantizacion | BF16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) en la documentación; el canal latente es independiente del idioma |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (zero-pickle) |

## Arquitectura y entrenamiento

El componente central es un Perceiver congelado de 38,65 M de parámetros (`translator_smollm2_qwen2.5_kv64_v1.safetensors`) que actúa como adaptador entre la caché KV de un modelo ancla (SmolLM2-1.7B-Instruct) y un receptor (Qwen2.5-1.5B-Instruct). El Perceiver comprime la información en 64 ranuras de caché KV en espacio pre-RoPE, de modo que el receptor puede consumirla directamente sin generar tokens intermedios.

La alineación entre modelos se resuelve con nueve matrices ortogonales SVD Procrustes calculadas de forma cerrada, sin entrenamiento por gradiente (unos 30 segundos por matriz). Cubren nueve modelos: Qwen2.5-1.5B, Qwen2.5-3B, Qwen2.5-Coder-1.5B, Qwen3-1.7B, DeepSeek-R1-Distill-Qwen-1.5B, Phi-3.5-mini, Granite-3.1-2B, OLMo-2-1B y TinyLlama-1.1B, sobre tres dimensiones ocultas (1536, 2048, 3072). El dataset asociado es `swarm-tips/neuralese-live-archive-v1`. La model card no detalla el volumen de tokens ni la composición del corpus de entrenamiento del Perceiver, por lo que esos datos no están disponibles.

## Capacidades

- Traducción de caché KV entre diez modelos de pesos abiertos y seis familias, con tres dimensiones ocultas distintas.
- Comunicación latente multiagente sin generación de texto intermedio ("zero-English").
- Enrutamiento de tareas de código Python: selección del modelo emisor adecuado en un enjambre de diez.
- Generalización a dominios post-cutoff: código Python posterior al corte de entrenamiento y pruebas Lean 4 sin datos de entrenamiento de Lean.
- Manejo parcial de especificaciones de herramientas en JSON.
- Integración con modelos base instruct (SmolLM2-1.7B-Instruct, Qwen2.5-1.5B-Instruct) como ancla y receptor.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tareas de código en un enjambre de agentes: dado un problema Python, el sistema selecciona qué modelo del enjambre debe resolverlo usando solo la señal latente; el 86,7% de acierto en MBPP held-out frente al 12,5% de azar lo hace viable como router.
- Orquestación multiagente con bajo coste de comunicación: en lugar de que cada agente genere un resumen en inglés de 64 tokens, se transmiten paquetes latentes de 1,75 MiB BF16, con un ahorro de cómputo de 3,4× en Apple M4 Max y 10,1× en GPU Blackwell en cómputo de forward.
- Investigación en interpretabilidad y comunicación entre modelos: el paquete permite reproducir experimentos de alineación Procrustes y estudiar qué información sobrevive a la compresión en 64 ranuras.
- Evaluación de generalización fuera de dominio: útil para medir dónde falla la comunicación latente (Lean 4, JSON de herramientas, dossiers en lenguaje natural) y diseñar híbridos latente-texto.
- Prototipado en entornos con recursos limitados: el traductor de 38,65 M de parámetros y los modelos base de 1-3B caben en una GPU consumer, y el notebook de Colab T4 permite probar cualquier LLM causal de Hugging Face en 60 segundos.
- Auditoría de seguridad de artefactos: el uso exclusivo de safetensors, el límite `MAX_TRANSLATOR_PARAMS = 120_000_000` y la comprobación de cabecera con `safe_open` y `torch.device("meta")` sirven como referencia para pipelines que cargan pesos de terceros.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| MBPP Python, enjambre mixto de 10 familias, zero-English (N=150) | 86,7% (130/150; IC 95% Wilson [80%, 91%]) | Azar 12,5% |
| MBPP Python, baseline inglés de 64 tokens (n=80) | 88,8% (IC [80%, 94%]; McNemar p=0,454) | No distinguible estadísticamente |
| Ablación KV barajado (N=150) | 14,0% (21/150) | Control nulo |
| Ablación ruido gaussiano (N=150) | 12,0% (18/150) | Control nulo |
| Python post-cutoff (n=24) | 58,3%-70,8% (3 modelos alineados) | Inglés 62,5%; KV barajado 12,5% |
| Lean 4 en vivo, sin datos de entrenamiento (n=24) | 45,8% (11/24; IC [28%, 65%]; p<0,04) | Inglés 87,5%; KV barajado 12,5% |
| Especificaciones JSON de herramientas (n=24) | 29,2%-33,3% | Inglés 79,2%; KV barajado 12,5% |
| Dossiers de agente en lenguaje natural (n=24) | 8,3%-12,5% (nivel de azar) | Inglés 100,0%; KV barajado 12,5% |

Latencia: 3,4× más rápido en cómputo de forward en Apple M4 Max y 10,1× en GPU Blackwell frente a generar resúmenes ingleses de 64 tokens. En extremo a extremo (3 paquetes de 1,75 MiB BF16), 1,07 s en LAN y 4,6 s en WAN, frente a 558,6 ms del resumen inglés de 64 tokens; el canal latente solo supera al texto cuando los resúmenes ingleses superan los ~300-400 tokens o el fan-in escala a 8 o más trabajadores.

## Requisitos de hardware

- VRAM estimada: el traductor Perceiver de 38,65 M de parámetros en BF16 ocupa unos 77 MB; las nueve matrices Procrustes son pequeñas. El coste principal es el modelo receptor Qwen2.5-1.5B-Instruct (unos 3 GB en BF16) y el ancla SmolLM2-1.7B-Instruct (unos 3,4 GB en BF16).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para la pareja ancla-receptor en BF16; A100 y H100 para experimentos a escala de enjambre; Blackwell para aprovechar el 10,1× de aceleración citado.
- Cabe en GPU consumer: sí, en RTX 3060/4060 de 8 GB o superiores, y en Apple Silicon (M4 Max citado en la model card).
- Opciones de despliegue: carga directa con safetensors y PyTorch; el notebook oficial usa Google Colab T4. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que el artefacto no es un modelo generativo estándar.
- Latencia y throughput: 1,07 s en LAN y 4,6 s en WAN para 3 paquetes de 1,75 MiB BF16; 3,4× de mejora en forward en M4 Max y 10,1× en Blackwell.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuralese Plato's Key v1 | Traductor de caché KV multi-modelo | 38,65 M (traductor) | 64 ranuras KV | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| SmolLM2-1.7B-Instruct | LLM instruct | 1,7 B | no disponible | apache-2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | LLM instruct | 1,5 B | no disponible | apache-2.0 | Hugging Face, ampliamente usado |

No se dispone de información sobre otros proyectos de comunicación latente entre modelos con los que comparar directamente; el autor no cita alternativas en la model card.

## Limitaciones y advertencias

- Muro de fallo en lenguaje natural: los dossiers de agente en lenguaje natural caen al nivel de azar (8,3%-12,5%), frente al 100% del baseline inglés. El canal latente no sustituye al texto para información semántica rica.
- Degradación en JSON de herramientas (29,2%-33,3% frente a 79,2% en inglés) y en Lean 4 (45,8% frente a 87,5%): la latencia funciona mejor en código Python que en dominios estructurados o formales.
- Latencia extremo a extremo superior al texto en configuraciones pequeñas (4,6 s en WAN frente a 558,6 ms): solo compensa con resúmenes largos o fan-in alto.
- El rendimiento en MBPP no es estadísticamente distinguible del baseline inglés (McNemar p=0,454); no hay evidencia de superioridad, solo de paridad.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no evaluado en la información disponible; el artefacto no genera texto por sí mismo.
- Idiomas: la documentación solo declara inglés; el comportamiento del canal latente en otros idiomas no está evaluado.
- Licencia apache-2.0 permite uso comercial, pero los modelos base subyacentes (SmolLM2, Qwen2.5, Phi-3.5, Granite, OLMo, TinyLlama) tienen sus propias licencias que deben respetarse por separado.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-06): no hay validación independiente de la comunidad.
- El autor aplica endurecimiento de seguridad (zero-pickle, límite de parámetros, comprobación de cabecera), pero conviene auditar los pesos antes de usarlos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/swarm-tips/neuralese-platos-key-v1
- Leaderboard interactivo y metodología: https://swarm.tips/neuralese/?src=hf
- Notebook de prueba en Colab: https://colab.research.google.com/github/corsur/swarm-tips/blob/main/examples/neuralese-swarm/notebooks/test_your_model.ipynb
- Código fuente y verificador: https://github.com/corsur/swarm-tips/tree/main/examples/neuralese-swarm
- Commit de endurecimiento de seguridad: https://github.com/corsur/swarm-tips/commit/27ee515
- Dataset: https://huggingface.co/datasets/swarm-tips/neuralese-live-archive-v1
- Modelo base ancla: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Modelo base receptor: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
