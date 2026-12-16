# oga5/gclm-rouge-rpg-models

## Resumen

GCLM Rouge v5 es una familia de dos modelos de lenguaje en japones de pequeno tamano (50M y 100M de parametros) desarrollados por el usuario oga5, disenados especificamente como cerebros de NPC para un roguelike RPG que se ejecuta integramente en el navegador. El proyecto se llama 灰燼の塔と灯火の街 y utiliza estos modelos para generar dialogos de cuatro NPC con progresion por estratos (1F-20F), comprension de un registro de partida (`[RUN_LOG]`) y etiquetas de progresion seguras frente a spoilers (`[STAGE:SURFACE]` / `[STAGE:DEEP]`).

La arquitectura es un transformer hibrido de 12 capas que combina 9 bloques de Gated DeltaNet con 3 bloques de atencion completa, una eleccion que reduce el coste de atencion para contextos largos manteniendo la calidad de recuperacion de informacion. Los pesos se distribuyen cuantizados en Q4_0 con un formato propio `.gclm`, y el runtime es un motor Rust+WASM SIMD128 de 196 KB o WebGPU WGSL, sin dependencias, lo que permite inferencia 100% local en el navegador. Su relevancia radica en demostrar que un modelo de 50-100M de parametros puede dar comportamiento de NPC coherente con estado y progresion en un entorno web sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 12 capas (9x Gated DeltaNet + 3x Full Attention) |
| Parametros totales | 50M (variante 50m) y 100M (variante 100m) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (formato propietario `.gclm`) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache 2.0 (con aviso de atribucion sobre datos generados con Gemma-4) |
| Formato de pesos | `.gclm` (Q4_0 propietario); tokenizer en `tokenizer.json` |

Datos adicionales de las dos variantes:

| Variante | Tamano del fichero | Dimension del modelo (d) | Pretrain |
|---|---:|---:|---|
| `gclm_50m_rouge_v5_q4.gclm` | 29,6 MB | 512 | 1,5B tokens |
| `gclm_100m_rouge_v5_q4.gclm` | 53,3 MB | 768 | 3,0B tokens (WSD) |

El tokenizer es un BPE japones con vocabulario de 12.288 tokens (`tokenizer.json`, 1,0 MB).

## Arquitectura y entrenamiento

La arquitectura es un transformer hibrido de 12 capas con dos tipos de bloque: 9 capas de Gated DeltaNet (una variante de atencion lineal con compuerta, del linaje DeltaNet) y 3 capas de atencion completa intercaladas. La variante de 50M usa dimension 512 y la de 100M dimension 768. Esta mezcla busca combinar el coste lineal de las capas recurrentes/lineales con la capacidad de recuperacion exacta de las capas de atencion completa, algo util en un modelo pequeno que debe mantener coherencia de estado a lo largo de una conversacion de RPG.

El entrenamiento se estructura en tres fases segun la model card: un pretrain de 1,5B tokens para el modelo de 50M y de 3,0B tokens con schedule WSD (warmup-stable-decay) para el de 100M; continuacion de pretrain (CPT) sobre lore sintetico del mundo del juego; y SFT sobre dialogos de NPC. Los datasets sinteticos de lore y dialogo se generaron con asistencia de Google Gemma-4 (`google/gemma-4-E4B-it`), lo que introduce una obligacion de atribucion bajo los Gemma Terms of Use. No se detalla en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineamiento.

## Capacidades

- Generacion de texto en japones orientada a dialogo de NPC.
- Comprension de estado de partida mediante el bloque `[RUN_LOG]` inyectado en el prompt.
- Progresion segura frente a spoilers mediante etiquetas `[STAGE:SURFACE]` y `[STAGE:DEEP]`, que condicionan que informacion del mundo puede revelar el NPC segun el estrato alcanzado.
- Coherencia con el lore del mundo 灰燼の塔と灯火の街 y con cuatro personajes NPC distintos.
- Inferencia local en navegador mediante runtime Rust+WASM SIMD128 (196 KB) o WebGPU WGSL, sin dependencias externas.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Dialogo de NPC en un roguelike web: el modelo recibe el `[RUN_LOG]` de la partida y el estrato actual, y genera respuestas del NPC coherentes con lo ocurrido sin filtrar contenido de estratos no alcanzados gracias a las etiquetas de stage.
- Juegos en navegador sin backend: al ejecutarse con WASM SIMD128 o WebGPU, permite distribuir un RPG con NPC conversacionales en Cloudflare Pages sin coste de inferencia en servidor ni dependencia de APIs externas.
- Prototipado de sistemas de dialogo con estado: sirve como banco de pruebas para tecnicas de inyeccion de estado (`[RUN_LOG]`) y control de spoilers en modelos pequenos antes de escalar a modelos mayores.
- Educacion y demos de inferencia local: el par de modelos (50M y 100M) y el runtime de 196 KB son un ejemplo reproducible de despliegue de LLM en el navegador para ensenar cuantizacion Q4_0 y arquitecturas hibridas.
- Investigacion en arquitecturas hibridas DeltaNet + atencion completa: al publicarse los pesos y el tokenizer, permite estudiar el comportamiento de mezclas 9:3 en modelos de 50-100M con presupuestos de pretrain de 1,5B-3,0B tokens.
- Generacion de contenido de juego en japones: puede emplearse para producir variantes de frases de NPC o descripciones de objetos dentro del dominio del lore entrenado, con la ventaja de un footprint de 30-53 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30 MB para la variante de 50M y 53 MB para la de 100M en Q4_0, mas el overhead del runtime y del contexto.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada) es suficiente; no se requieren A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo e incluso en CPU via WASM SIMD128; el runtime WASM ocupa 196 KB.
- Opciones de despliegue: runtime propio Rust+WASM SIMD128 o WebGPU WGSL incluido en `rouge_llm_game/` (alojado en Cloudflare Pages). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.gclm` es propietario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GCLM Rouge v5 50M | 50M | no disponible | Hibrida (DeltaNet + atencion) | Apache 2.0 | Hugging Face (repo `oga5/gclm-rouge-rpg-models`) |
| GCLM Rouge v5 100M | 100M | no disponible | Hibrida (DeltaNet + atencion) | Apache 2.0 | Hugging Face (mismo repo) |
| Alternativas de 50-100M en japones | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada; la comparativa se limita a las dos variantes del propio proyecto.

## Limitaciones y advertencias

- Modelo de dominio muy restringido: entrenado para NPC de un RPG concreto en japones; su utilidad fuera de ese contexto es limitada.
- Solo soporta japones (`ja`); no hay evidencia de capacidades multilingues.
- Longitud de contexto no documentada; el comportamiento con prompts largos o `[RUN_LOG]` extensos no esta verificado.
- Riesgo de alucinacion en lore y en detalles de la partida, especialmente fuera de los estratos y situaciones vistas en entrenamiento.
- Los datos sinteticos de CPT y SFT se generaron con asistencia de Gemma-4, lo que anade los Gemma Terms of Use como obligacion de atribucion adicional a la licencia Apache 2.0.
- Formato de pesos propietario `.gclm`: no es directamente compatible con ecosistemas estandar (GGUF, safetensors, vLLM, llama.cpp); requiere el runtime propio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No se documentan evaluaciones de sesgo, seguridad ni robustez frente a prompts adversarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oga5/gclm-rouge-rpg-models
- Runtime y juego (`rouge_llm_game/`, alojado en Cloudflare Pages): no disponible como URL directa en la informacion proporcionada.
- Modelo base usado para generar datos sinteticos: `google/gemma-4-E4B-it` (referenciado en la model card; sin URL directa en la informacion disponible).
