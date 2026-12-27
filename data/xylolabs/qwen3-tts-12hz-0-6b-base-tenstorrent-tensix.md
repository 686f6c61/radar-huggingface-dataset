# Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix es una version cuantizada del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-Base, publicada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (la arquitectura de NPU propietaria de Tenstorrent, con soporte para chips Blackhole y Wormhole). El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta variante lo adapta al stack de software de Tenstorrent (tt-metal, TT-NN y tt-forge) mediante cuantizacion en bloque con formato de coma flotante por bloques (BFP).

El modelo resuelve la generacion de voz a partir de texto y audio de referencia (text-to-speech con clonacion de voz) ejecutandose en hardware que no es GPU convencional, lo que abre la sintesis de voz en entornos de bajo consumo energeticamente hablando. Con 0,6 mil millones de parametros y una tasa de muestreo de representacion de 12 Hz, esta pensado para despliegues de inferencia energeticamente eficientes.

Su relevancia actual radica en que es una de las primeras distribuciones publicas de un modelo TTS cuantizado especificamente para tensores Tensix, con paquetes de tiles preempaquetados y un runner dedicado (tensix-runner) que permite ejecutar sintesis sobre un chip Blackhole p300c con una potencia de unos 38 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base de sintesis de voz Qwen3-TTS; el paquete describe modulos Talker, code predictor y speech decoder, no se especifica la arquitectura interna) |
| Parametros totales | 0,6B (segun nombre del modelo base: 0.6B) |
| Parametros activos | No es MoE segun la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8), agrupados por bloques; capas residuales en bf16 |
| Idiomas soportados | No disponible como lista; el benchmark incluido usa frases en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles Tensix empaquetados en TT-NN; `tensix_pack.json`, `quant4.json`) |

Detalles adicionales de las dos variantes publicadas:

| Carpeta | Formatos | Tamano (MiB) |
|---|---|---:|
| `bfp4-packed/` | Attention/MLP del Talker en bfloat4_b; code predictor y decoder de voz en bfloat8_b; cabezas, proyeccion de texto, encoder de hablante y resto en bf16; tiles Tensix | 1385,03 |
| `bfp8-packed/` | Attention/MLP del Talker, code predictor y decoder en bfloat8_b; cabezas, proyeccion de texto, encoder de hablante y resto en bf16; tiles Tensix | 1595,03 |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base es un sistema de texto a voz de Qwen (equipo de Alibaba) que opera a 12 Hz, es decir, produce representaciones de audio a 12 fotogramas por segundo. La model card no detalla la arquitectura interna, composicion del dataset de entrenamiento, numero de tokens consumidos ni si se aplico RLHF o DPO.

La adaptacion de Xylolabs introduce cuantizacion en bloque con punto flotante (block floating point, BFP) y posterior calibracion GPTQ para la variante bfp4. En concreto, las capas de atencion y MLP del modulo Talker se cuantizan a bfloat4_b en la variante bfp4, mientras que el code predictor y el decoder de voz usan bfloat8_b; en la variante bfp8 todas esas capas bajan a bfloat8_b. Los tensores se empaquetan en tiles Tensix y se validan mediante una comprobacion `check --host` que relee los 974 tensores de cada carpeta sobre sus rejillas BFP/bf16. La calibracion GPTQ de bfp4 se realizo con texto en ingles, lo que es un parametro tecnico relevante para la calidad resultante.

## Capacidades

- Sintesis de voz directa de texto a audio (pipeline `text-to-speech`).
- Clonacion de voz con audio de referencia (`--ref-audio` y `--ref-text` en el runner).
- Deteccion automatica de idioma y seleccion manual de idioma mediante `--language`.
- Ejecucion sobre NPU Tenstorrent Tensix (chips Blackhole y Wormhole), sin GPU convencional.
- Dos formatos de precision (BFP4 y BFP8) empaquetados en tiles TT-NN.
- Herramienta de linea de comandos (`tensix-runner speak`) para generar archivos WAV.
- No se dispone de informacion sobre soporte de tool calling, agentes o multimodalidad adicional.

## Casos de uso

- Sintesis de voz en dispositivos embarcados con NPU Tenstorrent: el modelo se ejecuta en un chip Blackhole p300c con unos 38 W, lo que lo hace adecuado para entornos de borde con restricciones termicas y energeticas.
- Generacion de locuciones con voz clonada: el flujo `tensix-runner speak ... --ref-audio REF.wav --ref-text ...` permite sintetizar texto con la voz de un hablante de referencia, util para audiolibros personalizados o asistentes con voz propia.
- Evaluacion de infraestructura Tenstorrent: los paquetes preempaquetados en TT-NN y la comprobacion `check --host` de 974 tensores son utiles para validar el stack tt-metal/tt-forge frente a un modelo real antes de desplegar cargas mayores.
- Pipelines de accesibilidad con requisitos de bajo consumo: al soportar deteccion automatica de idioma y ejecucion sin GPU, encaja en produccion de lecturas de pantalla o avisos hablados en entornos de bajo presupuesto energetico.
- Prototipado de integraciones de TTS: la automatizacion indicada con "Quickstart with agents" permite que un agente de programacion instale y ejecute el modelo en un flujo reproducible.
- Inferencia fuera de linea y revision de calidad: la generacion de archivos WAV via CLI y la comparativa entre variantes BFP4 y BFP8 permiten comparar calidad y velocidad en una misma maquina.

## Benchmarks y rendimiento

Unico benchmark publicado en la model card: un chip Tenstorrent Blackhole p300c, mediante `tensix-runner speak`, modo eager, 4 frases en ingles, semilla 0, parametros de exportacion por defecto, segunda pasada en caliente y sin contar la carga de pesos.

| Variante | Modo | RTF en caliente | Primer audio (s) | Audio (s) | Potencia del chip (W) |
|---|---|---:|---:|---:|---:|
| `bfp4-packed` | eager | 1,6465 | 7,14 | 17,36 | 38,2 |
| `bfp8-packed` | eager | 1,6171 | 6,95 | 17,20 | 36,4 |

No se han publicado resultados de benchmarks de calidad del modelo base (por ejemplo, MOS o WER) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Blackhole p300c en los benchmarks publicados; las menciones a Wormhole aparecen como marca registrada, no queda claro en la informacion disponible que esta variante se haya ejecutado en Wormhole).
- VRAM de GPU convencional: no aplica; los paquetes son tiles TT-NN para Tensix y no se distribuyen pesos GGUF ni safetensors de inferencia en GPU.
- Tamano en memoria/disco: 1385,03 MiB para `bfp4-packed` y 1595,03 MiB para `bfp8-packed`.
- Consumo energetico: 38,2 W (bfp4) y 36,4 W (bfp8) medidos en Blackhole p300c.
- Despliegue: `tensix-runner` v0.2.0 o posterior; tambien es posible desempaquetar mediante `tensix-bfp-gptq`.
- Latencia: primer audio en 7,14 s (bfp4) y 6,95 s (bfp8); RTF en caliente 1,6465 y 1,6171 respectivamente (RTF mayor que 1 implica sintesis mas lenta que tiempo real en este modo eager).
- No hay informacion de opciones vLLM, llama.cpp, Ollama ni TGI, que en principio no aplican a un objetivo Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix | 0,6B | no disponible | Tensix (Blackhole p300c medido) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | no disponible en la informacion dada | no disponible en la informacion dada (el modelo base se cita con revision 5d83992436eae1d760afd27aff78a71d676296fc) | Hugging Face |
| Otras variantes cuantizadas para Tensix | no disponible | no disponible | Tensix | no disponible | no disponible |

No hay datos suficientes en la informacion proporcionada para comparar metricas de calidad con alternativas TTS de otros fabricantes.

## Limitaciones y advertencias

- Las ganancias de velocidad de bfp8 sobre bfp4 son pequenas (RTF 1,6171 frente a 1,6465) y el benchmark es de una sola configuracion: 4 frases en ingles, semilla 0, modo eager. No hay evaluacion de calidad objetiva (MOS, WER) publicada.
- El RTF en caliente es mayor que 1 en las dos variantes, es decir, la sintesis no alcanza tiempo real en las condiciones medidas; utiles para procesamiento por lotes, no necesariamente para dialogo en vivo.
- La calibracion GPTQ de bfp4 se ha hecho con texto en ingles, lo que puede degradar la fidelidad en otros idiomas.
- No hay lista de idiomas soportados publicada; la seleccion manual o automatica depende de la deteccion de idioma del modelo base.
- Sesgos conocidos: no se han documentado sesgos en la model card, aunque la sintesis de voz con clonacion conlleva riesgos de suplantacion y uso indebido; la licencia Apache 2.0 no impone restricciones especificas al respecto.
- Aviso de marcas: proyecto de comunidad independiente, no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent.
- Dependencia fuerte del software: requiere `tensix-runner` v0.2.0 o superior y compatibilidad con tt-metal/tt-forge; no se describe portabilidad a GPU.
- El modelo es una conversion de otro modelo base; los cambios respecto al original estan en el archivo NOTICE, que no se incluye en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-Base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base/tree/5d83992436eae1d760afd27aff78a71d676296fc
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-0.6b-base-tenstorrent-tensix/
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
