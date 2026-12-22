# Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster es un fine-tune de rol y escritura creativa del modelo base AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, publicado por el usuario Provider bajo la serie Epigon Delphinus (variante Gamma). El objetivo declarado es reducir rechazos y "slop" (clichés repetitivos y sermonización) manteniendo coherencia de personaje en partidas multi-turno, además de emitir llamadas a herramientas estructuradas para Open Game Master y SillyTavern.

El modelo conserva la arquitectura multimodal del Gemma-4 base (pipeline image-text-to-text, con torres de visión y audio sin modificar) y añade un entrenamiento en dos etapas: LoRA SFT con supervisión de parada en la etiqueta tool_response de Gemma-4, seguido de DPO de "de-slop". El repositorio ocupa 24,0 GB en safetensors y se distribuye con licencia Apache-2.0.

Es relevante porque cubre un nicho concreto (Game Master de TTRPG y rol conversacional) con tool calling nativo y sin censura, algo poco habitual en modelos de 12B con visión. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay resultados de benchmarks estándar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Gemma-4 (image-text-to-text, con torres de visión y audio) |
| Parametros totales | 12B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo separado); LoRA (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16, un derivado "abliterated" de Gemma-4 12B. La model card indica que las torres de visión y audio del modelo base no se han modificado, por lo que las capacidades multimodales se heredan del Gemma-4 original. El pipeline declarado es image-text-to-text y la librería transformers con arquitectura gemma4_unified.

El entrenamiento (versión v3.3) consta de dos etapas. La primera es un LoRA SFT quirúrgico con r=16, alfa=32 y 95 pasos, con supervisión de parada en la etiqueta tool_response de Gemma-4 (50 ejemplos) y enmascarado de payload (51 ejemplos). La segunda etapa es DPO: primero una ronda De-Slop v3.1 con 106 pares durante 2 épocas (margen +6,544) y después un DPO de pulido unificado v3.3 con 188 pares auditados contra fugas, 1 época, beta=0,11, nll_w=0,22, lr=1,0e-5 y margen final +6,724. Los datos incluyen datasets públicos de rol y tool calling (PIPPA, Stheno/Kalo, trazas de SillyTavern y Open Game Master, Toolmaxx) más datasets privados de rol, relato y "permissive superalignment". La model card cita decodificación a 85–90 tk/s con razonamiento desactivado.

## Capacidades

- Generación de texto conversacional orientada a rol y escritura creativa, con menor tasa de rechazos que el modelo base.
- Tool calling y function calling nativo, con llamadas estructuradas para acciones de combate, tiradas de habilidad y generación de imágenes.
- Capacidad multimodal: entrada de imagen y audio (torres heredadas del Gemma-4 base).
- Razonamiento multi-turno y mantenimiento de personaje en partidas largas (hasta 10 turnos según los benchmarks internos).
- Modo de razonamiento configurable (la model card reporta resultados con `--reasoning off`); las etiquetas think no se detallan.
- Multilingüe: no disponible (no se especifican idiomas).
- Reducción de "slop" y de respuestas moralizantes, orientado a personajes sin censura.

## Casos de uso

- Game Master de TTRPG (D&D y similares): el modelo emite llamadas a herramientas para tiradas de habilidad, acciones de combate y generación de imágenes, integrándose con Open Game Master sin mezclar respuestas falsas de herramienta en la prosa.
- Rol multi-turno en SillyTavern: mantiene coherencia de personaje en sesiones largas con contexto de aventura, reduciendo clichés repetidos (la model card reporta 0 aciertos de slop en pruebas 3×3 de tarjetas).
- Escritura creativa y narrativa interactiva: generación de escenas en fantasía oscura o ciencia ficción con menor tendencia a la sermonización, adecuada para autores que necesitan borradores rápidos.
- Asistente de mesa virtual con visión: al conservar la torre de visión, puede interpretar mapas, fichas de personaje o imágenes de escena enviadas por el jugador.
- Generación de imágenes dentro de la partida: las llamadas a herramientas pueden disparar generación de ilustraciones de escenas o personajes en el flujo de juego.
- Prototipado de agentes conversacionales sin censura: útil para investigar comportamiento de tool calling en entornos donde se requiere baja tasa de rechazo, aunque con las advertencias de la sección de limitaciones.

## Benchmarks y rendimiento

La model card publica métricas internas propias (no benchmarks estándar como MMLU o HumanEval) comparando con el baseline AEON-7:

| Metrica | AEON-7 Baseline | Gamma v3.1 | Gamma v3.3 |
|---|---|---|---|
| Media de palabras por tarjeta (9 tarjetas) | 225,8 | 174,2 | 171,8 |
| Aciertos de slop en 9 tarjetas | 4 (4,00/10kW) | 2 (2,00/10kW) | 1 (solo "copper", 8/9 limpias) |
| Tool calling y contención | — | 5/5 | 5/5 (content_len=0) |
| RP multi-turno 3×3 | — | 0 aciertos | 0 aciertos |
| RP fantasía oscura 10 turnos | — | 84,7 w/t, 1 acierto | 91,1 w/t, 1 acierto |
| Ciencia ficción dura | 5 aciertos | 1 acierto ("ozone") | 1 acierto ("hum") |
| GM Cyberpunk 7 turnos | — | — | 2.717 palabras, 0 nombres slop, 4 aciertos (5/7 limpias) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo pesa 24,0 GB en safetensors (BF16), lo que sugiere aproximadamente 24 GB de VRAM para cargar los pesos en BF16, más overhead de contexto y KV cache.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, ajustado en BF16).
- Consumer GPU: posible en RTX 4090 en BF16 con contexto moderado; para GPUs de 16 GB o menos sería necesario usar la versión GGUF cuantizada (repo separado).
- Opciones de despliegue: transformers (librería declarada); GGUF disponible para llama.cpp/Ollama; endpoints compatibles según los tags. No se mencionan vLLM ni TGI explícitamente.
- Latencia y throughput: la model card reporta 85–90 tk/s con `--reasoning off`, sin especificar el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gamma (este modelo) | 12B | No disponible | Rol, escritura, tool calling, multimodal | Apache-2.0 | HF, 0 descargas |
| Delta (Gemma-4-E4B) | 4B (E4B) | No disponible | Mismo enfoque, menor tamaño | Apache-2.0 | HF (serie Epigon) |
| Epsilon (Gemma-4-E2B) | 2B (E2B) | No disponible | Mismo enfoque, menor tamaño | Apache-2.0 | HF (serie Epigon) |
| Beta (Muse-Glimmer-1.5 30B) | 30B | No disponible | Mismo enfoque, mayor tamaño | No disponible | HF (serie Epigon) |
| Alpha (NemoChonk-Nano 95B-A7B) | 95B (A7B MoE) | No disponible | Mismo enfoque, MoE grande | No disponible | HF, solo GGUF MXFP4 |

No se dispone de comparativas con modelos de rol de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": el fine-tune reduce deliberadamente los rechazos, por lo que puede producir contenido sensible o inapropiado; requiere filtrado y políticas de uso en producción.
- Riesgo de alucinación: no hay benchmarks estándar que midan factualidad; el entrenamiento en rol y narrativa puede favorecer la invención de detalles.
- Sesgos conocidos: no disponibles; el modelo base es un derivado "abliterated" de Gemma-4, con los sesgos heredados sin evaluar.
- Idiomas soportados: no disponibles; no hay evidencia de rendimiento multilingüe más allá de lo heredado del base.
- Longitud de contexto: no disponible; el rendimiento en contextos largos no está verificado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados pueden tener condiciones adicionales (los datasets de la serie se publican como CC-BY-ND-4.0).
- Madurez: 0 descargas y 0 likes en el momento de la consulta; el autor es un perfil de la comunidad, no un laboratorio establecido.
- Las métricas de la model card son internas y autoinformadas, sin verificación independiente.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Hugging Face (GGUF): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Hugging Face (LoRA): https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/AEON-7/Gemma-4-12B-it-AEON-Abliterated-K4-BF16
- Open Game Master: https://opengamemaster.com — https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app — https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Serie Epigon Delphinus (Alpha): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Serie Epigon Delphinus (Beta): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Serie Epigon Delphinus (Delta): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Serie Epigon Delphinus (Epsilon): https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
