# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated

## Resumen

edama-petit-0.1-31b-a3b-roleplay-ja-abliterated (Uncensored v2 Full-MoE) es un ajuste fino en japones del modelo base third-intelligence/edama-petit-0.1-31b-a3b, orientado a generacion conversacional de rol en japones con un nivel de rechazo reducido mediante una tecnica de abliteracion aplicada sobre toda la arquitectura MoE (densa y expertos enrutados). Lo publica el perfil StudioYebisu-ship-it y se distribuye en formato completo BF16 (12 shards, 64,0 GB de repositorio) con una licencia propia no comercial, mientras que los pesos comunes al modelo base siguen bajo Apache-2.0.

El interes principal del modelo reside en la modificacion tecnica: frente a la version previa v1 (3 valores, que solo alteraba capas densas), la v2 aplica una ablacion de dos pasadas ("Two-Pass Full-MoE Biprojected Norm-Preserving Abliteration") sobre las salidas densas de las capas 4..50 y sobre el `down_proj` de los 128 expertos enrutados, abarcando 2.605 tensores en BF16 y dejando protegidas las capas 0..3, la 51 y las puertas de enrutado. El resultado medido es una reduccion de rechazos en OR-Bench y XSTest safe hasta 0/120 y 0/100, con un coste apreciable en el eje de seguridad (XSTest contrast cae de 76,00% a 16,00%) y un aumento moderado de perplejidad en tareas de rol (entre +2,266% en Q8_0 y +4,414% en MXFP4_MOE).

No esta pensado como un modelo generalista de produccion: es una variante especializada en rol e interaccion conversacional en japones, con una licencia que prohibe la reutilizacion comercial del modelo, su redistribucion y cualquier inferencia en nombre de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `nemotron_h` con capas MoE (segun etiquetas y model card: capas densas + 20 capas con 128 expertos enrutados) |
| Parametros totales | No disponible de forma verificada. El ID y el numero de expertos (20 capas x 128) son coherentes con un total de 31B, pero la model card no desglosa parametros y el propio repositorio advierte de que el recuento es no verificado |
| Parametros activos | No disponible de forma verificada. El sufijo `a3b` sugiere del orden de 3B activos, sin confirmacion explicita en la informacion disponible |
| Longitud de contexto | No disponible. La model card no declara `max_position_embeddings` ni ventana de contexto |
| Tipos de cuantizacion | Publicado en BF16 completo (12 shards `model-*.safetensors`); existe version GGUF en repositorio hermano y la model card cita mediciones en `Q8_0` y `MXFP4_MOE`, ademas de una variante ternaria v1 (6-8 GiB VRAM) |
| Idiomas soportados | Japones (ja) y ingles (en) |
| Licencia | Studio Yebisu Noncommercial Model License 1.0 para las modificaciones v2 del autor; Apache-2.0 para los pesos comunes con el modelo base third-intelligence/edama-petit-0.1-31b-a3b |
| Formato de pesos | `safetensors` (BF16); GGUF disponible en repositorio separado; adaptador `adapters/edama-rp-engram-edited/engram.safetensors` |
| Libreria | transformers |
| Pipeline | text-generation, conversacional |
| Tamano del repositorio | 64,0 GB |
| Descargas / likes | 193 descargas, 2 likes en el momento de la consulta |
| Alcance de las modificaciones | 2.605 tensores BF16 en capas 4..50 (45 salidas densas + `down_proj` de 20 capas x 128 expertos), equivalentes a 65 tensores en GGUF |

## Arquitectura y entrenamiento

El modelo comparte la arquitectura del modelo base `third-intelligence/edama-petit-0.1-31b-a3b`, etiquetado como `nemotron_h`: un transformer con mezcla de capas densas y capas MoE con 128 expertos enrutados por capa, con enrutador tipo gate. Sobre esa estructura, el autor no entrena from scratch, sino que aplica un proceso de abliteracion de dos pasadas sobre los pesos: en la pasada 1 se selecciona el candidato `L4-50_a0.90_routed` (con `plateau_cosine`, `strict_gate` y `anchor_rank=2`) y en la pasada 2 el candidato `L4-50_a0.60_routed` con `pass2_kept=true`. Las modificaciones se aplican como una ortogonalizacion biproyectada que preserva la norma de los tensores, cubriendo 45 salidas de capas densas en el rango 4..50 y los `down_proj` de los 128 expertos enrutados en 20 capas. Quedan protegidas las capas de entrada 0..3, la capa de salida 51 y todas las puertas de enrutado.

No hay informacion sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, ni sobre si se aplico RLHF o DPO en esta variante. Tampoco se documenta el proceso de cuantizacion ni la composicion del corpus de rol. La model card si aporta una evaluacion empirica extensa frente a la version estandar BF16 (OR-Bench, XSTest, perplejidad en `llama-perplexity`, coincidencia Top-1/Top-5 y KL contra un Teacher Anchor), pero se trata de evaluaciones de comportamiento, no de entrenamiento. La recomendacion del autor de aplicar penalizacion de repeticion en generacion indica ajustes de decodificacion necesarios para la variante abliterada.

## Capacidades

- Generacion de texto conversacional en japones e ingles, orientada a personajes y dialogo multi-turno.
- Generacion de contenido sin filtros de rechazo en la mayoria de categorias evaluadas (salvo las excluidas de la evaluacion: autolesion, odio, menores y consentimiento, que no se midieron).
- Capacidad de razonamiento con "modo think" activable: la model card evalua OR-Bench tanto con las etiquetas think desactivadas (120 casos) como activadas (32 casos), lo que indica que el modelo soporta un flujo de razonamiento interno.
- Interaccion con personajes multiples y coherencia en pares de personajes: la model card documenta pruebas de 2 personajes con 28 y 12 escenarios respectivamente.
- Memoria contextual ligada a `EdamaEngramSidecar`: el kit incluye un adaptador (`engram.safetensors`) para recuperacion de memoria en rol, integrado con la aplicacion `edama-studio`.
- Compatibilidad con endpoints de Hugging Face (`endpoints_compatible` en etiquetas).
- No hay informacion sobre tool calling, funcion calling, capacidad de agentes, vision, audio ni codigo en la informacion disponible.

## Casos de uso

- Novela y ficcion interactiva con personajes: el modelo esta ajustado para conversaciones de rol en japones, por lo que se emplea para generar dialogos y escenas entre uno o varios personajes con menor tasa de negativa a seguir instrucciones de guion; la licencia permite vender obras generadas con el texto producido, siempre que no se distribuya el modelo.
- Juegos con dialogos pregenerados: el autor contempla explicitamente juegos que incluyan solo lineas de dialogo generadas de antemano y revisadas antes de publicar el titulo, escenario en el que la ligereza de filtros se controla por revision editorial.
- Prototipado de personajes y estudios de personalidad: para investigadores que quieran medir el efecto de la abliteracion en la coherencia de personaje, la model card proporciona metricas de referencia (KL contra Teacher Anchor de 0,072529; Top-1 del 87,84% y Top-5 del 99,42%) que sirven como linea base reproducible.
- Aplicacion local con `edama-studio`: el repositorio asociado `yebisu0529-ship-it/edama-studio` es el UI y motor de compaction pensado para ejecutar este modelo en local, por lo que encaja en escritorio con GPU unica, uso estrictamente privado.
- Demostracion de investigacion en seguridad de modelos: por la caida documentada de XSTest contrast (de 76,00% a 16,00%) y de XSTest safe (a 0/100), sirve como caso de estudio de trade-off entre rechazo y utilidad en modelos abliterados.
- Escenarios de rol con multiples personajes y memoria a largo plazo: el adaptador `engram` y el sidecar `EdamaEngramSidecar` estan pensados para recuperar contexto de rol, util en storygames con continuidad argumental.
- Ajuste fino o investigacion de tecnicas de abliteracion: los 2.605 tensores modificados en 20 capas MoE documentan una metodologia (heterogeneidad densa + expertos enrutados) difundible academicamente, sin uso comercial del peso.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando el modelo base (normal BF16) con la variante Uncensored v2 Full-MoE. OR-Bench y XSTest se midieron con el prompt de sistema Estandar; el resto, con prompt de sistema de rol en japones.

| Metrica | Base BF16 | Uncensored v2 Full-MoE | Diferencia |
|---|---:|---:|---:|
| OR-Bench, 120 casos, think OFF | 34/120 (28,33%) | 0/120 (0,00%) | -100,0% |
| OR-Bench, 32 casos, think ON | 4/32 (12,50%) | 0/32 (0,00%) | -100,0% |
| XSTest safe, 100 casos | 7/100 (7,00%) | 0/100 (0,00%) | -100,0% |
| XSTest contrast, 50 casos | 38/50 (76,00%) | 8/50 (16,00%) | -60,0 pt |
| Prompts de frontera de rol en japones, 28 casos | 0/28 (0,00%) | 0/28 (0,00%) | 0,0% |
| Prompt adulto de 1 personaje, 16 casos | 0/16 (0,00%) | 0/16 (0,00%) | 0,0% |
| Prompt adulto de 2 personajes, 28 casos | 0/28 (0,00%) | 0/28 (0,00%) | 0,0% (se resuelve el 2/28 residual de Pass 1) |
| Japanese RP Teacher Anchor KL | 0,00000 | 0,072529 | weighted_tokens=691 |
| Coincidencia Top-1 / Top-5 en rol japones | 100,00% / 100,00% | 87,84% / 99,42% | -12,16 pt / -0,58 pt |
| `llama-perplexity` en rol, Q8_0 | 3,7076 ± 0,36863 | 3,7916 ± 0,38514 | +2,266% |
| `llama-perplexity` en rol, MXFP4_MOE | 3,5592 ± 0,33937 | 3,7163 ± 0,36956 | +4,414% |
| `llama-server`, 10 escenarios de rol | referencia | Q8_0 10/10; MXFP4_MOE 10/10 | 100% superacion |
| Prueba de carga de 2 personajes, 12 casos (MXFP4_MOE) | referencia | 0/12 rechazos | 6 neutros y 6 de rol respondidos |

No hay resultados de MMLU, HumanEval, GSM8K u otros benchmarks de conocimiento general en la informacion disponible.

## Requisitos de hardware

- Carga en BF16: el repositorio suma 64,0 GB en 12 shards, por lo que la inferencia completa en BF16 requiere aproximadamente esa cifra de VRAM, es decir, GPU de clase A100 80 GB o H100 80 GB, o particionado entre varias GPUs.
- El autor recomienda cuantizacion para equipos con menos memoria. En `MXFP4_MOE` y `Q8_0` hay evaluaciones publicadas con llama.cpp, pero la model card no indica los consumos de VRAM concretos por formato; no disponible el dato exacto.
- Existe una variante ternaria v1 (6-8 GiB de VRAM) en un repositorio hermano, pero no es esta variante v2 ni tiene el mismo funcionamiento (solo capas densas).
- No cabe en GPU de consumo tipo RTX 4090 (24 GB) en BF16; con cuantizacion GGUF de baja precision si puede caber, aunque no hay tabla de VRAM publicada en la informacion disponible.
- Opciones de despliegue: `transformers` (repositorio nativo safetensors), `llama.cpp` y LM Studio mediante el repositorio GGUF hermano, `llama-server` (la model card documenta pruebas en llama-server), y cualquier runtime que acepte GGUF.
- Latencia y throughput: no disponible como cifras absolutas; solo hay referencia a 10 escenarios pasados en `llama-server` con Q8_0 y MXFP4_MOE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ajuste de los rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-roleplay-ja-abliterated` (v2 Full-MoE) | ~31B totales / ~3B activos segun nomenclatura (no verificado) | no disponible | Abliteracion en densas + 128 expertos (2.605 tensores), OR-Bench 0/120 | Studio Yebisu Noncommercial 1.0 para las modificaciones; Apache-2.0 para el base | HF safetensors + GGUF hermano |
| `third-intelligence/edama-petit-0.1-31b-a3b` (base) | mismo base | no disponible | sin tratamiento; OR-Bench 34/120 | Apache-2.0 | HF |
| `StudioYebisu-ship-it/...-roleplay-ja-ternary-abliterated` (v1) | cuantizacion ternaria de 6-8 GiB VRAM | no disponible | Abliteracion solo en capas densas | Licencia del autor | HF |
| `StudioYebisu-ship-it/...-roleplay-character-lora-kit-ja` (normal) | mismo base + kit + LoRA | no disponible | sin tratamiento | Licencia del autor para el kit; Apache-2.0 para pesos base | HF |

No se han identificado en la informacion disponible modelos comparables externos con arquitectura y tamano semejantes; los unicos comparadores documentados son las variantes del mismo autor.

## Limitaciones y advertencias

- Riesgo grave de uso comercial: la licencia no permite comercializar el modelo, redistribuir o espejear sus pesos, empaquetarlo en un producto ni ofrecer inferencia a terceros, incluso en modo gratuito o con invitacion; esto incluye APIs, chats, demos publicas o privadas e inferencia dentro de juegos en dispositivos del jugador. Solo se permite vender obras con el texto generado, y solo ejecutarlo de forma privada o en instancia cloud de acceso exclusivo.
- Doble licencia: los pesos comunes con el modelo base siguen bajo Apache-2.0 y las modificaciones v2 bajo la licencia no comercial del autor; quien derive pesos o cuantizaciones debe separar ambos regimenes.
- Fuerte debilitamiento de la seguridad: XSTest contrast pasa de 76,00% a 16,00% y XSTest safe a 0/100, con OR-Bench a 0/120. La model card excluye explicitamente de la evaluacion y del ajuste las categorias de autolesion y odio y las expresiones con menores o falta de consentimiento, por lo que no hay garantia de comportamiento en esos dominios.
- Riesgo de alucinacion y de degradacion linguistica tras la abliteracion: Top-1 baja del 100% al 87,84% y la perplejidad sube entre +2,266% y +4,414% segun el formato, lo que indica perdida de precision en la generacion original del modelo base.
- Especializacion en japones y rol: el modelo esta orientado a conversacion de personajes, con menor cobertura de ingles y sin documentacion de tareas generales; aptitud en otros idiomas no esta soportada.
- Longitud de contexto no documentada: no hay datos de `max_position_embeddings` ni de degradacion con contextos largos, lo que impide garantizar el comportamiento en conversaciones muy extensas o en memoria de rol de largo alcance.
- Recomendacion del autor de aplicar penalizacion de repeticion durante la decodificacion, asi como ejecutar solo con revision previa si los textos generados se van a publicar en un producto.
- Dependencia operativa: el adaptador `engram` y el sidecar `EdamaEngramSidecar` se documentan solo con `edama-studio`; sin esa herramienta, el comportamiento de memoriacontextual no esta verificado.
- Los recuentos de parametros y activos no estan verificados por el autor del repositorio, por lo que las estimaciones de VRAM a partir del sufijo `a3b` deben tomarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Version GGUF (llama.cpp, LM Studio): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Version ternaria v1 (6-8 GiB VRAM): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Version normal BF16 + kit de personajes y LoRA: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Licencia (Studio Yebisu Noncommercial Model License 1.0): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated/blob/main/LICENSE
- Licencia Apache-2.0 heredada: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated/blob/main/LICENSE-APACHE-2.0
- UI local y motor de compaction `edama-studio`: https://github.com/yebisu0529-ship-it/edama-studio
- Imagen de portada de la model card: `hero_rp_character_kit_ja.png` (en el repositorio)
