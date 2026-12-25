# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA es un adaptador LoRA PEFT desarrollado por Provider sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo de 30.000 millones de parámetros. El adaptador especializa al modelo base para roleplay sin censura, escritura creativa y funciones de Game Master de rol de mesa (TTRPG), con soporte nativo de tool calling orientado a Open Game Master y SillyTavern.

Forma parte de la constelación Epigon Delphinus, una serie de adaptadores con el mismo objetivo (reducir el estilo repetitivo o "slop" y las negativas del modelo) distribuida en varias tallas (Alpha, Beta, Gamma, Delta, Epsilon). La versión Beta se apoya en Muse-Glimmer-1.5 30B y se publica también como BF16, GGUF y Basalt (NVFP4+DFlash2+Vision); esta ficha corresponde únicamente al adaptador LoRA, de 0,4 GB.

El adaptador se entrenó con DPO con normalización de longitud para De-Slop (beta=0,10, nll_w=0,20, anchor_w=0,60, lr=8e-6, 188 pares auditados contra fugas, margen final +4,895). Su relevancia actual reside en que ofrece una alternativa especializada y de licencia Apache-2.0 para aplicaciones de narrativa interactiva y agentes de juego, manteniendo las capacidades de tool calling del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer; arquitectura exacta del modelo base no disponible |
| Parametros totales | 30B en el modelo base; tamano del adaptador no disponible (repo de 0,4 GB) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base tiene variantes BF16, GGUF y NVFP4 (Basalt) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored mediante PEFT (librería `peft`), por lo que la arquitectura subyacente es la del modelo base de 30B, cuyos detalles (tipo de atención, número de capas, contexto) no se detallan en la model card. El entrenamiento se realizó con DPO de normalización de longitud orientado a De-Slop, con hiperparámetros beta=0,10, nll_w=0,20, anchor_w=0,60 y lr=8e-6, sobre 188 pares auditados contra fugas ("leak-audited") y con un margen final de +4,895.

Los datos de entrenamiento incluyen datasets públicos de roleplay y tool calling (PIPPA, conjuntos de RP ricos al estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y datos de function calling al estilo Toolmaxx) junto con un conjunto privado de roleplay, historias y "ethics & permissive superalignment". También se publican datasets CC-BY-ND-4.0 asociados: Permissive Superalignment y Provider Universe Book. El ajuste busca eliminar clichés repetitivos y sermones, reducir las negativas y generar llamadas a herramientas limpias (acciones de combate, tiradas de habilidad, generación de imágenes) sin filtrar respuestas falsas de herramienta en la prosa.

## Capacidades

- Generación de narrativa y roleplay multi-turno con permanencia en personaje en aventuras largas.
- Escritura creativa y de historias con reducción de "slop" (clichés, repetición, tono predicador).
- Game Master de TTRPG/D&D: gestión de escenas, reglas y progresión de partida.
- Tool calling y function calling nativos (acciones de combate, skill checks, generación de imágenes) con llamadas estructuradas limpias.
- Integración con SillyTavern y Open Game Master.
- Modo de razonamiento configurable mediante `reasoning_effort: "low"` (según la model card).
- Comportamiento "uncensored" con menos negativas por defecto.
- Capacidades multilingües: no disponible.

## Casos de uso

- Partidas de rol asistidas por IA en Open Game Master: el adaptador emite llamadas estructuradas para tiradas de habilidad y acciones de combate sin mezclar respuestas falsas de herramienta en la narración, por lo que el motor del juego puede procesar el estado de la partida de forma fiable.
- Chat de rol en SillyTavern: permanencia en personaje en conversaciones multi-turno y menor tendencia a clichés y sermones, adecuado para sesiones largas de RP.
- Escritura creativa y generación de historias: redacción de escenas y diálogos con menor repetición y estilo más variado gracias al entrenamiento De-Slop.
- Simulación de mesa para diseño de módulos: el modelo actúa como GM para probar encuentros, PNJ y reglas antes de publicar un módulo.
- Agentes de juego con generación de imágenes: el tool calling incluye acciones de generación de imágenes, útil en pipelines de narrativa visual interactiva.
- Prototipado de aplicaciones de narrativa interactiva: base de 30B con licencia Apache-2.0 para experimentar en entornos de desarrollo antes de escalar a producción.
- Evaluación de técnicas de reducción de sesgo de estilo (De-Slop DPO): el adaptador y sus pares auditados sirven como referencia para investigar control de estilo y rechazo en modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card sólo reporta métricas del entrenamiento DPO (188 pares auditados, margen final +4,895).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,4 GB en disco y añade poca VRAM sobre el modelo base. Para el base de 30B: ~60 GB en BF16, ~30 GB en cuantización de 8 bits, ~18-20 GB en Q4 y ~12-14 GB en Q3 (estimaciones estándar para 30B; no aportadas por el autor).
- GPU recomendadas: A100 80GB, H100 80GB o 2x RTX 4090 24GB para BF16; una RTX 4090/3090 24GB es suficiente para cuantizaciones Q4/Q5.
- ¿Cabe en GPU de consumidor? Sí, con cuantización GGUF Q4/Q5 en GPUs de 24 GB; en Q3 podría entrar en 16 GB (estimación, no confirmada).
- Despliegue: llama.cpp/Ollama con la versión GGUF del conjunto Beta; vLLM o TGI para BF16 con soporte de adaptadores LoRA; PEFT/Hugging Face Transformers para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Beta LoRA) | 30B (base) | no disponible | RP/GM + tool calling | Apache-2.0 | LoRA 0,4 GB; BF16/GGUF/Basalt en el ecosistema Beta |
| Epigon-Delphinus-Alpha (LoRA) | 95B-A7B (MoE, base NemoChonk-Nano) | no disponible | RP/GM + tool calling | no disponible en la informacion | GGUF MXFP4 y Basalt MXFP4+MTP+Vision |
| Epigon-Delphinus-Gamma (LoRA) | 12B (base Gemma-4) | no disponible | RP/GM + tool calling | no disponible en la informacion | BF16, GGUF y LoRA |
| Epigon-Delphinus-Delta/Epsilon (LoRA) | E4B / E2B (base Gemma-4) | no disponible | RP/GM + tool calling | no disponible en la informacion | BF16, GGUF y LoRA |

No se dispone de datos de rendimiento comparado entre las variantes ni de benchmarks frente a otros modelos de roleplay.

## Limitaciones y advertencias

- Es un adaptador LoRA: no funciona de forma autónoma, requiere cargar el base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored.
- El ajuste "uncensored" reduce las negativas y puede producir contenido sensible o inapropiado; se recomienda filtrado y supervisión en despliegues públicos.
- La reducción de censura y de estilo no elimina el riesgo de alucinación, especialmente en reglas de juego y hechos externos.
- No hay datos sobre idiomas soportados ni longitud de contexto; el rendimiento multilingüe y en contextos largos no está verificado.
- Los datasets asociados se publican con licencia CC-BY-ND-4.0, que prohíbe obras derivadas; revisar su uso si se reentrena o redistribuye.
- Es una versión "Beta" de la constelación; puede haber cambios o inestabilidad frente a versiones futuras.
- Parámetros de inferencia recomendados por el autor: `reasoning_effort: "low"`, temperatura 0,72-0,75, top_p 0,9, min_p 0,05, rep_pen 1,0 y max_tokens >= 768; desviarse puede degradar la calidad.
- No se han publicado benchmarks que avalen las mejoras de calidad frente al modelo base.

## Enlaces

- Adaptador LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Versión BF16: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Versión GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Versión Basalt (NVFP4+DFlash2+Vision): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- GitHub Open Game Master: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- GitHub SillyTavern: https://github.com/SillyTavern/SillyTavern
