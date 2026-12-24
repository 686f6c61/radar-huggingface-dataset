# Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix

## Resumen

`Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix` es un export cuantizado de `openai/whisper-large-v3-turbo` preparado especificamente para los NPU Tensix de Tenstorrent (arquitectura Blackhole y Wormhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su proposito es permitir la ejecucion de reconocimiento automatico del habla (ASR) directamente sobre aceleradores Tenstorrent usando el runtime `tensix-runner` en lugar de GPU o CPU convencionales.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper large-v3-turbo, con aproximadamente 809 millones de parametros, pero almacena las matrices cuantizadas como tiles nativos TT-NN en formatos de bloque de coma flotante (`bfloat4_b` y `bfloat8_b`). El repositorio ocupa 1,4 GB e incluye dos variantes empaquetadas: `bfp4-packed/` (691,20 MiB) y `bfp8-packed/` (891,20 MiB).

Su relevancia actual es doble: por un lado, demuestra que la cuantizacion a 4 y 8 bits en formato BFP de Tenstorrent puede mantener una calidad de transcripcion equivalente a la del modelo base (1,38 % de WER en LibriSpeech test-clean en ambas variantes); por otro, ofrece tasas de procesamiento en tiempo real de hasta 70,6x sobre un unico chip Blackhole p300c con un consumo de 60,4 W.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base Whisper large-v3-turbo tiene ~809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point, empaquetado en tiles Tensix); LM head y normas en `bf16` |
| Idiomas soportados | No disponibles (la inferencia admite `--language CODE` o deteccion automatica por ventana de 30 s) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles TT-NN (`tensix_pack.json`, `quant4.json`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo` en FP16, un transformer encoder-decoder disenado para reconocimiento automatico del habla con ventanas de audio de 30 segundos y decodificacion autoregresiva. Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento (GPTQ para la variante `bfp4-packed/`, calibrada con 17 clips de desarrollo del dataset FLEURS bajo licencia CC BY 4.0) y reempaqueta las matrices en tiles nativos Tensix.

La variante `bfp4-packed/` cuantiza las FFN del encoder a `bfloat4_b` y mantiene atencion del encoder y atencion/FFN del decoder en `bfloat8_b`; la variante `bfp8-packed/` usa `bfloat8_b` en todo el encoder y decoder. En ambas, la LM head y las capas de normalizacion permanecen en `bf16`. Las matrices cuantizadas se desempaquetan a `bf16` en tiempo de carga mediante `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`. No se documenta en la informacion disponible ningun ajuste por RLHF, DPO ni datos adicionales de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ventanas de 30 segundos.
- Deteccion automatica del idioma por ventana de 30 segundos, o seleccion manual mediante el parametro `--language CODE`.
- Ejecucion en decodificacion trazada (`--kernels`) sobre NPU Tensix mediante `tensix-runner`.
- Inferencia con dos niveles de precision intercambiables (`bfp4-packed/` y `bfp8-packed/`) sin cambio de API.
- No se documentan en la informacion disponible capacidades de traduccion, tool calling, function calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio a 70,6x tiempo real en un chip Blackhole p300c, lo que permite transcribir una hora de audio en menos de un minuto sin depender de servicios en la nube.
- Subtitulado batch en pipelines de medios: la decodificacion trazada con `tensix-runner` y la inferencia por ventanas de 30 s facilitan el procesamiento por lotes de ficheros WAV en un servidor con NPU Tenstorrent.
- Despliegue en entornos con restricciones de consumo energetico: 60,4 W de consumo de chip para la variante `bfp4-packed/` lo hacen adecuado para edge o racks de baja potencia donde una GPU no es viable.
- Evaluacion y prototipado de hardware Tenstorrent: el repositorio sirve como referencia reproducible (WER de 1,38 % en LibriSpeech test-clean) para validar el rendimiento de nuevos firmwares o versiones de `ttnn` y `tensix-runner`.
- Integracion en flujos de accesibilidad: transcripcion de audio en tiempo real para subtitulado de eventos o contenidos grabados con hardware de bajo coste y licencia MIT.
- Investigacion en cuantizacion de bloques: las dos variantes permiten comparar el impacto de `bfloat4_b` frente a `bfloat8_b` en calidad ASR y en tamano de pesos (691,20 MiB frente a 891,20 MiB) con el mismo modelo base.

## Benchmarks y rendimiento

Resultados medidos por el autor en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, `ttnn 0.83.0`, `tensix-runner` del 2026-12-18 y `tensix-kernels` del 2026-12-17) sobre 40 clips de LibriSpeech `test-clean` (362,0 s de audio), decodificacion trazada con `--kernels`, RTF en ventana caliente de 30 s y potencia medida con TT-KMD `hwmon`:

| Carpeta | RTF trazado (40 clips) | RTF ventana caliente 30 s | WER LibriSpeech | Potencia de chip | Carga (s) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 0,0266 | 0,0142 (70,6x RT) | 1,38 % | 60,4 W | 7,7 |
| `bfp8-packed/` | 0,0273 | 0,0144 (69,4x RT) | 1,38 % | 60,6 W | 8,1 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos o frente al Whisper large-v3-turbo original en FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como VRAM porque el modelo se ejecuta en memoria de chip NPU Tenstorrent, no en GPU; el paquete `bfp4-packed/` ocupa 691,20 MiB en disco y el `bfp8-packed/` 891,20 MiB.
- GPU recomendadas: no aplica; el export esta empaquetado para NPU Tensix (Blackhole p300c y, segun los tags, tambien Wormhole) y requiere el runtime `tensix-runner` v0.2.0 o superior.
- Compatibilidad en GPU de consumo: no documentada en la informacion proporcionada; los pesos no estan en formato estandar safetensors de PyTorch, por lo que no son cargables directamente con `transformers`, `llama.cpp` ni `Ollama`.
- Opciones de despliegue: `tensix-runner` (linea de comandos: `tensix-runner transcribe <carpeta> FILE.wav [--language CODE]`), con soporte de decodificacion trazada `--kernels`. No se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 70,6x tiempo real en ventana caliente de 30 s con `bfp4-packed/` y 69,4x con `bfp8-packed/`; tiempo de carga de 7,7 s y 8,1 s respectivamente.
- Consumo: 60,4 W y 60,6 W de chip respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia | WER LibriSpeech test-clean |
|---|---|---|---|---|---|---|
| Xylolabs whisper-large-v3-turbo-Tenstorrent-Tensix (`bfp4-packed/`) | no disponible (base ~809 M) | 30 s por ventana | Tiles TT-NN `bfloat4_b`/`bfloat8_b` | NPU Tenstorrent Tensix | MIT | 1,38 % |
| Xylolabs whisper-large-v3-turbo-Tenstorrent-Tensix (`bfp8-packed/`) | no disponible (base ~809 M) | 30 s por ventana | Tiles TT-NN `bfloat8_b` | NPU Tenstorrent Tensix | MIT | 1,38 % |
| openai/whisper-large-v3-turbo (FP16) | ~809 M (no verificado en la informacion proporcionada) | 30 s por ventana | safetensors estandar | GPU/CPU | MIT | no disponible en la informacion proporcionada |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye comparativas con modelos ASR alternativos (por ejemplo, distil-whisper o variantes cuantizadas en GGUF), por lo que el contraste se limita a las dos variantes del propio export y al modelo base.

## Limitaciones y advertencias

- El modelo solo puede ejecutarse en NPU Tenstorrent Tensix; no es compatible de forma directa con GPU, CPU ni runtimes estandar como `transformers`, `llama.cpp` o `Ollama`.
- Requiere `tensix-runner` v0.2.0 o superior y versiones concretas de `ttnn` y kernels; los benchmarks se midieron con versiones especificas (2026-12-17 y 2026-12-18), por lo que los resultados pueden variar con otras versiones.
- Los pesos cuantizados en `bfloat4_b` provienen de calibracion GPTQ con solo 17 clips de desarrollo de FLEURS, una muestra reducida que puede no representar dominios acusticos diversos (ruido, acentos fuertes, jerga).
- El WER de 1,38 % se ha medido exclusivamente en LibriSpeech `test-clean`, un corpus de lectura en ingles; no hay datos publicados en la informacion disponible sobre otros idiomas o condiciones ruidosas.
- Sesgos: no se documentan analisis de sesgos en la informacion proporcionada; hereda los del modelo base Whisper, cuyo dataset de entrenamiento no se detalla en esta ficha.
- Riesgo de alucinacion: el modelo puede generar transcripciones plausibles pero incorrectas en audio de baja calidad o silencios, comportamiento conocido de la familia Whisper y no evaluado en este export.
- La licencia MIT permite uso comercial sin restricciones, siempre que se mantengan los avisos de copyright y la lista de cambios en `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de datos de descargas ni de adopcion de la comunidad (0 descargas, 0 likes en el momento de la consulta), lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Revision concreta del modelo base referenciada: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Runtime de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-tenstorrent-tensix/
- Dataset de calibracion (FLEURS): https://huggingface.co/datasets/google/fleurs
