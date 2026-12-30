# Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt es un ajuste fino (finetune) orientado a rol, escritura creativa y dirección de partidas de rol de mesa (game master), publicado por el autor Provider sobre el modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored. Se presenta como parte de la familia "Epigon Delphinus Constellation", una serie de variantes de la misma receta aplicada a distintos modelos base.

El modelo es de tipo MoE (mixture of experts) con 95B de parámetros totales y unos 7B activos por token (según la nomenclatura A7B), con capacidades de visión nativa (torre Pixtral), predicción multi-token (MTP) como drafter especulativo y soporte de tool calling nativo orientado a Open Game Master y SillyTavern. Su relevancia actual radica en que el paquete `.basalt` distribuido conserva intacta la pila nativa original (expertos enmarañados en MXFP4, secciones densas en MXFP8, torre de visión en BF16 y tokenizer Tekken v15), permitiendo ejecución local con decodificación especulativa en GPUs NVIDIA Blackwell.

El paquete ocupa 59,2 GB (55,15 GiB) y está verificado bit a bit frente al modelo base mediante comprobaciones sha256, lo que lo convierte en una opción para despliegues locales de alto rendimiento en RTX PRO 6000 / Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre stack Mistral 5 Nano, con torre de vision Pixtral y modulo MTP (multi-token prediction) |
| Parametros totales | 95B (según nomenclatura del nombre del modelo) |
| Parametros activos | ~7B (según nomenclatura A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (capas densas/shared-expert/output head), BF16 (torre de vision); GGUF MXFP4 disponible en variante separada |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other") |
| Formato de pesos | Basalt v2 (.basalt, 55,15 GiB); GGUF MXFP4 en repo separado; LoRA en repo separado |

## Arquitectura y entrenamiento

El modelo parte de NemoChonk-Nano-95B-A7B-Uncensored, un MoE de Mistral 5 Nano con 512 expertos enrutados por capa, al que se ha aplicado un ajuste fino específico para rol, escritura creativa y "Game Master" de juegos de mesa. El paquete `.basalt` conserva 512/512 expertos por capa repackados de forma bit-exacta en GGML MXFP4 (tipo 39), 1.048 tensores GGUF en MXFP8 (tipo 46) con escalas de bloque-32 recomputadas en las capas modificadas por LoRA, 274 tensores BF16 de la torre de visión Pixtral y 2.081 tensores nativos del drafter MTP.

El ajuste incluye DPO (según las etiquetas del autor), trabajo de "deslopping" para reducir clichés y prosa repetitiva, y reducción de rechazos (uncensored). Los datos de entrenamiento, número de tokens y composición no están detallados en la información disponible. El paquete incrusta el tokenizador nativo Tekken v15 y, según el autor, mantiene el drafter MTP intacto para decoding especulativo (`--spec 4`), alcanzando 2,43–2,48 tokens por ventana de borrador en pruebas en vivo.

## Capacidades

- Generación de texto narrativo y de rol multi-turno, con instrucciones de personaje y mantenimiento de personaje a lo largo de aventuras largas.
- Escritura creativa y guionización de partidas de rol de mesa (TTRPG, D&D).
- Tool calling / function calling nativo con salida JSON estructurada, orientado a acciones de combate, tiradas de habilidad y generación de imágenes (integrado con Open Game Master).
- Soporte de visión (torre Pixtral en BF16), con modo `--vision dynamic`.
- Decodificación especulativa mediante drafter MTP (`--spec 4`), con tasas de aceptación reportadas de 150/315 y 96/195 borradores por sesión.
- Modo de razonamiento con etiquetas think (visibles en el ejemplo de salida del autor: `[THINK]...[/THINK]`).
- Compatibilidad con SillyTavern y Open Game Master.
- Reducción de rechazos ("uncensored") y de "slop" (clichés, sermones).

## Casos de uso

- Motor de dirección de partidas de rol de mesa (TTRPG) integrado en Open Game Master: el modelo emite tool calls limpios (`pc_attack[ARGS]{...}`) sin filtrar respuestas falsas de herramientas en la prosa, lo que permite gestionar combate, tiradas y turnos.
- Personajes NPC persistentes en SillyTavern: mantiene personaje a lo largo de conversaciones multi-turno y evita prosa repetitiva gracias al ajuste deslopped y DPO.
- Generación de escenas narrativas e imágenes asociadas: la torre de visión y el tool calling permiten enlazar acciones del juego con prompts de generación de imágenes dentro del mismo flujo de tool calling.
- Chatbots de rol de personaje único con alto mantenimiento de personaje para plataformas de roleplay comunitario, beneficiándose de 322 tk/s en RTX PRO 6000 con `--spec 4`.
- Pipelines creativos de escritura narrativa: generación de capítulos, diálogos y descripciones con reducción de clichés; el DPO aplicado ayuda a evitar patrones narrativos gastados.
- Asistente de diseño de partidas y balanceo de encuentros: el modelo puede llamar herramientas para generar estadísticas de enemigos, dado que el tool calling nativo produce JSON estructurado sin marcado superfluo.
- Evaluación local en Blackwell: la combinación MTP+MXFP4 permite servir el modelo con baja latencia en GPUs de escritorio Blackwell (RTX PRO 6000), útil para prototipado de juegos narrativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor sí reporta métricas de ejecución en vivo:

| Prueba | Resultado |
|---|---|
| Verificación bit-exact (`convert.py --verify`) | OK en 125 s; 8/8 secciones sha256 ok; 49.627.004.928 bytes de expertos + 1.048 tensores GGUF bit-exactos |
| Colocación en VRAM | 100,0 % en RTX PRO 6000 Blackwell Workstation (96 GB, driver 617.42, cuBLAS 13.8.0) |
| Inferencia RP ("The Butler") con `--spec 4 --greedy` | 322 tk/s (256 tokens en 794 ms; 150/315 borradores aceptados = 2,43 tok/ventana) |
| Tool call OGM (`pc_attack`) con `--spec 4 --greedy` | 333 tk/s (160 tokens en 480 ms; 96/195 borradores aceptados = 2,48 tok/ventana) |

## Requisitos de hardware

- VRAM estimada: 55,15 GiB de paquete en disco; el autor reporta colocación al 100 % en VRAM en una RTX PRO 6000 Blackwell con 96 GB (512/512 expertos por capa + 4,28 GiB densos + cabeza drafter MTP). El tamaño exacto mínimo de VRAM no está indicado en la información disponible, pero por debajo de ~56-64 GB probablemente requiera offload o cuantización adicional.
- GPU recomendadas (según el autor): NVIDIA Blackwell (`sm_120`/`sm_121`); RTX PRO 6000 Blackwell Workstation Edition (96 GB). No hay datos para A100/H100/RTX 4090 en la información disponible.
- No cabe en GPU de consumo convencionales (RTX 4090 24 GB, ni similares): el paquete de ~55 GiB no se ajusta sin offload o una variante GGUF adicional.
- Opciones de despliegue: Basalt v0.9.0+ (verificado en v0.10.0) con `--spec 4` y `--vision dynamic`; export GGUF MXFP4 por separado (repo hermano) para llama.cpp/Ollama.
- Latencia y throughput reportados: 322–333 tk/s con decodificación especulativa en RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

El autor publica una constelación de modelos de la misma receta (Epigon Delphinus):

| Modelo | Base | Parametros | Contenido | Licencia |
|---|---|---|---|---|
| Alpha (este) | NemoChonk-Nano 95B-A7B | 95B / A7B | MXFP4+MTP+Vision (`.basalt`) | mistral-5-ecosystem-open-weight-license |
| Beta | Muse-Glimmer-1.5 30B | 30B | BF16 / GGUF / NVFP4+DFlash2+Vision / LoRA | no disponible |
| Gamma | Gemma-4 12B | 12B | BF16 / GGUF / LoRA | no disponible |
| Delta | Gemma-4 E4B | 4B | BF16 / GGUF / LoRA | no disponible |
| Epsilon | Gemma-4 E2B | 2B | BF16 / GGUF / LoRA | no disponible |

Comparación con alternativas externas de la misma categoría (95B MoE, rol y tool calling): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la reducción de rechazos implica menor alineación de seguridad; no se recomienda su uso directo en producción orientada a público sin filtros adicionales.
- Riesgo de alucinación inherente a modelos conversacionales; el tool calling puede verse afectado en casos límite (el ejemplo del autor confirma JSON limpio, pero no hay datos sistemáticos de tasa de fallo).
- Sesgos conocidos: no disponibles en la información proporcionada; existen sesgos derivados del dataset de rol y escritura creativa, sin documentar.
- Longitud de contexto: no disponible; el autor menciona "long multi-turn adventures" pero no cuantifica tokens.
- Idiomas soportados: no disponibles; el modelo base es Mistral 5 Nano, pero la ficha no lista idiomas verificados.
- Licencia `mistral-5-ecosystem-open-weight-license` con etiqueta "other": las condiciones exactas de uso comercial no están detalladas en la información disponible; hay que revisar el texto de la licencia.
- Dependencia de hardware Blackwell (`sm_120`/`sm_121`) para la variante `.basalt`; fuera de esa familia puede requerirse la variante GGUF o un reempaquetado.
- El paquete `.basalt` está diseñado para Basalt v0.9.0+/v0.10.0; versiones inferiores podrían no cargar correctamente los tensores MTP y de visión.
- Datasets asociados con licencia CC-BY-ND-4.0 (Permissive Superalignment y Provider Universe Book), lo que puede restringir obras derivadas de los datasets.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- Variante GGUF: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Variante LoRA: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Open Game Master: https://opengamemaster.com
- Repositorio Open Game Master: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- Repositorio SillyTavern: https://github.com/SillyTavern/SillyTavern
- Basalt: https://github.com/jesdga95/basalt
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
