# Xylolabs/LFM3-1.7B-DX-M1

## Resumen

LFM3-1.7B-DX-M1 es una conversión a formato DXNN del modelo LiquidAI/LFM3-1.7B, preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 (formato M.2, PCIe Gen3 x4) mediante el runtime open source `dx-open-runtime`. El modelo base es un transformer de 1,7 mil millones de parámetros desarrollado por Liquid AI; este paquete no incluye los pesos originales en safetensors, sino grafos DXNN cuantizados con GPTQ para la NPU y un tokenizador auxiliar.

La relevancia de esta ficha radica en que ilustra un caso poco habitual: un modelo de lenguaje pequeño de código abierto empaquetado para aceleración en hardware de borde en lugar de GPU. Los pesos se cuantizan a 6 bits GPTQ, con proyecciones de atención y convolución en 8 bits para la fase de prompt, mientras que los embeddings permanecen en BF16 en el host. En la tarjeta DX-M1 se miden 268 ms hasta el primer token y 40,1 ms por token de salida (24,9 tokens/s) con 128 tokens de prompt y 128 de generación, usando 2,41 GiB de memoria del dispositivo.

El paquete está publicado el 14 de diciembre de 2026 y actualizado el 23 de diciembre de 2026, ocupa 3,1 GB en el repositorio y se distribuye bajo la LFM Open License v1.0 heredada del modelo base. No tiene descargas ni likes registrados en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B), convertido a grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 1,7 mil millones (según el nombre del modelo base; no se detalla desglose en la model card) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ de 6 bits en la mayoría de pesos; 8 bits en proyecciones de atención y convolución para el prompt; embeddings en BF16 en el host |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | Grafos DXNN (221 grafos, 2,41 GiB en dispositivo) más `pack/tokenizer.json`; no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM3-1.7B, un transformer de 1,7 mil millones de parámetros de Liquid AI. Esta publicación no entrena un modelo nuevo: toma la revisión `f382538cba9c` del modelo base y la compila en 221 grafos DXNN ejecutables sobre la NPU DEEPX DX-M1 a través de `dx-open-runtime`. Los pesos se cuantizan con GPTQ a 6 bits, salvo las proyecciones de atención y convolución que se mantienen en 8 bits para el recorrido de prompt; los embeddings se dejan en BF16 en el host.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí documenta métricas de fidelidad de la cuantización frente a FP32: divergencia KL de 0,036 en chat y 0,047 en WikiText-2 para los grafos de decodificación, con una concordancia top-1 del 92,7% y el 88,2% respectivamente; los grafos de prompt obtienen KL de 0,028 y 0,031. El paquete incluye un modo `--prefill` que procesa el prompt mediante grafos de 128 filas, frente al recorrido token a token sin esa opción.

## Capacidades

- Generación de texto autoregresiva en el pipeline `text-generation`.
- Inferencia en NPU de borde DEEPX DX-M1 mediante `dx-open-runtime` v0.5.0, con soporte de decodificación greedy y procesamiento de prompt por lotes de 128 filas con `--prefill`.
- Ejecución con reparto de la fase de prompt en varios hilos del host (`--threads`), lo que reduce el tiempo hasta el primer token.
- Uso de driver `dxm1-open` con la opción `--fast` y control de espera activa (`--spin-us`).
- Capacidades específicas del modelo base (razonamiento, código, matemáticas, multilingüismo o tool calling) no documentadas en esta model card; deben consultarse en la ficha de LiquidAI/LFM3-1.7B.

## Casos de uso

- Inferencia de texto en dispositivos de borde sin GPU: el paquete está pensado para ejecutarse en una tarjeta DX-M1 M.2 con 2,41 GiB de memoria de dispositivo, lo que permite desplegar generación de texto en equipos compactos con un consumo y un espacio reducidos.
- Asistentes locales en estaciones de trabajo con hardware DEEPX: con 24,9 tokens/s y 268 ms hasta el primer token, es adecuado para interacciones conversacionales de baja concurrencia (batch 1) en entornos donde no hay GPU disponible.
- Procesamiento por lotes de prompts de hasta 128 tokens con `--prefill`: útil para tareas de resumen, extracción de campos o clasificación de documentos cortos donde el cuello de botella es el tiempo hasta el primer token.
- Integración en pipelines de CI o pruebas de regresión de cuantización: las métricas de KL y concordancia top-1 frente a FP32 permiten validar que una nueva versión de firmware o runtime no degrada la calidad del modelo.
- Evaluación comparativa de NPUs de borde: sirve como referencia reproducible para medir latencia, throughput y fidelidad numérica de un LLM de 1,7B en DX-M1 frente a alternativas como CPU o GPU integrada.
- Prototipado de aplicaciones de texto en entornos con restricciones de espacio y sin acceso a la nube, siempre que el caso de uso encaje con las limitaciones de licencia y con las capacidades efectivas del modelo base.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.8.1), host Ryzen 5 9600X, driver `dxm1-open` 3.2.2, `dx-open-runtime` v0.5.0, 128 tokens de prompt, 128 tokens de salida greedy, batch 1, media de 4 ejecuciones iniciadas a 70 °C o menos:

| Metrica | Valor |
|---|---:|
| Tiempo hasta el primer token | 268 ms |
| Tiempo por token de salida | 40,1 ms (24,9 tokens/s) |
| Memoria de dispositivo | 2,41 GiB (221 grafos) |
| Divergencia KL frente a FP32, chat / WikiText-2 | 0,036 / 0,047 |
| Concordancia top-1 frente a FP32, chat / WikiText-2 | 92,7% / 88,2% |
| Divergencia KL de los grafos de prompt, chat / WikiText-2 | 0,028 / 0,031 |

Notas adicionales de la model card: con un solo hilo en la fase de prompt el tiempo hasta el primer token sube a 303 ms (mediana de 5 ejecuciones, firmware 2.7.6, `dx-open-runtime` `5ab3b84`). No se publican resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 en formato M.2 con interfaz PCIe Gen3 x4; firmware 2.8.1 para las cifras de rendimiento publicadas (algunas métricas de KL se midieron con firmware 2.7.6).
- Memoria de dispositivo: 2,41 GiB para los 221 grafos DXNN.
- Host: se documenta un Ryzen 5 9600X; el tokenizador y los embeddings en BF16 se ejecutan en el host, por lo que se recomienda un equipo con varios núcleos (la model card usa `--threads 4`).
- Driver: `dxm1-open` 3.2.2, necesario para la opción `--fast`.
- Runtime: `dx-open-runtime` v0.5.0, compilando el binario `dx_open_llm`.
- No es compatible con GPU convencionales ni con formatos GGUF/safetensors estándar en este repositorio; no cabe en GPU de consumo porque no está empaquetado para CUDA.
- Opciones de despliegue: únicamente el flujo `dx_open_llm` de `dx-open-runtime` con los grafos DXNN y el `pack/tokenizer.json` incluidos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24,9 tokens/s por token de salida en batch 1 y 268 ms hasta el primer token con `--prefill` y `--threads 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-DX-M1 | 1,7B (base LFM3-1.7B) | No disponible | Grafos DXNN para NPU DX-M1 | LFM Open License v1.0 | Hugging Face, 0 descargas, 0 likes |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | Pesos originales del modelo base | LFM Open License v1.0 | Hugging Face (repositorio base) |
| Otros LLM de ~1,7B en formato GGUF | Variable | No disponible | GGUF para CPU/GPU | Variable | No comparado en la información disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible: la model card solo referencia el modelo base LiquidAI/LFM3-1.7B y no incluye métricas de calidad frente a otros modelos.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni comportamiento frente a alucinaciones; deben evaluarse en el modelo base antes de usarlo en producción.
- La fidelidad de la cuantización no es perfecta: la concordancia top-1 frente a FP32 es del 92,7% en chat y del 88,2% en WikiText-2, con divergencia KL de 0,036 y 0,047; en tareas sensibles a la precisión numérica esto puede traducirse en degradación de calidad.
- Las métricas de rendimiento se midieron con batch 1 y 128 tokens de prompt y salida; el comportamiento con lotes mayores o secuencias más largas no está documentado.
- La longitud de contexto del modelo base no se especifica en esta ficha; conviene verificarla antes de planificar casos de uso con contextos largos.
- El modelo solo se ejecuta en hardware DEEPX DX-M1 con el driver `dxm1-open` y `dx-open-runtime`; no hay rutas de despliegue alternativas documentadas.
- La licencia LFM Open License v1.0 no es una licencia permisiva estándar; es necesario revisar sus términos y el archivo NOTICE antes de cualquier uso comercial.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio no tiene descargas ni likes registrados, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio dx-open-driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
