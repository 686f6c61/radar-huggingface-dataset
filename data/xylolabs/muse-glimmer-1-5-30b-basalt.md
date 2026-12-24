# Xylolabs/Muse-Glimmer-1.5-30B-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Basalt es un empaquetado de un solo archivo (formato Basalt v8) del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, publicado por Xylolabs para GPU NVIDIA Blackwell (sm_120 y sm_121). Incluye los pesos de texto cuantizados en NVFP4 calibrados por Xylolabs, la torre de visión de Meta y el drafter DFlash 2 de Meta para decodificación especulativa.

El modelo subyacente es un transformer causal denso de aproximadamente 29,6 mil millones de parámetros con un codificador de percepción ViT-G/14 de unos 1,8 mM de parámetros. Está orientado a flujos de trabajo agénticos y de programación, con soporte declarado de contexto de 1M+ tokens y entradas multimodales (texto, imagen y vídeo). La relevancia de esta variante concreta es que reduce el peso en disco a 19,3 GB (pesos de 4 bits por debajo de 4,5 bits por peso) para despliegue en setups con memoria limitada, manteniendo una fidelidad medida frente al modelo original mediante divergencia KL.

La ficha se centra en el paquete Basalt, pero describe también las características declaradas del modelo base, ya que el pack no altera la arquitectura ni las capacidades, solo el formato de almacenamiento y la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción ViT-G/14 |
| Parámetros totales | ~29,6B (incluye codificador de visión de ~1,8B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens (sliding window de 2048 en capas locales) |
| Tipos de cuantización | NVFP4; decodificación en W4A16 y prefill en W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md del upstream) |
| Formato de pesos | Basalt v8 (archivo único `Muse-Glimmer-1.5-30B-NVFP4.basalt`); también GGUF, MLX 4-bit, NVFP4 y Strata |
| Tamaño del pack | 19,31 GB |
| Dimensión oculta | 6656 |
| Capas | 52 |
| Patrón de atención | [Local, Local, Local, Global] repetido; ventana deslizante 2048 |
| Cabezas Q / KV | 32 / 2 (GQA 16:1), dimensión de cabeza 128, atención con compuerta |
| FFN | SwiGLU, dimensión intermedia 19 968 |
| Codificación posicional | RoPE (θ = 500 000), solo en capas locales |
| Vocabulario | 202 048 (200 000 BPE + 2048 especiales) |
| Tokens visuales máximos por imagen | 4096 |
| Modalidades | Entrada: texto + imagen + vídeo; salida: texto |
| Hardware objetivo del pack | NVIDIA Blackwell (sm_120 / sm_121) |
| Librería | basalt |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Muse Glimmer 1.0: un transformer causal denso de 52 capas con dimensión oculta de 6656 y una alternancia de atención local y global ([Local, Local, Local, Global]) con ventana deslizante de 2048 tokens. Usa GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave/valor), atención con compuerta (gated attention), FFN SwiGLU de 19 968 de dimensión intermedia y RoPE con θ = 500 000 aplicado solo en las capas locales. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536 con patch size 14, de unos 1,8B de parámetros, con hasta 4096 tokens visuales por imagen.

Muse Glimmer 1.5 declara mejoras sobre la versión 1.0 en capacidades agénticas y de código, trazas de razonamiento más cortas, mayor eficiencia en uso de herramientas, contexto ampliado a 1M+ tokens mediante entrenamiento en contextos extendidos y soporte nativo de imagen y vídeo. El entrenamiento combina contenido multimodal, pero la model card disponible está truncada y no detalla el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO.

El pack Basalt añade dos elementos propios de Xylolabs: pesos NVFP4 calibrados con una escala compartida (`weight_scale_2`) unificada en los grupos fusionados `attn_qgkv` y `mlp.gate/up`, y la inclusión del drafter DFlash 2 de Meta para decodificación especulativa. Según el autor, en un DGX Spark (GB10, sm_121) la decodificación pasa de 11,9 tok/s sin drafter a 44,6 tok/s con el drafter activado.

## Capacidades

- Generación de texto y razonamiento, con trazas de razonamiento más concisas que en la versión 1.0.
- Generación y edición de código en tareas de programación compleja.
- Razonamiento agéntico multi-paso y secuencias de llamadas a herramientas más cortas.
- Tool calling / function calling, orientado a agentes.
- Comprensión multimodal de imagen y vídeo (entrada), con salida únicamente de texto; hasta 4096 tokens visuales por imagen.
- Manejo de contexto largo (1M+ tokens), reforzado con entrenamiento en contextos extendidos.
- Decodificación especulativa mediante el drafter DFlash 2 incluido en el pack.
- Capacidades multilingües: no detalladas en la información disponible (vocabulario BPE de 200 000 tokens, pero sin lista de idiomas declarada).

## Casos de uso

- Agentes de programación autónomos: el modelo puede mantener sesiones largas de edición de código sobre repositorios extensos gracias al contexto de 1M+ tokens y al soporte de tool calling para ejecutar comandos o leer archivos.
- Asistentes de revisión de código en CI/CD: integrado como paso de análisis que recibe el diff, el contexto del repositorio y las reglas del proyecto, y emite comentarios o parches con llamadas a herramientas del pipeline.
- Atención al cliente multimodal: gestión de conversaciones multi-turno donde el usuario adjunta capturas o vídeos, con el codificador ViT-G/14 procesando hasta 4096 tokens visuales por imagen.
- Automatización de flujos de trabajo documentales: extracción de información de documentos escaneados y vídeos de formación, combinando percepción visual con razonamiento y salida estructurada.
- Copiloto de desarrollo en estación de trabajo local: despliegue en una GPU Blackwell de 24 GB o más mediante `basalt serve`, con decodificación especulativa para reducir latencia interactiva.
- Análisis de vídeo para generación de resúmenes o etiquetado: la entrada de vídeo nativa permite procesar clips y producir descripciones o transcripciones estructurales en texto.
- Evaluación de calidad de respuestas en pipelines de datos: uso del modelo como juez con contexto largo para comparar documentos o conversaciones extensas.
- Prototipado de agentes con memoria extendida: el contexto de 1M+ tokens permite mantener historiales de herramientas y observaciones sin resúmenes agresivos.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la cuantización frente al modelo de referencia, medidas en WikiText-2 (80 chunks), chat (36 chunks) y texto retenido (40 chunks) a 512 tokens por chunk:

| Archivo | Modo | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Respuestas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Muse-Glimmer-1.5-30B-NVFP4.basalt` | W4A16 (decode) | 19,31 GB | 0,026015 | 0,011910 | 0,033670 | 0,023865 | 94,41% | 7/7 |
| `Muse-Glimmer-1.5-30B-NVFP4.basalt` | W4A4 (prompt) | 19,31 GB | 0,052481 | 0,024484 | 0,059024 | 0,045330 | 92,12% | 7/7 |

Rendimiento declarado en NVIDIA DGX Spark (Blackwell GB10, sm_121): 11,9 tok/s en decodificación sin drafter (`--spec 0`) y 44,6 tok/s con el drafter DFlash 2 de Meta.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM mínima declarada por el autor: 24 GB o más, exclusivamente en GPU NVIDIA Blackwell (sm_120 / sm_121).
- El pack ocupa 19,31 GB en disco; con la caché KV en NVFP4 (`--kv nvfp4`) el margen sobre 24 GB es reducido, por lo que contextos muy largos exigirán GPUs con más memoria.
- GPU objetivo citadas: NVIDIA Blackwell, con validación en DGX Spark (GB10, sm_121). No hay datos de compatibilidad con generaciones anteriores (Hopper, Ada) ni con GPU de consumo no Blackwell.
- Despliegue: servidor `basalt` (rama `release/muse-glimmer` hasta su fusión en `main`), con el comando `basalt serve Muse-Glimmer-1.5-30B-NVFP4.basalt --kv nvfp4 --vision dynamic`.
- Formatos alternativos para otros motores: GGUF, MLX 4-bit, NVFP4 y Strata, publicados en repositorios separados de Xylolabs.
- Latencia y throughput: 11,9 tok/s sin drafter y 44,6 tok/s con drafter DFlash 2 en DGX Spark GB10.
- La model card del modelo base indica que, hasta que los motores upstream soporten Muse Glimmer 1.5 de forma nativa, debe seguirse la guía de inicio de Meta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Basalt (Xylolabs) | ~29,6B (incl. ~1,8B visión) | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | HF, formato Basalt para Blackwell |
| Muse-Glimmer-1.5-30B (Meta, BF16) | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | HF, pesos BF16 |
| Muse-Glimmer-1.5-30B-NVFP4 (Xylolabs) | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | HF, NVFP4 sin empaquetar |
| Muse-Glimmer-1.5-30B-GGUF (Xylolabs) | ~29,6B | 1M+ | Texto, imagen, vídeo (entrada) | Apache 2.0 | HF, GGUF |

Las variantes comparten arquitectura y licencia; difieren en formato y en el hardware objetivo. El pack Basalt es la única variante que incluye el drafter DFlash 2 y escalas unificadas, y está restringido a GPU Blackwell. No se dispone de comparativas de rendimiento frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware: el pack Basalt solo funciona en NVIDIA Blackwell (sm_120 / sm_121); no es portable a GPU Hopper, Ada ni a CPU.
- Dependencia de una rama no fusionada del servidor `basalt` (`release/muse-glimmer`), lo que implica riesgo de cambios de API y de soporte hasta su integración en `main`.
- La cuantización NVFP4 introduce pérdida medible de fidelidad: KL medio de 0,0239 en decodificación W4A16 y 0,0453 en prefill W4A4, con Top-1 del 94,41% y 92,12% respectivamente, frente al modelo de referencia.
- La evaluación de respuestas se limita a siete preguntas cortas; no hay evidencia publicada de rendimiento en tareas de código, agentes o contexto largo.
- El tamaño de 19,31 GB con 24 GB de VRAM deja poco margen para caché KV en contextos muy extensos; conviene verificar la memoria real necesaria con `--kv nvfp4`.
- La model card del modelo base no detalla composición del dataset de entrenamiento, número de tokens ni proceso de alineación (RLHF/DPO), por lo que no se pueden evaluar sesgos conocidos ni riesgos de alucinación con datos concretos.
- No se declara lista de idiomas soportados; el rendimiento fuera de inglés no está verificado.
- Licencia Apache 2.0 con política de uso adicional del upstream en `USAGE_POLICY.md`; conviene revisarla antes de uso comercial.
- La model card disponible está truncada, por lo que puede faltar información relevante sobre el modelo base.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Variante NVFP4: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-NVFP4
- Variante GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-4bit
- Variante Strata: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Strata-tt-model
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Servidor basalt: https://github.com/jesdga95/basalt
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
