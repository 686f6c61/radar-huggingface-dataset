# Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicada por Xylolabs y optimizada para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole) mediante el stack tt-metal, tt-NN y tt-forge. El modelo resuelve la inferencia de text-to-speech en hardware NPU de Tenstorrent, un ecosistema abierto alternativo a GPU, empleando formatos de bloque flotante (block-floating-point) bfloat4_b y bfloat8_b en lugar de cuantizacion entera.

La ficha tecnica del modelo base indica 1.7B parametros y una tasa de 12 Hz, lo que sugiere una arquitectura de generador de codigos de audio a 12 frames por segundo. El repositorio ocupa 3.6 GB y distribuye dos carpetas de pesos empaquetados en tiles Tensix: `bfp4-packed` (1990.90 MiB) y `bfp8-packed` (2662.90 MiB), con 976 tensores por carpeta. La relevancia actual radica en que demuestra un flujo de cuantizacion GPTQ especifico para formatos BFP de Tenstorrent, con herramientas propias de carga y verificacion (`tensix-runner`, `tensix-bfp-gptq`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo TTS derivado de Qwen3-TTS-12Hz-1.7B-Base (generador de codigos de audio a 12 Hz) |
| Parametros totales | 1.7B (segun el identificador del modelo base) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (talker attention/MLP), bfloat8_b (code predictor y speech decoder), bf16 (heads, text proj, speaker encoder y resto); empaquetado en tiles Tensix |
| Idiomas soportados | No disponibles en la metadata; la calibracion GPTQ de `bfp4-packed` usa texto en ingles y el runner admite `--language` (por defecto automatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`tensix_pack.json`, `quant4.json`), no GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-Base es un sistema de text-to-speech de 1.7B parametros que genera audio a 12 Hz. La model card de esta version cuantizada no detalla la arquitectura interna del modelo base (tipo de transformer, capas, dimensiones) ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original de Qwen.

La innovacion tecnica de esta publicacion es la cuantizacion para Tenstorrent Tensix. Se aplica GPTQ con calibracion en texto ingles sobre los modulos de atencion y MLP del "talker" para producir bfloat4_b, mientras que el code predictor y el speech decoder se cuantizan a bfloat8_b; las cabezas, la proyeccion de texto, el speaker encoder y el resto de tensores permanecen en bf16. Los pesos se empaquetan en tiles Tensix y se verifican con `check --host`, que lee de vuelta los 976 tensores de cada carpeta sobre sus rejillas BFP/bf16.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con soporte de audio de referencia (`--ref-audio` y `--ref-text`) para clonacion o condicionamiento de voz.
- Seleccion de idioma mediante el parametro `--language`, con modo automatico por defecto.
- Generacion de audio en formato WAV como salida.
- Ejecucion en NPU Tenstorrent Tensix (Blackhole p300c) mediante `tensix-runner`.
- Dos variantes de precision intercambiables: `bfp4-packed` (menor huella, mayor velocidad) y `bfp8-packed` (mayor precision).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada distinto de la referencia de voz, ni razonamiento multi-paso.

## Casos de uso

- Sintesis de voz en dispositivos con acelerador Tenstorrent: el modelo se ejecuta en una unica chip Blackhole p300c con un consumo medido de 40.0 W (bfp4) o 41.6 W (bfp8), lo que lo hace adecuado para prototipos de TTS de bajo consumo fuera de GPU.
- Clonacion de voz condicionada: el runner acepta `--ref-audio` y `--ref-text`, permitiendo generar locuciones con timbre de un hablante de referencia en aplicaciones de doblaje o audiolibros.
- Generacion de avisos y locuciones en pipelines automatizados: la interfaz de linea de comandos `tensix-runner speak` permite integrar la sintesis en scripts de CI o tareas batch sin servidor de inferencia.
- Evaluacion de cuantizacion BFP: investigadores que comparan bfloat4_b frente a bfloat8_b disponen de dos carpetas con los mismos 976 tensores y metricas RTF y potencia publicadas para reproducir el estudio.
- Demostraciones de hardware abierto: util para mostrar TTS sobre el stack tt-metal/tt-NN en ferias o articulos tecnicos, con un RTF medido de 1.93 (bfp4) y 2.34 (bfp8) en modo eager.
- Base para fine-tuning o reempaquetado: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para adaptaciones a otros idiomas o voces, aunque requiere las herramientas de desempaquetado de Xylolabs.

## Benchmarks y rendimiento

Rendimiento medido en una unica chip Tenstorrent Blackhole p300c con `tensix-runner speak` (modo eager, 4 frases en ingles, semilla 0, ajustes de exportacion por defecto; segunda pasada en caliente, sin contar la carga de pesos):

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio (s) | Potencia de chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 1.9303 | 8.49 | 17.60 | 40.0 |
| `bfp8-packed` | eager | 2.3414 | 10.01 | 17.12 | 41.6 |

No se han publicado resultados de benchmarks de calidad de audio (MOS, WER) ni comparativas con el modelo base en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, con benchmarks sobre una chip Blackhole p300c; no se indica compatibilidad con Wormhole en la informacion disponible.
- VRAM: no aplica; el modelo reside en memoria del acelerador Tensix. Tamanos de carpeta: 1990.90 MiB (`bfp4-packed`) y 2662.90 MiB (`bfp8-packed`).
- Consumo medido: 40.0 W (bfp4) y 41.6 W (bfp8) en Blackhole p300c.
- No cabe en GPU consumer ni se documenta ejecucion en CUDA; los pesos estan empaquetados en tiles Tensix y requieren `tensix-runner` (`e4361257` o posterior) o desempaquetado con `tensix-bfp-gptq`.
- Despliegue: `tensix-runner speak` en linea de comandos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer audio a 8.49 s (bfp4) y 10.01 s (bfp8); RTF en caliente de 1.9303 y 2.3414 respectivamente, es decir, generacion mas lenta que tiempo real en modo eager.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix (este) | 1.7B | No disponible | Tenstorrent Tensix (Blackhole p300c) | bfloat4_b / bfloat8_b / bf16 en tiles Tensix | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1.7B | No disponible | GPU/CPU generico (formato original) | No cuantizado en la ficha base | No disponible en esta informacion | Hugging Face (modelo base referenciado) |
| Alternativas TTS de 1-2B en formato GGUF/ONNX | No disponible | No disponible | CPU/GPU consumer | Q4/Q8 enteros | Variable | No disponible en esta informacion |

No se dispone de datos de rendimiento del modelo base ni de terceros comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, hardware y licencia.

## Limitaciones y advertencias

- La cuantizacion GPTQ de `bfp4-packed` se calibro con texto en ingles; el rendimiento en otros idiomas puede degradarse y no se han publicado evaluaciones por idioma.
- El modo de ejecucion documentado es eager y el RTF en caliente supera 1.9, por lo que la sintesis es mas lenta que tiempo real en Blackhole p300c.
- Los pesos estan empaquetados en tiles Tensix propietarios del stack tt-metal/tt-NN; no son directamente utilizables en GPU, CPU ni en formatos GGUF sin desempaquetado previo.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay validacion comunitaria ni soporte contrastado.
- La model card no detalla sesgos, riesgo de alucinacion, limites de contexto ni calidad de audio; al ser un modelo TTS, existe riesgo de artefactos, prosodia incorrecta o pronunciacion erronea no cuantificada.
- Licencia Apache 2.0 en los pesos cuantizados, heredada del modelo base; los cambios se documentan en `NOTICE`. Es un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se documenta soporte para tool calling, agentes ni entrada multimodal distinta del audio de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Revision del modelo base referenciada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base/tree/fd4b254389122332181a7c3db7f27e918eec64e3
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
