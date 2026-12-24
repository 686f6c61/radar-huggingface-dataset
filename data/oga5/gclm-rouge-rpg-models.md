# oga5/gclm-rouge-rpg-models

## Resumen

GCLM Rouge v5.1 es un conjunto de dos modelos linguisticos pequenos (50M y 100M parametros) desarrollados por oga5 para el RPG roguelike de navegador 灰燼の塔と灯火の街. Los modelos gestionan los 4 NPC del juego, con dialogos conversacionales cortos, trasfondo de personajes y comprension dinamica de un registro de partida (`[RUN_LOG]`), manteniendo coherencia de spoilers segun la profundidad alcanzada (`[STAGE:SURFACE]` / `[STAGE:DEEP]`).

La arquitectura es un transformer hibrido de 12 capas que combina 9 bloques Gated DeltaNet (atencion lineal recurrente) con 3 bloques de atencion completa, disenada para reducir el coste de atencion con contextos largos de partida. El modelo se distribuye en cuantizacion Q4_0 en un formato propietario `.gclm` y se ejecuta 100 por ciento en local dentro del navegador mediante un runtime Rust+WASM SIMD128 (196 KB) o WebGPU WGSL incluido en el proyecto `rouge_llm_game/`.

Su relevancia radica en el diseno extremo para despliegue en cliente: 29.6 MB y 53.3 MB de pesos, sin peticiones de red, con tokenizer BPE japones propio de 12.288 tokens. Es un caso de estudio de modelos de dominio cerrado (NPC de videojuego) optimizados para inferencia en navegador y hardware sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 12 capas: 9 x Gated DeltaNet + 3 x Full Attention |
| Parametros totales | 50M (d=512) y 100M (d=768) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (formato propietario `.gclm`) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.gclm` (propietario), mas `tokenizer.json` |
| Vocabulario del tokenizer | BPE japones, 12.288 tokens |
| Tamano de pesos | 29.6 MB (50M) y 53.3 MB (100M) |
| Runtime objetivo | Navegador: Rust+WASM SIMD128 (196 KB) o WebGPU WGSL |
| Tamano del repositorio | 0.2 GB |

## Arquitectura y entrenamiento

Ambos modelos comparten un esqueleto hibrido de 12 capas con 9 bloques Gated DeltaNet y 3 bloques de atencion completa (proporcion 3:1). Gated DeltaNet es una atencion lineal con estado recurrente que sustituye parte de la atencion cuadratica, reduciendo el coste por token y el consumo de memoria KV, algo critico cuando el gasto de memoria debe caber en un navegador. La dimension del modelo es d=512 para la variante de 50M y d=768 para la de 100M.

Los datos de entrenamiento son sinteticos y de dominio cerrado. La variante de 50M se preentreno con 1.500 millones de tokens; la de 100M con 5.000 millones de tokens usando un planificador WSD (warmup-stable-decay) y dos epocas de SFT. Hubo una fase de continued pretraining (CPT) sobre lore del mundo del juego y una fase de SFT de dialogos de NPC (Q&A coloquial corto y trasfondo). El autor declara que los datasets sinteticos de lore (CPT) y de dialogo (SFT) se generaron con asistencia de Google Gemma-4 (`google/gemma-4-E4B-it`), sujeto a los terminos de uso de Gemma; no se detalla la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto corto en japones coloquial, optimizada para respuestas de NPC.
- Mantenimiento de personaje y trasfondo de NPC a partir de SFT de dominio.
- Comprension dinamica del registro de partida (`[RUN_LOG]`).
- Control de spoilers segun la profundidad: etiquetas `[STAGE:SURFACE]` y `[STAGE:DEEP]` para acotar lo que el NPC puede revelar.
- Contextualizacion por nivel/estrato del juego (1F-20F).
- Ejecucion local en cliente: navegador via WASM SIMD128 o WebGPU.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso

- NPC conversacional a pie de partida en el juego: el modelo recibe el estado de la run via `[RUN_LOG]` y las etiquetas `[STAGE:*]` para responder con informacion coherente con la profundidad alcanzada, evitando spoilers de estratos no visitados.
- Solucion offline y sin coste de servidor: al ejecutarse en WASM/WebGPU con 29.6 MB de pesos, sirve dialogos a jugadores sin peticiones de red ni factura de inferencia en la nube.
- Modo sin GPU en portatiles y moviles: la cuantizacion Q4_0 y la atencion lineal permiten inferencia en CPU con SIMD128, lo que cubre dispositivos donde no hay GPU discretas ni API WebGPU.
- Prototipado de personajes: el trasfondo SFT permite cambiar dialogo y registro de los 4 NPC del juego reimprimiendo o reentrenando sin infraestructura de servidor.
- Experimentos academicos en atencion hibrida: la combinacion 9:3 de Gated DeltaNet y atencion completa es un banco de pruebas republishable para medir calidad de japonés en modelos de 50M y 100M.
- Adaptacion de Juegos Libertad Heredados (离线 primero), donde se requiere que la partida guarde tipo `[RUN_LOG]` y las reglas del estado del mundo.
- Evaluacion de runtime de inferencia en cliente (benchmarking de WASM SIMD128 vs WebGPU WGSL) usando los mismos pesos `.gclm` como carga reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos: 29.6 MB (50M) y 53.3 MB (100M) en Q4_0. La memoria de inferencia en disputa depende de la ventana de contexto activa y del tamano del registro de partida; no se publica una cifra concreta de VRAM/RAM.
- GPU: no se listan modelos recomendados (A100, H100, RTX 4090). El despliegue objetivo no es un servidor GPU, sino el navegador del jugador.
- Consumer: cabe en equipos de gama baja por tamano de pesos, en CPU mediante WASM SIMD128 o en GPU via WebGPU. Concretamente en Chrome/Edge/Firefox con WebGPU habilitado.
- Despliegue: runtime propio de `rouge_llm_game/` (Rust+WASM SIMD128 de 196 KB o WebGPU WGSL), alojado en Cloudflare Pages. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI porque el formato `.gclm` es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables con la misma combinacion de arquitectura hibrida Gated DeltaNet, tamano 50M/100M, foco en japones y despliegue exclusivo en navegador dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Dominio extremadamente cerrado: entrenado para el RPG 灰燼の塔と灯火の街, por lo que su utilidad fuera de ese contexto (dialogo de NPC y lore del juego) no esta demostrada.
- Solo japones: la model card declara `ja` como unico idioma; no hay soporte ni evaluacion de castellano u otros idiomas.
- Riesgo de alucinacion por SFT sintetico: el dataset de dialogo y lore se generó con asistencia de Gemma-4, por lo que puede reproducir hechos inventados tal como si fueran canon.
- Dependencia de etiquetas de estado (`[STAGE:*]`, `[RUN_LOG]`): el comportamiento anti-spoiler depende de que el juego envíe las etiquetas correctas; si se omiten o se manipulan, el control de relevancia se debilita.
- Formato de pesos propietario: `.gclm` Q4_0 no es cargable por herramientas estándar (llama.cpp, vLLM, transformers) sin el runtime del autor.
- Licencia Apache-2.0 en el repositorio, pero los datos sinteticos derivan de Gemma-4 y estan sujetos a los Gemma Terms of Use; revisar compatibilidad antes de uso comercial.
- Sin resultados de benchmarks publicados; cualquier pretension de calidad es no verificada.
- Longitud de contexto no documentada: el diseno gestiona registros de partida, pero no hay cifra de tokens máxima ni pruebas de degradacion.
- Descargas y validacion comunitaria nulas al momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de revision independiente.

## Enlaces

- Hugging Face: https://huggingface.co/oga5/gclm-rouge-rpg-models
- Repositorio de modelos: https://huggingface.co/oga5/gclm-rouge-rpg-models
- Modelo base citado para generacion de datos: https://huggingface.co/google/gemma-4-E4B-it
- Juego contenedor del runtime (`rouge_llm_game/`, alojado en Cloudflare Pages): no se proporciona URL directa en la informacion disponible.
