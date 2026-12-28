# uncloseai/unQwen3-0.6B-Base

## Resumen

unQwen3-0.6B-Base es una adaptación del modelo Qwen3-0.6B-Base de Qwen que introduce inferencia recurrente en profundidad (depth-recurrent / looped transformer) sin añadir un solo parámetro nuevo a la arquitectura original. Desarrollado por el usuario uncloseai y publicado en Hugging Face bajo licencia Apache 2.0, el modelo reutiliza las cuatro capas centrales (L12–L15) como bloque recurrente con amortiguación residual (α = 0.5) y reentrada de ancla (β = 0.25), de modo que puede ejecutarse como un transformer estándar de 28 capas (K = 1) o como un modelo "enlazado" de 32 capas (K = 2) o 36 capas (K = 3) efectivas.

La propuesta es relevante porque demuestra que es posible ganar precisión en tareas de razonamiento mediante cómputo adicional en tiempo de inferencia (test-time compute) sin aumentar el número de parámetros ni reentrenar desde cero. Según los datos publicados por el autor, el modelo mejora en +4,75 % las respuestas brutas y +5,50 % las normalizadas frente al Qwen3-0.6B-Base original en una evaluación de 1.600 preguntas retenidas, con un coste de perplejidad (BPB) inferior al +1 % en prosa limpia.

El modelo tiene 596.049.920 parámetros totales (440,5 M sin embeddings), una dimensión oculta de 1024, 28 capas físicas con GQA 16Q/8KV y embeddings atados. Está orientado exclusivamente al inglés y se distribuye en formato safetensors junto con un script auxiliar (`unqwen_looped.py`) para la inferencia recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloque recurrente en profundidad (looped / depth-recurrent) sobre Qwen3 |
| Parametros totales | 596.049.920 (440.467.456 sin embeddings) |
| Parametros activos | No aplica (modelo denso; el bloque recurrente reutiliza L12–L15 sin parámetros extra) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; compatible con cuantización estándar de Qwen3 mediante transformers, vLLM o llama.cpp en modo K=1) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas físicas | 28 (bloque recurrente L12–L15) |
| Dimension oculta | 1024 |
| Atención | GQA 16 cabezas query / 8 cabezas KV |
| Embeddings | Atados (tied) |
| Tokenizer | Nativo Qwen3 (`add_bos_token=false`, `bos_token=null`, `eos_token_id=151643`) |
| Modos de inferencia | K = 1 (28L nativo), K = 2 (32L), K = 3 (36L, mayor precisión) |
| Amortiguación residual (α) | 0.5 |
| Reentrada de ancla (β) | 0.25 |
| Cache KV | Slots virtuales por visita (`VirtualSlotCache`) con posiciones RoPE físicas |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base y no añade ningún parámetro nuevo: conserva las 28 capas, la dimensión oculta de 1024, la atención GQA con 16 cabezas query y 8 KV, y los embeddings atados. La innovación consiste en adaptar las capas 12 a 15 (índices 0-based) para que funcionen como bloque recurrente: en cada visita se aplica una actualización residual amortiguada `h = h + α * (f(h) - h)` con α = 0.5, y al reentrar en la capa 12 se mezcla el estado con un ancla original `h = 0.75 * h + 0.25 * h_anchor` (β = 0.25). La cache KV gestiona slots virtuales independientes por visita con posiciones RoPE físicas.

Con K = 1 el modelo equivale a un Qwen3-0.6B nativo de 28 capas y es compatible sin cambios con transformers, vLLM o llama.cpp como cargador estándar de Qwen3. Con K = 2 y K = 3 se ejecuta el bloque recurrente dos o tres veces respectivamente, alcanzando 32 y 36 capas efectivas mediante cómputo extra en tiempo de inferencia. No se han publicado detalles sobre el dataset de entrenamiento, número de tokens, composición, ni sobre si se empleó RLHF o DPO.

## Capacidades

- Generación de texto en inglés.
- Razonamiento incrementado mediante cómputo recurrente en tiempo de inferencia (K = 2, K = 3).
- Evaluado específicamente en tareas de sentido común y conocimiento: ARC-Easy, ARC-Challenge, PIQA y HellaSwag.
- Compatible con el ecosistema estándar de Qwen3 en modo K = 1 (transformers, vLLM, llama.cpp).
- Inferencia recurrente mediante el script `unqwen_looped.py` incluido en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Evaluación de investigación sobre cómputo en tiempo de inferencia: comparar el rendimiento de un transformer estándar (28L) frente a versiones enlazadas (32L / 36L) usando el mismo checkpoint y el script `unqwen_looped.py`, para estudiar la relación entre profundidad efectiva y precisión en tareas de sentido común.
- Tareas de clasificación de sentido común: el modelo está evaluado en ARC-Easy, ARC-Challenge, PIQA y HellaSwag, por lo que puede usarse para prototipar sistemas de pregunta-respuesta sobre conocimiento general con la opción de activar K = 3 cuando se necesite máxima precisión.
- Drop-in replacement en pipelines existentes de Qwen3-0.6B: en modo K = 1, el modelo es compatible con cualquier cargador Qwen3 estándar (transformers, vLLM, llama.cpp), por lo que puede sustituir al base sin cambios de código ni infraestructura.
- Investigación en arquitecturas recurrentes: sirve como referencia práctica de cómo adaptar un modelo denso ya entrenado a profundidad recurrente sin añadir parámetros, útil para experimentos académicos sobre block-recurrent transformers.
- Despliegue en entornos con GPUs modestas: con solo 596 M de parámetros, cabe en GPUs de consumo, y permite estudiar compromisos latencia/precisión activando o no el modo enlazado.
- Validación de pipeline de inferencia recoyente: el repositorio incluye `unqwen_looped.py` como referencia de implementación de `VirtualSlotCache` y actualización amortiguada, útil como base de pipelines experimentales de decodificación recurrente.
- Prototipado educativo: sirve para explicar visualmente cómo funciona una profundidad recurrente en transformers sobre una arquitectura pequeña y bien documentada.

## Benchmarks y rendimiento

Evaluación sobre `n = 1.600` preguntas retenidas (400 por tarea) de ARC-Easy, ARC-Challenge, PIQA y HellaSwag, con `offset=200..600` y guard de BPB ≤ +1 %:

| Modelo | Política | Prof. efectiva | 4-Task Raw | 4-Task Norm | BPB Δ |
|---|---|---:|---:|---:|---:|
| Qwen/Qwen3-0.6B-Base | K=1 | 28L | 53,06 % (849) | 53,75 % (860) | +0,00 % |
| Qwen/Qwen3-0.6B-Base (damped inferencia) | K=2 | 32L | 54,75 % (876) | 55,69 % (891) | +0,66 % |
| Qwen/Qwen3-0.6B-Base (damped inferencia) | K=3 | 36L | 55,44 % (887) | 56,50 % (904) | +0,89 % |
| Control nativo pareado (+25 % tokens + SFT + Pref) | K=1 | 28L | 57,19 % (915) | 58,25 % (932) | -0,09 % |
| unQwen3-0.6B-Base (v2) | K=1 (nativo) | 28L | 56,62 % (906) | 58,25 % (932) | +0,41 % |
| unQwen3-0.6B-Base (v2) | K=2 (looped) | 32L | 57,31 % (917) | 58,75 % (940) | +0,38 % |
| unQwen3-0.6B-Base (v2) | K=3 (mejor) | 36L | 57,81 % (925, +4,75 %) | 59,25 % (948, +5,50 %) | +0,84 % |

Decomposición reportada por el autor: +57 respuestas brutas provienen de la adaptación y el post-entrenamiento en K=1; las pasadas recurrentes añaden +19 respuestas netas (906 → 925; 47W/28L, p exacto bilateral = 0,03695) en K=3, manteniéndose por debajo del guard de +1,0 % en BPB de prosa limpia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,2 GB en bfloat16/fp16 para los pesos (596 M × 2 bytes ≈ 1,19 GB) más el overhead de cache KV y activaciones. En cuantización 4-bit podría situarse por debajo de 1 GB (no publicado por el autor).
- GPU recomendadas: el modelo cabe en cualquier GPU de consumo. Se puede ejecutar en una RTX 3060 12 GB, RTX 4060, RTX 4090 o RTX A5000 con amplio margen; una GPU A100 o H100 queda sobredimensionada para inferencia de un modelo de 0,6 B.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥ 4 GB de VRAM, incluidos portátiles con RTX 3050 4 GB o incluso en CPU para inferencia puntual.
- Opciones de despliegue: transformers (modo K=1 y K>1 con `unqwen_looped.py`), vLLM y llama.cpp en modo K=1 (compatible con cargador Qwen3 estándar). El modo recurrente K=2/K=3 requiere el script incluido.
- Latencia y throughput: no disponibles en la información proporcionada. Como cota aproximada (no publicada por el autor), el modo K=1 es comparable al Qwen3-0.6B-Base; K=2 y K=3 multiplican el coste de cómputo del bloque L12–L15.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| unQwen3-0.6B-Base | 596 M (440,5 M sin embeddings) | No disponible | Apache 2.0 | Adaptación recurrente de Qwen3-0.6B-Base; 57,81 % raw en K=3 |
| Qwen/Qwen3-0.6B-Base | 596 M (440,5 M sin embeddings) | Contexto Qwen3 (no especificado en la info) | Apache 2.0 | Modelo base original; 53,06 % raw en K=1 |
| Control nativo pareado | 596 M | No disponible | No disponible | +25 % tokens + SFT + Pref; 57,19 % raw |
| Alt. misma categoría (transformers pequeños en inglés ~0,5–1 B) | ~600 M | Variable | Variable | No disponible en la información proporcionada |

El autor compara especialmente con Qwen/Qwen3-0.6B-Base (origen) y con un control nativo pareado (mayor presupuesto de datos + SFT + preferencias). Los números indican que unQwen3-0.6B-Base en K=3 supera ligeramente al control nativo (57,81 % vs 57,19 % raw), con un modelo sin parámetros añadidos.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos, pero al derivar de Qwen3-0.6B-Base hereda los sesgos del corpus de entrenamiento original y su sesgo hacia el inglés.
- Riesgo de alucinación: no se documenta mitigación específica; el modelo es una versión "Base" sin alineación reportada de RLHF/DPO en la información disponible, lo que aumenta el riesgo de alucinación en tareas abiertas.
- Idiomas: solo inglés (`en`). El tokenizer Qwen3 está desneutralizado respecto a otros idiomas, pero el autor no reporta evaluaciones multilenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución (ver `NOTICE`); no hay cláusulas de uso restringido documentadas.
- Caveats para producción: el modo recurrente (K=2, K=3) requiere `unqwen_looped.py` en lugar de los cargadores estándar; no se ha validado en vLLM/llama.cpp para K>1. El uso del modelo en modo K=1 es drop-in compatible, pero el modo K=3 introduce latencia adicional y una cache KV virtual.
- Repositorio con 0 descargas y 0 likes en el momento de la redacción: modelo recién publicado por autor individual (`uncloseai`), sin acceso a más reproducibilidad que la reportada por el autor.
- Contexto: la longitud de contexto no está especificada en la información disponible (los benchmarks usan ventanas cortas típicas de ARC/PIQA/HellaSwag).

## Enlaces

- Hugging Face (modelo): https://huggingface.co/uncloseai/unQwen3-0.6B-Base
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Script de inferencia recurrente: `unqwen_looped.py` (incluido en el repositorio)
- Licencia y atribución: `LICENSE` y `NOTICE` (en el repositorio)
