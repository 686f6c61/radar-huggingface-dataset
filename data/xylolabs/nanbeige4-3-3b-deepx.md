# Xylolabs/Nanbeige4.3-3B-DEEPX

## Resumen

Nanbeige4.3-3B-DEEPX es un paquete de cuantización INT8 en formato DXNN v9 del modelo base Nanbeige/Nanbeige4.3-3B, creado por Xylolabs. Su objetivo no es entrenar un modelo nuevo, sino adaptar un transformer de 3.000 millones de parámetros para que se ejecute íntegramente en las NPU DEEPX DX-M1, tarjetas de aceleración de bajo consumo pensadas para inferencia en el borde. El pack emplea la librería dxrt y el runtime dx-open-runtime para cargar y ejecutar grafos DXNN sobre el hardware.

El modelo destaca por ser una implementación real y verificable de un transformer con capas repetidas ("looped transformer"): sus 22 capas únicas se ejecutan dos veces, dando 44 capas efectivas, y la cabeza LM está dividida en 21 fragmentos no atados que también residen en la NPU. El pack ocupa 4,7 GB en el repositorio y requiere 3,421 GiB de memoria residente en la DX-M1. Es relevante ahora porque demuestra que un modelo de 3B con cuantización INT8 puede ejecutarse completamente en una NPU de borde con una degradación medida frente a FP32 de solo 0,01291 de KL en WikiText-2, lo que abre la puerta a despliegues fuera de GPU.

La licencia es Apache 2.0, heredada del modelo base de Nanbeige. El proyecto es una iniciativa comunitaria independiente y no está afiliada a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas repetidas (looped transformer), 22 capas unicas ejecutadas 2 veces (44 efectivas), cabeza LM no atada en 21 fragmentos |
| Parametros totales | ~3B (heredados de Nanbeige4.3-3B; no se detalla el desglose en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en el ejemplo de ejecucion del paquete (--ctx 1024); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponibles (no declarados en la model card del pack) |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (grafos propietarios para NPU DEEPX DX-M1); tokenizer.json incluido en el pack |

## Arquitectura y entrenamiento

El pack no implica un entrenamiento nuevo: es una cuantización post-entrenamiento a INT8 del checkpoint Nanbeige4.3-3B (commit `2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12`), empaquetada en grafos DXNN v9 para la NPU DX-M1. La peculiaridad arquitectónica es el esquema de capas repetidas: 22 capas Transformer únicas se aplican dos veces, lo que equivale a 44 capas efectivas sin duplicar el almacenamiento de pesos. La cabeza LM, no atada al embedding, se divide en 21 shards que se ejecutan íntegramente en la NPU.

La cuantización se evalúa frente al modelo en FP32 con métricas de divergencia de distribución: KL de 0,01291 y top-1 del 95,30 % en WikiText-2 (4.088 filas), y KL de 0,00674 y top-1 del 94,94 % en un conjunto de 8 prompts de chat (494 filas). En una comprobación de respuestas greedy con 33 ítems y modo thinking activado, el pack acierta 31/33 frente a 32/33 del modelo en BF16. No se detallan en la información disponible los datos de entrenamiento originales del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy (el ejemplo de la model card usa 128 tokens de prompt y 128 de salida).
- Razonamiento con modo "thinking" (la model card menciona una comprobación de respuestas greedy con thinking activado, y la etiqueta think del modelo base).
- Conversación multi-turno mediante plantilla de chat (la model card indica aplicar la plantilla de chat antes de codificar).
- Ejecución completa en NPU: 44 capas efectivas y la cabeza LM fragmentada corren en la DX-M1, sin descarga a CPU para los pesos.
- Codificación de prompts mediante `pack/tokenizer.json`.
- Capacidades multilingües: no disponibles (los idiomas del pack no se declaran; dependen del modelo base).

## Casos de uso

- Inferencia en el borde en dispositivos con NPU DEEPX DX-M1: el pack está diseñado para ejecutarse íntegramente en la NPU con 3,421 GiB de memoria residente, lo que permite desplegar un modelo de 3B en equipos sin GPU y con presupuesto térmico y energético reducido.
- Asistentes locales de chat en tiempo real: con 233,49 ms por token (4,28 tokens/s) sobre DX-M1 y contexto de 1024 tokens, es viable para respuestas conversacionales de longitud moderada en aplicaciones de escritorio o industriales.
- Procesamiento de documentos cortos en el dispositivo: clasificación, resumen o extracción de entidades sobre textos de hasta 1024 tokens sin salir del dispositivo, útil en entornos con requisitos de privacidad.
- Evaluación de cuantización INT8 en pipelines de investigación: el pack incluye métricas reproducibles de KL y top-1 frente a FP32, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en arquitecturas con capas repetidas.
- Integración en flujos de CI/CD de modelos: el repositorio incluye `src/dxm1_new_rt.cpp` y un script de compilación con g++ y OpenMP, lo que facilita automatizar la validación de packs DXNN en pipelines internos.
- Prototipado de aplicaciones de agente con modo thinking: la comprobación de 33 ítems con thinking activado (31/33) indica que el modelo mantiene capacidad de razonamiento tras la cuantización, adecuado para tareas de planificación corta en el dispositivo.
- Benchmarking comparativo entre NPUs: el proyecto mantiene datos cruzados en `npu-benchmarks`, útil para equipos que comparan DX-M1 con otras aceleradoras de borde.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre `dxm1-open 3.0.0`, prompt de 128 tokens y 128 tokens greedy de salida (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 3,421 GiB |
| Velocidad de decodificacion (44 capas efectivas) | 4,28 tokens/s (233,49 ms TPOT) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,01291 / 95,30 % |
| Chat 8 prompts KL / top-1 vs FP32 (494 filas) | 0,00674 / 94,94 % |
| Comprobacion greedy de 33 items (thinking on) | 31/33 (BF16: 32/33) |

No se publican en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este pack.

## Requisitos de hardware

- Memoria residente en NPU: 3,421 GiB en DEEPX DX-M1 (dato medido).
- Acelerador objetivo: DEEPX DX-M1 en formato M.2, con interfaz PCIe Gen3 x4 y firmware 2.7.6.
- Host de referencia en las mediciones: Ryzen 5 9600X.
- GPU: no aplica; el pack está orientado a NPU y no se documenta ejecución en GPU convencional (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible; el formato DXNN v9 no es portable a CUDA sin reconversión.
- Despliegue: runtime `dx-open-runtime` (tag `cpp-runtime-3.2.2`) y binario `dxm1_new_rt` compilado con g++ -O3 -std=c++20 -march=native -fopenmp. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 233,49 ms por token y 4,28 tokens/s en decodificación con 44 capas efectivas sobre DX-M1.
- Contexto de ejecución en el ejemplo: 1024 tokens de contexto y hasta 512 tokens nuevos (`--max-new 512`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DEEPX (este pack) | ~3B, 22 capas unicas x2 | 1024 en el ejemplo | INT8 DXNN v9 / NPU DEEPX DX-M1 | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Nanbeige/Nanbeige4.3-3B (base) | ~3B | no disponible | Pesos originales del modelo base | Apache 2.0 | Hugging Face (modelo base) |
| Otros packs DXNN para DX-M1 | no disponible | no disponible | INT8 DXNN v9 / NPU DEEPX DX-M1 | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de 3B en la información proporcionada, por lo que la comparativa se limita a disponibilidad y formato.

## Limitaciones y advertencias

- El pack está acoplado al hardware DEEPX DX-M1 y al runtime `dx-open-runtime` (tag `cpp-runtime-3.2.2`); no es portable a GPU ni a otros aceleradores sin una nueva conversión.
- El contexto documentado en el ejemplo es de 1024 tokens; no se especifica si el modelo soporta ventanas mayores en este formato.
- La cuantización INT8 introduce una degradación medible: 31/33 frente a 32/33 en BF16 en la comprobación greedy con thinking, y top-1 del 95,30 % en WikiText-2 frente a FP32.
- No se declaran los idiomas soportados en la model card del pack; deben verificarse en el modelo base antes de usarlo en producción multilingüe.
- Los benchmarks publicados son de divergencia frente a FP32 y de una comprobación greedy de 33 ítems, no de tareas estándar (MMLU, HumanEval, GSM8K); el rendimiento en tareas reales no está cuantificado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema muy incipiente, sin validación comunitaria amplia.
- El proyecto es independiente y no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE y las condiciones del modelo base Nanbeige4.3-3B.
- Requiere `pip install 'tokenizers<1'` para el script de tokenización incluido en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DEEPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados en el repositorio de Hugging Face del pack
