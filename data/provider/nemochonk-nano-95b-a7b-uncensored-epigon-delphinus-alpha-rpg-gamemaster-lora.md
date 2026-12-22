# Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA es un adaptador PEFT LoRA publicado por el usuario Provider sobre el modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un checkpoint convertido a formato Hugging Face que sigue la arquitectura Mistral5Nemochonk. El adaptador está orientado a rol (roleplay), escritura creativa y a actuar como Game Master de juegos de mesa (TTRPG), con soporte nativo de tool calling para Open Game Master y SillyTavern.

El adaptador tiene rango 16, alfa 32 y 24,05 millones de parámetros entrenables distribuidos en 184 capas de atención LM, atención lineal GDP y expertos compartidos; los 512 expertos enrutados en MXFP4 y la torre de visión permanecen congelados. La versión Alpha (v3.3) incorpora un ajuste DPO adicional sobre 212 pares auditados para fugas, con el objetivo de reducir frases repetitivas ("slop"), nombres y lugares genéricos, construcciones del tipo "not-X-but-Y" y bucles en las etiquetas think, manteniendo a la vez la capacidad de tool calling sin fugas de respuestas falsas en la prosa.

Es relevante porque muestra un caso de especialización muy estrecha sobre un modelo MoE grande (95B totales, 7B activos) mediante un LoRA pequeño de 0,1 GB, lo que permite aplicar el ajuste sin redistribuir los pesos completos y desplegarlo con llama.cpp en cuantización MXFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre modelo base MoE (arquitectura Mistral5Nemochonk) |
| Parámetros totales | 95B en el modelo base (según el nombre del modelo); adaptador LoRA: 24,05M entrenables |
| Parámetros activos | 7B en el modelo base (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 (GGUF companion); el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (PEFT LoRA); GGUF MXFP4 para el modelo base adaptado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de tipo Mixture of Experts con 95B parámetros totales y 7B activos, que combina capas de atención LM, capas de atención lineal GDP y expertos compartidos. El LoRA tiene rango 16 y alfa 32, con 24,05 millones de parámetros entrenables repartidos en 184 capas; los 512 expertos enrutados en MXFP4 y la torre de visión quedan congelados durante el ajuste, de modo que el adaptador solo modifica las proyecciones de atención y los expertos compartidos.

El entrenamiento parte de la versión v3 y se actualiza en la v3.3 con un conjunto de 212 pares DPO auditados para fugas (`dpo_pairs_alpha_v33.jsonl`), entrenados durante 1 época con beta=0,10, nll_w=0,20, anchor_w=0,50 y learning rate 6e-6. El margen máximo alcanzado es +5,521 y el margen estabilizado +1,255. Los datos de entrenamiento incluyen datasets públicos de rol y tool calling (PIPPA, conjuntos estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y datos estilo Toolmaxx) junto con datasets privados de rol, narrativa y alineamiento permisivo. El objetivo declarado del ajuste es reducir frases repetitivas, nombres y lugares genéricos, construcciones "not-X-but-Y" y bucles en las etiquetas think, manteniendo 5/5 en tool calling básico (GenerateImage tc=2) y 0 slop en pruebas de rol de 3x3 cartas, fantasía oscura de 10 turnos y ciencia ficción dura.

## Capacidades

- Generación de texto creativo y narrativo orientado a rol y escritura de historias.
- Actuación como Game Master de juegos de mesa (TTRPG, DnD) con mantenimiento de personaje en aventuras multi-turno largas.
- Tool calling y function calling nativo, con llamadas estructuradas para acciones de combate, tiradas de habilidad y generación de imágenes.
- Integración específica con Open Game Master y SillyTavern.
- Modo de razonamiento con etiquetas think, recomendado con `reasoning_effort: "low"` y `max_tokens >= 2048`.
- Reducción de rechazos (uncensored) y de frases repetitivas ("deslopped").
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- Capacidades de visión: la torre de visión existe en el modelo base pero queda congelada durante el ajuste; no se detalla su uso en el adaptador.

## Casos de uso

- Game Master automatizado en partidas de TTRPG: el modelo mantiene el personaje y la coherencia narrativa a lo largo de aventuras multi-turno y emite tool calls estructurados para resolver combates, tiradas de habilidad y generación de imágenes sin mezclar respuestas falsas de herramientas en la prosa.
- Integración en SillyTavern para rol conversacional: el adaptador está entrenado con trazas de SillyTavern y reduce frases repetitivas y nombres genéricos, lo que mejora la calidad de conversaciones largas con personajes.
- Escritura creativa y narrativa: generación de historias y diálogos con menor tendencia a clichés y construcciones repetitivas gracias al ajuste DPO de la v3.3.
- Agentes con tool calling en pipelines de juego: las llamadas estructuradas a funciones (combate, tiradas, imágenes) permiten conectar el modelo a un motor de reglas externo mediante function calling.
- Prototipado de asistentes de rol sin censura: para investigadores que estudian el comportamiento de modelos uncensored en dominios creativos y de ficción, con la advertencia de licencia y sesgos que se detallan más abajo.
- Despliegue local con llama.cpp: usando el GGUF MXFP4 companion en llama.cpp >= b13584 se obtienen aproximadamente 100-105 tokens por segundo, adecuado para pruebas interactivas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del ajuste DPO (margen máximo +5,521, margen estabilizado +1,255), 5/5 en tool calling básico (GenerateImage tc=2) y 0 slop en tres pruebas cualitativas (rol 3x3 cartas, fantasía oscura de 10 turnos y ciencia ficción dura), sin comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 95B parámetros totales con 7B activos, por lo que el requisito depende de la cuantización. Con MXFP4 el peso completo ronda decenas de GB, pero no se da cifra exacta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo base (95B) hace improbable que quepa en una GPU de consumo individual en la mayoría de configuraciones.
- Opciones de despliegue: llama.cpp >= b13584 con el GGUF MXFP4 companion; PEFT para aplicar el LoRA sobre el modelo base.
- Latencia y throughput estimados: 100-105 tokens por segundo con el GGUF MXFP4 en llama.cpp >= b13584 (dato reportado por el autor).

## Comparativa con modelos similares

No disponible. La model card menciona otros modelos de la misma serie Epigon Delphinus Constellation (Beta sobre Muse-Glimmer-1.5 30B, Gamma sobre Gemma-4 12B, Delta sobre Gemma-4 E4B, Epsilon sobre Gemma-4 E2B), pero no se aportan datos de rendimiento comparativo que permitan establecer una comparativa rigurosa.

## Limitaciones y advertencias

- Modelo uncensored: el ajuste reduce rechazos de forma deliberada, lo que aumenta el riesgo de generar contenido inapropiado o no alineado con políticas de uso en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el enfoque en ficción y rol no garantiza precisión en tareas de conocimiento.
- Longitud de contexto e idiomas soportados no disponibles, lo que impide garantizar comportamiento en contextos largos o en idiomas distintos del inglés.
- Licencia mistral-5-ecosystem-open-weight-license (license: other): es necesario revisar los términos concretos antes de cualquier uso comercial; no se detallan restricciones en la información disponible.
- El adaptador solo modifica 184 capas y deja congelados los 512 expertos enrutados y la torre de visión, por lo que las capacidades de visión del modelo base no se ven mejoradas por este LoRA.
- Dependencia de una versión concreta de llama.cpp (>= b13584) para el GGUF MXFP4 companion.
- Requiere mantener las etiquetas think activas con `reasoning_effort: "low"` y `max_tokens >= 2048`; desactivarlas o reducir max_tokens puede degradar el comportamiento.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- GGUF MXFP4 companion: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
