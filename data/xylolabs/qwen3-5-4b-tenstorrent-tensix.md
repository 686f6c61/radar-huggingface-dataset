# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix es una cuantizacion del modelo base Qwen/Qwen3.5-4B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y, presumiblemente, Wormhole). No es un modelo nuevo: es una conversion de los pesos del modelo Qwen3.5-4B de 4.000 millones de parametros a los formatos de bloque `bfloat4_b` y `bfloat8_b` propios de Tensix, con los tensores almacenados como tiles de la arquitectura Tensix.

El repositorio ofrece dos carpetas empaquetadas: `bfp4-packed/` (5,474 GB) y `bfp8-packed/` (7,258 GB), cada una con un compromiso distinto entre tamano y fidelidad numerica frente a BF16 (KL medio de 0,04447 y 0,00084 respectivamente, medido sobre 16.312 posiciones en ingles y coreano). El modelo conserva la modalidad image-text-to-text del original y la licencia Apache 2.0.

Su relevancia es practica: permite desplegar un modelo multimodal de 4B en hardware de IA no-GPU (Blackhole p300c, TT-QuietBox 2) con throughput medido de hasta 178 tok/s en decodificacion sostenida con 4 chips, y ofrece una alternativa de inferencia de bajo consumo (69,6 W en un chip) para entornos donde el acceso a GPU es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, DeltaNet y MLP (derivada de Qwen3.5-4B); pesos almacenados como tiles Tensix |
| Parametros totales | 4B (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | block floating point `bfloat4_b` y `bfloat8_b` (tiles Tensix); tensores restantes en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.5-4B, que segun la model card incluye bloques de atencion, capas DeltaNet y MLP. Xylolabs no entrena el modelo: aplica cuantizacion de bloque con formatos `bfloat4_b` y `bfloat8_b` sobre los tensores de atencion, DeltaNet y MLP, dejando el resto de tensores en BF16/FP32, y reorganiza los pesos en el layout de tiles que requiere el hardware Tensix.

La fidelidad de la cuantizacion se reporta como divergencia KL media frente a BF16 sobre 16.312 posiciones en ingles y coreano (plantilla simple y de chat): 0,04447 para `bfp4-packed/` y 0,00084 para `bfp8-packed/`. En Blackhole, las capas 0, 16 y 31 alcanzan un PCC >= 0,999966 y la decodificacion greedy coincide con Transformers en 32/32 casos. No se detallan datos de entrenamiento, RLHF/DPO ni innovaciones de decodificacion especulativa; la model card menciona decodificacion trazada (traced decode) y MTP desactivado en las mediciones.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados de Qwen3.5-4B.
- Entrada multimodal imagen + texto (pipeline `image-text-to-text`), ejecutable en Blackhole con `tensix-runner` a partir de la version `75a66da`.
- Decodificacion greedy verificada contra Transformers (coincidencia 32/32).
- Soporte de cuantizacion selectiva por carpeta: `bfp4` para maxima compresion y `bfp8` para mayor fidelidad numerica.
- Ejecucion en configuraciones de 1, 2 y 4 chips Tensix con paralelismo de tensor (TP2, TP4).
- No se documentan tool calling, function calling, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Inferencia multimodal en hardware no-GPU: desplegar un modelo image-text-to-text de 4B sobre Blackhole p300c o TT-QuietBox 2 cuando no hay acceso a GPU, con 69,6 W de consumo en un solo chip.
- Servicio de chat de bajo consumo energetico: con `bfp4-packed/` en un chip se obtienen 92,52 tok/s sostenidos con 0,752 J/tok, adecuado para despliegues con restricciones termicas o de energia.
- Escalado horizontal en 2 o 4 chips: usar TP2/TP4 para alcanzar hasta 178,04 tok/s sostenidos en 4 chips, util en entornos de laboratorio o edge con varios aceleradores Tensix.
- Evaluacion de fidelidad de cuantizacion: emplear `bfp8-packed/` (KL 0,00084) como referencia cuando la precision numerica importa mas que el tamano, y `bfp4-packed/` como alternativa comprimida.
- Prototipado de pipelines de vision-lenguaje: la ejecucion con `--image` permite validar tareas de descripcion de imagenes o VQA sobre hardware Tensix antes de portar a produccion.
- Investigacion en formatos de bloque: el repositorio sirve como caso de estudio reproducible de GPTQ con block floating point sobre tiles Tensix, con utilidades de desempaquetado a BF16 (`python -m tensix_bfp.packed unpack`).
- Integracion en flujos de CI con `tensix-runner`: verificar coincidencia greedy frente a Transformers como test de regresion numerica tras cambios en kernels.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, relojes de serie, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |

No se han publicado resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K en la informacion disponible. La fidelidad se reporta unicamente como KL medio frente a BF16 y PCC por capa.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c; TT-QuietBox 2). No se indica soporte para GPU NVIDIA o AMD en la informacion disponible.
- VRAM: no aplica; el modelo se ejecuta sobre memoria de chip Tensix. El repo ocupa 9,3 GB en total; `bfp4-packed/` pesa 5,474 GB y `bfp8-packed/` 7,258 GB empaquetados.
- Configuraciones soportadas: 1 chip, 2 chips (TP2) y 4 chips (TP4).
- Potencia: 69,6 W (bfp4, 1 chip), 119,4 W (bfp4, 2 chips), 207,0 W (bfp4, 4 chips), 68,9 W (bfp8, 1 chip).
- Despliegue: `tensix-runner` (version `ce67aea` o posterior; `75a66da`+ para entrada de imagen) y utilidades de `tensix-bfp-gptq` para desempaquetado a BF16.
- No hay datos de despliegue en vLLM, llama.cpp, Ollama o TGI, dado que los pesos estan en formato de tiles Tensix y no en safetensors estandar.
- Latencia y throughput: ver tabla de benchmarks (pp512 hasta 5.591 tok/s en 2 chips; decode sostenido hasta 178 tok/s en 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (`bfp4`) | 4B | no disponible | Tenstorrent Tensix (Blackhole) | Apache 2.0 | Hugging Face, 90 descargas |
| Qwen/Qwen3.5-4B (base, BF16) | 4B | no disponible | GPU / CPU | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (`bfp8`) | 4B | no disponible | Tenstorrent Tensix (Blackhole) | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros ecosistemas (por ejemplo, cuantizaciones GGUF de Qwen3.5-4B para llama.cpp) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de pesos y el hardware: el base se ejecuta en GPU/CPU, mientras que esta version solo es utilizable con el stack `tensix-runner`/`ttnn`.

## Limitaciones y advertencias

- Los pesos estan en formato de tiles Tensix; no son cargables directamente con Transformers, vLLM ni llama.cpp sin desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- La cuantizacion `bfp4_b` introduce una divergencia KL media de 0,04447 frente a BF16, notablemente mayor que la de `bfp8_b` (0,00084); para tareas sensibles a precision conviene `bfp8-packed/`.
- La evaluacion de fidelidad se limita a 16.312 posiciones en ingles y coreano; no hay datos de otros idiomas, incluido el castellano.
- No se reportan benchmarks de calidad (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El soporte de imagen requiere una version minima de `tensix-runner` (`75a66da`+); versiones anteriores no ejecutan la ruta multimodal.
- El modelo tiene solo 90 descargas y 0 likes en el momento de la consulta, lo que indica un ecosistema de usuarios muy reducido y poca validacion externa.
- La longitud de contexto no se especifica en la model card; no debe asumirse el contexto del modelo base sin verificarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio de Hugging Face
- Activos de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
