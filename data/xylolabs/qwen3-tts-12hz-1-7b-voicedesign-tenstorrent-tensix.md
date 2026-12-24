# Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix es una cuantizacion especifica para aceleradores NPU de Tenstorrent (arquitectura Tensix) del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-VoiceDesign, desarrollado originalmente por Qwen (Alibaba). El modelo base es un sistema text-to-speech de 1.7b parametros con control de voz por descripcion textual (instrucciones de estilo, tono o timbre), y esta variante redistribuye sus pesos en formato de bloque flotante (block-floating-point, bfloat4_b y bfloat8_b) empaquetados en tiles Tensix.

La relevancia de esta ficha radica en que permite ejecutar TTS de calidad sobre hardware no GPU, concretamente chips Blackhole p300c, con un consumo medido de 34-35.5 W y un tamano de pesos de 1.97-2.64 GiB segun la variante. Frente al modelo original en bf16, la cuantizacion reduce la huella de memoria y habilita despliegues en entornos de borde o aceleradores especializados, a costa de un factor de tiempo real (RTF) superior a 1.

La ficha se publica bajo licencia Apache 2.0 y mantiene la relacion de cuantizacion declarada con el modelo base, lo que facilita su trazabilidad y su uso comercial con las obligaciones habituales de atribucion y avisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Talker, code predictor y decoder de voz del modelo Qwen3-TTS), adaptado a tiles Tensix |
| Parametros totales | 1.7B (modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (Talker attention/MLP en bfp4-packed), bfloat8_b (code predictor y decoder de voz en ambos; Talker en bfp8-packed), bf16 para cabezas, proyeccion de texto y resto |
| Idiomas soportados | No disponibles (la CLI permite `--language`, por defecto automatico; la calibracion GPTQ de bfp4 usa texto en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix/tt-nn (`tensix_pack.json`, `quant4.json`) en carpetas `bfp4-packed/` y `bfp8-packed/` |

| Carpeta | Formatos | Tamano (MiB) |
|---|---|---:|
| `bfp4-packed/` | Talker attention/MLP bfloat4_b; code predictor y decoder de voz bfloat8_b; cabezas, proyeccion de texto y resto bf16; tiles Tensix | 1967.99 |
| `bfp8-packed/` | Talker, code predictor y decoder de voz attention/MLP bfloat8_b; cabezas, proyeccion de texto y resto bf16; tiles Tensix | 2639.99 |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign sigue la arquitectura de Qwen3-TTS, que combina un modulo Talker (transformer autoregresivo que genera unidades discretas de habla a 12 Hz), un code predictor para refinar las tokens acusticas y un decoder de voz que convierte esas representaciones en audio. La variante aqui publicada conserva esa topologia, pero reorganiza los tensores en tiles Tensix de 32x32 elementos y aplica cuantizacion en bloque flotante (BFP) para que el modelo pueda ejecutarse sobre el motor tt-metal/tt-nn.

El proceso de cuantizacion se documenta en el repositorio `tensix-bfp-gptq` y utiliza GPTQ con texto de calibracion en ingles para la variante `bfp4-packed`. La variante `bfp8-packed` mantiene bfloat8_b en el Talker, mientras que la bfp4 baja a bfloat4_b las capas attention y MLP del Talker, dejando el code predictor y el decoder de voz en bfloat8_b para preservar calidad acustica. El script `check --host` lee los 900 tensores de cada carpeta y verifica su rejilla BFP/bf16. No se detallan en la informacion disponible el numero de tokens de entrenamiento del modelo base ni si hubo fases de RLHF/DPO.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto escrito, con control de voz mediante instrucciones (`--instruct`) que describen estilo, timbre o tono.
- Generacion de audio en formato WAV con tasa de muestreo definida por el decodificador del modelo base.
- Seleccion de idioma explicita mediante `--language` o deteccion automatica por defecto.
- Modo "VoiceDesign": las instrucciones textuales permiten disenar voces sin muestra de referencia.
- Ejecucion en hardware Tenstorrent via `tensix-runner` (v0.2.0 o superior), con backend tt-metal/tt-nn.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada o razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Narracion de contenidos de largo formato en entornos sin GPU: el modelo se ejecuta sobre un chip Blackhole p300c con 34-35.5 W de consumo, lo que permite integrar un narrador TTS en un servidor de bajo consumo para podcasts, articulos o audiolibros.
- Atencion al cliente telefónica o de voz en dispositivos de borde: la capacidad de VoiceDesign por instruccion textual permite generar voces con un timbre concreto y resistente a cambios entre versiones, desplegable en hardware Tenstorrent on-premise.
- Sintesis de voz accesible en terminales o quioscos: la CLI `tensix-runner speak` convierte texto e instruccion en un fichero WAV en un unico comando, lo que simplifica el despliegue en puntos de informacion publica.
- Prototipado de voces para videojuegos o doblaje: el control por descripcion textual permite probar rapidamente variantes de personaje; para iterar sobre el mismo texto, el uso de `bfp8-packed` preserva mas calidad (2639.99 MiB frente a 1967.99 MiB).
- Pruebas de investigacion en cuantizacion BFP y GPTQ sobre aceleradores Tensix: el repositorio publica las rejillas bfloat4_b y bfloat8_b y los scripts de verificacion (`check --host`), utiles para estudiar el impacto de la cuantizacion en TTS.
- Integracion en pipelines offline de generacion de audio bajo demanda: al no requerir GPU NVIDIA, encaja en flotas con acceleradores Tenstorrent y librerias tt-metal/tt-forge existentes.

## Benchmarks y rendimiento

Se han publicado mediciones de rendimiento en un unico chip Tenstorrent Blackhole p300c con `tensix-runner speak` (modo eager, 4 frases en ingles, semilla 0, ajustes de exportacion por defecto, segunda pasada en caliente sin contar carga de pesos):

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio (s) | Consumo del chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 1.5057 | 7.37 | 19.60 | 35.5 |
| `bfp8-packed` | eager | 1.6132 | 7.93 | 19.68 | 34.0 |

No se han publicado resultados de benchmarks de calidad acustica (MOS, WER) ni comparaciones con el modelo base en bf16 en la informacion disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole p300c (un chip es suficiente segun los benchmarks del autor). No se documentan requisitos para Wormhole.
- Tamano de pesos: 1967.99 MiB (`bfp4-packed`) y 2639.99 MiB (`bfp8-packed`), empaquetados en tiles Tensix.
- Software necesario: `tensix-runner` v0.2.0 o superior, y el stack tt-metal/tt-nn/tt-forge para cargar los tiles.
- Opciones de despliegue: CLI `tensix-runner speak` para inferencia directa; el repositorio `tensix-bfp-gptq` permite desempaquetar los tensores a rejillas BFP/bf16 para otras herramientas, aunque no se documentan runners estandar como vLLM, llama.cpp u Ollama para este formato.
- No cabe en GPU de consumo (RTX 4090, etc.) en el formato publicado: los pesos estan empaquetados para Tensix, no para CUDA.
- Latencia y throughput: en Blackhole p300c, RTF de 1.5057 (bfp4) y 1.6132 (bfp8); 7.37 s y 7.93 s hasta el primer audio respectivamente, con 34-35.5 W de consumo del chip. Al ser RTF mayor que 1, la generacion es mas lenta que el tiempo real en este hardware.

## Comparativa con modelos similares

La informacion disponible solo permite comparar entre las dos variantes publicadas por el propio autor y con el modelo base:

| Modelo | Parametros | Contexto | Formatos | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3-TTS-12Hz-1.7B-VoiceDesign Tenstorrent (`bfp4-packed`) | 1.7B | No disponible | Tiles Tensix BFP4/BFP8/BF16 | Apache 2.0 | Blackhole p300c |
| Xylolabs Qwen3-TTS-12Hz-1.7B-VoiceDesign Tenstorrent (`bfp8-packed`) | 1.7B | No disponible | Tiles Tensix BFP8/BF16 | Apache 2.0 | Blackhole p300c |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (base) | 1.7B | No disponible | safetensors (bf16) | Apache 2.0 | GPU/CPU genericos |
| Otros modelos TTS de ~1.7B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de benchmarks que comparen esta variante con otros modelos TTS de tamano similar; los unicos datos numericos son los de RTF y consumo del propio autor.

## Limitaciones y advertencias

- Rendimiento inferior al tiempo real en el hardware medido: RTF de 1.5057 y 1.6132 implica que no es adecuado para voz interactiva en tiempo real con un solo chip p300c salvo que se asuma esa latencia (7-8 s hasta el primer audio).
- La calibracion GPTQ de `bfp4-packed` se realizo con texto en ingles; el comportamiento en otros idiomas con la variante de 4 bits esta documentado como risk de deriva, aunque no se cuantifica.
- Los modos de cuantizacion bfloat4_b y bfloat8_b introducen error numerico adicional respecto al modelo base en bf16, especialmente en la capa Talker, lo que puede afectar a la estabilidad prosodica o a la inteligibilidad en frases largas; no se han publicado metricas de MOS.
- No se documenta la lista de idiomas soportados ni el comportamiento del modo automatico de deteccion de idioma.
- El formato de pesos es propietario del stack Tensix (`tensix_pack.json`, `quant4.json`): no es directamente cargable en frameworks genericos sin des-empaquetar mediante `tensix-bfp-gptq`.
- La licencia Apache 2.0 cubre el codigo y los pesos derivados, pero se deben conservar los avisos de atribucion (el repo incluye un `NOTICE` con los cambios respecto al modelo base).
- Aviso legal del autor: "Independent community project; not affiliated with, endorsed by, or sponsored by Tenstorrent Inc." Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El modelo es un TTS de un solo hablante por instruccion; no se documentan capacidades de clonacion de voz a partir de audio de referencia en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign/tree/5ecdb67327fd37bb2e042aab12ff7391903235d3
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-voicedesign-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
