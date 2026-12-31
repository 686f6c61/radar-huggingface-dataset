# Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix

## Resumen

Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix es una cuantizacion de los pesos de Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign, un modelo de sintesis de voz (text-to-speech) de 1.7B parametros, preparada especificamente para ejecutarse en aceleradores NPU de Tenstorrent con arquitectura Tensix. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.

El modelo resuelve el problema de ejecutar un TTS neural de calidad media-alta en hardware alternativo a GPU, usando formatos de punto flotante por bloques (block-floating-point) propios de Tensix: bfloat4_b y bfloat8_b. Se distribuye en dos carpetas empaquetadas (`bfp4-packed` y `bfp8-packed`) con tiles TT-NN listos para cargar mediante `tensix-runner` (v0.4.0 o superior). La relevancia actual es que permite desplegar TTS en chips Blackhole p300c con un consumo de 34-35 W, lo que abre la puerta a inferencia de voz en entornos con restricciones termicas o energeticas.

El modelo base tiene 1.7B parametros y una frecuencia de muestreo de 12 Hz en el tokenizador de audio, con capacidad de diseno de voz por instruccion textual (`--instruct`). El repo ocupa 3.6 GB en total, repartidos entre las dos variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para TTS (talker + code predictor + decoder de voz); rasgos de MoE (activacion selectiva de expertos) no confirmados en la informacion disponible |
| Parametros totales | 1.7B (heredados del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4 GCCQ), bfloat8_b (BFP8), bf16 para cabezales y proyeccion de texto |
| Idiomas soportados | no disponibles en la informacion del repo; el modelo base es multilingue pero el detalle no se especifica aqui |
| Licencia | apache-2.0 |
| Formato de pesos | Tensix tiles empaquetados (`tensix_pack.json`, `quant4.json`); safetensors como tag del repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-VoiceDesign es un sistema de sintesis de voz que combina un modelo "talker" (generador de tokens de audio a 12 Hz), un "code predictor" que refine el codigo discreto de audio y un "speech decoder" que convierte esos tokens en forma de onda. La cuantizacion de Xylolabs no reentrena el modelo: aplica GPTQ con formatos block-floating-point especificos de Tenstorrent Tensix. En la variante `bfp4-packed`, las capas de atencion y MLP del talker usan bfloat4_b, mientras que el code predictor y el decoder usan bfloat8_b; cabezales, proyeccion de texto y el resto se mantienen en bf16. En `bfp8-packed` todo el bloque talker/code predictor/decoder usa bfloat8_b.

La calibracion GPTQ para `bfp4-packed` se realizo con texto en ingles, lo que puede afectar a la calidad en otros idiomas. Los cambios respecto al modelo base estan documentados en `NOTICE`. El repo incluye 900 tensores por carpeta y una comprobacion `--host` para verificar la reconstruccion de los tensores en sus rejillas BFP/bf16.

## Capacidades

- Generacion de voz a partir de texto en castellano u otros idiomas (sintesis text-to-speech).
- Control de estilo y timbre mediante instrucciones en lenguaje natural (`--instruct "DESCRIPTION"`), lo que permite disenar la voz sin muestras previas.
- Seleccion de idioma explicita con `--language` o deteccion automatica.
- Salida a fichero WAV.
- Integracion con `oTensix` bajo el alias `qwen3-tts:1.7b-voicedesign`.
- Ejecucion en chips Blackhole p300c de Tenstorrent mediante `tensix-runner`.
- Capacidad multilingue heredada del modelo base (detalle de idiomas y cobertura no disponible).

## Casos de uso

- Generacion de locuciones para contenido en entornos sin GPU: en una estacion con una Blackhole p300c y 35 W de consumo, se puede sintetizar voz para audiolibros o podcasts sin equipo NVIDIA.
- Diseno de voces personalizadas por prompt: creacion de voces sinteticas para personajes o marcas usando la flag `--instruct`, integrandolo en un flujo de produccion de audio.
- Investigacion sobre cuantizacion block-floating-point: estudiar la degradacion de calidad de TTS al pasar de bf16 a bfloat4_b/bfloat8_b usando el par de carpetas BFP4/BFP8 y el benchmark RTF publicado.
- Prototipado en hardware no-GPU: despliegue en entornos de borde o laboratorios con aceleradores Tenstorrent para comparar latencias (RTF 1.5057 en BFP4 frente a 1.6132 en BFP8).
- Pruebas de regresion de firmware TT-Metal/TT-NN: validar kernels con un modelo TTS real y su verificacion de 900 tensores por variante.
- Integracion en agentes de codigo: el prompt de "Quickstart with agents" permite que un agente autonomo descargue los pesos, compile kernels y ejecute `tensix-runner speak` sin supervision humana.

## Benchmarks y rendimiento

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio total (s) | Potencia del chip (W) |
|---|---|---:|---:|---:|---:|
| bfp4-packed | eager | 1.5057 | 7.37 | 19.60 | 35.5 |
| bfp8-packed | eager | 1.6132 | 7.93 | 19.68 | 34.0 |

Medido en un chip Blackhole p300c individual con `tensix-runner speak`, modo eager, 4 frases en ingles, semilla 0, ajustes de exportacion por defecto, segunda pasada en caliente y sin contar la subida de pesos. RTF > 1 indica sintesis mas lenta que tiempo real en ese ajuste. No se publican resultados de calidad (MOS, WER) ni benchmarks tipicos tipo MMLU o HumanEval porque no aplican a un modelo TTS.

## Requisitos de hardware

- Acelerador obligatorio: Tenstorrent Blackhole p300c (arquitectura Tensix) para ejecucion directa; la verificacion `--host` puede hacerse en CPU.
- Unidades: cada variante empaquetada se carga en una unica p300c segun los benchmarks publicados.
- VRAM/DRAM del chip: 1967.99 MiB (bfp4) y 2639.99 MiB (bfp8) de pesos empaquetados; no se indica memoria adicional de activaciones requerida.
- No compatible con GPU NVIDIA ni Apple Silicon en esta distribucion; el formato Tensix tiles no es un GGUF ni un safetensors estandar cargable por vLLM/llama.cpp/Ollama/TGI.
- Despliegue: `tensix-runner` v0.4.0 o superior, `oTensix`, y `tensix-bfp-gptq` para desempaquetar; la primera ejecucion compila kernels y tarda mas.
- Consumo energetico: 34.0-35.5 W de chip durante la sintesis.
- Throughput: RTF 1.5057 (BFP4) y 1.6132 (BFP8) en caliente con ajustes eager; latencia hasta primer audio 7.37 s y 7.93 s respectivamente en el mismo entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix | 1.7B | no disponible | RTF 1.51/1.61 en Blackhole p300c | apache-2.0 | HF, 0 descargas |
| Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign (modelo base) | 1.7B | no disponible | Depende del backend (GPU/CPU) | apache-2.0 | HF oficial |
| Otros TTS abiertos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

Las alternativas TTS cuantificadas para NPU no-GPU no tienen equivalente publicado en la informacion disponible; la comparativa se limita al modelo base y al derivado para Tensix.

## Limitaciones y advertencias

- La cuantizacion BFP4/BFP8 puede degradar la fidelidad de la voz respecto al modelo base en bf16; no se aportan datos de calidad (MOS, WER) para cuantificar la perdida.
- La calibracion GPTQ de `bfp4-packed` se hizo solo con texto en ingles, por lo que la calidad en castellano u otros idiomas no esta validada y puede empeorar.
- RTF > 1 en modo eager: la sintesis es mas lenta que tiempo real, por lo que no sirve para escenarios interactivos de baja latencia en la configuracion medida (7.37 s hasta primer audio).
- Requiere hardware Tenstorrent Tensix especifico (Blackhole p300c); no es portable a GPU convencional sin reexportar el modelo base.
- Repo comunitario con 0 descargas y 0 likes: madurez y soporte a largo plazo no garantizados.
- El modelo base puede heredar sesgos de voz (acentos, genero) del dataset de entrenamiento de Qwen3-TTS, no detallado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero marca Tenstorrent/Tensix/Blackhole/Wormhole con sus titulares; el proyecto es independiente y no afiliado.
- Los cambios respecto al modelo base se documentan en `NOTICE`; conviene revisarlo antes de componer en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-VoiceDesign-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- Modelo base, revision: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign/tree/5ecdb67327fd37bb2e042aab12ff7391903235d3
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-voicedesign-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
