# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt es un paquete de cuantización en formato `.basalt` (`v2`) de un modelo de 30.000 millones de parámetros ajustado para juegos de rol de mesa, escritura creativa y narración interactiva, con vision y tool calling nativo. Lo publica el usuario Provider dentro de la serie Epigon Delphinus y deriva del modelo base `Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster` (relación de cuantización).

El objetivo del ajuste es reducir las negativas a peticiones y el "slop" típico de los LLM (clichés repetitivos y sermones moralizantes) manteniendo la coherencia de personaje en aventuras de múltiples turnos, y emitir llamadas a herramientas estructuradas (acciones de combate, tiradas de habilidad y generación de imágenes) sin filtrar respuestas falsas de herramienta dentro de la prosa. Está diseñado para integrarse en Open Game Master y SillyTavern.

Es relevante porque ofrece tres variantes de cuantización pensadas para GPUs NVIDIA Blackwell de consumo: una NVFP4 para 24 GB o más, y dos variantes STQ-Trellis (PAIR1) de 13,93 GiB y 12,46 GiB que caben en tarjetas de 16 GB y 12 GB con visión y DFlash 2 incluidos. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de 52 capas según el detalle de proyecciones cuantizadas; tipo transformer no confirmado) |
| Parámetros totales | 30B (según el nombre del modelo) |
| Parámetros activos | No disponible |
| Longitud de contexto | 128K texto / 64K visión en la variante STQ de 16 GB; no disponible en el resto |
| Tipos de cuantización | NVFP4_PLANES (4,0 bpw); STQ-Trellis PAIR1 3,50–3,75 bpw en atención / 3,00–3,25 bpw en MLP; STQ-Trellis PAIR1 3,00–3,25 bpw en atención / 2,50–2,75 bpw en MLP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (v2, librería Basalt); existen variantes BF16, GGUF y LoRA del modelo base |

## Arquitectura y entrenamiento

El paquete `Basalt` contiene tres archivos cuantizados del modelo base: `NVFP4` (17,98 GiB de archivo, 16,33 GiB de pesos en GPU, 18,07 GiB con DFlash 2), `STQ-3.00bpw-Attn3.50` (13,93 GiB de archivo, 12,26 GiB en GPU, 14,00 GiB con DFlash 2) y `STQ-2.50bpw-Attn3.00` (12,46 GiB de archivo, 10,80 GiB en GPU, 12,54 GiB con DFlash 2). Las dos variantes STQ cuantizan 260 proyecciones de texto densas (52 capas × `attn_qgkv`, `attn_output`, `ffn_gate`, `ffn_up`, `ffn_down`) directamente desde el BF16 de la versión `v3.3` del modelo base, usando calibración Hessian Block-LDLQ con 65.000 tokens, procesado incoherente Hadamard-128 y codificación de trellis PAIR1 Viterbi de cola mordida de 16 bits (esquema `pair1-w16-v1`, con verificación de paso del 100 % según la model card).

Todas las variantes incluyen intactos de las publicaciones originales el codificador de visión `ViT-G/14` y DFlash 2 (1,74 GiB, `--spec 16`), que actúa como módulo de decodificación especulativa. El modelo base incorpora DPO según las etiquetas de la ficha, pero no se detalla la composición del dataset de entrenamiento ni el número de tokens.

## Capacidades

- Generación de texto creativo y narración de rol de mesa (TTRPG, D&D) con coherencia de personaje en conversaciones multi-turno.
- Escritura de historias y ficción creativa con reducción declarada de clichés y de tono sermoneador.
- Comprensión de imágenes (pipeline `image-text-to-text`) mediante el codificador de visión ViT-G/14.
- Tool calling y function calling nativos orientados a acciones de combate, tiradas de habilidad y generación de imágenes.
- Emisión de llamadas a herramientas estructuradas sin inyectar respuestas falsas de herramienta en el texto narrativo.
- Modo sin censura ("uncensored") con menos negativas a peticiones.
- Compatibilidad con Open Game Master y SillyTavern.
- Etiquetas de razonamiento: no disponibles.

## Casos de uso

- Partidas de rol en línea con un director de juego automatizado: el modelo mantiene personajes y trama a lo largo de turnos largos y emite llamadas a herramientas para tiradas y acciones de combate, lo que encaja con la integración declarada en Open Game Master.
- Frontends de chat de personajes en SillyTavern: la cuantización STQ de 16 GB permite ejecutar el modelo en una sola GPU de consumo con 128K de contexto para sesiones extensas.
- Narrativa interactiva con generación de imágenes por turno: el tool calling de generación de imágenes y el codificador ViT-G/14 permiten alternar texto e ilustraciones en la misma sesión.
- Edición y escritura creativa de larga duración: el contexto largo y la reducción declarada de "slop" son adecuados para borradores de novelas o guiones por capítulos.
- Prototipado de agentes de juego con acciones estructuradas: el modelo puede servir como núcleo de un entorno de simulación que consume tool calls verificables.
- Investigación sobre alineación permisiva: el autor publica datasets asociados (Permissive Superalignment y Provider Universe Book) para evaluar el comportamiento con menos restricciones.
- Despliegue en estaciones de trabajo modestas: la variante STQ de 12,46 GiB permite inferencia en GPUs de 12 GB renunciando al DFlash 2 (`--spec 0`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (`sm_120` / `sm_121`) con Basalt v0.9.0+ para NVFP4 y v0.11.0+ para STQ.
- Variante NVFP4: 16,33 GiB de pesos en GPU, 18,07 GiB con DFlash 2; orientada a GPUs de 24 GB o más.
- Variante STQ 3,00/3,50: 12,26 GiB de pesos en GPU, 14,00 GiB con DFlash 2; recomendada para 16 GB de VRAM (128K texto / 64K visión).
- Variante STQ 2,50/3,00: 10,80 GiB de pesos en GPU, 12,54 GiB con DFlash 2; para 16 GB con contexto máximo y visión, o para 12 GB sin decodificación especulativa (`--spec 0`).
- El repositorio ocupa 47,6 GB, lo que refleja que contiene los tres paquetes.
- Opciones de despliegue: Basalt (librería nativa del formato); existen variantes BF16, GGUF y LoRA del modelo base para otros runtimes, pero no se detallan en esta ficha.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa DFlash 2 (`--spec 16`) se menciona como aceleración, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Epigon-Delphinus Beta Basalt (este) | 30B | 128K texto / 64K visión (STQ 16 GB) | Apache 2.0 | Basalt, 2.817 descargas |
| NemoChonk-Nano 95B-A7B Epigon-Delphinus Alpha (Basalt) | 95B totales / A7B activos | No disponible | No disponible | Basalt, GGUF, LoRA |
| Gemma-4 12B Epigon-Delphinus Gamma | 12B | No disponible | No disponible | BF16, GGUF, LoRA |
| Modelo base BF16 de este ajuste | 30B | No disponible | Apache 2.0 | BF16, GGUF, LoRA |

El resto de modelos comparables de la misma categoría (juegos de rol y escritura creativa sin censura a tamaño 30B) no está identificado en la información disponible.

## Limitaciones y advertencias

- Modelo "uncensored": es previsible que el filtrado de contenido sensible sea mínimo, lo que exige controles propios en aplicaciones de producción.
- Riesgo de alucinación no cuantificado: no hay benchmarks que permitan estimar precisión factual o de razonamiento.
- Idiomas soportados no especificados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés documentado.
- Las cuantizaciones STQ a 2,50–3,75 bpw reducen el contexto efectivo o exigir desactivar DFlash 2 en GPUs de 12 GB.
- Requiere GPUs Blackwell (`sm_120`/`sm_121`); no funciona en generaciones anteriores como Ampere o Ada salvo usando las variantes BF16 o GGUF del modelo base.
- Los datos de rendimiento y longitud de contexto del modelo base no se han verificado en esta ficha.
- Los datasets asociados se publican bajo CC-BY-ND-4.0, con restricción de obras derivadas.
- La compatibilidad del formato `.basalt` está limitada a la librería Basalt, con versiones mínimas distintas por variante.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
- Modelo base: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Variante GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Variante LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Open Game Master: https://opengamemaster.com — https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app — https://github.com/SillyTavern/SillyTavern
- Basalt: https://github.com/jesdga95/basalt
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
