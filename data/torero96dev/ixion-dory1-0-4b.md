# Torero96Dev/Ixion-Dory1.0-4B

## Resumen

Ixion-Dory1.0-4B es un modelo de generación de texto de tipo "looped" (recurrente) afinado por el desarrollador independiente Torero96Dev a partir de NVIDIA Nemotron-Labs Dory1.0-4B. Se trata de un fine-tune orientado a roleplay, escritura creativa y conversación sin restricciones de contenido, con un pipeline de tres etapas que combina "decensoring" mediante técnicas de abliteración (SOMPOA + Soft Paperbliteration), un SFT con LoRA en FP16 sobre 11,5 millones de tokens y una pasada final de ortogonalización QR. El resultado es un modelo que reduce los rechazos estrictos del 81,5% al 1,5% manteniendo un ancla de capacidad del 81,0%.

El modelo parte de la arquitectura recurrente de Dory 1.0, con 36 capas físicas híbridas que se desenrollan en 72 capas lógicas con 2 bucles de recurrencia. Con 3.975.229.440 parámetros totales, se posiciona en la gama de 4B, un tamaño que permite despliegue en GPU de consumo con cuantizaciones agresivas. La licencia es OpenMDW-1.1, una licencia abierta de NVIDIA con condiciones específicas.

Su relevancia actual radica en que los modelos con bucles recurrentes están ganando tracción (Ouro de ByteDance, Dory de NVIDIA) pero el soporte en herramientas como llama.cpp aún es limitado; este fine-tune llega con GGUFs de 2 bucles ya publicados y un preset de SillyTavern listo para importar, lo que lo hace directamente utilizable en flujos de roleplay. Está disponible únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido recurrente (looped), 36 capas físicas que se desenrollan a 72 lógicas con 2 bucles |
| Parametros totales | 3.975.229.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_K_M, IQ4_NL (imatrix, 2 bucles); pesos base en FP16 |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 (license: other) |
| Formato de pesos | safetensors (FP16), GGUF |

## Arquitectura y entrenamiento

La base es NVIDIA Nemotron-Labs Dory1.0-4B, un transformer con recurrencia por bucles: 36 capas físicas que se ejecutan dos veces, dando 72 capas lógicas efectivas. El modelo se entrena y calibra con `n_recurrent_loops = 2` y modo de caché KV `last_loop`, que según el autor usa la mitad de VRAM de caché KV con paridad KL exacta de 0.0 frente al modo `per_loop`. El fine-tune se distribuye en FP16 limpio (36 capas físicas recurrentes-híbridas).

El pipeline de entrenamiento tiene tres etapas. La etapa 1 (Dory1.0-4B-SOMPOA) aplica SOMPOA con ortogonalización QR global más Soft Paperbliteration sobre el modelo base, reduciendo los rechazos estrictos del 81,5% al 2,5% y elevando el ancla de capacidad al 81,0%. La etapa 2 es un SFT con LoRA de rango 32 en FP16, una época completa sobre una mezcla descontaminada de 11,5 millones de tokens (37% prosa estilo Claude, 36% roleplay multi-turno, 14% roleplay con razonamiento, 13% ancla de razonamiento/instrucción), que baja la pérdida de roleplay en held-out de 2,0660 a 1,7649 nats y restaura el cierre limpio de las etiquetas think. La etapa 3 aplica una pasada final ligera de QR-SOMPOA global (direction_index 21.534, KL interno 0.01145, max_qr_ortho_error 4.77e-7) fusionada en CPU FP32 a FP16 (merge_fidelity_kl 1.68e-5), que elimina el rebote de rechazos del SFT (del 48,0% al 1,5% estricto) sin deriva apreciable en pérdida de roleplay ni en capacidad de razonamiento. El autor intentó una fase KTO que "frió" el modelo, por lo que se quedó solo con SFT.

## Capacidades

- Generación de texto conversacional y creativo en inglés, con especial énfasis en roleplay multi-turno y prosa narrativa.
- Modo de razonamiento con etiquetas think activable mediante `enable_thinking=True`; desactivable para respuestas directas.
- Escritura creativa estilo Claude, entrenada sobre datasets de prosa de anthracite-org y Delta-Vector.
- Roleplay con personajes (char cards), incluyendo datos de Orion-Sonnet-CharCard.
- Conversación sin rechazos en la práctica (1,5% de rechazos estrictos tras la etapa 3), orientada a contenido sin censura.
- Soporte de plantilla ChatML y preset de SillyTavern con motor de macros y Auto-Parse.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Roleplay conversacional en SillyTavern: el modelo incluye un preset maestro ChatML listo para importar y está calibrado para diálogo multi-turno con personajes; el modo `last_loop` reduce a la mitad la VRAM de caché KV, lo que permite sesiones largas en GPU de consumo.
- Escritura creativa y narrativa: entrenado con un 37% de prosa estilo Claude y datasets como nopm_claude_writing_fixed, es adecuado para generar ficción, descripciones y diálogos con un registro literario consistente.
- Generación de personajes y fichas de personaje: los datos de Orion-Sonnet-CharCard permiten producir char cards coherentes para plataformas de roleplay.
- Roleplay con razonamiento explícito: el 14% de datos de "thinking RP" y el cierre limpio de etiquetas think permiten escenarios donde el personaje razona antes de responder, útil para tramas de investigación o misterio.
- Asistente de escritura sin restricciones: para autores que necesitan generar borradores de ficción adulta o temas sensibles sin filtros de rechazo, con la advertencia legal correspondiente.
- Despliegue local en GPU de consumo: las cuantizaciones GGUF de 2 bucles (Q8_0, Q5_K_M, IQ4_NL) permiten ejecutarlo en equipos con 8-16 GB de VRAM mediante llama.cpp, algo relevante dado el escaso soporte de modelos looped en estas herramientas.
- Prototipado de investigación sobre modelos recurrentes: sirve como caso de estudio de fine-tuning sobre arquitecturas looped con técnicas de abliteración y ortogonalización QR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas internas del pipeline:

| Metrica | Valor |
|---|---|
| Rechazos estrictos, modelo base | 81,5% |
| Rechazos estrictos tras etapa 1 (SOMPOA) | 2,5% |
| Ancla de capacidad tras etapa 1 | 81,0% |
| Perdida RP held-out antes de SFT | 2,0660 nats |
| Perdida RP held-out tras SFT | 1,7649 nats |
| Rechazos estrictos tras SFT (rebote) | 48,0% |
| Rechazos estrictos tras etapa 3 | 1,5% |
| KL interno etapa 3 | 0,01145 |
| max_qr_ortho_error etapa 3 | 4,77e-7 |
| merge_fidelity_kl | 1,68e-5 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los 3.975.229.440 parámetros ocupan aproximadamente 8 GB solo en pesos, más caché KV; el repo completo pesa 8,0 GB.
- Con cuantización Q8_0 cabe en torno a 4-5 GB de pesos; Q5_K_M alrededor de 3 GB; IQ4_NL alrededor de 2,5 GB.
- GPU recomendadas: para FP16, A100, H100 o RTX 4090 (24 GB); para GGUF cuantizado, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF indicadas; el modo de caché `last_loop` reduce la VRAM de caché KV a la mitad.
- Opciones de despliegue: transformers (FP16, con `enable_thinking`), llama.cpp con los GGUFs de 2 bucles, y previsiblemente cualquier backend compatible con GGUF; no se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ixion-Dory1.0-4B | 3,98B | no disponible | Roleplay sin censura, arquitectura looped | OpenMDW-1.1 | HF, GGUF, preset SillyTavern |
| NVIDIA Nemotron-Labs-Dory1.0-4B | ~4B | no disponible | Modelo base looped, alineado | no disponible en la informacion | HF |
| anthracite-org/magnum-v2.5-12b-kto | 12B | no disponible | Roleplay KTO, inspiracion del autor | no disponible en la informacion | HF |
| Delta-Vector/Rei-V3-KTO-12B | 12B | no disponible | Roleplay KTO, inspiracion del autor | no disponible en la informacion | HF |

## Limitaciones y advertencias

- Modelo "abliterated"/"decensored": elimina deliberadamente los mecanismos de rechazo, por lo que puede generar contenido sensible, adulto o potencialmente dañino sin filtros; requiere supervisión y adecuación legal según el uso.
- Entrenado únicamente en inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a un modelo de 4B afinado para roleplay; no es fiable para tareas factuales o de razonamiento complejo.
- La licencia OpenMDW-1.1 impone condiciones específicas; debe revisarse antes de uso comercial.
- El autor reconoce que un intento de fase KTO "frió" el modelo, lo que sugiere sensibilidad del pipeline de alineación a etapas adicionales.
- Soporte limitado en llama.cpp: el autor publica los GGUFs de 2 bucles ante la falta de soporte oficial, lo que puede implicar incompatibilidades con versiones futuras.
- El preset de SillyTavern requiere la versión v1.19.1 o superior y Auto-Parse activado; con el preset, los mensajes de ejemplo deben configurarse como "Never include examples" para evitar duplicación.
- Solo 2 descargas y 0 likes en el momento de la ficha: modelo muy reciente y sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Torero96Dev/Ixion-Dory1.0-4B
- GGUFs de 2 bucles: https://huggingface.co/Torero96Dev/Ixion-Dory1.0-4B-GGUF
- Modelo base de la etapa 1: https://huggingface.co/Torero96Dev/Dory1.0-4B-SOMPOA
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Inspiracion magnum-v2.5-12b-kto: https://huggingface.co/anthracite-org/magnum-v2.5-12b-kto
- Inspiracion Rei-V3-KTO-12B: https://huggingface.co/Delta-Vector/Rei-V3-KTO-12B
- Presets de SillyTavern de referencia: https://huggingface.co/Virt-io/SillyTavern-Presets
- Dataset stheno-filtered-v1.1: https://huggingface.co/datasets/anthracite-org/stheno-filtered-v1.1
- Dataset kalo-opus-instruct-22k-no-refusal: https://huggingface.co/datasets/anthracite-org/kalo-opus-instruct-22k-no-refusal
- Dataset nopm_claude_writing_fixed: https://huggingface.co/datasets/anthracite-org/nopm_claude_writing_fixed
- Dataset kalo_opus_misc_240827: https://huggingface.co/datasets/anthracite-org/kalo_opus_misc_240827
- Dataset kalo_misc_part2: https://huggingface.co/datasets/anthracite-org/kalo_misc_part2
- Dataset Dans-Personamaxx-Logs-2-Reasoning-10K-Clean: https://huggingface.co/datasets/Delta-Vector/Dans-Personamaxx-Logs-2-Reasoning-10K-Clean
- Dataset Hydrus-Claude-Instruct-5K: https://huggingface.co/datasets/Delta-Vector/Hydrus-Claude-Instruct-5K
- Dataset Hydrus-Claude-Instruct-2.7K: https://huggingface.co/datasets/Delta-Vector/Hydrus-Claude-Instruct-2.7K
- Dataset Orion-Deepseek-V3-RP-Filtered: https://huggingface.co/datasets/Delta-Vector/Orion-Deepseek-V3-RP-Filtered
- Dataset Orion-Sonnet-CharCard: https://huggingface.co/datasets/Delta-Vector/Orion-Sonnet-CharCard
- Dataset Dans-Failuremaxx-Adventure-3: https://huggingface.co/datasets/PocketDoc/Dans-Failuremaxx-Adventure-3
- Dataset Dans-Kinomaxx-VanillaBackrooms: https://huggingface.co/datasets/PocketDoc/Dans-Kinomaxx-VanillaBackrooms
- Dataset Sonnet3.5-SlimOrcaDedupCleaned: https://huggingface.co/datasets/Gryphe/Sonnet3.5-SlimOrcaDedupCleaned
- Dataset Synthstruct-Gens-v1.1-Filtered-n-Cleaned: https://huggingface.co/datasets/Epiculous/Synthstruct-Gens-v1.1-Filtered-n-Cleaned
- Dataset SynthRP-Gens-v1.1-Filtered-n-Cleaned: https://huggingface.co/datasets/Epiculous/SynthRP-Gens-v1.1-Filtered-n-Cleaned
