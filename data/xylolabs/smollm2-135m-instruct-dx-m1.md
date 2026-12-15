# Xylolabs/SmolLM2-135M-Instruct-DX-M1

## Resumen

SmolLM2-135M-Instruct-DX-M1 es un empaquetado en formato DXNN v9 con cuantización INT8 del modelo SmolLM2-135M-Instruct de HuggingFaceTB, preparado por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una conversión optimizada del modelo base (commit `12fd25f77366`) para aceleración hardware en el borde.

El pack contiene 126 grafos de proyección y cabeza que se ejecutan íntegramente en la NPU, mientras que las embeddings, normalizaciones, RoPE, atención KV y muestreo permanecen en el host. Con 135 millones de parámetros y cuantización INT8, ocupa 131,8 MiB de memoria residente en la DX-M1 y alcanza 63,69 tokens por segundo en decodificación greedy con batch 1.

Su relevancia radica en demostrar la viabilidad de ejecutar modelos de lenguaje pequeños en NPUs dedicadas de bajo consumo (tarjeta M.2 PCIe Gen3 x4), con una fidelidad numérica alta frente a FP32 (coseno de logits de 0,995979 y 46 de 49 posiciones con top-1 coincidente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en la configuración de benchmark (cache de 2.048); el modelo base soporta hasta 8.192 |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | DXNN v9 (pack de grafos para dx-open-runtime); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parámetros desarrollado por HuggingFaceTB. Esta ficha corresponde a una cuantización INT8 empaquetada en DXNN v9 para la NPU DEEPX DX-M1: los 126 grafos de proyección y cabeza se compilan para ejecutarse en la NPU, y el resto de operaciones (embeddings, norms, RoPE, atención KV y muestreo) se ejecutan en el host a través de dx-open-runtime.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en la información proporcionada; esos datos corresponden al modelo base SmolLM2-135M-Instruct y no se detallan en esta model card. La innovación técnica destacable es la conversión a DXNN v9 con cuantización INT8 y la partición NPU/host, que permite decodificación a 63,69 tokens por segundo con 4,641 ms por token de tiempo de firmware NPU.

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas no confirmados en la información disponible).
- Instrucciones conversacionales (variante Instruct del modelo base).
- Ejecución en NPU DEEPX DX-M1 con runtime dx-open-runtime.
- Decodificación greedy con cache KV de hasta 2.048 tokens en la configuración medida.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en el borde con NPU dedicada: el pack está diseñado para ejecutarse en tarjetas DX-M1 M.2 (PCIe Gen3 x4) con 131,8 MiB de memoria residente, lo que permite integrar generación de texto en dispositivos embebidos con presupuesto de memoria muy ajustado.
- Asistentes locales de bajo consumo: con 63,69 tokens por segundo en batch 1, el modelo puede gestionar respuestas conversacionales en tiempo real en dispositivos sin GPU, delegando la carga de proyecciones a la NPU.
- Clasificación y etiquetado de texto en dispositivos: la fidelidad numérica frente a FP32 (coseno de logits 0,995979) lo hace adecuado para tareas de generación corta donde se requiere reproducibilidad respecto al modelo original.
- Prototipado de pipelines de IA en el borde: el repositorio incluye ejemplos de uso con `dx_open_llm` y `generate.py`, útil para validar integraciones antes de pasar a modelos mayores.
- Autocompletado y sugerencias en aplicaciones de escritorio o móviles: el tamaño reducido (135M parámetros, INT8) permite incluirlo en aplicaciones con requisitos estrictos de latencia y memoria.
- Investigación en cuantización y despliegue en NPU: sirve como referencia reproducible para estudiar la partición NPU/host y el impacto de INT8 en la calidad de generación.

## Benchmarks y rendimiento

Medido en tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con `dx_open_llm` sobre `dxm1-open 3.0.0`, batch 1, decodificación greedy en 44 pasos, cache de 2.048 tokens, excluyendo carga y prefill:

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 131,8 MiB (126 grafos) |
| Velocidad de decodificacion | 63,69 tokens/s (15,701 ms por token) |
| Tiempo de firmware NPU | 4,641 ms por token |
| Coseno de logits vs FP32 (49 posiciones) | 0,995979 (46/49 top-1) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6.
- Memoria residente en la NPU: 131,8 MiB para los 126 grafos.
- Host con driver `dx-open-driver` y runtime `dx-open-runtime` compilado.
- No cabe en GPU consumer convencional en este formato: los pesos están en DXNN v9, no en safetensors ni GGUF, por lo que la inferencia requiere la NPU DX-M1 y el runtime específico.
- Despliegue mediante `dx_open_llm` y los ejemplos de `dx-open-runtime` (por ejemplo, `examples/generate.py`).
- Latencia medida: 15,701 ms por token en decodificación greedy, de los cuales 4,641 ms corresponden al firmware NPU.
- Throughput medido: 63,69 tokens por segundo en batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-DX-M1 | 135M | 2.048 (config. medida) | DXNN v9 INT8 | Apache-2.0 | NPU DEEPX DX-M1 |
| SmolLM2-135M-Instruct (base) | 135M | hasta 8.192 | safetensors | Apache-2.0 | GPU/CPU genéricos |
| Otros modelos de 135M en INT8 para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante: mismo número de parámetros y licencia, pero el pack DX-M1 está restringido a la NPU DEEPX y a un contexto medido de 2.048 tokens, a cambio de un despliegue optimizado en hardware de borde.

## Limitaciones y advertencias

- El pack solo es ejecutable con la NPU DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU, CPU estándar ni a formatos GGUF/safetensors.
- La cuantización INT8 introduce una pequeña divergencia respecto a FP32: 46 de 49 posiciones coinciden en top-1, con coseno de logits de 0,995979.
- El contexto medido en el benchmark es de 2.048 tokens; no se confirma en la información proporcionada el contexto máximo soportado por este pack.
- No se detallan los idiomas soportados ni datos de sesgo o alucinación específicos de esta conversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- La licencia Apache-2.0 proviene del modelo base SmolLM2-135M-Instruct; conviene revisar el archivo NOTICE del repositorio para atribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-135M-Instruct-DX-M1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets/benchmarks: https://github.com/XylolabsInc/tensix-bfp-gptq
