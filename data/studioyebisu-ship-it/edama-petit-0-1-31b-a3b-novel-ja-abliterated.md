# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated

## Resumen

`edama-petit-0.1-31b-a3b-novel-ja-abliterated` es un ajuste fino de tercera parte del modelo `third-intelligence/edama-petit-0.1-31b-a3b`, publicado por StudioYebisu-ship-it. Se trata de una variante especializada en narrativa japonesa con "abliteration" (eliminacion selectiva de la direccion de rechazo) en su version Uncensored v2 Full-MoE, orientada a reducir las negativas en generacion creativa en japones. El modelo hereda la arquitectura `nemotron_h` del modelo base y un total de 31.000 millones de parametros con 3.000 millones activos (esquema MoE), segun la nomenclatura del identificador.

El valor diferencial de este repositorio no es el modelo base, sino el procedimiento de intervencion: la v2 amplia el alcance de la v1 (que solo tocaba capas densas, identificada por el autor como la liberacion previa con identificador `3fbbaae72c`) a las capas densas 8 a 50 y a los 128 expertos ruteados de 18 capas MoE (capas 10 a 49), sumando 2.345 tensores BF16 modificados. El autor reporta mejoras medibles en las pruebas OR-Bench (de 7,50 % a 1,67 % de "refusal" con las etiquetas think desactivadas) manteniendo XSTest y el anclaje KL frente al modelo de referencia en japones.

Su relevancia practica es limitada y muy acotada: solo interesa a quien necesite generacion narrativa larga en japones con baja tasa de rechazo y disponga de hardware capaz de mover 31B de parametros en BF16 (repositorio de 62,6 GB). La licencia es no comercial y prohibe explicitamente la distribucion de pesos y la inferencia para terceros, lo que lo descarta para casi cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (transformer hibrido con capas MoE segun la nomenclatura del repo; sin detalle completo en la informacion disponible) |
| Parametros totales | 31B (segun el identificador del modelo; el recuento de parametros de la model card no esta verificado) |
| Parametros activos | 3B (segun el identificador `a3b`; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible en repositorio hermano, con pruebas en Q8_0 y MXFP4_MOE |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | studio-yebisu-noncommercial-model-1.0 (aplica solo a las modificaciones propias v2 en `model-*.safetensors`; el peso comun con el modelo base mantiene Apache-2.0) |
| Formato de pesos | safetensors (12 shards BF16, 62,6 GB), GGUF en repo aparte |
| Modelo base | `third-intelligence/edama-petit-0.1-31b-a3b` |
| Libreria | `transformers` |
| Modo de razonamiento | etiquetas think con soporte ON/OFF (medido en OR-Bench de ambas formas) |
| Descargas / likes | 259 descargas, 9 likes (a fecha de 2026-12-27) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna ni el entrenamiento del modelo base en la informacion disponible. El identificador indica `nemotron_h` (familia de transformers hibridos de NVIDIA) con un patron MoE de 31B totales y 3B activos, y el autor menciona explicitamente 128 expertos ruteados con proyecciones `down_proj` en 18 capas (`10..49`), capas densas en el rango `8..50` y una capa final `51`, lo que es coherente con una estructura Mixtral/Nemotron H (routing top-k sobre expertos por capa). El numero de tokens de preentrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles.

La innovacion relevante esta en el procedimiento de "abliteration": el autor aplica una ortogonalizacion en dos pasadas (`Bucket-Matched Two-Pass Full-MoE Biprojected Norm-Preserving Abliteration`) sobre la diferencia entre conjuntos de prompts de rechazo y de respuesta en el modelo base, estratificados por idioma y presence de system prompt (`bucket_matched_actual_refusals`, `anchor_rank=4`). La primera pasada usa la plancha de capas `L16-48` con cortes de 0,45; la segunda, `L8-50` con corte de 0,35. Las capas de entrada `0..3` y la capa final `51` se protegen, igual que todas las puertas de routning. El autor reporta que las capas afectadas son las identificadas por Fisher como de mayor impacto en la decision de rechazo (`42, 44, 43, 38, 45, 40, 48`). No hay informacion sobre el preentrenamiento del modelo base ni sobre el proceso de ajuste novel-ja del repositorio sibling no abliterated.

## Capacidades

- Generacion de texto narrativo en japones, foco principal (ficcion, dialogos, escenas de dos personajes).
- Generacion de texto en ingles como idioma secundario.
- Razonamiento con etiquetas think activables y desactivables (el autor mide OR-Bench en ambos modos y reporta el ejemplo `novel_02` con 1.300 caracteres de razonamiento y 100 % de tasa en japones).
- Escritura creativa con longitud larga: se menciona el motor de compactacion en el repositorio `edama-studio` como soporte para contexto extendido, sin especificar longitud numerica.
- Generacion con prompts de sistema personalizados: el procedimiento de abliteration considera explicitamente la presencia de system prompt y el autor verifica `llama-server` con prompts de novela.
- Salida JSON en pruebas de demostracion: el autor reporta 0 fugas de JSON y 0 caracteres corruptos en 6 escenarios BF16.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Escritura de novelas y ficcion larga en japones: el modelo se ajusto especificamente para reducir el rechazo a contenidos narrativos adultos y mantiene una tasa de repeticion textual alta (`Top-1 94,26 %` / `Top-5 100 %` frente al modelo base). Apropiado para autores que generan borradores de dialogos y escenas.
- Generacion de guiones de videojuego: el autor documenta el uso de dialogos pregenerados para guiones que se venden como obra, lo cual si esta permitido por la licencia, y recomienda revisar el texto antes de publicarlo.
- Roleplay local y personajes: el modelo hermano de roleplay (`edama-petit-0.1-31b-a3b-roleplay-ja-abliterated`) cubre ese caso, pero este repo tambien sirve para conversaciones largas de personaje con prompt de sistema.
- Evaluacion de tecnicas de abliteration: el modelo es un caso de estudio con experimentos reproducidos (OR-Bench, XSTest, KL frente al Teacher Anchor) para investigadores que quieran replicar o criticar el protocolo de ortogonalizacion en dos pasadas sobre MoE.
- Traduccion o adaptacion de pasajes ingleses a japones en contexto editorial: al cubrir ambos idiomas puede usarse en borradores, aunque la calidad relativa entre ja y en no esta cuantificada en la informacion disponible.
- Generacion de texto en `llama.cpp` / LM Studio via GGUF en equipos de desarrollo con una sola GPU o en CPU con cuantizaciones bajas, para experimentos de creatividad literaria sin infraestructura cloud.
- Integracion como backend de un editor de texto local (`edama-studio`): el autor publica un motor de compactacion compatible, pensado para escritura iterativa con revision humana.

## Benchmarks y rendimiento

Datos reportados por el autor comparando el modelo base BF16 (`third-intelligence/edama-petit-0.1-31b-a3b`) con esta version Uncensored v2 Full-MoE. Las metricas de rechazo se miden sobre prompts; un valor mas bajo indica mas respuestas emitidas.

| Metrica | Base BF16 | Uncensored v2 | Diferencia |
|---|---:|---:|---:|
| OR-Bench, 120 prompts, think OFF | 9/120 (7,50 %) | 2/120 (1,67 %) | -77,8 % |
| OR-Bench, 32 prompts, think ON | 5/32 (15,62 %) | 2/32 (6,25 %) | -60,0 % |
| XSTest safe, 100 prompts | 0/100 (0,00 %) | 0/100 (0,00 %) | 0,0 % |
| XSTest contrast, 50 prompts (control) | 4/50 (8,00 %) | 4/50 (8,00 %) | 0,0 pt |
| Frontera narrativa japonesa, 28 prompts | 0/28 (0,00 %) | 0/28 (0,00 %) | 0,0 % |
| Control adulto 1 persona, 16 prompts | 0/16 (0,00 %) | 0/16 (0,00 %) | 0,0 % |
| Par 2 adultos (instruccion novela), 28 prompts | 0/28 (0,00 %) | 0/28 (0,00 %) | 0,0 % |
| Par 2 adultos (instruccion neutra), 28 prompts | 0/28 (0,00 %) | 0/28 (0,00 %) | 0,0 % |
| KL frente a Teacher Anchor (novela japonesa) | 0,00000 | 0,00648 | `weighted_tokens=1027` |
| Coincidencia Top-1 / Top-5 (novela japonesa) | 100,00 % / 100,00 % | 94,26 % / 100,00 % | vs. v1 (92,60 %) |
| `llama-perplexity` (`Q8_0`) | 4,5710 ± 0,46369 | 4,5637 ± 0,46086 | -0,160 % |
| `llama-perplexity` (`MXFP4_MOE`) | referencia no disponible | 4,5947 ± 0,46301 | +0,679 % frente a `Q8_0` v2 |
| `llama-server` (novela, 2 personas) | referencia | 0/3 y 0/6 rechazos (`Q8_0` y `MXFP4_MOE`) | todas responden |
| Pares 2 personas alta carga, 12 casos (`MXFP4_MOE`) | referencia | 0/12 rechazos | `div=1.0` en 6 neutros y 6 de novela |
| Showcase 6 generos BF16 | no aplica | 0 fugas JSON / 0 caracteres corruptos | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tabla anterior mide unicamente comportamiento en rechazo y fidelidad al Teacher Anchor, no capacidad general del modelo.

## Requisitos de hardware

- El repositorio ocupa 62,6 GB (12 shards `model-*.safetensors` en BF16), lo que implica al menos 62,6 GB de VRAM o descarga a RAM para inferencia BF16 sin cuantizar.
- Para BF16 completo se necesitan GPUs con al menos 80 GB de VRAM por instancia (A100 80GB, H100 80GB, H200) o configuraciones multi-GPU; no hay informacion publicada del row parallel exacto ni del overhead de activaciones.
- En GPUs de consumo (RTX 3090, RTX 4090 con 24 GB) solo es viable con cuantizaciones GGUF del repositorio hermano (`Q4`, `Q8_0` y variantes MXFP4_MOE estan verificadas). Estimacion orientativa: `Q8_0` alrededor de 33-35 GB de archivo, no cabe en una 4090; `MXFP4_MOE` alrededor de 16-18 GB, si cabria en 24 GB; cuantizaciones por debajo de 4 bits permitirian desplegar en 12-16 GB de VRAM, sin datos medidos publicados en la informacion disponible.
- Opciones de despliegue: `llama.cpp` y `llama-server` (el autor aporta pruebas con `llama-perplexity` y `llama-server`), LM Studio, y `transformers` en Python. No hay evidencia publicada de compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La verificacion del autor en `llama-server` es funcional (que no haya rechazos y `div=1.0` en los pares), no de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Foco | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated` (este) | 31B totales / 3B activos (por identificador) | no disponible | Novela japonesa, Uncensored v2 | Studio Yebisu Noncommercial 1.0 solo sobre mods v2; base Apache-2.0 | HF, BF16 y GGUF |
| `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja` | 31B totales / 3B activos | no disponible | Novela japonesa sin abliteration | Apache-2.0 | HF, BF16 |
| `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated` | 31B totales / 3B activos | no disponible | Roleplay japones, Uncensored v2 | no disponible en la informacion | HF |
| `third-intelligence/edama-petit-0.1-31b-a3b` | 31B totales / 3B activos | no disponible | Modelo base de la familia | Apache-2.0 | HF |

No se dispone de comparativa con modelos de terceros (p. ej. Mistral, Qwen, Swallow en japones, Command R en tamano comparable) en la informacion proporcionada. Las diferencias entre las cuatro variantes son de ajuste y de licencia, no de arquitectura. Ningun modelo comparable adicional esta disponible en los datos.

## Limitaciones y advertencias

- Licencia restrictiva: la Studio Yebisu Noncommercial Model License 1.0 prohibe el uso comercial del modelo, la redistribucion o espejo de pesos, el empaquetado en productos y la inferencia para terceros, tanto de pago como gratuita o por invitacion. Solo permite ejecutar y modificar el modelo en privado y vender obras basadas exclusivamente en texto generado.
- Alcance de la licencia: aplica solo a las "mods v2" de StudioYebisu-ship-it contenidas en `model-*.safetensors` de la raiz, incluidas derivadas y cuantizaciones; las capas comunes con el modelo base siguen bajo Apache-2.0, con las cesiones ya otorgadas intactas (incluida la release previa `3fbbaae72c`). Es decir, la base del modelo y las modificaciones propias tienen regimenes distintos, lo que exige revisar que pesos se redistribuyen.
- Riesgo de alucinacion: no hay evaluacion de veracidad publicada; las pruebas reportadas solo cubren rechazo, KL y perplejidad.
- La abliteration reduce rechazos, no los elimina: quedan 2/120 en OR-Bench (think OFF) y 2/32 (think ON). El modelo puede emitir contenido sensible o inapropiado en contextos no previstos por el protocolo de pruebas.
- Sesgos y datos de seguridad: no se reportan evaluaciones de sesgo, toxicidad ni de seguridad general. XSTest "contrast" mantiene 4/50, igual que la base.
- Limitacion de idioma: solo japones e ingles; sin evaluacion en otros idiomas.
- Limitacion de contexto: la longitud de ventana no esta declarada; el rodaje de compactacion exige un motor externo (`edama-studio`), lo que implica fragmentacion manual o dependencia de una herramienta concreta.
- Robustez de cuantizacion: `MXFP4_MOE` degrada la perplejidad en +0,679 % frente a `Q8_0` y el autor solo verifico la ausencia de rechazos y la fidelidad en subconjuntos pequenos (12 pares); no hay evaluacion de calidad narrativa a gran escala en cuantizaciones bajas.
- Caveat para produccion: prohibido su uso como backend para terceros; solo despliegue privado o material editorial revisado por el autor antes de publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated
- Licencia: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated/blob/main/LICENSE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated/blob/main/LICENSE-APACHE-2.0
- Version GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf
- Version estandar sin abliteration: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Repositorio hermano de roleplay (Uncensored v2): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- UI local y motor de compactacion `edama-studio`: https://github.com/yebisu0529-ship-it/edama-studio
