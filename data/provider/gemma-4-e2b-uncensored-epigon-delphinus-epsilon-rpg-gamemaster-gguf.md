# Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF es la version cuantizada en formato GGUF de un ajuste fino del modelo Gemma-4 E2B orientado a rol, escritura creativa y direccion de partidas de rol de mesa (Game Master). Lo publica el usuario Provider dentro de la serie "Epigon Delphinus Constellation", una coleccion de modelos derivados de distintas bases (NemoChonk, Muse-Glimmer, Gemma-4) con el mismo objetivo: reducir rechazos y "slop" estilistico manteniendo el personaje y las llamadas a herramientas.

El modelo parte de `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic` y aplica un ajuste fino con DPO normalizado en longitud, que segun la model card eleva el soporte nativo de tool calling de 3/5 a 5/5 y reduce el "slop" en un 39%. Segun los metadatos del Hub, los pesos completos suman 4.628.569.635 parametros y el repositorio ocupa 19,7 GB, distribuyendo varias cuantizaciones GGUF calibradas con `llama-imatrix`.

Es relevante ahora porque ofrece una alternativa pequena (E2B, alrededor de 2 mil millones de parametros activos) que cabe en GPU de consumo de 4-6 GB VRAM, con soporte multimodal (vision y audio mediante `mmproj`), tool calling limpio y compatibilidad directa con SillyTavern y Open Game Master, dos entornos habituales para juegos de rol asistidos por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma-4 E2B, ajuste fino DPO) |
| Parametros totales | 4.628.569.635 (metadatos del Hub; no se especifica si es MoE con parametros activos inferiores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; la configuracion de ejemplo de `llama-server` usa `-c 65536` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (calibradas con llama-imatrix, 48 chunks, PPL final 31,6584 +- 1,21245) y mmproj BF16 |
| Idiomas soportados | no disponibles (heredados de la base Gemma-4, sin detalle en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyector multimodal `mmproj` en GGUF BF16) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del ajuste fino Epigon-Delphinus-Epsilon, que a su vez deriva de `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic` mediante un fine-tune con DPO normalizado en longitud ("direct length-normalized De-Slop DPO"). Segun la model card, este ajuste eleva las llamadas a herramientas nativas de 3/5 a 5/5 y reduce el "slop" en un 39%, manteniendo intactas las torres de vision y audio de la base.

Las cuantizaciones de baja precision (`Q6_K`, `Q4_K_M`, `IQ4_XS`, `Q3_K_M`) se calibraron con `llama-imatrix` sobre 48 chunks de texto ajeno a Epigon, con una perplejidad final de 31,6584 +- 1,21245. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases adicionales de RLHF. Se mencionan dos datasets asociados en la model card (`Epigon-Permissive-Superalignment-Dataset` y `Provider-Universe-Book-Dataset`), ambos con licencia CC-BY-ND-4.0, que forman parte del ecosistema de la serie.

## Capacidades

- Generacion de texto conversacional orientada a rol de mesa y escritura creativa, con un registro menos repetitivo y menos "slop" que la base.
- Llamadas a herramientas y funciones nativas: acciones de combate, tiradas de habilidad y generacion de imagenes, sin filtrar respuestas falsas de herramientas en la prosa.
- Soporte multimodal: vision y audio a traves del proyector `mmproj` BF16 incluido en el repositorio.
- Integracion directa con SillyTavern y Open Game Master.
- Modo de razonamiento opcional (etiquetas think): la model card recomienda `--reasoning off` para respuestas directas de rol o tool calling, o desactivarlo por peticion con `enable_thinking: false`.
- Agentes de varios pasos: pensado para mantener el personaje y la coherencia a lo largo de aventuras multi-turno.
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Direccion de partidas de rol (Game Master) en Open Game Master: el modelo emite llamadas a herramientas estructuradas para gestionar combate, tiradas de habilidad y generacion de imagenes dentro de una partida en curso, gracias a su tool calling afinado especificamente para ese flujo.
- Sesiones de rol de larga duracion en SillyTavern: la ventana configurable (la configuracion de ejemplo usa 65.536 tokens) y el ajuste contra "slop" permiten mantener coherencia y personaje en aventuras de multiples turnos.
- Asistente de escritura creativa: generacion de escenas, dialogos y continuaciones con un estilo menos formulaico y sin la tendencia a sermonear que la model card atribuye a la base.
- Modo "uncensored" para narrativa adulta o tematicas sensibles: el ajuste reduce los rechazos, lo que facilita guiones y narrativa sin bloqueos innecesarios en contextos creativos.
- Integracion multimodal local: con el `mmproj` BF16 el modelo puede procesar imagenes y audio en un mismo bucle conversacional, por ejemplo para describir mapas o fichas del jugador en una partida.
- Despliegue en GPU de consumo: con cuantizaciones de 3-4,6 GiB y un proyector de 0,92 GiB cabe en equipos con 4-6 GB de VRAM, lo que permite ejecutar partidas y agentes locales sin dependencia de la nube.
- Uso como base de experimentacion para evaluar tecnicas de reduccion de "slop" y DPO normalizado en modelos pequenos, ya que se publica junto a la familia completa y sus datasets.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa ("Benchmark Summary, vs. Baseline, 3-Pass Apples-to-Apples") evaluada en `Q8_0` a `temp=0.7-0.75, top_p=0.9, min_p=0.05, rep_pen=1.0` en modo sin razonamiento. En la informacion disponible solo aparecen las columnas de metrica y el valor de la linea base E2B; los valores concretos de Epigon-Delphinus-Epsilon no estan completos.

| Metrica | E2B Baseline | Epigon-Delphinus-Epsilon |
|---|---|---|
| Tool calling nativo | 3/5 | 5/5 (segun el texto de la model card) |
| Slop | referencia | -39% (segun la model card) |
| Perplejidad (calibracion imatrix) | no disponible | 31,6584 +- 1,21245 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada por cuantizacion:
  - Q8_0: 4,61 GiB, para 6-8 GB VRAM o mas, calidad casi sin perdida.
  - Q6_K: 3,57 GiB, recomendado para 6 GB VRAM con o sin `mmproj`.
  - Q4_K_M: 3,18 GiB, uso diario en 4-6 GB VRAM; cabe con `mmproj` en 6 GB.
  - IQ4_XS: 3,07 GiB, para 4 GB VRAM o contextos largos en 6 GB.
  - Q3_K_M: 2,97 GiB, la cuantizacion mas pequena publicada, para 4 GB VRAM o maximo margen de contexto.
  - `mmproj` BF16: 0,92 GiB adicionales si se quiere vision y audio.
- GPU recomendadas: `llama-server` con `-ngl 99`; la model card menciona explicitamente 4 GB, 6 GB y 16 GB de memoria unificada como escenarios de despliegue. No se indican modelos concretos (A100, H100, RTX 4090), aunque el tamano lo hace apto para cualquier GPU de consumo moderna con 6 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas con 4-6 GB VRAM en cuantizaciones Q3/Q4.
- Opciones de despliegue: `llama-server` / `llama.cpp` (instructivo en la model card), con soporte de `--flash-attn on`, `--jinja`, `--cache-type-k q8_0`, `--cache-type-v q8_0`. Compatible con endpoints conversacionales. No se documenta vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de ejemplo recomendada: `-ngl 99 -c 65536 -np 2 --kv-unified --cache-ram 0 --flash-attn on --jinja --reasoning off`, sampler `temp=0.7-0.75, top_p=0.9, min_p=0.05, rep_pen=1.0`.

## Comparativa con modelos similares

La propia serie Epigon Delphinus permite comparar con sus hermanos, todos derivados de distintas bases y con el mismo ajuste RPG/Game Master:

| Modelo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B Epsilon (este) | Gemma-4 E2B | ~4,63 B (total) | 65.536 en config de ejemplo | apache-2.0 | GGUF y LoRA publicados |
| Gemma-4-E4B Delta | Gemma-4 E4B | no disponible | no disponible | apache-2.0 | BF16, GGUF y LoRA |
| Gemma-4-12B Gamma | Gemma-4 12B | no disponible | no disponible | apache-2.0 | BF16, GGUF y LoRA |
| Muse-Glimmer-1.5-30B Beta | Muse-Glimmer-1.5 30B | no disponible | no disponible | apache-2.0 | BF16, GGUF, Basalt y LoRA |
| NemoChonk-Nano-95B-A7B Alpha | NemoChonk-Nano 95B-A7B | no disponible | no disponible | apache-2.0 | GGUF (MXFP4), Basalt y LoRA |

No se han facilitado comparativas con modelos de la misma categoria fuera de esta serie (por ejemplo otras variantes uncensored de Gemma-4 E2B) en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo "uncensored": deliberadamente reduce rechazos, por lo que los filtros de seguridad propios son minimos y la generacion puede producir contenido ofensivo o inapropiado. Requiere moderacion a nivel de aplicacion.
- Riesgo de alucinacion: cuantizaciones agresivas (Q3_K_M, IQ4_XS) pueden degradar la precision en tool calling y razonamiento; para produccion se recomienda como minimo Q4_K_M o Q6_K.
- Tool calling nativo: aunque la model card afirma 5/5, se trata de una evaluacion interna de tres pasadas sin comparativa con benchmarks publicos, por lo que la cifra no es auditable de forma independiente.
- Contexto: la longitud oficial de contexto no aparece en la model card; los 65.536 tokens son una configuracion de ejemplo de `llama-server`, no un limite declarado.
- Idiomas: no se documenta la cobertura linguistica; el render de etiquetas y plantillas de chat puede degradar la calidad en idiomas distintos del ingles.
- Licencia Apache 2.0, pero los datasets asociados (`Epigon-Permissive-Superalignment-Dataset` y `Provider-Universe-Book-Dataset`) tienen licencia CC-BY-ND-4.0, lo que impide su redistribucion modificada; conviene revisar el aviso legal antes de usar el modelo en productos que reutilicen esos datos.
- Modo razonamiento: si no se desactiva (`--reasoning off` o `enable_thinking: false`), el modelo puede consumir tokens en la etiqueta think afectando a la latencia y al formato del rol.
- Los parametros totales del Hub (4.628.569.635) no coinciden con los de un "E2B" nominal; la model card no explica si es un modelo combinado (MoE o variantes de torre) ni los parametros activos, por lo que las estimaciones de VRAM deben basarse en el tamano real del fichero GGUF.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Modelo base (BF16): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- LoRA: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Gemma-4 E4B Delta BF16: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Gemma-4 E4B Delta GGUF: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Gemma-4 E4B Delta LoRA: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Gemma-4-12B Gamma BF16: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Gemma-4-12B Gamma GGUF: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Gemma-4-12B Gamma LoRA: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Muse-Glimmer-1.5-30B Beta BF16: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Muse-Glimmer-1.5-30B Beta GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Muse-Glimmer-1.5-30B Beta Basalt: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
- Muse-Glimmer-1.5-30B Beta LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- NemoChonk-Nano-95B-A7B Alpha GGUF: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- NemoChonk-Nano-95B-A7B Alpha Basalt: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- NemoChonk-Nano-95B-A7B Alpha LoRA: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
