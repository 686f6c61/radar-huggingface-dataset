# Xylolabs/LFM3-1.7B-DEEPX

## Resumen

LFM3-1.7B-DEEPX es una compilación de grafos DXNN del modelo LiquidAI/LFM3-1.7B (commit `f382538cba9c`), publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No se trata de un modelo entrenado desde cero, sino de una cuantización y compilación específica de hardware del modelo base de LiquidAI, orientada a inferencia de texto en dispositivos de borde con acelerador NPU.

La relevancia de esta ficha radica en que documenta un caso poco habitual: un modelo de 1.700 millones de parámetros cuantizado a 6 bits con GPTQ (salvo proyecciones de atención y convolución en 8 bits para el prompt, con embeddings en BF16 en el host) y empaquetado en 221 grafos DXNN que ocupan 2,41 GiB de memoria de dispositivo. El resultado medido en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) es de 278 ms hasta el primer token y 40,1 ms por token de salida (24,9 tokens por segundo) con lote 1.

El modelo hereda la licencia LFM Open License v1.0 del modelo base y se distribuye bajo la librería `dx-open-runtime`, no como pesos estándar de Hugging Face Transformers. Es un proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.700 millones (1.7B, segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ de 6 bits en pesos; 8 bits en proyecciones de atencion y convolucion para el prompt; embeddings en BF16 en el host |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, etiqueta `license: other`) |
| Formato de pesos | Grafos DXNN (221 grafos) empaquetados para `dx-open-runtime`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion del modelo base LiquidAI/LFM3-1.7B en la informacion proporcionada. Lo que si se documenta es el proceso de compilacion: los pesos del modelo base se cuantizan con GPTQ a 6 bits, con excepcion de las proyecciones de atencion y convolucion, que se mantienen en 8 bits para la fase de prompt, y los embeddings, que permanecen en BF16 en el host. El resultado se compila en 221 grafos DXNN ejecutables sobre la NPU DX-M1.

La innovacion tecnica destacable es el propio pipeline de compilacion y ejecucion: el runtime `dx-open-runtime` permite ejecutar el prompt mediante grafos de 128 filas (`--prefill`) o token a token, repartir la parte host del pase de prompt entre hilos (`--threads 4`, que reduce el tiempo hasta el primer token de 303 ms a 278 ms) y usar el driver `dxm1-open` con la opcion `--fast` y `--spin-us 2000`. La fidelidad de la cuantizacion se mide frente a FP32: divergencia KL de 0,036 en chat y 0,047 en WikiText-2 para los grafos de decodificacion, con una concordancia top-1 del 92,7 % y 88,2 % respectivamente; los grafos de prompt obtienen 0,028 y 0,031 de divergencia KL.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`), con decodificacion voraz documentada en los benchmarks.
- Ejecucion en NPU de borde DEEPX DX-M1 mediante grafos DXNN y el runtime `dx-open-runtime`.
- Procesamiento de prompt por lotes de 128 tokens mediante grafos especificos (`--prefill`), con alternativa token a token.
- Control de longitud de generacion (`--max-new`) y salida a directorio de resultados.
- No se documentan capacidades de tool calling, agentes, vision, audio, modo de razonamiento ni multilingues en la informacion proporcionada.

## Casos de uso

- Inferencia de texto en dispositivos de borde con NPU DEEPX DX-M1: el modelo esta compilado especificamente para esta NPU y ocupa 2,41 GiB de memoria de dispositivo, lo que permite desplegar generacion de texto en equipos con acelerador de bajo consumo sin depender de GPU.
- Asistentes locales embebidos en hardware industrial o de escritorio: con 24,9 tokens por segundo y 278 ms hasta el primer token en lote 1, es adecuado para respuestas conversacionales de baja latencia en un host Ryzen 5 9600X con tarjeta DX-M1 M.2.
- Prototipado de pipelines de IA en el borde: el runtime `dx-open-runtime` y el formato de IDs empaquetados (`pack/tokenizer.json`) permiten integrar el modelo en aplicaciones C/C++ o servicios locales sin pila de Python.
- Evaluacion de fidelidad de cuantizacion: los datos de divergencia KL y concordancia top-1 frente a FP32 permiten usar esta compilacion como referencia para validar pipelines GPTQ de 6 bits en hardware NPU.
- Generacion de texto por lotes pequenos en entornos con restricciones termicas: los benchmarks se midieron con ejecuciones iniciadas a 70 °C o menos, lo que da una referencia de comportamiento termico en produccion.
- Despliegue de modelos de 1,7B en sistemas sin GPU dedicada: al mantener los embeddings en BF16 en el host y descargar el resto a la NPU, se libera VRAM y se aprovecha la memoria del dispositivo.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con host Ryzen 5 9600X y driver `dxm1-open` 3.2.2: 128 tokens de prompt, 128 tokens de salida voraces, lote 1, mediana de 5 ejecuciones iniciadas a 70 °C o menos.

| Metrica | Valor |
|---|---:|
| Tiempo hasta el primer token | 278 ms |
| Tiempo por token de salida | 40,1 ms (24,9 tokens por segundo) |
| Memoria de dispositivo | 2,41 GiB (221 grafos) |
| Divergencia KL frente a FP32, chat / WikiText-2 | 0,036 / 0,047 |
| Concordancia top-1 frente a FP32, chat / WikiText-2 | 92,7 % / 88,2 % |

Las filas de precision corresponden a los grafos de decodificacion; los grafos de prompt obtienen 0,028 / 0,031 de divergencia KL. Con un solo hilo en el pase de prompt, el tiempo hasta el primer token sube a 303 ms.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dxm1-open` 3.2.2; memoria de dispositivo necesaria: 2,41 GiB.
- Host de referencia: Ryzen 5 9600X; el pase de prompt en el host se reparte con `--threads 4`.
- No cabe en GPU consumer: el formato de pesos son grafos DXNN para NPU, no tensores estándar; no se documenta ejecucion en CUDA, ROCm ni CPU.
- Despliegue: compilar `dx_open_llm` desde `dx-open-runtime` y ejecutar con `--lfm3 --pack ... --graphs ... --prefill --threads 4 --fast --spin-us 2000`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 278 ms hasta el primer token y 24,9 tokens por segundo en las condiciones de benchmark indicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DEEPX | 1,7B | No disponible | Grafos DXNN para NPU DX-M1 | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | Pesos del modelo base | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otras compilaciones DXNN de modelos 1-2B | No disponible | No disponible | Grafos DXNN para NPU DX-M1 | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion de rendimiento cuantitativa.

## Limitaciones y advertencias

- La cuantizacion GPTQ de 6 bits introduce degradacion frente a FP32: divergencia KL de 0,036-0,047 y concordancia top-1 de 88,2-92,7 % en los grafos de decodificacion, lo que puede afectar a tareas sensibles a la precision.
- El modelo solo se ejecuta sobre NPU DEEPX DX-M1 con el runtime `dx-open-runtime`; no hay soporte documentado para GPU, CPU ni otros aceleradores.
- No se documentan idiomas soportados, longitud de contexto ni capacidades de tool calling o agentes; no deben asumirse en produccion.
- La licencia LFM Open License v1.0 es una licencia "other" con posibles restricciones de uso comercial; debe revisarse el archivo LICENSE y NOTICE antes de desplegar.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.
- Los benchmarks se midieron en un unico host y configuracion (Ryzen 5 9600X, DX-M1 M.2, lote 1, 128+128 tokens); el rendimiento en otras configuraciones puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso legal: NOTICE (en el repositorio de Hugging Face)
