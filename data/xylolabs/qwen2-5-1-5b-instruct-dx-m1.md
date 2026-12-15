# Xylolabs/Qwen2.5-1.5B-Instruct-DX-M1

## Resumen

Qwen2.5-1.5B-Instruct-DX-M1 es un empaquetado en formato DXNN v9 con cuantización INT8 del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por Xylolabs para su ejecución en el acelerador de borde DEEPX DX-M1 (factor M.2) mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una conversión optimizada del checkpoint oficial de Qwen (revisión `989aa7980e4c`) orientada a inferencia en NPU de bajo consumo.

El paquete incluye los grafos compilados (`pack`, `graphs`, `prefill_s16`) y se distribuye con la librería `dxrt`, con un tamaño de repositorio de 3,3 GB. Su relevancia radica en que permite desplegar un modelo de 1.500 millones de parámetros en hardware de borde con un footprint de 1,45 GiB en decodificación, algo inusual para modelos de esta familia y útil para escenarios embebidos con presupuesto térmico y de memoria muy ajustado.

Al estar basado en Qwen2.5-1.5B-Instruct, hereda las capacidades del modelo original (generación de texto, instrucciones, código y matemáticas básicas), pero las métricas publicadas por el autor se centran en el rendimiento del runtime sobre DX-M1, no en benchmarks generales de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), empaquetado como grafos DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de uso emplea `--ctx 512` |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | No disponibles (heredados del modelo base Qwen2.5, que soporta múltiples idiomas, pero no se detallan en la ficha) |
| Licencia | Apache 2.0 (pesos bajo licencia upstream; cambios de empaquetado en NOTICE) |
| Formato de pesos | DXNN v9 (pack + graphs + prefill_s16), librería `dxrt` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.500 millones de parámetros desarrollado por Alibaba Qwen. Xylolabs no ha entrenado el modelo: ha realizado una cuantización INT8 y una compilación a grafos DXNN v9 específicos para la NPU DEEPX DX-M1, con soporte de prefill separado (`prefill_s16`) y decodificación optimizada mediante el binario `dx_open_llm` del runtime dx-open-runtime.

No se proporcionan en la información disponible datos sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base. Tampoco se documentan innovaciones técnicas propias más allá del proceso de empaquetado (cuantización INT8, grafos DXNN v9 y soporte de prefill con `S = 16`). El repositorio asociado a la herramienta de cuantización es `XylolabsInc/tensix-bfp-gptq`, lo que sugiere el uso de GPTQ para la cuantización, aunque no se detalla en la ficha.

## Capacidades

- Generación de texto e instrucciones en el estilo del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y resolución de problemas de complejidad moderada, limitado por el tamaño de 1.500 millones de parámetros.
- Generación de código y matemáticas a nivel de modelo pequeño (no se publican benchmarks específicos).
- Ejecución en NPU de borde DEEPX DX-M1 con cuantización INT8 y footprint reducido.
- Soporte de prefill separado (`prefill_s16`) para acelerar la fase de prompt.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la ficha (heredadas del modelo base, sin detalle).

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el paquete está compilado específicamente para esta NPU y permite ejecutar un modelo de 1.500 millones de parámetros con 1,45 GiB de footprint en decodificación, adecuado para equipos embebidos con memoria limitada.
- Asistentes locales en hardware de bajo consumo: al caber en un módulo M.2 con NPU dedicada, puede integrarse en cajas industriales, routers o dispositivos IoT que requieran generación de texto sin conexión a la nube.
- Clasificación y extracción de información en flujos de borde: con prompts cortos (el ejemplo usa `--ctx 512`), el modelo puede etiquetar, resumir o extraer campos de textos breves en tiempo casi real (TTFT de 422,6 ms y 18,91 tok/s en el benchmark del autor).
- Generación de respuestas en asistentes de voz o chat de borde: el throughput de ~19 tok/s es suficiente para respuestas conversacionales breves en aplicaciones de atención al usuario en dispositivo.
- Prototipado de pipelines de IA en NPU: el runtime `dx_open_llm` y el formato DXNN v9 permiten validar flujos de cuantización INT8 y despliegue en DX-M1 antes de escalar a modelos mayores.
- Evaluación comparativa de cuantización: el paquete publica métricas de WikiText-2 y KL de chat frente al modelo base, útil para medir la degradación introducida por la cuantización INT8 en un caso real de despliegue.
- Automatización de tareas de texto en entornos sin GPU: al no requerir GPU dedicada, puede desplegarse en equipos con NPU DX-M1 donde no hay acelerador gráfico disponible.

## Benchmarks y rendimiento

Datos publicados por el autor en DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128 de entrada / 128 de salida, greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 1,45 GiB en decodificación / 2,67 GiB con `S = 16` en prefill |
| TTFT / Decode | 422,6 ms / 18,91 tok/s (52,89 ms/tok) |
| WikiText-2 / Chat KL | 0,05340 (89,8 %) / 0,29001 (85,1 %) |
| Answer check | 25/33 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,45 GiB en decodificación y 2,67 GiB con prefill `S = 16` según el benchmark del autor; el repositorio ocupa 3,3 GB en disco.
- Hardware objetivo: NPU DEEPX DX-M1 en formato M.2; no se documenta ejecución en GPU.
- GPU recomendadas: no aplica; el paquete está compilado para NPU DX-M1 y no se indica compatibilidad con CUDA, ROCm ni otros backends.
- ¿Cabe en GPU de consumo? No disponible; el formato DXNN v9 está orientado a la NPU DX-M1, no a GPUs convencionales.
- Opciones de despliegue: runtime `dx-open-runtime` (rama `feat/dx-llm-supergraphs`), binario `dx_open_llm` compilado con Cargo, con parámetros `--pack`, `--graphs`, `--prefill`, `--prefill-dir`, `--ctx`, `--max-new`, `--fast`, `--fast-math`, `--threads`.
- Latencia y throughput: TTFT de 422,6 ms y 18,91 tok/s (52,89 ms/tok) en DX-M1 M.2 con 128 tokens de entrada y 128 de salida, en modo greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-1.5B-Instruct-DX-M1 | 1,5 B | No disponible (ejemplo con 512) | DXNN v9 / NPU DEEPX DX-M1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | No disponible en la ficha | Safetensors / GPU y CPU | Apache 2.0 | Hugging Face (modelo base oficial) |
| Qwen2.5-1.5B-Instruct en GGUF (p. ej. Q4_K_M) | 1,5 B | No disponible en la ficha | GGUF / llama.cpp en CPU y GPU | Apache 2.0 | Amplia disponibilidad comunitaria |

La comparativa se limita al modelo base oficial y a cuantizaciones GGUF genéricas, ya que no se dispone de datos de otros empaquetados específicos para DX-M1 en la información proporcionada. El paquete DX-M1 se diferencia por su formato propietario DXNN v9 y su orientación exclusiva a NPU DEEPX, mientras que el modelo base y las variantes GGUF son portables a GPU y CPU.

## Limitaciones y advertencias

- El paquete está compilado exclusivamente para NPU DEEPX DX-M1; no es portable a GPU, CPU u otras NPU sin reconversión.
- La cuantización INT8 introduce degradación medible: WikiText-2 al 89,8 % y KL de chat al 85,1 % respecto al modelo base, según el autor.
- El modelo base de 1.500 millones de parámetros tiene capacidad limitada de razonamiento avanzado, matemáticas complejas y generación de código extenso; no es adecuado para tareas que requieran precisión alta sin verificación.
- Riesgo de alucinación inherente a modelos de este tamaño; no se documentan mecanismos de mitigación en la ficha.
- La longitud de contexto no está especificada en la información disponible; el ejemplo de uso emplea `--ctx 512`, lo que sugiere ventanas cortas en la configuración de referencia.
- Los idiomas soportados no se detallan; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero los cambios de empaquetado se documentan en NOTICE; es necesario revisar dicho archivo y la licencia upstream del modelo base.
- El repositorio tiene 0 descargas y 0 likes en la información disponible, lo que indica que es un paquete reciente y sin validación comunitaria extensa.
- El runtime requerido (`dx-open-runtime`, rama `feat/dx-llm-supergraphs`) se distribuye desde un repositorio de GitHub y debe compilarse con Cargo; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-1.5B-Instruct-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct/tree/989aa7980e4cf806f80c7fef2b1adb7bc71aa306
- Runtime: https://github.com/XylolabsInc/dx-open-runtime (rama `feat/dx-llm-supergraphs`)
- Herramienta de cuantización referenciada en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST: referenciados en la model card, sin URL directa en la información proporcionada.
