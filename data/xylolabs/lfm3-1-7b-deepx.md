# Xylolabs/LFM3-1.7B-DEEPX

## Resumen

LFM3-1.7B-DEEPX es una conversion del modelo base LiquidAI/LFM3-1.7B a grafos DXNN cuantizados para la NPU DEEPX DX-M1, publicada por Xylolabs (XylolabsInc) bajo el runtime abierto dx-open-runtime. El problema que resuelve es ejecutar un modelo de lenguaje de 1,7 mil millones de parametros en hardware de borde basado en NPU en lugar de GPU, con un consumo de memoria de dispositivo de 2,41 GiB distribuido en 221 grafos y una latencia medida de 268 ms hasta el primer token y 40,1 ms por token (24,9 tokens por segundo) en una tarjeta DX-M1 M.2 sobre PCIe Gen3 x4.

La relevancia actual es la aparicion de runtimes y formatos especificos de NPU que permiten inferencia de LLM en dispositivos de borde con presupuesto termico y de memoria muy limitado. El modelo conserva la licencia original LFM Open License v1.0 de LiquidAI y se distribuye como pesos cuantizados a 6 bits con GPTQ, salvo las proyecciones de atencion y convolucion del prompt a 8 bits y los embeddings, que permanecen en BF16 en el host.

La ficha se publica el 14 de diciembre de 2026 (ultima actualizacion el 23 de diciembre de 2026) con 0 descargas y 0 likes, lo que indica un lanzamiento muy reciente sin adopcion registrada en el Hub. El repositorio ocupa 3,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/LFM3-1.7B compilado a grafos DXNN para NPU DEEPX DX-M1; la arquitectura interna del modelo base no se detalla en la model card |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo y el modelo base) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la card referencia grafos de prompt de 128 filas y 128 tokens de salida greedy) |
| Tipos de cuantizacion | 6 bits GPTQ en pesos; 8 bits en proyecciones de atencion y convolucion del prompt; embeddings en BF16 en host |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-1.7B) |
| Formato de pesos | Grafos DXNN (DX-M1) y artefacto pack con tokenizer.json, consumidos por dx-open-runtime; tamano del repo 3,1 GB |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado desde cero, sino una cuantizacion y compilacion del modelo base LiquidAI/LFM3-1.7B (revision `f382538cba9c`) a grafos DXNN ejecutables en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. La card indica que los pesos estan cuantizados a 6 bits con GPTQ, con la excepcion de las proyecciones de atencion y convolucion empleadas en la ruta de prompt, que se mantienen a 8 bits, y de los embeddings, que permanecen en BF16 en el lado del host.

La ruta de ejecucion distingue grafos de prompt (128 filas) y grafos de decodificacion, con 221 grafos en total y 2,41 GiB de memoria de dispositivo. Segun la model card, la divergencia KL frente a FP32 es de 0,036 en chat y 0,047 en WikiText-2 en la ruta de decodificacion, y la coincidencia Top-1 frente a FP32 es del 92,7 % en chat y del 88,2 % en WikiText-2; los grafos de prompt obtienen 0,028 y 0,031 de KL. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que deben consultarse en la ficha del modelo original de LiquidAI.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (la medicion oficial usa 128 tokens de salida).
- Inferencia por lotes de tamano 1 en NPU DX-M1 con decodificacion asistida por 221 grafos DXNN.
- Ruta de prompt opcionalmente acelerada mediante grafos de 128 filas (`--prefill`), frente a procesamiento token a token sin esa bandera.
- Ejecucion con el runtime abierto dx-open-runtime mediante la herramienta `dx_open_llm`, con reparto del lado host en varios hilos (`--threads 4`) y sondeo activo configurable (`--spin-us 2000`).
- Modo `--fast` que requiere el driver dxm1-open.
- Capacidad multilingue: no disponible.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Asistente local en dispositivo de borde con NPU: desplegar el modelo en un equipo con tarjeta DX-M1 M.2 para generar respuestas en lotes de 1 con un TTFT de 268 ms y 24,9 tokens por segundo, adecuado para asistentes conversacionales de baja concurrencia donde no hay GPU disponible.
- Clasificacion y etiquetado de texto en el propio dispositivo: aprovechar la generacion de texto corta (menos de 128 tokens) para tareas de resumen, extraccion o etiquetado sin enviar datos a la nube, con 2,41 GiB de memoria de dispositivo.
- Prototipado de pipelines de LLM en hardware DEEPX: validar la integracion de dx-open-runtime y dx-open-suite antes de invertir en desarrollo propio, usando la guia del Model Zoo de Xylolabs como referencia.
- Evaluacion comparativa de cuantizacion en NPU: usar los datos de divergencia KL (0,036 en chat, 0,047 en WikiText-2) y coincidencia Top-1 (92,7 % y 88,2 %) como linea base para comparar otras configuraciones de cuantizacion sobre el mismo modelo base.
- Generacion en entornos con presupuesto termico restringido: la medicion se realizo sobre 4 ejecuciones iniciadas a 70 °C o menos en un host Ryzen 5 9600X, lo que permite dimensionar el comportamiento en carcasas cerradas o ventilacion pasiva.
- Investigacion en inferencia de borde: servir como caso reproducible de cuantizacion GPTQ de 6 bits con atencion y convolucion a 8 bits para estudiar el equilibrio entre precision numerica y latencia en NPU.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento y fidelidad numerica del autor, realizadas en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.8.1) con host Ryzen 5 9600X, driver dxm1-open 3.2.2 y dx-open-runtime v0.5.0, con 128 tokens de prompt y 128 tokens greedy, batch 1, media de 4 ejecuciones:

| Metrica | Valor |
|---|---:|
| Tiempo hasta el primer token | 268 ms |
| Tiempo por token de salida | 40,1 ms (24,9 tokens/s) |
| Memoria de dispositivo | 2,41 GiB (221 grafos) |
| Divergencia KL vs FP32 (chat / WikiText-2) | 0,036 / 0,047 |
| Coincidencia Top-1 vs FP32 (chat / WikiText-2) | 92,7 % / 88,2 % |
| Divergencia KL de grafos de prompt (chat / WikiText-2) | 0,028 / 0,031 |
| Tiempo hasta el primer token con un solo hilo | 303 ms |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. Las cifras anteriores son de fidelidad frente a FP32 y rendimiento en el dispositivo, no de calidad de tarea.

## Requisitos de hardware

- Memoria de dispositivo estimada: 2,41 GiB en la NPU DX-M1 para los 221 grafos.
- Acelerador requerido: NPU DEEPX DX-M1, en formato de tarjeta M.2 conectada por PCIe Gen3 x4. No se indica compatibilidad con otros aceleradores.
- GPU: no aplica; el artefacto se ejecuta en NPU, no en GPU NVIDIA o AMD. No cabe en GPU de consumo porque el formato de destino son grafos DXNN.
- CPU host: el ejemplo de la card usa 4 hilos (`--threads 4`); la medicion de referencia se hizo en un Ryzen 5 9600X. Con un hilo, el tiempo hasta el primer token sube a 303 ms.
- Drivers y runtime: driver dxm1-open 3.2.2, firmware 2.8.1 (las mediciones de KL usan firmware 2.7.6), dx-open-runtime v0.5.0. El modo `--fast` exige el driver dxm1-open.
- Opciones de despliegue: exclusivamente dx-open-runtime mediante la herramienta `dx_open_llm`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 268 ms hasta el primer token y 40,1 ms por token (24,9 tokens/s) con prefill por grafos de 128 filas, batch 1 y configuracion `--fast --spin-us 2000`.

## Comparativa con modelos similares

No se dispone de datos para comparar con otras cuantizaciones ni con otros artefactos para la misma NPU. La referencia directa es el modelo base de LiquidAI:

| Modelo | Parametros | Formato | Acelerador | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Xylolabs/LFM3-1.7B-DEEPX | 1,7B | DXNN con GPTQ 6 bits | NPU DX-M1 | LFM Open License v1.0 | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B | 1,7B | Pesos originales del modelo base (no detallado en la card) | GPU/CPU (no detallado) | LFM Open License v1.0 | Hugging Face |
| Otros modelos comparables de 1-2B en NPU | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El artefacto esta atado a la NPU DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU, CPU ni otros aceleradores sin una nueva cuantizacion y compilacion.
- La ruta de decodificacion pierde fidelidad numerica frente a FP32: divergencia KL de 0,036 en chat y 0,047 en WikiText-2, con coincidencia Top-1 del 92,7 % y 88,2 %, respectivamente. Para tareas sensibles a la precision conviene validar la salida.
- No hay informacion sobre idiomas soportados, datos de entrenamiento, sesgos ni riesgo de alucinacion del modelo base en esta ficha; deben consultarse en la card de LiquidAI/LFM3-1.7B.
- La licencia LFM Open License v1.0 ("other") impone condiciones propias de LiquidAI que deben revisarse antes de usar el modelo en produccion o de forma comercial; la card enlaza LICENSE y NOTICE del repositorio.
- Las mediciones se realizaron con batch 1, 128 tokens de prompt y 128 de salida a 70 °C o menos; el rendimiento con contextos mas largos, lotes mayores o temperaturas superiores no esta documentado.
- La licencia no cubre marcas de terceros: DEEPX y DX-M1 son marcas de DEEPX Co., Ltd., y el proyecto se declara independiente y no afiliado a DEEPX.
- El repositorio tiene 0 descargas y 0 likes a fecha de esta ficha, por lo que no existen reportes externos de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DEEPX
- Repositorio del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-deepx/
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face del modelo)
