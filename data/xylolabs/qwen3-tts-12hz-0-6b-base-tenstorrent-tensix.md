# Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz (text-to-speech) Qwen3-TTS-12Hz-0.6B-Base de Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitecturas Blackhole y Wormhole). El modelo original es un sistema TTS de 0,6 mil millones de parametros con una frecuencia de operacion de 12 Hz, disenado para convertir texto en audio de forma autonoma.

La relevancia de esta variante radica en que traslada un modelo TTS de tamano medio a un formato de pesos especifico para NPUs de Tenstorrent, empleando cuantizacion en bloque de punto flotante (block-floating-point, BFP) con formatos bfloat4_b y bfloat8_b, y tiles Tensix empaquetados. Se distribuye en dos carpetas (`bfp4-packed/` y `bfp8-packed/`) con distintos niveles de precision, lo que permite elegir entre menor huella de memoria y mayor fidelidad numerica.

El repositorio ocupa 1,9 GB y se publica bajo licencia Apache 2.0. No se dispone de informacion sobre idiomas soportados ni sobre el rendimiento del modelo original en benchmarks estandar; los unicos datos de rendimiento publicados corresponden a la inferencia en un chip Blackhole p300c.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en transformer con "talker", "code predictor" y "speech decoder" (detalles de capas no disponibles) |
| Parametros totales | 0,6B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en bloque; bf16 para cabezales, proyeccion de texto y encoder de hablante |
| Idiomas soportados | no disponible (la model card menciona seleccion de idioma con `--language`, por defecto automatico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); 974 tensores por carpeta |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-Base es un sistema de sintesis de voz de 0,6B de parametros que, segun la model card, se compone de al menos tres modulos diferenciados: un "talker" (generador principal), un "code predictor" (predictor de tokens de codigo de audio) y un "speech decoder" (decodificador de audio), ademas de cabezales, una proyeccion de texto y un encoder de hablante. La denominacion "12Hz" indica la tasa de generacion de tokens de audio (12 tokens por segundo). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO) del modelo base.

La adaptacion de Xylolabs aplica cuantizacion GPTQ con calibracion en texto en ingles para la variante `bfp4-packed/`. En `bfp4-packed/`, la atencion y el MLP del talker usan bfloat4_b, mientras que el code predictor y el speech decoder usan bfloat8_b; el resto de componentes permanece en bf16. En `bfp8-packed/`, talker, code predictor y speech decoder usan bfloat8_b en atencion y MLP, con el resto en bf16. Los pesos se empaquetan en tiles Tensix y se cargan mediante `tensix-runner` o se desempaquetan con `tensix-bfp-gptq`. La herramienta `check --host` verifica la lectura de los 974 tensores de cada carpeta sobre sus rejillas BFP/bf16.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con condicionamiento por audio de referencia y texto de referencia (clonacion de voz).
- Seleccion de idioma explicita mediante `--language` o deteccion automatica.
- Generacion de audio en formato WAV como salida.
- Ejecucion en NPUs Tenstorrent Tensix (Blackhole y Wormhole) mediante `tensix-runner`.
- Dos niveles de precision seleccionables (BFP4 y BFP8) para equilibrar calidad y consumo de memoria.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision u otras modalidades.

## Casos de uso

- Sintesis de voz en dispositivos perifericos con NPU Tenstorrent: el modelo puede ejecutarse en un chip Blackhole p300c con un consumo de 34,5 W (BFP4) o 41,1 W (BFP8), lo que lo hace adecuado para sistemas embebidos o servidores de bajo consumo que requieran TTS local.
- Clonacion de voz para asistentes personalizados: la interfaz `speak` acepta audio de referencia (`--ref-audio`) y su transcripcion (`--ref-text`), permitiendo generar locuciones con una voz concreta en aplicaciones de accesibilidad o narracion.
- Generacion de audiolibros y contenido narrado: el modelo convierte texto en audio WAV, apto para pipelines de produccion de contenido donde se prefiera inferencia local frente a servicios en la nube.
- Integracion en sistemas de atencion al cliente con requisitos de privacidad: al ejecutarse en hardware local sin dependencia de APIs externas, el audio no sale del entorno del operador.
- Prototipado de interfaces de voz en investigacion: la variante BFP4 reduce el peso a 1385 MiB, facilitando experimentos rapidos en placas Tenstorrent con memoria limitada.
- Evaluacion de cuantizacion BFP en cargas de trabajo TTS: la disponibilidad de dos carpetas (BFP4 y BFP8) permite comparar fidelidad y velocidad (RTF 2,65 frente a 3,14 en Blackhole p300c) para decidir el compromiso adecuado en produccion.
- Sistemas de anuncios y senalizacion en entornos industriales: la baja latencia de primer audio (11,51 s en BFP4 para frases en ingles) y el consumo contenido permiten desplegar TTS en equipos con NPU dedicada.

## Benchmarks y rendimiento

Unicos datos publicados en la model card (chip Tenstorrent Blackhole p300c, modo eager, 4 frases en ingles, semilla 0, segunda pasada en caliente, sin contar la carga de pesos):

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio (s) | Potencia del chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 2,6544 | 11,51 | 17,36 | 34,5 |
| `bfp8-packed` | eager | 3,1379 | 13,48 | 17,20 | 41,1 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MOS de calidad de audio, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 1385,03 MiB para `bfp4-packed/` y 1595,03 MiB para `bfp8-packed/` (tamano de los pesos empaquetados).
- Hardware objetivo: NPUs Tenstorrent Tensix, con benchmarks publicados en un unico chip Blackhole p300c. La model card menciona tambien Wormhole como arquitectura Tensix.
- No se dispone de informacion sobre ejecucion en GPU consumer (RTX 4090, etc.) ni en GPU de datacenter (A100, H100); el formato de pesos esta empaquetado en tiles Tensix y requiere `tensix-runner` o desempaquetado previo con `tensix-bfp-gptq`.
- Despliegue: `tensix-runner speak` (repositorio https://github.com/XylolabsInc/tensix-runner, commit `e4361257` o posterior). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks, RTF de 2,65 (BFP4) y 3,14 (BFP8); primer audio a 11,51 s y 13,48 s respectivamente; 17,36 s y 17,20 s de audio generado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix (este) | 0,6B | no disponible | RTF 2,65-3,14 en Blackhole p300c | Apache 2.0 | Hugging Face, pesos Tensix |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Otras variantes TTS de 0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- La cuantizacion GPTQ de `bfp4-packed/` se calibro con texto en ingles, lo que puede degradar la calidad en otros idiomas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en TTS, artefactos o pronunciacion incorrecta) ni evaluaciones de calidad perceptual (MOS).
- El modelo esta empaquetado en tiles Tensix y no es directamente cargable en frameworks estandar como PyTorch o transformers sin desempaquetado previo.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios respecto al modelo base.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Los benchmarks publicados son limitados (4 frases en ingles, una sola pasada, semilla 0) y no cubren otros idiomas, longitudes de texto ni condiciones de carga.
- No se dispone de informacion sobre la longitud maxima de texto de entrada ni sobre el contexto del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base/tree/5d83992436eae1d760afd27aff78a71d676296fc
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
