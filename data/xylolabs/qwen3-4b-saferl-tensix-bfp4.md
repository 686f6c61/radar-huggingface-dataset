# Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tensix-BFP4 es una cuantizacion del modelo Qwen3-4B-SafeRL (una version alineada por seguridad de Qwen3-4B) publicada por Xylolabs, orientada especificamente a la ejecucion en hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante el formato de bloque flotante (`bfloat4_b` y `bfloat8_b`) y la pila de software `tt-metal`/`ttnn`. El modelo base es un transformer denso de 4.000 millones de parametros con capacidad de razonamiento hibrido (modos think y non-think) desarrollado por Qwen.

La relevancia de esta ficha radica en que no es un modelo nuevo en si, sino un artefacto de despliegue optimizado para aceleradores Tenstorrent: los pesos se empaquetan en tiles Tensix y se ofrecen dos variantes (`bfp4-packed` y `bfp8-packed`) con distinta fidelidad numerica frente al BF16 original (KL medio de 0,067 y 0,001 respectivamente). El modelo conserva la licencia Apache 2.0 del modelo base y esta pensado para entornos de inferencia en hardware no-GPU.

La informacion disponible es limitada en cuanto a arquitectura interna y datos de entrenamiento del modelo base; esta ficha recoge unicamente lo publicado en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B) cuantizado a tiles Tensix |
| Parametros totales | 4B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed) y `bfloat8_b` (bfp8-packed) en tiles Tensix; tensores restantes en BF16 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tiles Tensix empaquetados; carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base, Qwen3-4B-SafeRL, es un transformer denso de 4B parametros de la familia Qwen3, con modos de razonamiento hibrido (think y non-think) heredados de Qwen3-4B. Sobre ese modelo se aplica una alineacion por Reinforcement Learning con una funcion de recompensa hibrida que combina tres objetivos: maximizacion de seguridad (detectada por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-Helpsteer2) y minimizacion de rechazos innecesarios. El objetivo declarado es reducir respuestas daninas sin caer en rechazos evasivos.

La cuantizacion de Xylolabs convierte los pesos del decoder a formato de bloque flotante propio de Tensix (`bfloat4_b` o `bfloat8_b`) y los almacena como tiles Tensix; el resto de tensores permanece en BF16. Segun la model card, la variante `bfp4-packed` ocupa 3,612 GB empaquetados con un KL medio de 0,067216 frente a BF16, mientras que `bfp8-packed` ocupa 5,428 GB con un KL medio de 0,001148. La evaluacion de KL se realizo sobre 16.240 posiciones en ingles y coreano, tanto en texto plano como con plantilla de chat.

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento hibrido: modos think (cadena de pensamiento) y non-think, heredados de Qwen3-4B.
- Alineacion de seguridad reforzada frente a prompts daninos o adversarios, con menor tasa de rechazos innecesarios que el modelo base.
- Razonamiento matematico y generacion de codigo (los benchmarks del modelo base muestran capacidades en AIME25 y LCB-v6).
- Soporte de plantilla de chat (evaluado en el calculo de KL).
- Decodificacion greedy verificada: coincide con Transformers en 31/32 posiciones con un empate (`bfp4-packed`) y 32/32 (`bfp8-packed`).
- No se menciona soporte explicito de tool calling, agentes o vision en la informacion disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar el modelo en chips Blackhole o Wormhole mediante `tensix-runner` y `ttnn`, aprovechando el formato de tiles nativo para reducir el consumo energetico (74,5 W y 0,622 J/token en `bfp4-packed`).
- Inferencia en entornos con restricciones de memoria: la variante `bfp4-packed` ocupa 3,612 GB empaquetados, lo que permite cargar el modelo en dispositivos con menos memoria que la version BF16.
- Generacion de texto en ingles y coreano: el modelo esta evaluado en ambos idiomas y puede usarse para tareas de generacion y chat en esos idiomas.
- Aplicaciones sensibles a seguridad: al estar alineado con RL y Qwen3Guard, es adecuado para escenarios donde se requiere filtrar contenido danino sin rechazos excesivos (por ejemplo, asistentes conversacionales con politicas de seguridad).
- Razonamiento matematico en modo think: los benchmarks del modelo base muestran 63,5 en AIME25 (Pass@1) en modo think, util para tareas de resolucion de problemas.
- Generacion de codigo en modo non-think: 27,7 en LCB-v6 (Pass@1), adecuado para asistencia de codigo en entornos con latencia baja.
- Evaluacion de cuantizacion: el modelo sirve como referencia para medir el impacto de `bfloat4_b` y `bfloat8_b` frente a BF16 en tareas de generacion.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card del modelo base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (Winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

Rendimiento de la cuantizacion en un chip Tenstorrent Blackhole `p300c` (180 W TDP, batch 1, decode trazado, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |

Fidelidad frente a BF16: PCC >= 0,999993 (`bfp4-packed`) y >= 0,999991 (`bfp8-packed`) en las capas 0, 18 y 35.

## Requisitos de hardware

- VRAM estimada: no disponible como VRAM (el modelo esta disenado para memoria de dispositivo Tenstorrent, no GPU). El tamano empaquetado es de 3,612 GB (`bfp4-packed`) y 5,428 GB (`bfp8-packed`).
- GPU recomendadas: no aplica; el formato de tiles Tensix requiere hardware Tenstorrent (Blackhole `p300c`, Wormhole). No se indica compatibilidad con GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible; los pesos estan en formato Tensix empaquetado y requieren `tensix-runner` o desempaquetado a BF16 con `tensix_bfp.packed unpack`.
- Opciones de despliegue: `tensix-runner` (version `ce67aea` o posterior), `ttnn 0.83.0`, `tt-metal`, y el repositorio `tensix-bfp-gptq` para desempaquetar tiles a BF16. No se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en un chip Blackhole `p300c`, 5.492,32 tok/s en pp512 y 119,87 tok/s en decode sostenido (`bfp4-packed`); 4.720,99 tok/s en pp512 y 87,60 tok/s en decode sostenido (`bfp8-packed`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tensix-BFP4 | 4B | no disponible | apache-2.0 | Tenstorrent Tensix | Hugging Face (127 descargas) |
| Qwen/Qwen3-4B-SafeRL | 4B | no disponible | apache-2.0 | GPU/CPU (BF16) | Hugging Face |
| Qwen/Qwen3-4B | 4B | no disponible | apache-2.0 | GPU/CPU (BF16) | Hugging Face |

La diferencia principal frente a las alternativas es el formato de cuantizacion y el hardware objetivo: las versiones de Qwen estan en BF16 y se ejecutan en GPU, mientras que esta version esta empaquetada en tiles Tensix para aceleradores Tenstorrent. En rendimiento, la version cuantizada conserva la alineacion de seguridad del modelo base (Safety Rate 86,5/83,4 en el modelo base) con una perdida de fidelidad medida por KL de 0,067 (`bfp4`) y 0,001 (`bfp8`).

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al ser un modelo alineado por RL, puede presentar sesgos derivados de los modelos de recompensa (Qwen3Guard-Gen-4B y WorldPM-Helpsteer2).
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo base es un transformer de 4B con riesgo habitual de alucinacion.
- Limitaciones de contexto o idioma: solo se declaran ingles y coreano; no se especifica la longitud de contexto.
- Restricciones de licencia: Apache 2.0, con cambios documentados en `NOTICE`; el proyecto es independiente y no esta afiliado a Tenstorrent Inc.
- Caveats para produccion: los pesos estan en formato Tensix empaquetado y requieren `tensix-runner` o desempaquetado previo a BF16; no hay soporte declarado para vLLM, llama.cpp u otros motores habituales. La cuantizacion `bfloat4_b` introduce un KL medio de 0,067 frente a BF16, lo que puede afectar a tareas sensibles a la precision numerica. El recuento de parametros no esta verificado en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
