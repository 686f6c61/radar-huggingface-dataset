# SLM-Records/fromziro__Syn-2.6M

## Resumen

Syn-2.6M es un modelo de generación de texto de tipo Tiny Language Model (TLM) con 2.604.210 parámetros, desarrollado por Paul Courneya y Jonathan LY y publicado bajo el identificador `SLM-Records/fromziro__Syn-2.6M` en Hugging Face. Su nombre, Syn, abrevia "synthetic": el modelo se entrenó sobre aproximadamente 2,7 mil millones de tokens de datos sintéticos, repartidos entre FinePhrase, Tiny-Strange-Textbooks, TinyStoriesV2 y LongPage.

El modelo emplea una arquitectura Qwen3.5 reducida (hidden size de 140, 9 capas, 4 cabezas de atención con 1 cabeza KV, embedding de 3584 tokens y ventana máxima de 640 posiciones) y una licencia Apache 2.0. Su relevancia es fundamentalmente académica y experimental: demuestra que un modelo de 2,6 millones de parámetros puede entrenarse en 1,8 horas sobre una única GPU NVIDIA RTX 2060, lo que lo convierte en un caso de referencia para estudiar escalado mínimo, datos sintéticos y flujos de entrenamiento accesibles.

No es un asistente conversacional. El propio autor documenta explícitamente que no puede mantener diálogo, razonar, programar ni responder preguntas, y que con frecuencia produce texto no factual. Por tanto, debe evaluarse como artefacto de investigación y como base para ajuste fino, no como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer de estilo decoder-only) |
| Parámetros totales | 2.604.210 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 640 tokens (max_position_embeddings); el entrenamiento se realizó con longitud de secuencia de 256 por error reconocido por el autor |
| Tipos de cuantización | No disponible en la información proporcionada (pesos publicados en safetensors; inferencia documentada en float16 y float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles internos adicionales: hidden size de 140, 9 capas, tamaño intermedio de 392 (expansión de 2,8x), 4 cabezas de atención, 1 cabeza KV, dimensión por cabeza de 35, vocabulario de 3584 tokens.

## Arquitectura y entrenamiento

La arquitectura sigue el diseño Qwen3.5 en su versión mínima: un transformer decoder con embedding de 3584 entradas, hidden size de 140 y 9 bloques con proyección intermedia de 392. El uso de una sola cabeza KV con 4 cabezas de atención reduce la memoria del KV cache, algo coherente con un tamaño de apenas 2,6 millones de parámetros y un vocabulario muy compacto.

El entrenamiento se realizó durante 1,8 horas sobre una NVIDIA RTX 2060, con tokenización en un AMD Ryzen 5 2600. Se ejecutó 1 época a 2,7 mil millones de tokens, con secuencia de 256 (el autor indica que fue un error frente a las 640 posiciones configuradas), batch size de 428, acumulación de gradiente de 2, gradient checkpointing activado, clipping de gradiente de 1,0 y Torch Compile en modo `max-autotune-no-cudagraphs`. El optimizador fue AdamW con betas (0,9, 0,95), learning rate máximo de 3e-3 con mínimo 0 y un schedule WSD (warmup 0,02, stable 0,78, decay 0,20). El split de evaluación fue de 0,006 y el dtype de entrenamiento float16. La pérdida final quedó en 2,37 de entrenamiento y 2,357 de validación.

La mezcla de datos es íntegramente sintética o semi-sintética: FinePhrase (8,000 GB, 61,61 %), Tiny-Strange-Textbooks (4,000 GB, 30,81 %), TinyStoriesV2 (0,700 GB, 5,39 %) y LongPage (0,284 GB, 2,19 %). No hay evidencia en la información proporcionada de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto continuando una petición (texto plano en inglés, sin formato de chat).
- Capacidad lingüística superficial en inglés, reflejada en un 65,33 % en BLiMP y un 32,11 % en ARC Easy.
- Comprensión de sentido común limitada: 27,03 % en HellaSwag, 33,38 % en SWAG y 53,48 % en PiQA.
- Aritmética elemental muy limitada: 26,48 % de media en ArithMark-2.0.
- No dispone de soporte de tool calling, function calling ni capacidades demostradas de agente o razonamiento multi-paso.
- No es multilingüe: solo inglés.
- No dispone de capacidades de visión, audio, modo de razonamiento explícito ni ventana de contexto larga.
- El autor declara explícitamente que el modelo no puede conversar, razonar, programar ni responder preguntas.

## Casos de uso

- Investigación sobre escalado mínimo: sirve para estudiar cómo se comporta una arquitectura Qwen3.5 con 2,6 millones de parámetros y medir puntos de saturación de pérdida y benchmarks en modelos minúsculos.
- Estudio del impacto de datos sintéticos: al estar entrenado en un 100 % sobre corpora sintéticos (FinePhrase, Tiny-Strange-Textbooks, TinyStoriesV2, LongPage), permite analizar qué capacidades emergen y cuáles no cuando no hay datos humanos reales.
- Reproducción de recetas de entrenamiento a bajo coste: 1,8 horas de entrenamiento sobre una RTX 2060 con configuración documentada en detalle (WSD, AdamW, gradient checkpointing) lo convierte en un banco de pruebas replicable para investigadores sin presupuesto de clúster.
- Punto de partida para ajuste fino ior: sus 2,6 millones de parámetros permiten iterar sobre fine-tunings en una sola GPU de gama media en cuestión de minutos, aunque el modelo base parte de un estado muy limitado.
- Aplicaciones de juguete y demostraciones educativas sobre IA: el autor lo lista explícitamente como "just for fun", útil para talleres donde se explica qué hace un transformer generativo token a token.
- Referencia en benchmarks de SLMs: el modelo está incluido en el leaderboard `AxiomicLabs/Open_SLM_Leaderboard`, por lo que sirve como línea base comparativa en evaluaciones de modelos diminutos.
- Despliegue en dispositivos edge muy restringidos: al ocupar del orden de megabytes en memoria, es viable en microcontroladores o entornos embebidos con CPU, aunque la utilidad práctica del texto generado sea marginal.

## Benchmarks y rendimiento

| Tarea | Syn-2.6M |
|---|---:|
| BLiMP | 65,33 % |
| ARC Easy | 32,11 % |
| ARC Challenge | 20,39 % |
| HellaSwag | 27,03 % |
| SWAG | 33,38 % |
| PiQA | 53,48 % |

AritM

| Ops = 1 | Ops = 2 | Ops = 3 | Media |
|---:|---:|---:|---:|
| 25,04 % | 30,13 % | 24,60 % | 26,48 % |

No se han publicado resultados comparativos frente a modelos similares en la información disponible; el autor enlaza a un leaderboard externo (`AxiomicLabs/Open_SLM_Leaderboard`) para esa comparación.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de megabytes. Con 2,6 millones de parámetros, los pesos en float16 ocupan aproximadamente 5,2 MB y en float32 unos 10,4 MB, más un KV cache mínimo sobre una ventana de 640 tokens.
- GPU recomendadas: cualquier GPU moderna sirve; el propio entrenamiento se hizo en una NVIDIA RTX 2060. También es viable en CPU e incluso en Apple Silicon vía MPS.
- Cabe con holgura en cualquier GPU de consumo, desde GPUs integradas hasta RTX 2060, RTX 3060, RTX 4090, A100 o H100, sin que la capacidad de la GPU sea un cuello de botella.
- Opciones de despliegue: el autor proporciona un script de inferencia basado en `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`, `PreTrainedTokenizerFast`), con selección automática de dispositivo CUDA, MPS o CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas directas en la información proporcionada. El autor remite al leaderboard `AxiomicLabs/Open_SLM_Leaderboard` para situar el modelo frente a otros SLMs. A continuación se indican los datos conocidos del propio modelo, sin inventar cifras de terceros:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Syn-2.6M | 2.604.210 | 640 | Apache 2.0 | Hugging Face (`SLM-Records/fromziro__Syn-2.6M`) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

Conviene advertir que el modelo original se publica bajo el identificador `fromziro/Syn-2.6M` en el README y `SLM-Records/fromziro__Syn-2.6M` en el Hub; la licencia Apache 2.0 aparece en los metadatos, mientras que el README remite a un archivo `LICENSE.txt` en el repositorio `fromziro/Syn-2.6M`. Verifíquese la procedencia si se va a reutilizar comercialmente.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre corpus sintéticos (TinyStoriesV2, Tiny-Strange-Textbooks, FinePhrase, LongPage), hereda los sesgos de esos generadores y no ha pasado por filtrado o alineación de seguridad documentada.
- Riesgo de alucinación muy alto: el autor indica que el modelo es "casi siempre no factual".
- No puede mantener conversación, razonar, escribir código ni responder preguntas de forma fiable; no está ajustado por instrucciones (no hay RLHF ni DPO documentados).
- Contexto efectivo reducido: aunque la configuración declara 640 posiciones, el entrenamiento se realizó con secuencia de 256, por lo que más allá de ese rango el comportamiento es impredecible. El autor lista "sin manejo de contexto largo" como limitación.
- Idioma: solo inglés; no hay soporte multilingüe.
- Licencia: los metadatos indican Apache 2.0, pero el README exige leer el `LICENSE.txt` del repositorio `fromziro/Syn-2.6M` antes de usar, distribuir, vender o modificar el software. Verifíquese la compatibilidad antes de cualquier uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta y tamaño de repo de 0,0 GB: la disponibilidad y el empaquetado de pesos deben comprobarse antes de integrarlo en un pipeline.
- No está recomendado para producción, atención al cliente, generación de código ni ninguna tarea que requiera exactitud factual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/fromziro__Syn-2.6M
- Repositorio referenciado en el README (licencia): https://huggingface.co/fromziro/Syn-2.6M/blob/main/LICENSE.txt
- Leaderboard de SLMs abiertos: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Dataset FinePhrase: https://huggingface.co/datasets/Ricky1509/finephrase
- Dataset Tiny-Strange-Textbooks: https://huggingface.co/datasets/nampdn-ai/tiny-strange-textbooks
- Dataset TinyStoriesV2: https://huggingface.co/datasets/noanabeshima/TinyStoriesV2
- Dataset LongPage: https://huggingface.co/datasets/Pageshift-Entertainment/LongPage
