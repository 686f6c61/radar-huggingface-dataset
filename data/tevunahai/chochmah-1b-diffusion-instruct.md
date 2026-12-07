# TevunahAi/Chochmah-1B-Diffusion-Instruct

## Resumen

Chochmah-1B-Diffusion-Instruct es un modelo de lenguaje de 1.183 millones de parámetros desarrollado por TevunahAi que emplea difusión discreta por bloques (block discrete diffusion, BD3-LM) en lugar de generación autorregresiva token a token. Se trata de la versión ajustada por instrucciones del modelo base Chochmah-1B-Diffusion, que a su vez es una conversión a difusión de un transformer de 1,18B parámetros preentrenado desde cero sobre 45.000 millones de tokens en una única GPU de estación de trabajo (RTX 5000 Ada de 32 GB). El modelo genera texto en bloques de 8 tokens, desenmascarando posiciones de forma iterativa según la confianza del modelo.

La relevancia de esta ficha reside en su valor comparativo: es la contraparte en difusión de Chochmah-1B-Instruct, un modelo autorregresivo con el mismo preentrenamiento, el mismo dataset de ajuste (SmolTalk) y el mismo número de épocas. Ambos forman un par emparejado para estudiar qué cambia cuando se modifica el orden de generación manteniendo constante todo lo demás. No es un asistente de conocimiento general ni un modelo más rápido que su equivalente autorregresivo.

La arquitectura de red es la del bloque Qwen3 (GQA, QK-norm por cabeza, SwiGLU, RMSNorm, embeddings atados), aunque sin pesos, datos ni tokenizador de Qwen en ninguna etapa. El contexto heredado es de 4.096 tokens, con ajuste fino sobre conversaciones de hasta 2.048. Se distribuye en bf16 safetensors (2,4 GB) bajo licencia Apache-2.0 y requiere `trust_remote_code=True` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con bloque Qwen3 (GQA, QK-norm por cabeza, SwiGLU, RMSNorm, embeddings atados) + difusión discreta por bloques (BD3-LM) |
| Parametros totales | 1.183.031.296 (1,18B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (heredada del base); ajuste fino sobre conversaciones de hasta 2.048 tokens |
| Tipos de cuantizacion | No disponible (solo se publica bf16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 2,4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,18B parámetros con la estructura del bloque Qwen3: atención con consultas agrupadas (GQA), normalización QK por cabeza, activación SwiGLU, RMSNorm y embeddings atados. Sobre esta red se aplica el objetivo de difusión discreta por bloques BD3-LM de Arriola et al. (2025), entrenado mediante el framework dLLM. El tokenizador es SmolLM2 (49.152 BPE) más un token de máscara adicional (id 49152). No carga como `Qwen3ForCausalLM` porque una clase causal-LM no puede expresar el patrón de atención que requiere la difusión por bloques; la clase del modelo y su sampler se distribuyen en un único archivo autocontenido.

El preentrenamiento del modelo base se realizó desde cero sobre 45.000 millones de tokens, seguido de 3.000 millones de tokens de entrenamiento en difusión por bloques. El ajuste por instrucciones consistió en SFT de parámetros completos sobre SmolTalk durante 2 épocas (1.720 millones de tokens) bajo el objetivo de difusión por bloques, sin ajuste de preferencias posterior. Todo el entrenamiento se ejecutó en una única NVIDIA RTX 5000 Ada de 32 GB durante aproximadamente 149 horas (14–21 de noviembre de 2026). La generación procede bloque a bloque de izquierda a derecha, con tamaño de bloque de 8 tokens y desenmascaramiento iterativo dentro de cada bloque según la confianza; los bloques anteriores se cachean en claves y valores.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML (tokens `<|im_start|>` id 1 y `<|im_end|>` id 2).
- Generación por difusión por bloques: 8 tokens por bloque, desenmascaramiento iterativo por confianza, con posibilidad de elegir un token conociendo tokens a su derecha dentro del mismo bloque.
- Ajuste por instrucciones mediante SFT sobre SmolTalk, orientado a respuestas de asistente.
- Dominio temático declarado en los tags: derecho (law, legal) y filosofía (philosophy), aunque sin datos de evaluación que lo cuantifiquen.
- Soporte de plantilla de chat mediante `apply_chat_template`; sin prompt de sistema por defecto, aunque acepta mensajes `system`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: solo inglés declarado.

## Casos de uso

- Estudio comparativo de órdenes de generación: emparejar este modelo con Chochmah-1B-Instruct (mismo preentrenamiento, mismo dataset, misma arquitectura de red) para medir experimentalmente el efecto de la difusión por bloques frente a la generación autorregresiva en tareas controladas.
- Investigación en modelos de difusión discreta: servir como punto de partida reproducible para experimentos con BD3-LM, variando tamaño de bloque, estrategia de desenmascaramiento o número de pasos, gracias a que el sampler se distribuye en un archivo autocontenido.
- Ajuste fino académico en dominios jurídicos o filosóficos: los tags del autor apuntan a estos dominios y el tamaño de 1,18B permite SFT de parámetros completos en una GPU de 32 GB, como demuestra el propio entrenamiento del autor.
- Despliegue en entornos con recursos limitados: los 2,4 GB en bf16 y la inferencia a ~65 tokens/s en una RTX 5000 Ada permiten ejecutar el modelo en una única GPU de gama profesional o de consumo alta, sin infraestructura multi-GPU.
- Generación de respuestas cortas en chat: con contexto efectivo de 2.048 tokens en ajuste fino, es adecuado para turnos de conversación breves en inglés donde el formato ChatML sea aceptable.
- Docencia y demostraciones de difusión discreta: el par de modelos permite ilustrar en clase la diferencia entre decodificación autorregresiva y decodificación por bloques con el mismo sustrato de red.
- Evaluación de robustez de samplers: al ser un modelo pequeño y totalmente público (Apache-2.0, linaje completo), sirve para probar estrategias de commit dentro del bloque y medir su impacto en calidad y latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta velocidad de inferencia: aproximadamente 65 tokens por segundo en la GPU de entrenamiento (RTX 5000 Ada, bf16, un token por pase).

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,4 GB en bf16 para los pesos; con overhead de activaciones y caché KV para 4.096 tokens, se estima un uso práctico de 4–6 GB en bf16 (estimación propia, no confirmada por el autor).
- GPU de entrenamiento declarada: 1x NVIDIA RTX 5000 Ada 32 GB.
- GPU recomendadas: cualquier GPU con al menos ~6 GB de VRAM en bf16; RTX 4090, RTX 5000 Ada, A100 y H100 son sobradas. En GPUs sin bf16 nativo puede requerirse fp32 (mayor uso de VRAM).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, siempre que se disponga de soporte bf16 o se use fp32.
- Opciones de despliegue: `transformers` con `AutoModelForMaskedLM` y `trust_remote_code=True` (probado en transformers 4.57 y 5.23, sin otras dependencias). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, lo que es esperable dado el patrón de atención no causal.
- Latencia y throughput: ~65 tokens/s en RTX 5000 Ada en bf16 con un token por pase; no se reportan cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chochmah-1B-Diffusion-Instruct | 1,18B | 4.096 | Difusión discreta por bloques (BD3-LM), bloque de 8 | Apache-2.0 | Hugging Face, `trust_remote_code` |
| Chochmah-1B-Instruct | 1,18B (mismo preentrenamiento) | No disponible en la informacion proporcionada | Autorregresivo | Apache-2.0 (segun el par declarado) | Hugging Face |
| Chochmah-1B-Diffusion (base) | 1,18B | 4.096 | Difusión discreta por bloques, sin SFT | Apache-2.0 | Hugging Face |

La comparación con modelos de difusión discreta de otros autores (por ejemplo, familias basadas en BD3-LM) no está disponible en la información proporcionada; no se aportan datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No es un asistente de conocimiento general: el propio autor lo advierte de forma explícita en la model card.
- No es más rápido que su equivalente autorregresivo; la generación por bloques con desenmascaramiento iterativo implica varios pases por bloque.
- Solo inglés declarado; no hay datos de rendimiento en otros idiomas.
- Contexto limitado a 4.096 tokens, con ajuste fino únicamente sobre conversaciones de hasta 2.048 tokens; rendimiento más allá de ese rango no está validado.
- Solo SFT, sin ajuste de preferencias (RLHF/DPO); cabe esperar alucinaciones y respuestas no alineadas con preferencias humanas en mayor medida que en modelos con post-entrenamiento completo.
- No se documentan sesgos evaluados ni evaluaciones de seguridad.
- Requiere `trust_remote_code=True` y una clase de modelo personalizada; no es compatible con stacks de inferencia estándar para modelos causales (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue en producción.
- Sin prompt de sistema por defecto; el comportamiento depende de que el usuario lo proporcione.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de benchmarks y de evaluaciones de seguridad hace recomendable una validación propia antes de cualquier despliegue en producción.
- El modelo se creó en noviembre de 2026 y cuenta con 68 descargas y 0 likes en el momento de redactar esta ficha; la comunidad de validación es prácticamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TevunahAi/Chochmah-1B-Diffusion-Instruct
- Modelo base (difusión): https://huggingface.co/TevunahAi/Chochmah-1B-Diffusion
- Contraparte autorregresiva: https://huggingface.co/TevunahAi/Chochmah-1B-Instruct
- Perfil del autor: https://huggingface.co/TevunahAi
- Paper BD3-LM (Arriola et al., 2025): https://arxiv.org/abs/2503.09573
- Framework dLLM: https://github.com/ZHZisZZ/dllm
- Dataset SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
