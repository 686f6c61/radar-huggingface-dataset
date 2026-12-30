# Xylolabs/LFM3-1.7B-DEEPX

## Resumen

LFM3-1.7B-DEEPX es una cuantizacion y compilacion del modelo base LiquidAI/LFM3-1.7B para ejecutarse en la NPU DEEPX DX-M1 mediante los grafos DXNN del runtime abierto dx-open-runtime. El proyecto lo mantiene Xylolabs y esta orientado a inferencia de texto en aceleradores de borde, no en GPU convencionales.

Se trata de un proyecto comunitario independiente, sin afiliacion con DEEPX Co., Ltd. El paquete redistribuye el modelo base cuantizado con GPTQ de 6 bits para los pesos generales y de 8 bits en las proyecciones de atencion y convolucion de la ruta de prompt, manteniendo los embeddings en BF16 en el host. El repositorio ocupa aproximadamente 3.1 GB e incluye 221 grafos compilados que consumen 2.41 GiB de memoria de dispositivo.

Su relevancia radica en demostrar la ejecucion de un modelo de 1.7B parametros sobre hardware de borde dedicado con un rendimiento medido de 268 ms hasta el primer token y 24.9 tokens por segundo en decodificacion, con divergencia KL de 0.036 frente a FP32 en conversacion. Es un ejemplo practico de cuantizacion agresiva combinada con compilacion estatica para NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base LiquidAI/LFM3-1.7B compilado como grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 1.7B (heredados del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ 6 bits en pesos; 8 bits en proyecciones de atencion y convolucion (ruta de prompt); embeddings en BF16 en host |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-1.7B) |
| Formato de pesos | Grafos DXNN compilados (carpeta `graphs`) y paquete `pack`; entrada en 128 filas para prefill |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: parte del checkpoint LiquidAI/LFM3-1.7B en la revision `f382538cba9c` y lo cuantiza con GPTQ a 6 bits, con excepciones de 8 bits en las proyecciones de atencion y convolucion que alimentan la ruta de prompt. Los embeddings permanecen en BF16 en el host. Sobre esa cuantizacion, Xylolabs compila 221 grafos DXNN para la NPU DX-M1, ejecutados a traves de dx-open-runtime v0.7.4 y el driver dxm1-open 3.2.2.

La cuantizacion se evalua frente a la referencia FP32 con divergencia KL de 0.036 (chat) y 0.047 (WikiText-2) en la ruta de decodificacion, y de 0.028 y 0.031 en los grafos de prompt. La concordancia top-1 es del 92.7% en chat y del 88.2% en WikiText-2. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Ejecucion en la NPU DEEPX DX-M1 a traves de dx-open-runtime con grafos precompilados.
- Ruta de prompt con grafos de 128 filas y opcion `--prefill`.
- Compatibilidad con la plantilla de chat del modelo base: se observa el formato `<|im_start|>user ... <|im_end|>` y etiquetas think vacias en el ejemplo de la model card.
- Tokenizacion mediante `tokenizer.json` incluido en el paquete.
- No se documentan en la informacion disponible capacidades de tool calling, razonamiento multi-paso, vision, audio ni multilingueismo especificas.

## Casos de uso

- Inferencia de texto en dispositivos de borde con NPU DX-M1: el modelo se ejecuta localmente con 2.41 GiB de memoria de dispositivo, adecuado para entornos donde no hay GPU disponible.
- Asistentes conversacionales en hardware embebido: con 24.9 tokens por segundo en decodificacion y 268 ms hasta el primer token, es viable para respuestas interactivas cortas.
- Prototipado de pipelines de cuantizacion GPTQ para NPU: el repositorio sirve de referencia para convertir modelos LiquidAI a grafos DXNN.
- Evaluacion de degradacion numerica en cuantizacion agresiva: las metricas KL y concordancia top-1 permiten comparar configuraciones 6/8 bits frente a FP32.
- Despliegue en placas M.2 DX-M1 en hosts x86-64 con AVX2/FMA: el quickstart detalla instalacion con dxm1-open y runtime precompilado.
- Integracion en aplicaciones de generacion corta con batch 1, como clasificacion o resumen de textos breves en entornos de bajo consumo.
- Experimentacion con prefill de 128 filas para reducir latencia inicial en tareas de preguntas cortas.

## Benchmarks y rendimiento

Medido en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.8.1) sobre un Ryzen 5 9600X con driver dxm1-open 3.2.2, 128 tokens de prompt, 128 tokens de salida greedy, batch 1, runtime v0.5.0, media de 4 ejecuciones iniciadas a 70 °C o menos. Las filas de precision usan la ruta de decodificacion salvo indicacion.

| Metrica | Valor |
|---|---:|
| Tiempo hasta el primer token | 268 ms |
| Tiempo por token de salida | 40.1 ms (24.9 tokens/s) |
| Memoria de dispositivo | 2.41 GiB (221 grafos) |
| Divergencia KL vs FP32 (chat / WikiText-2) | 0.036 / 0.047 |
| Concordancia top-1 vs FP32 (chat / WikiText-2) | 92.7% / 88.2% |
| Divergencia KL grafos de prompt | 0.028 / 0.031 |
| Tiempo al primer token con 1 hilo y prefill | 303 ms (runtime v0.1.0 desarrollo, firmware 2.7.6, mediana de 5 ejecuciones) |

No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2, con 2.41 GiB de memoria de dispositivo para los 221 grafos.
- Host x86-64 con AVX2/FMA; la guia indica Ubuntu 26.04 y verificacion con Ryzen 5 9600X.
- Driver dxm1-open 3.2.2 y runtime dx-open-runtime v0.7.4 (las metricas KL usaron una build de desarrollo v0.1.0 y firmware 2.7.6).
- No cabe en GPU consumer: el artefacto esta compilado para NPU DX-M1, no para CUDA.
- Opciones de despliegue: dx-open-runtime mediante el binario `dx_open_llm` con parametros `--lfm3`, `--pack`, `--graphs`, `--prefill`, `--threads`, `--spin-us`.
- Latencia y throughput medidos: 268 ms hasta el primer token, 24.9 tokens/s en decodificacion, batch 1, `--spin-us 2000`.
- Almacenamiento: repositorio de 3.1 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-DEEPX | 1.7B | No disponible | Grafos DXNN para NPU DX-M1, GPTQ 6/8 bits | LFM Open License v1.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| LiquidAI/LFM3-1.7B | 1.7B | No disponible | Checkpoint original del modelo base | LFM Open License v1.0 | Hugging Face (modelo base referenciado) |
| Xylolabs dx-open-suite / dx-open-runtime | No aplica (runtime) | No disponible | Herramientas de ejecucion para DX-M1 | No disponible en la informacion proporcionada | GitHub |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Plataforma restringida: solo funciona en NPU DEEPX DX-M1 con dx-open-runtime y driver dxm1-open; no hay soporte documentado para GPU, CPU general ni otros aceleradores.
- Cuantizacion agresiva: la divergencia KL de 0.036 a 0.047 y la concordancia top-1 de 88.2% a 92.7% implican perdida de fidelidad frente a FP32, especialmente fuera de chat.
- Requisitos de sistema especificos: Ubuntu 26.04 x86-64 con AVX2/FMA y versiones concretas de runtime y firmware; el proyecto esta en fase temprana (runtime v0.7.4, builds de desarrollo referenciadas en las metricas).
- Sin datos de idiomas, contexto ni evaluaciones estandar: no se puede garantizar el comportamiento multilingue ni en tareas de razonamiento, codigo o matematicas.
- Licencia LFM Open License v1.0: es necesario revisar los terminos de la licencia y el archivo NOTICE antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion: no hay informacion sobre tecnicas de mitigacion en la cuantizacion ni evaluaciones de fidelidad factual.
- Proyecto comunitario sin afiliacion ni respaldo de DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a esa compania.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido y soporte limitado.
- El ejemplo de la model card usa etiquetas think vacias; el comportamiento del modelo base con modo de razonamiento no esta documentado para esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DEEPX
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lfm3-1.7b-deepx/
- Suite de runtime abierto: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de instalacion del runtime v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
