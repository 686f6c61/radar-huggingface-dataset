# Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16

## Resumen

Supertonic 3 para Tenstorrent Tensix es una redistribucion del modelo de sintesis de voz Supertone/supertonic-3, preparada por Xylolabs para ejecutarse sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila de software TTNN. No se trata de un modelo nuevo, sino de una conversion de los pesos ONNX originales a un paquete de safetensors en BF16 y FP32, junto con componentes cuantizados en BFP8, para que puedan cargarse en hardware Tensix. El objetivo es habilitar inferencia de texto a voz sobre NPUs alternativas a las GPU, algo poco frecuente en el ecosistema.

El modelo base, supertonic-3, es un sistema TTS completo compuesto por cuatro subgrafos: un predictor de duracion, un codificador de texto, un estimador de vectores (la parte generativa propiamente dicha) y un vocoder. El paquete incluye 99.218.647 parametros totales y ocupa unos 0,9 GB en el repositorio, con dos carpetas diferenciadas: `bf16/` (0,20 GB, pesos en BF16/FP32) y `components-bfp8/` (0,69 GB, grupos de componentes en BFP8/BF16).

La relevancia de esta publicacion es fundamentalmente de infraestructura: demuestra que es posible portar un pipeline TTS multi-componente a Tensix manteniendo una fidelidad numerica razonable respecto a los grafos originales en CPU. Es util para equipos que ya trabajan con hardware Tenstorrent y necesitan capacidades de sintesis de voz local, no para quienes buscan un modelo TTS nuevo con mejor calidad o mas idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS multi-componente (predictor de duracion, codificador de texto, estimador de vectores, vocoder); grafos ONNX convertidos a safetensors |
| Parametros totales | 99.218.647 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa texto de entrada; el codificador de texto de los componentes BFP8 trabaja con 64 tokens) |
| Tipos de cuantizacion | BF16, FP32, BFP8 (block floating point de 8 bits), BFP8_B |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (BigScience Open RAIL-M, con restricciones de uso del anexo A); el codigo de conversion es Apache-2.0 |
| Formato de pesos | safetensors (bundle que materializa grafos ONNX); ONNX tras la restauracion |

## Arquitectura y entrenamiento

El modelo base supertonic-3 es un sistema de texto a voz por etapas. El predictor de duracion determina la longitud de cada segmento fonetico; el codificador de texto transforma la entrada linguistica en representaciones; el estimador de vectores genera los marcos latentes (con variantes para 32, 48 y 64 marcos en la carpeta de componentes); y el vocoder convierte esos latentes en audio. Esta publicacion no entrena nada: toma los pesos ONNX de Supertone y los reempaqueta en safetensors con los layouts de grafo originales, de modo que tras ejecutar `convert_supertonic.py --restore` se recuperan ficheros con las mismas interfaces de entrada y salida que los ONNX de origen.

La innovacion tecnica esta en la conversion y el empaquetado para Tensix. La carpeta `bf16/` conserva precision BF16/FP32 y reporta una comparacion numerica frente a los grafos originales en CPU: error L2 relativo de 0 en el predictor de duracion, 0,00975 (SNR 40,22 dB) en el codificador de texto, 0,00848 (SNR 41,43 dB) en el estimador de vectores y 0,04679 (SNR 26,60 dB) en el vocoder. La carpeta `components-bfp8/` ofrece versiones cuantizadas en BFP8 agrupadas por tamano de ventana latente (32, 48 y 64 marcos) y un codificador de texto de 64 tokens, pensadas para ejecucion en NPU. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (texto a audio) mediante el pipeline completo de cuatro etapas.
- Generacion de audio con control de duracion por fonema a traves del predictor de duracion.
- Soporte de distintas longitudes de ventana latente (32, 48 y 64 marcos) en la variante de componentes.
- Ejecucion sobre NPU Tenstorrent Wormhole y Blackhole mediante TTNN.
- Restauracion a ONNX con interfaces originales, compatible con el bucle de sintesis del repositorio base.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente TTS.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Sintesis de voz en servidores con NPU Tenstorrent: equipos que ya tienen Wormhole o Blackhole pueden desplegar TTS local sin GPU, usando la carpeta `bf16/` para maxima fidelidad y `components-bfp8/` para menor huella.
- Generacion de audiolibros o narracion por lotes: el pipeline por etapas permite procesar textos largos segmentando por frases y ajustando la duracion con el predictor, lo que facilita el control del ritmo.
- Asistentes de voz embebidos en infraestructura propia: al ejecutarse sobre aceleradores dedicados, se reduce la dependencia de servicios TTS en la nube y la latencia de red.
- Prototipado de interfaces conversacionales: la restauracion a ONNX permite validar la calidad en CPU antes de portar el mismo pipeline a la NPU, comparando SNR entre ambas ejecuciones.
- Investigacion en cuantizacion para NPU: la carpeta BFP8 con grupos por tamano de ventana sirve como banco de pruebas para medir el impacto de la cuantizacion block floating point en calidad de audio.
- Evaluacion comparativa de hardware: el mismo modelo en CPU (ONNX) y en Tensix permite aislar el efecto del backend en latencia y fidelidad numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MOS, WER, MCD) en la informacion disponible. La unica metrica reportada es la fidelidad numerica de la conversion frente a los grafos originales en CPU:

| Componente | Error L2 relativo | SNR (dB) |
|---|---|---|
| Predictor de duracion | 0 | no disponible |
| Codificador de texto | 0,00975 | 40,22 |
| Estimador de vectores | 0,00848 | 41,43 |
| Vocoder | 0,04679 | 26,60 |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole con la pila TTNN; no esta pensado para GPU convencional en su forma empaquetada.
- VRAM: no aplica; el consumo depende de la memoria SRAM/DRAM de la NPU. El repo pesa 0,9 GB y la carpeta `bf16/` 0,20 GB, lo que da una idea del orden de magnitud de pesos a cargar.
- GPU consumer: no es el objetivo de esta publicacion, aunque la restauracion a ONNX permite ejecutar en CPU con ONNX Runtime.
- Opciones de despliegue: TTNN sobre Tensix para el paquete nativo; ONNX Runtime en CPU tras ejecutar `convert_supertonic.py --restore`; el front-end de texto, las voces y el bucle de sintesis provienen del repositorio original de Supertone.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16 | 99,2 M | no disponible | NPU Tenstorrent Tensix | OpenRAIL-M | Hugging Face, 173 descargas |
| Supertone/supertonic-3 (base) | no disponible en la informacion | no disponible | CPU/GPU via ONNX | no disponible en la informacion | Hugging Face |
| Otros TTS open source (p. ej. Piper, Kokoro) | no disponible en la informacion | no disponible | CPU/GPU | variable | Hugging Face / GitHub |

La comparacion con alternativas TTS genericas no puede cuantificarse con los datos proporcionados; la diferencia principal de esta publicacion es el backend Tensix, no la calidad del modelo.

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad de sintesis es la del supertonic-3 original; esta publicacion solo cambia el empaquetado y el backend.
- La licencia OpenRAIL-M incluye restricciones de uso del anexo A que deben conservarse y hacerse cumplir en cualquier redistribucion posterior; no es una licencia permisiva para uso comercial sin condiciones.
- El vocoder es el componente con mayor degradacion numerica (SNR 26,60 dB), lo que puede traducirse en artefactos audibles frente a la ejecucion en CPU.
- La carpeta BFP8 no incluye comparacion numerica publicada, por lo que se desconoce el impacto en calidad de la cuantizacion de 8 bits.
- Idiomas soportados no documentados; no se debe asumir cobertura multilingue.
- Dependencia de la pila TTNN y del hardware Tensix; el soporte de la comunidad es limitado (0 likes, 173 descargas).
- Riesgo de alucinacion en el sentido de prosodia o pronunciacion incorrecta no evaluado; no hay benchmarks de intelligibility ni de naturalidad.
- El proceso de restauracion requiere una revision concreta del repositorio (`724fb5abbf5502583fb520898d45929e62f02c0b`) y las dependencias torch, numpy, safetensors, ONNX y ONNX Runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Licencia: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/LICENSE
- Codigo de conversion: https://huggingface.co/Xylolabs/supertonic-3-Tenstorrent-Tensix/blob/main/bf16/convert_supertonic.py
- Repositorio de herramientas Tensix BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
