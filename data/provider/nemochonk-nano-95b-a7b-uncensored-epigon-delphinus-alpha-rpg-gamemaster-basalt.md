# Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt es un ajuste fino (finetune) del modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, empaquetado en formato `.basalt` por el autor Provider. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de tipo Mistral 5 Nano, con 95B de parámetros totales y 7B activos por token, orientado a rol (roleplay), escritura creativa y funciones de Game Master para juegos de rol de mesa (TTRPG), con soporte nativo de tool calling y visión.

El modelo está diseñado para mantener el personaje a lo largo de aventuras multi-turno largas, reducir clichés repetitivos y sermones moralistas (etiquetado como "deslopped"), y emitir llamadas a herramientas estructuradas limpias (acciones de combate, tiradas de habilidad, generación de imágenes) sin filtrar respuestas falsas de herramientas en la prosa. Está pensado para integrarse con Open Game Master y SillyTavern.

Su relevancia radica en que es un empaquetado `.basalt` autocontenido (55,15 GiB) que preserva la pila nativa completa de Mistral 5 Nano: expertos MoE enrutados en MXFP4 bit-exact, sección densa en MXFP8, borrador especulativo MTP, torre de visión Pixtral en BF16 y tokenizador Tekken v15. Está optimizado para GPUs NVIDIA Blackwell (`sm_120`/`sm_121`) y la herramienta Basalt v0.9.0+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo Mistral 5 Nano, con torre de vision Pixtral y borrador especulativo MTP |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, tipo 39), MXFP8 (sección densa, tipo 46), BF16 (torre de visión) |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | Basalt (`.basalt`, empaquetado `v2` autocontenido de 55,15 GiB / 59.214.119.960 bytes); GGUF disponible en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de tipo Mistral 5 Nano con 512 expertos enrutados por capa, todos repackeados en `ggml` MXFP4 bit-exact (tipo 39) sin dequantización ni recuantización. La sección densa, expertos compartidos, GDP y cabeza de salida se almacenan en MXFP8 (tipo 46) con escalas de bloque-32 recomputadas limpiamente en las capas modificadas por LoRA. Incluye un borrador especulativo MTP (multi-token prediction) con 2.081 tensores nativos intactos para decodificación especulativa (`--spec 4`), una torre de visión Pixtral con 274 tensores nativos en BF16 (`--vision dynamic`) y el tokenizador nativo Tekken v15 embebido.

El ajuste fino se realizó sobre el modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored mediante LoRA y DPO (según las etiquetas de la model card), con el objetivo de reducir rechazos y "slop" del LLM. Los datasets asociados son "Epigon-Permissive-Superalignment-Dataset" y "Provider-Universe-Book-Dataset", ambos con licencia CC-BY-ND-4.0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni los detalles exactos de la fase de RLHF/DPO.

## Capacidades

- Generación de texto creativo y narrativo para rol y escritura de historias.
- Razonamiento multi-turno con mantenimiento de personaje en aventuras largas.
- Tool calling y function calling nativo (acciones de combate, tiradas de habilidad, generación de imágenes).
- Soporte de agentes y razonamiento multi-paso para Game Master de TTRPG.
- Capacidades de visión mediante torre Pixtral (modo `--vision dynamic`).
- Modo de razonamiento con etiquetas think (observado en la salida de ejemplo `[THINK]...[/THINK]`).
- Decodificación especulativa mediante MTP para acelerar la generación.
- Salida estructurada en JSON limpio para llamadas a herramientas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Game Master automatizado en partidas de TTRPG: el modelo mantiene el rol de narrador y árbitro a lo largo de sesiones multi-turno, emitiendo llamadas a herramientas estructuradas (por ejemplo `pc_attack` con JSON exacto) para resolver acciones de combate y tiradas de habilidad sin filtrar respuestas falsas en la prosa.
- Integración con SillyTavern para roleplay: el ajuste DPO y la reducción de "slop" permiten conversaciones con personajes coherentes y sin sermones moralistas, adecuado para sesiones largas de rol.
- Generación de contenido creativo y escritura de historias: el modelo produce prosa narrativa con menor repetición de clichés, útil para autores que necesitan borradores de ficción interactiva.
- Agentes conversacionales con tool calling: la salida JSON limpia y el soporte nativo de function calling permiten integrarlo en pipelines que requieren invocar herramientas externas (por ejemplo generación de imágenes) sin contaminar el texto.
- Asistente de mesa con visión: la torre Pixtral permite interpretar mapas, fichas de personaje o imágenes de referencia durante una partida.
- Despliegue en estaciones de trabajo Blackwell: el empaquetado `.basalt` con decodificación especulativa MTP alcanza 322-333 tk/s en una RTX PRO 6000 Blackwell, adecuado para aplicaciones interactivas de baja latencia.
- Evaluación de modelos sin censura para investigación: el ajuste "uncensored" permite estudiar comportamientos de modelos sin rechazos en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pruebas de humo (smoke tests) de rendimiento en una RTX PRO 6000 Blackwell Workstation Edition (96 GB VRAM, driver 617.42, cuBLAS 13.8.0):

| Prueba | Resultado |
|---|---|
| `convert.py --verify` (`verify_mistral5.py`) | OK (125 s), 8/8 secciones sha256 ok, 49.627.004.928 bytes de expertos + 1.048 tensores gguf bit-exact |
| Colocación | 100,0% VRAM (512/512 expertos/capa + 4,28 GiB denso + cabeza MTP) |
| The Butler RP (`--spec 4 --greedy`) | 322 tk/s (256 tokens en 794 ms, 150/315 borradores MTP aceptados = 2,43 tok/ventana) |
| OGM `pc_attack` tool call (`--spec 4 --greedy`) | 333 tk/s (160 tokens en 480 ms, 96/195 borradores MTP aceptados = 2,48 tok/ventana) |

## Requisitos de hardware

- VRAM estimada: el empaquetado `.basalt` ocupa 55,15 GiB (59.214.119.960 bytes), por lo que requiere al menos ~56 GB de VRAM para colocación completa; la prueba de referencia usó una RTX PRO 6000 Blackwell con 96 GB y logró 100,0% en VRAM.
- GPU recomendadas: NVIDIA Blackwell (`sm_120`/`sm_121`), verificada en RTX PRO 6000 Blackwell Workstation Edition (96 GB VRAM).
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; por tamaño (55,15 GiB) no cabe en GPUs de consumo de 24 GB sin cuantización adicional o descarga a RAM.
- Opciones de despliegue: Basalt v0.9.0+ (verificado en v0.10.0) con soporte `--spec 4` y `--vision dynamic`; existe un export GGUF (MXFP4) en el repositorio hermano.
- Latencia y throughput: 322 tk/s en RP y 333 tk/s en tool calling con decodificación especulativa `--spec 4 --greedy` sobre RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha (este) | 95B totales / 7B activos | no disponible | 322-333 tk/s en RTX PRO 6000 Blackwell (smoke test) | mistral-5-ecosystem-open-weight-license | Basalt (MXFP4+MTP+Vision), GGUF, LoRA |
| NemoChonk-Nano-95B-A7B-Uncensored (base) | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster | 30B | no disponible | no disponible | no disponible | BF16, GGUF, Basalt (NVFP4+DFlash2+Vision), LoRA |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | 12B | no disponible | no disponible | no disponible | BF16, GGUF, LoRA |

## Limitaciones y advertencias

- El modelo está ajustado como "uncensored" y con reducción de rechazos, por lo que puede generar contenido sensible o inapropiado sin filtros; requiere supervisión en producción.
- Riesgo de alucinación no cuantificado en la información disponible; en tareas de tool calling puede emitir argumentos incorrectos si no se valida la salida JSON.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; es necesario revisar el texto completo de la licencia antes de desplegar.
- El empaquetado `.basalt` está verificado únicamente en NVIDIA Blackwell (`sm_120`/`sm_121`) con Basalt v0.10.0; la compatibilidad con otras arquitecturas de GPU no está confirmada.
- El tamaño del repositorio (59,2 GB) y del pack (55,15 GiB) limita el despliegue a hardware de gama alta.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que dificulta evaluar su idoneidad para casos multilingües o contextos muy largos.
- Los datasets de entrenamiento tienen licencia CC-BY-ND-4.0, lo que puede afectar a la redistribución de derivados.
- Las pruebas de rendimiento son smoke tests con decodificación greedy y no constituyen una evaluación exhaustiva de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- Repositorio GGUF (MXFP4): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Repositorio LoRA: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Basalt (GitHub): https://github.com/jesdga95/basalt
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
