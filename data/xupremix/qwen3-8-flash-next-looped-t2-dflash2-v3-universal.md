# xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal

## Resumen

Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal es un modelo de decodificación especulativa (draft model) desarrollado por el usuario xupremix, pensado para acelerar la inferencia del modelo Looped-Qwen3.8-Flash-Next mediante la herramienta Strata. No es un modelo generativo autónomo: es un cabezal de propuestas (draft) de 603 millones de parámetros que predice tokens candidatos para que el modelo objetivo los verifique en bloque, reduciendo el coste por token generado.

El modelo se obtiene mediante fine-tuning de incoai/Qwen3.8-Flash-Next-DFlash2 sobre los estados ocultos de la pasada final (T=2) del modelo Looped-Qwen3.8-Flash-Next, con una pequeña porción de datos T=1 para evitar regresiones en decodificación no iterativa. La relevancia actual radica en que la decodificación especulativa es una de las técnicas más eficaces para acelerar modelos MoE grandes en producción, y este draft está específicamente entrenado para el modo looped de Qwen3.8-Flash-Next.

El repositorio incluye pesos en BF16 (1,21 GB), dos packs cuantizados Q4_0 de 324 MB para uso con Strata y un informe de evaluación con los registros de entrenamiento. La licencia es Apache 2.0 y el modelo está etiquetado como text-generation, aunque su función real es la de acelerador de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (draft model para decodificacion especulativa, familia DFlash2) |
| Parametros totales | 603.065.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos completos); Q4_0 con selector (packs `.q4_0-selq4.pack`) |
| Idiomas soportados | no disponible (los benchmarks cubren ingles, italiano y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y packs propietarios de Strata (`.pack`) |

## Arquitectura y entrenamiento

El modelo es un draft model de tipo DFlash2, un transformer denso de 603 millones de parámetros que propone tokens candidatos para la verificación especulativa del modelo objetivo. Se entrenó sobre los estados ocultos de la pasada final (T=2) del modelo Looped-Qwen3.8-Flash-Next, con taps extraídos de las capas 5, 15, 25, 35 y 45, la mitad desde la cuantización UD-IQ4_XS de Unsloth y la mitad desde IQ3_S de alesha-pro, con un 1,2 % de ruido gaussiano en los taps durante el entrenamiento.

El entrenamiento constó de 5 épocas con pesos maestros en FP32, autocast BF16 y QAT con STE en ggml Q4_0 en las épocas 4 y 5, sobre 308 secuencias (156.108 tokens generados) con una mezcla del 50 % en modo thinking y 50 % directo, y un 88 % de datos T=2 frente a un 12 % de T=1. Los datasets empleados fueron HuggingFaceTB/smoltalk, HuggingFaceH4/ultrachat_200k, ise-uiuc/Magicoder-Evol-Instruct-110K, CohereLabs/aya_dataset y NousResearch/hermes-function-calling-v1. El empaquetado se realizó con `terminal/tools/dflash2_pack.py --q4_0 --q4_0-selector`.

La innovación principal es la especialización en el modo looped (T=2) del modelo objetivo: al proponer drafts que el verificador acepta con mayor frecuencia, se reducen las rondas de verificación rechazadas y, en un MoE de 512 expertos, disminuye el número de expertos únicos cargados en memoria durante la verificación, lo que se traduce en un aumento del throughput en tiempo de reloj.

## Capacidades

- Generación de propuestas de tokens (drafting) para decodificación especulativa con Strata.
- Soporte específico del modo looped T=2 del modelo Looped-Qwen3.8-Flash-Next, con una porción T=1 para no degradar la decodificación estándar.
- Dos variantes de pack: `v3-uncal` (recomendada para T=2, mayor aceptación de drafts) y `v3-universal` (con `norm.weight` escalado por 1,10 para ventanas de draft más largas con `--draft-conf 0.7`).
- Compatibilidad con decodificación greedy y con parámetros de muestreo especulativo (`--spec 4`, `--draft-conf 0.7`, `--draft-fallback none`).
- No es un modelo de chat, razonamiento, código o visión por sí mismo: no genera respuestas finales ni soporta tool calling de forma nativa.
- Capacidades multilingües: no documentadas; los benchmarks cubren prompts en inglés, italiano y chino, pero no se declaran idiomas soportados.

## Casos de uso

- Aceleración de inferencia en producción de Looped-Qwen3.8-Flash-Next: el draft se usa como cabezal especulativo para reducir el coste por token generado en despliegues con Strata, especialmente en modo T=2 donde el benchmark reporta un +27,1 % de throughput medio.
- Servidores de chat de baja latencia: al incrementar la aceptación de drafts (84,38 % de media en T=2 frente al 79,75 % de la línea base `strata1`), se reducen las rondas de verificación y mejora el tiempo hasta el primer token en conversaciones multi-turno.
- Generación de código en pipelines CI/CD: los prompts de Python y Rust muestran las mayores ganancias de throughput (180,37 tok/s y 151,36 tok/s en T=2), lo que lo hace adecuado para autocompletado y generación de tests en herramientas de desarrollo.
- Razonamiento matemático y modo thinking: los prompts de matemáticas alcanzan 217,32 tok/s con un 95,5 % de aceptación, útil en asistentes de resolución de problemas donde el modelo objetivo opera en modo thinking.
- Salidas estructuradas JSON: con un 95,6 % de aceptación y 226,62 tok/s, es adecuado para pipelines que generan JSON validado en agentes y automatizaciones.
- Evaluación y benchmarking de decodificación especulativa: el repositorio incluye `eval_report.json` con logs por prompt, lo que permite reproducir y comparar configuraciones de draft en entornos de investigación.
- Despliegue en GPU de gama alta con cuantización IQ3_S del modelo objetivo: el pack Q4_0 de 324 MB reduce el espacio en VRAM frente a los pesos BF16, facilitando su combinación con el modelo base cuantizado en una RTX PRO 6000 o similar.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en una RTX PRO 6000 (96 GB, modelo objetivo en IQ3_S en VRAM) con `--spec 4 --draft-conf 0.7 --draft-fallback none --greedy` sobre 8 prompts no vistos en entrenamiento.

Modo looped T=2 (`--loop-passes 2`):

| Prompt | strata1 (tok/s) | v3-uncal (tok/s) | strata1 (acc) | v3-uncal (acc) |
|---|---:|---:|---:|---:|
| general (think) | 109,17 | 138,56 | 77,1 % | 84,0 % |
| writing (direct) | 89,21 | 126,98 | 66,6 % | 71,6 % |
| python (direct) | 130,32 | 180,37 | 81,0 % | 88,6 % |
| rust (think) | 111,62 | 151,36 | 77,0 % | 77,8 % |
| math (think) | 182,69 | 217,32 | 94,3 % | 95,5 % |
| italian (direct) | 105,50 | 146,93 | 75,7 % | 78,7 % |
| chinese (direct) | 103,91 | 151,89 | 75,8 % | 83,2 % |
| json (direct) | 221,93 | 226,62 | 90,5 % | 95,6 % |
| **Media** | **131,79** | **167,50 (+27,1 %)** | **79,75 %** | **84,38 %** |

La variante `v3-universal` promedió 165,61 tok/s con 81,93 % de aceptación y 2,381 tokens por ronda, frente a 2,339 de `v3-uncal` y 2,520 de `strata1`.

Comprobación estándar T=1 (3 prompts no vistos):

| Prompt | strata1 (tok/s) | v3-universal (tok/s) | strata1 (acc) | v3-universal (acc) |
|---|---:|---:|---:|---:|
| general (think) | 126,07 | 223,38 | 66,9 % | 78,3 % |
| writing (direct) | 120,67 | 201,56 | 72,4 % | 73,8 % |
| python (direct) | 217,21 | 294,41 | 82,4 % | 84,9 % |
| **Media** | **154,65** | **239,78** | **73,90 %** | **79,00 %** |

## Requisitos de hardware

- VRAM estimada para el draft: 324 MB en formato pack Q4_0 o 1,21 GB en BF16; debe sumarse a la VRAM del modelo objetivo (Looped-Qwen3.8-Flash-Next en IQ3_S o UD-IQ4_XS).
- GPU de referencia en las pruebas: RTX PRO 6000 de 96 GB; el benchmark se ejecutó con el modelo objetivo en IQ3_S en VRAM.
- Cabe en GPU de consumo en cuanto al draft, pero el despliegue completo requiere también el modelo objetivo, el adaptador looped y los ficheros PLE, por lo que el conjunto excede la VRAM típica de una RTX 4090.
- Opciones de despliegue: exclusivamente la herramienta Strata (`strata` CLI) con los flags `--pack`, `--native`, `--ple-gguf`, `--loop-adapter`, `--loop-passes`, `--draft`, `--draft-model`, `--mtp-draft-vocab`, `--spec` y `--draft-conf`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput observado: 167,50 tok/s de media en T=2 con `v3-uncal` y 239,78 tok/s en T=1 con `v3-universal`, sobre la RTX PRO 6000 de referencia. No se publican latencias por token ni métricas en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal | 603 M | no disponible | Draft especulativo para T=2 | Apache 2.0 | Hugging Face |
| incoai/Qwen3.8-Flash-Next-DFlash2 | no disponible | no disponible | Draft especulativo base | no disponible | Hugging Face |
| strata1 (línea base de Strata) | no disponible | no disponible | Draft especulativo de referencia | no disponible | integrado en Strata |

La comparación directa con `strata1` se recoge en la sección de benchmarks: el modelo aquí descrito supera a la línea base en throughput (+27,1 % en T=2) y en aceptación de drafts (84,38 % frente a 79,75 %). No se dispone de datos de otros draft models comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: solo produce propuestas de tokens y depende de Strata y del modelo objetivo para generar texto final.
- Requiere una configuración específica (modelo base Looped-Qwen3.8-Flash-Next, adaptador looped, ficheros PLE y vocabulario de draft); no funciona de forma aislada.
- Los benchmarks se limitan a 8 prompts en T=2 y 3 en T=1, sin información sobre sesgos, alucinación o robustez fuera de ese conjunto.
- No se declaran idiomas soportados; la cobertura multilingüe observada (italiano, chino) es anecdótica y no garantiza calidad en otras lenguas.
- El rendimiento medido corresponde a una única GPU (RTX PRO 6000) y a una cuantización concreta del modelo objetivo (IQ3_S); los resultados pueden variar en otros entornos.
- La variante `v3-universal` escala `norm.weight` por 1,10, lo que produce los mismos tokens argmax que los pesos sin escalar pero puede alterar el comportamiento con otros parámetros de muestreo.
- Aunque la licencia es Apache 2.0, el uso comercial está condicionado por las licencias de los modelos base y de los datasets de entrenamiento, que no se detallan.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal
- Modelo base: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Modelo looped: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Herramienta Strata: https://github.com/alesha-pro/Strata
- Pack recomendado (T=2): https://huggingface.co/xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal/resolve/main/qwen3.8-flash-next-dflash2.looped-v3-uncal.q4_0-selq4.pack
- Pack universal: https://huggingface.co/xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal/resolve/main/qwen3.8-flash-next-dflash2.looped-v3-universal.q4_0-selq4.pack
- Pesos BF16: https://huggingface.co/xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal/resolve/main/model.safetensors
- Configuración: https://huggingface.co/xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal/resolve/main/config.json
- Informe de evaluación: https://huggingface.co/xupremix/Qwen3.8-Flash-Next-Looped-T2-DFlash2-v3-Universal/resolve/main/eval_report.json
