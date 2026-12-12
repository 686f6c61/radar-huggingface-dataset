# raahemnabeel/cohost-ornith-122b-qwen3vl

## Resumen

cohost-ornith-122b-qwen3vl es un paquete de despliegue (serving stack) publicado por el usuario raahemnabeel que empaqueta tres modelos en un unico proceso sobre hardware Tenstorrent: el LLM de razonamiento Ornith-1.5-122B (de ornith-ai) y los dos modelos Qwen3-VL de 8B de Alibaba Qwen, el embedder Qwen3-VL-Embedding-8B y el reranker Qwen3-VL-Reranker-8B. No es un modelo entrenado desde cero ni un fine-tune: los checkpoints se sirven sin modificar (convertidos a menor precision en carga), y el valor del paquete esta en la orquestacion, no en los pesos.

El objetivo es montar una pila completa de recuperacion aumentada y agentes de deep research en una sola maquina QuietBox 2 (dos placas p300 con cuatro chips Blackhole en total), con el LLM ocupando los cuatro chips y los dos modelos de 8B compartiendo una torre de texto Qwen3-VL cuyos pesos se reparten por chip (chips 0-1 el embedder, chips 2-3 el reranker). Cada endpoint expone una API compatible con OpenAI: chat y tool calls en el puerto base, rerank en +4, embeddings en +5 y estado del co-host en +6.

Es relevante porque demuestra co-hosting real de un modelo de 122B con modelos auxiliares de retrieval en aceleradores no-GPU, con mediciones publicadas de throughput y latencia, y porque el autor reporta que co-hostear no penaliza a Ornith mientras los modelos de 8B estan inactivos. La ficha se centra en lo que el paquete declara; los detalles de entrenamiento y evaluacion de cada modelo remiten a sus model cards originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible para el paquete; componentes: Ornith-1.5-122B (LLM, arquitectura no detallada en la informacion) y Qwen3-VL-Embedding-8B / Qwen3-VL-Reranker-8B (torre de texto Qwen3-VL compartida, con torres de vision opcionales) |
| Parametros totales | 122B (Ornith) + 8B (embedder) + 8B (reranker); el par de 8B comparte torre de texto |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para Ornith; pares de hasta 8.192 tokens en embedder/reranker (hasta 4.096 en trazas capturadas, mas largos en modo eager) |
| Tipos de cuantizacion | Conversion a menor precision en carga; perfil lean con pesos MLP de los 8B en bfp4; no se detallan otros formatos |
| Idiomas soportados | No disponibles |
| Licencia | other (mit-and-apache-2.0 segun la model card) |
| Formato de pesos | Checkpoints originales de Hugging Face convertidos en carga; cache de pesos por chip (unos 40 GB) generada en el primer arranque |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: sirve checkpoints publicados sin modificar, convertidos a menor precision al cargar. La pieza tecnica propia es el empaquetado con tt-model-manager (esquema de manifiesto 5.1, tipo `cohost`, grupo mixto vLLM + aplicacion) y la estrategia de comparticion: los dos modelos de 8B comparten una unica torre de texto Qwen3-VL cuyos pesos se reparten por chip, de modo que cada chip lleva una copia de 8B y una sola pasada puede atender peticiones de ambos modelos. Los modelos se turnan en los chips: cuando el embedder o el reranker ejecuta una pasada, la decodificacion de Ornith se pausa.

El paquete ofrece cinco perfiles de servicio: `ornith122b` (texto), `ornith122b-lean` (MLP de los 8B en bfp4, unos 2,6 GiB menos por chip, liberando DRAM para el pool KV de Ornith), `ornith122b-vision` (por defecto, anade ambas torres de vision tensor-parallel sobre los cuatro chips, una imagen por entrada), y dos baselines de validacion (`ornith122b-solo` y `qwen3vl-solo`). Los detalles de entrenamiento, datos y alineacion de cada componente no se recogen en la informacion disponible y deben consultarse en las model cards originales.

## Capacidades

- Generacion de texto con razonamiento: Ornith expone razonamiento en el campo `reasoning` de la API.
- Tool calling / function calling mediante API compatible con OpenAI chat y completions.
- Entrada multimodal en Ornith: hasta 4 imagenes por peticion.
- Embeddings de retrieval con Qwen3-VL-Embedding-8B: salida de 4096 dimensiones con dimensiones Matryoshka desde 64.
- Reranking de relevancia con Qwen3-VL-Reranker-8B en `/v1/rerank` y `/v1/score`.
- Embeddings y reranking de imagenes de pagina (una imagen por entrada) en el perfil de vision.
- Pares de hasta 8.192 tokens en embedder y reranker.
- Endpoint de estado del co-host con readiness, DRAM y L1 por miembro.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Agentes de deep research en una sola maquina: el LLM de razonamiento, el embedder y el reranker conviven en un mismo proceso, de modo que un agente puede recuperar, reordenar y razonar sin saltar entre servicios externos.
- RAG sobre documentacion tecnica: indexar fragmentos con el embedder (4096 dimensiones, recorte Matryoshka para indices mas pequenos) y reordenar los candidatos con el reranker antes de pasarlos a Ornith.
- Busqueda sobre documentos escaneados: el perfil de vision permite generar embeddings de imagenes de pagina (612x792 en 0,15 s con una consulta) y reordenar lotes de 8 imagenes en 1,61 s.
- Asistentes con acceso a herramientas: el soporte de tool calls en la API de chat permite construir agentes multi-paso que consultan APIs externas y razonan sobre los resultados.
- Analisis de capturas o diagramas: Ornith acepta hasta 4 imagenes por peticion, util para soporte tecnico sobre pantallazos o revision de figuras.
- Despliegue en entornos con aceleradores Tenstorrent: equipos que ya disponen de una QuietBox 2 pueden servir la pila completa sin GPUs, con latencias medidas y perfiles ajustables por DRAM.
- Validacion y benchmarking interno: los perfiles `ornith122b-solo` y `qwen3vl-solo` permiten comparar el comportamiento co-hospedado frente al de cada modelo por separado.

## Benchmarks y rendimiento

Medido en una QuietBox 2 (4x Blackhole p300c), 2026-11-06, perfil `ornith122b-vision`, los tres miembros cargados y en caliente. Ornith con hasta 128 tokens de salida por peticion, en streaming y greedy.

| Metrica | Otros miembros inactivos | Con 8 streams de Ornith decodificando |
|---|---:|---:|
| Ornith, 1 usuario | 147,6 tok/s, TTFT 0,18 s | |
| Ornith, 8 usuarios | 364 tok/s totales (46 tok/s por usuario), TTFT 1,43 s | |
| Embedder, 1 consulta | 0,064 s | 0,127 s |
| Embedder, 64 documentos | 0,64 s | 0,70 s |
| Embedder, 1 imagen de pagina (612x792) | 0,15 s | 0,20 s |
| Reranker, 30 documentos | 0,47 s | 0,56 s |
| Reranker, 8 imagenes de pagina | 1,61 s | 1,88 s |

Comparativa con el baseline mono-modelo (2026-11-04): Ornith en solitario en el mismo runtime alcanza 147,4 tok/s con 1 usuario y 347 tok/s con 8, frente a 133 tok/s con 1 usuario en su paquete mono-modelo, de modo que el co-hosting no cuesta rendimiento a Ornith mientras los 8B estan inactivos. DRAM por chip tras el arranque: 28,73 GiB (par Qwen3-VL con ambas torres de vision 8,55; pesos de Ornith 17,01; KV de Ornith 2,22; warm-up y trazas 0,95). L1 retenida por nucleo: 258,8 KiB. Tiempo hasta listo con caches calientes: unos 15 minutos (carga de pesos de Ornith: unos 11 minutos).

## Requisitos de hardware

- Hardware validado: una QuietBox 2 con dos placas p300 y los cuatro chips Blackhole libres. No se documenta soporte para GPU.
- Disco: unos 34 GB para los tres checkpoints mas unos 40 GB para la cache de pesos de los 8B repartida por chip, generada en el primer arranque.
- Memoria por chip: 28,73 GiB de DRAM tras el arranque en el perfil de vision; el perfil `ornith122b-lean` libera unos 2,6 GiB por chip pasando los MLP de los 8B a bfp4.
- Software: Docker y una version de tt-model con grupos mixtos co-host (vLLM y aplicacion en un mismo grupo); si no esta en release, se instala desde la rama `raahem/cohost-mixed-groups` del fork de tt-kernel-package-manager.
- Despliegue: `tt-model pull ... --with-weights` y `tt-model serve ... --port 8000`, con endpoints en los offsets +0 (chat), +4 (rerank), +5 (embeddings) y +6 (estado).
- Arranque: unos 15 minutos con caches calientes; la carga de pesos de Ornith supone unos 11 minutos.
- Throughput y latencia: los de la tabla de benchmarks; cuando el embedder o el reranker ejecuta una pasada, la decodificacion de Ornith se pausa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohost-ornith-122b-qwen3vl (este paquete) | 122B + 8B + 8B | Pares de 8.192 tokens en embedder/reranker; contexto de Ornith no disponible | 147,6 tok/s con 1 usuario; 364 tok/s con 8 (QuietBox 2) | other (mit-and-apache-2.0) | Hugging Face, 0 descargas |
| raahemnabeel/ornith-1.5-122b (paquete mono-modelo del mismo autor) | 122B | No disponible | 133 tok/s con 1 usuario | No disponible | Hugging Face |
| ornith-ai/Ornith-1.5-122B (modelo base) | 122B | No disponible | No disponible en la informacion | No disponible | Hugging Face |
| Qwen/Qwen3-VL-Embedding-8B y Qwen3-VL-Reranker-8B (componentes) | 8B cada uno | Pares de 8.192 tokens | No disponible en la informacion | No disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparacion cuantitativa mas amplia.

## Limitaciones y advertencias

- El paquete depende de una funcionalidad de tt-model (grupos mixtos co-host) que puede no estar en una release estable; la model card indica instalarla desde una rama concreta de un fork.
- Solo esta validado en hardware Tenstorrent QuietBox 2 con cuatro chips Blackhole libres; no hay informacion sobre otros aceleradores.
- Los modelos se turnan en los chips: cada pasada del embedder o del reranker pausa la decodificacion de Ornith, lo que afecta a la latencia en cargas mixtas.
- El perfil `ornith122b-lean` altera ligeramente los embeddings y las puntuaciones de rerank al pasar los MLP a bfp4.
- La validacion reportada es acotada: 16 textos para el embedder (coseno medio 0,9993, minimo 0,9984), 8 consultas para el reranker (top-1 correcto en 8/8, orden completo en 7/8) y 16 salidas identicas para Ornith en batch-1 greedy. No hay evaluacion a gran escala publicada en la informacion.
- La licencia es `other` con nombre `mit-and-apache-2.0`; conviene verificar las condiciones de los tres modelos base para uso comercial, ya que la informacion disponible no detalla la combinacion exacta.
- No se dispone de datos sobre sesgos, riesgo de alucinacion o cobertura idiomatica especificos de este paquete.
- El repositorio tiene 0 descargas y 0 likes, y su fecha de creacion es posterior a la de los modelos base citados; se trata de un artefacto de despliegue reciente y poco contrastado por la comunidad.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/raahemnabeel/cohost-ornith-122b-qwen3vl
- Modelo base Ornith-1.5-122B: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Embedder Qwen3-VL-Embedding-8B: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Reranker Qwen3-VL-Reranker-8B: https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B
- Paquete mono-modelo de Ornith del mismo autor: https://huggingface.co/raahemnabeel/ornith-1.5-122b
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Rama con grupos mixtos co-host: https://github.com/rnabeelTT/tt-kernel-package-manager/tree/raahem/cohost-mixed-groups
