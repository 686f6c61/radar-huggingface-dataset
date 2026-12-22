# Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF

## Resumen

Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF es una cuantización GGUF calibrada con imatrix de un fine-tune DPO del modelo Gemma-4-E4B-it en su variante "ultra uncensored heretic" de llmfan46. Lo publica el usuario Provider dentro de la serie "Epigon Delphinus Constellation", un conjunto de variantes orientadas a rol, escritura creativa y dirección de partidas de rol de mesa (TTRPG), con soporte nativo de tool calling para Open Game Master y SillyTavern.

El modelo está diseñado para mantenerse en personaje en aventuras multi-turno largas, reducir clichés repetitivos y sermoneras, y emitir llamadas a herramientas estructuradas limpias (acciones de combate, tiradas de habilidad, generación de imágenes) sin filtrar respuestas falsas de herramientas en la prosa. Se distribuye en varios niveles de cuantización (Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M) más un proyector multimodal opcional (mmproj) para visión y audio.

La relevancia actual radica en que combina un modelo base compacto (7.463.013.674 parámetros según los metadatos del Hub) con cuantizaciones que caben en GPUs de consumo de 6-8 GB de VRAM, manteniendo capacidades multimodales y de function calling, algo poco común en modelos afinados para rol sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención híbrida con KV sharing, según la model card) |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de llama-server usa `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (calibradas con imatrix en los niveles inferiores a Q8_0) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con mmproj BF16 opcional para multimodal) |

## Arquitectura y entrenamiento

El modelo parte de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, un Gemma-4 E4B-it ya modificado para reducir rechazos. Sobre esa base, Provider aplica un fine-tune DPO con normalización de longitud ("direct length-normalized De-Slop DPO"), orientado a reducir "slop" (clichés, muletillas y respuestas prefabricadas) y a mantener el tool calling nativo en 5/5. Según la model card, las torres de visión y audio quedan intactas, y el modelo conserva el modo de razonamiento del base (canal `thought`), que el autor recomienda desactivar con `--reasoning off` o `enable_thinking: false` para rol y tool calling.

Las cuantizaciones de menor precisión (Q6_K, Q4_K_M, IQ4_XS, Q3_K_M) están calibradas con `llama-imatrix` usando 48 chunks de texto de calibración ajeno a Epigon, con una perplejidad final reportada de 17.0046 ± 0.57236. La model card destaca que la atención híbrida y el KV sharing de Gemma-4 reducen el overhead de la caché KV incluso en contextos largos.

## Capacidades

- Generación de texto conversacional orientada a rol, escritura creativa y narrativa de partidas de rol.
- Tool calling y function calling nativos (reportados como 5/5 en la evaluación del autor), con llamadas estructuradas para acciones de combate, tiradas de habilidad y generación de imágenes.
- Soporte de agentes y razonamiento multi-paso mediante el modo de razonamiento del base (canal `thought`, desactivable por petición).
- Capacidades multimodales: visión y audio a través del proyector `mmproj` BF16 opcional.
- Modo "uncensored": reducción de rechazos y de respuestas moralizantes, según el autor.
- Compatibilidad con SillyTavern y Open Game Master mediante plantillas de chat y tarjetas de personaje en el rol `system`.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso

- Dirección de partidas de rol de mesa (TTRPG/D&D) automatizada: el modelo mantiene el personaje del Game Master a lo largo de turnos múltiples, emite llamadas a herramientas para tiradas de habilidad y acciones de combate, y evita filtrar respuestas falsas de herramientas en la prosa narrativa.
- Rol conversacional en SillyTavern: con tarjetas de personaje en el mensaje de sistema, el modelo gestiona conversaciones multi-turno largas con contexto extendido (el ejemplo de despliegue usa 32.768 tokens) y un estilo menos repetitivo que el base.
- Escritura creativa y narrativa: generación de ficción y diálogos con menos clichés y sermoneras, gracias al fine-tune DPO de "De-Slop".
- Asistente multimodal de mesa: con el proyector `mmproj` BF16, el modelo puede procesar imágenes (mapas, fichas de personaje escaneadas) y audio en el mismo flujo de partida.
- Integración en pipelines de agentes con function calling: el soporte nativo de tool calling permite conectar el modelo a herramientas externas (dados, cálculo de daño, generación de imágenes) sin post-procesado frágil.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (4,94 GB) e IQ4_XS (4,69 GB) permiten ejecutar el modelo en GPUs de 6-8 GB de VRAM para prototipos de juegos de rol o asistentes narrativos locales.
- Evaluación de modelos "uncensored" en investigación: como caso de estudio de fine-tuning DPO con métricas de "slop" y de rechazo publicadas por el autor.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del autor (evaluación en Q8_0, `temp=0.7–0.75`, `top_p=0.9`, `min_p=0.05`, `rep_pen=1.0`, modo sin razonamiento, 3 pasadas):

| Metrica | E4B Baseline | Delta v1 | Epigon-Delphinus-Delta (v1.1) |
|---|---|---|---|
| Media de palabras por tarjeta (9 tarjetas) | 176,6 | 171,0 | 172,2 |
| Aciertos de "slop" en 9 tarjetas (3 pasadas) | 2, 4, 4 (media 3,33) | 4, 4, 3 (media 3,67) | 3, 2, 2 (media 2,33) |
| Aciertos en 18 pasadas (Jaina/Harriet/JP/Asmongold/Butler/Dan-01) | 1 | 2 | 0 |
| Tool calling y contención | 5/5 | 5/5 | 5/5 (`content_len=0`) |
| Slop en RP multi-turno 3×3 | 1 acierto / 902 palabras | 0 aciertos / 870 palabras | 0 aciertos / 787 palabras |
| RP de fantasía oscura de 10 turnos | 4 (dato truncado en la model card) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores son internas del autor y no comparables con benchmarks académicos.

## Requisitos de hardware

- VRAM estimada según la tabla del autor:
  - Q8_0 (7,43 GB): 10-12 GB+ de VRAM para calidad máxima, prácticamente sin pérdida.
  - Q6_K (5,75 GB): 8 GB de VRAM (texto o con `mmproj` y contexto moderado).
  - Q4_K_M (4,94 GB): 6-8 GB de VRAM, opción diaria recomendada.
  - IQ4_XS (4,69 GB): 6 GB de VRAM o contexto largo en 8 GB.
  - Q3_K_M (4,49 GB): 6 GB de VRAM o máximo margen de contexto.
  - `mmproj` BF16 (0,92 GB): proyector multimodal opcional.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo de 6-8 GB (p. ej. RTX 3060, RTX 4060) en cuantizaciones Q3-Q4, y en 10-12 GB (RTX 3080/4070) en Q8_0. Para A100/H100 no hay datos específicos.
- Cabe en GPU de consumo: sí, en cuantizaciones Q3_K_M a Q8_0 según VRAM.
- Opciones de despliegue: `llama-server` (llama.cpp) con `--jinja`, `--flash-attn`, caché KV en q8_0 y `--reasoning off`; compatible con endpoints (tag `endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor indica que el overhead de la caché KV es pequeño gracias a la atención híbrida y el KV sharing de Gemma-4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta (este) | 7.463.013.674 | No disponible (ejemplo con 32.768) | Rol/TTRPG, uncensored, tool calling, multimodal | Apache-2.0 | GGUF en HF; BF16 y LoRA enlazados |
| Epigon-Delphinus-Gamma (Gemma-4 12B) | No disponible | No disponible | Misma serie, base de 12B | Apache-2.0 (según la serie) | BF16, GGUF y LoRA en HF |
| Epigon-Delphinus-Epsilon (Gemma-4 E2B) | No disponible | No disponible | Misma serie, base de 2B | Apache-2.0 (según la serie) | BF16, GGUF y LoRA en HF |
| llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic | No disponible | No disponible | Base sin el fine-tune DPO de rol | No disponible | Modelo base en HF |

No se dispone de comparativas con modelos de la misma categoría fuera de la serie Epigon Delphinus; los datos de rendimiento de los modelos alternativos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo "uncensored" con reducción de rechazos, puede producir contenido sensible o inapropiado sin filtros; el autor no documenta salvaguardas.
- Riesgo de alucinación: no evaluado en la información disponible; el fine-tune se centra en estilo y tool calling, no en veracidad factual.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud máxima de contexto; el ejemplo de despliegue usa 32.768 tokens, pero no se confirma como límite oficial.
- Restricciones de licencia: Apache-2.0 según la model card y los metadatos, pero el modelo base es un fine-tune de terceros (`llmfan46/...`) cuyos términos no se detallan; conviene verificar la licencia del base antes de uso comercial. Los datasets asociados de la serie se publican como CC-BY-ND-4.0.
- Caveats para producción: los benchmarks son internos del autor y no comparables con estándares académicos; el modo de razonamiento debe desactivarse explícitamente para rol y tool calling; el proyector multimodal es opcional y añade 0,92 GB; el modelo está pensado para rol y escritura creativa, no para tareas factuales o de código en producción.
- El repositorio ocupa 30,3 GB por incluir todas las cuantizaciones; descargar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic
- BF16 de la misma variante: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- LoRA de la misma variante: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
