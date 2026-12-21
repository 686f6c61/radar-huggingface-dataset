# Xylolabs/Qwen3-ASR-0.6B-DX-M1

## Resumen

Xylolabs/Qwen3-ASR-0.6B-DX-M1 es un paquete cuantizado en INT8 del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, empaquetado en el formato DXNN v9 de Xylolabs para su ejecucion sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base es un sistema ASR de 0,6 mil millones de parametros que combina un codificador de audio Conv2d/Transformer con un decodificador de texto derivado de la familia Qwen3.

El paquete cubre tanto el codificador de audio como el decodificador de texto en 319 grafos NPU, con un consumo residente de 1,156 GiB en la NPU DX-M1 (0,181 GiB para audio y 0,975 GiB para texto). Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo ASR completo en hardware de borde con aceleracion NPU dedicada, manteniendo una tasa de error de palabras del 0,00% frente a la referencia FP32 en la prueba reportada por el autor.

La distribucion se publica bajo licencia Apache 2.0, heredada del modelo base, y esta orientada a desarrolladores que integren transcripcion de voz en dispositivos con NPU DX-M1, no a inferencia en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Conv2d/Transformer + decodificador de texto Qwen3 |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea --ctx 512) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (grafos NPU para DEEPX DX-M1); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-ASR-0.6B: un codificador de audio basado en bloques Conv2d y Transformer que procesa espectrogramas mel de 128 bins, y un decodificador de texto Qwen3 que genera la transcripcion. En este paquete de Xylolabs, ambos componentes se han convertido a grafos DXNN v9 cuantizados a INT8 para ejecutarse en la NPU DEEPX DX-M1, repartidos en 319 grafos con 1,156 GiB de memoria residente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La innovacion tecnica principal de este paquete es el proceso de cuantizacion INT8 y la compilacion a grafos DXNN para NPU de borde, con una fidelidad reportada de coseno 0,993000 en el codificador de audio respecto a la referencia FP32. El uso de tokens de audio splice (token 151676) permite insertar las representaciones de audio en la secuencia de entrada del decodificador de texto.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto a partir de espectrogramas mel de 128 bins.
- Procesamiento de audio mediante codificador Conv2d/Transformer con cuantizacion INT8.
- Generacion de texto autoregresiva con el decodificador Qwen3.
- Ejecucion en NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime.
- Soporte de prefill con contexto configurable (el ejemplo usa --ctx 512 y --max-new 96).
- No se dispone de informacion sobre tool calling, function calling, capacidades de agentes, modo de razonamiento extendido, vision ni audio de salida.

## Casos de uso

- Transcripcion de voz en dispositivos de borde: el paquete esta disenado para ejecutarse en tarjetas NPU DX-M1 (M.2, PCIe Gen3 x4), lo que permite integrar ASR en equipos embebidos o industriales sin GPU dedicada, con un factor de tiempo real de 0,1710 en la prueba reportada.
- Subtitulado y dictado en tiempo real: con una latencia de extremo a extremo de 1.891,62 ms para un audio de 11,065 s, el modelo es adecuado para aplicaciones de transcripcion casi en tiempo real en localizaciones con requisitos de privacidad.
- Asistentes de voz embebidos: el decodificador de texto Qwen3 puede generar respuestas o comandos a partir de la transcripcion, integrándose en flujos de control por voz en dispositivos con NPU.
- Procesamiento de audio en entornos con restricciones de conectividad: al ejecutarse en hardware local, permite transcribir grabaciones sin enviar datos a la nube, relevante en sanidad, industria o defensa.
- Pipelines de accesibilidad: integracion en aplicaciones de ayuda a personas con discapacidad auditiva que requieran transcripcion local de conversaciones en dispositivos de bajo consumo.
- Analisis de llamadas y reuniones en sistemas embebidos: el bajo consumo de memoria residente (1,156 GiB) permite desplegar transcripcion en equipos con recursos limitados, procesando grabaciones por lotes mediante el runtime dx-open-runtime.

## Benchmarks y rendimiento

Datos medidos por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1-open 3.0.0, mediana de 10 ejecuciones sobre una locucion de 11,065 s de LibriSpeech test-clean (144 tokens de audio, 36 tokens de salida):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 1,156 GiB (0,181 GiB audio + 0,975 GiB texto) |
| Latencia del codificador de audio (11,065 s) | 351,85 ms (factor de tiempo real 0,0318) |
| TTFT / velocidad de decodificacion de texto | 522,61 ms / 35,47 tokens por segundo |
| Latencia de transcripcion extremo a extremo | 1.891,62 ms (factor de tiempo real 0,1710) |
| Coseno del codificador de audio frente a FP32 | 0,993000 |
| WER de transcripcion frente a FP32 y verdad | 0,00% (36/36 tokens exactos) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en GPU; el paquete requiere 1,156 GiB de memoria residente en la NPU DX-M1.
- GPU recomendadas: no aplica; el formato DXNN v9 esta orientado exclusivamente a NPU DEEPX DX-M1.
- Compatibilidad con GPU de consumo: no disponible; el paquete no esta pensado para ejecutarse en GPU convencionales.
- Opciones de despliegue: runtime dx-open-runtime (repositorio XylolabsInc/dx-open-runtime), con los binarios qwen3_asr_enc y dxm1_new_rt compilados desde las fuentes src/qwen3_asr_enc.cpp y src/dxm1_new_rt.cpp.
- Latencia y throughput estimados: latencia extremo a extremo de 1.891,62 ms y 35,47 tokens por segundo en decodificacion de texto sobre DX-M1 (datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-0.6B-DX-M1 | 0,6 B | no disponible | Apache 2.0 | DXNN v9 / NPU DX-M1 | Cuantizado INT8, 1,156 GiB residentes |
| Qwen/Qwen3-ASR-0.6B | 0,6 B | no disponible | Apache 2.0 | Pesos originales (no detallado) | Modelo base sin cuantizar |
| Otros modelos ASR de 0,6 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia de hardware: el paquete solo es ejecutable en NPU DEEPX DX-M1 con el runtime dx-open-runtime; no es portable a GPU ni a CPU sin reconversion.
- Idiomas soportados: no se especifican en la informacion disponible, por lo que no se puede garantizar cobertura multilingue.
- Longitud de contexto: no se documenta el maximo del modelo base; el ejemplo de uso emplea --ctx 512, lo que sugiere ventanas cortas en la configuracion de referencia.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion en transcripcion para este paquete; el WER de 0,00% corresponde a una unica locucion de prueba.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE del proyecto.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la documentacion de benchmarks se limita a una locucion; conviene validar el rendimiento en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
