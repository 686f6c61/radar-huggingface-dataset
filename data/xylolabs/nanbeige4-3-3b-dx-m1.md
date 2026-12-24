# Xylolabs/Nanbeige4.3-3B-DX-M1

## Resumen

Nanbeige4.3-3B-DX-M1 es un paquete de pesos cuantizados en INT8 del modelo Nanbeige4.3-3B, preparado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el formato DXNN v9 y la librería dxrt. El modelo base, de 3.000 millones de parámetros, emplea una arquitectura de transformer con capas recurrentes: 22 capas únicas que se ejecutan dos veces (44 capas efectivas) y una cabeza LM no atada (untied) dividida en 21 fragmentos.

El paquete resuelve un problema de despliegue en el borde: habilitar un LLM conversacional de 3B en una tarjeta NPU M.2 de bajo consumo con 3,421 GiB de memoria residente, completamente fuera de la CPU y sin depender de GPUs. Es relevante porque incluye mediciones reproducibles de fidelidad frente a FP32 (KL de 0,01291 y top-1 del 95,30 % en WikiText-2) y de velocidad (4,28 tokens por segundo con 233,49 ms por token).

La ficha del repositorio no documenta la longitud de contexto nativa del modelo base ni los idiomas soportados; la ventana citada en el ejemplo de ejecución es de 1.024 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (looped transformer): 22 capas únicas ejecutadas 2 veces, 44 capas efectivas; cabeza LM untied en 21 fragmentos |
| Parámetros totales | 3B (según el modelo base Nanbeige4.3-3B) |
| Parámetros activos | No disponible (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible en la model card; el ejemplo de ejecución usa --ctx 1024 |
| Tipos de cuantización | INT8 (formato DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Paquete propietario DXNN v9: directorios pack/ (tokenizer.json) y graphs/ (grafos compilados) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer de 3B parámetros con dos rasgos estructurales destacados: capas recurrentes (las mismas 22 capas se aplican dos veces, dando 44 pasos efectivos) y una cabeza LM sin atar (untied) repartida en 21 fragmentos para caber en la NPU. La cuantización a INT8 se realizó por Xylolabs y se compila a grafos DXNN v9 que incluyen tanto las capas del transformer como la cabeza de salida, de modo que todo el cálculo ocurre dentro de la NPU sin reenviar activaciones al host excepto el muestreo y la gestión de tokens.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación consultada. El repositorio incluye enlaces a BENCHMARKS.md con ablaciones y referencias a GGUF como línea base, que no se han podido consultar directamente en esta ficha.

## Capacidades

- Generación de texto autoregresiva en modo greedy sobre el NPU DX-M1.
- Modo de razonamiento ("thinking on") a través del chat template del modelo base: la prueba de 33 preguntas con razonamiento activado acierta 31/33 respuestas, frente a 32/33 en BF16.
- Chat multi-turno si se aplica la plantilla de chat del modelo base antes de la tokenización.
- Codificación con tokenizer.json incluido en el paquete (compatible con la librería `tokenizers<1`).
- No se documentan capacidades de tool calling, agentes, visión o audio en la información disponible.
- Multilingüismo: no disponible en la model card.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DEEPX DX-M1: el paquete y el runtime dx_open_rt permiten ejecutar un LLM de 3B en una tarjeta M.2 PCIe Gen3 x4 con 3,421 GiB de memoria residente, sin GPU ni CPU dedicada al cómputo.
- Asistentes integrados en hardware industrial o embebido: aplicaciones de control de planta donde el modelo responde a consultas de operador con la ventana de 1.024 tokens del ejemplo, evitando servicios en la nube.
- Evaluación de cuantización INT8 sobre NPU: el repositorio aporta métricas de KL y top-1 frente a FP32 (WikiText-2 y chateo) que permiten medir la degradación introducida por la cuantización en el dispositivo destino.
- Prototipos de preguntas y respuestas en local: el modo de razonamiento obtiene 31/33 aciertos en la prueba de respuestas greedy, adecuado para tareas cortas de razonamiento con verificación posterior.
- Integración en pipelines CI/CD de compilación de grafos DXNN: el ejemplo de build g++ con dx_open_rt y el cargador de packs sirven de plantilla para validar conversiones de otros modelos del zoo.
- Investigación en transformers recurrentes: el paquete ejecuta de forma observable el bucle de 2x22 capas, útil para comparar latencia y calidad del patrón recurrente frente a modelos densos equivalentes.
- Despliegue en entornos con restricciones de temperatura o consumo: al residir toda la inferencia en la NPU, la CPU host (Ryzen 5 9600X en el benchmark) solo gestiona la orquestación.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre `dxm1-open 3.0.0`, prompt de 128 tokens y 128 tokens greedy, mediana de 10 ejecuciones.

| Métrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 3,421 GiB |
| Velocidad de decodificación (44 capas efectivas) | 4,28 tokens/s (233,49 ms TPOT) |
| KL / top-1 en WikiText-2 frente a FP32 (4.088 filas) | 0,01291 / 95,30 % |
| KL / top-1 en chateo de 8 prompts frente a FP32 (494 filas) | 0,00674 / 94,94 % |
| Verificación greedy de 33 preguntas (think activado) | 31/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU DEEPX DX-M1 en formato M.2 con enlace PCIe Gen3 x4; memoria residente del modelo 3,421 GiB.
- No requiere GPU; el cómputo del transformer y de la cabeza LM se ejecuta íntegramente en la NPU.
- Host de referencia en las mediciones: Ryzen 5 9600X con firmware 2.7.6 y runtime `dxm1-open 3.0.0`.
- Despliegue: runtime C++ personalizado (`src/dxm1_new_rt.cpp` compilado contra `dx-open-runtime`, checkout `cpp-runtime-3.2.2`) con g++ -O3, C++20 y OpenMP; carga de grafos y pack mediante los flags `--pack`, `--graphs`, `--ctx`, `--max-new`, `--output` e `--ids`.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este paquete; los GGUF se mencionan únicamente como línea base de comparación en BENCHMARKS.md.
- Latencia y rendimiento observados: 4,28 tokens/s y 233,49 ms por token con 128 tokens de entrada y salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DX-M1 | 3B | No disponible (ejemplo: 1.024) | DXNN v9 INT8 para NPU DX-M1 | Apache 2.0 | Hugging Face (Xylolabs) |
| Nanbeige4.3-3B (base) | 3B | No disponible | Safetensors en BF16/FP32 (inferido del benchmark) | Apache 2.0 | Hugging Face (Nanbeige) |
| GGUF de referencia | 3B | No disponible | GGUF cuantizado para CPU/GPU | Apache 2.0 (heredada) | Citado en BENCHMARKS.md, no verificado |

No se dispone de datos suficientes para comparar rendimiento frente a alternativas de 3B de otros autores (no disponible).

## Limitaciones y advertencias

- El paquete solo se ejecuta en NPU DEEPX DX-M1 con firmware y runtime específicos (dx-open-runtime cpp-runtime-3.2.2); no es portable a GPU, CPU o Apple Silicon sin reconvertir los pesos.
- La cuantización INT8 introduce una degradación medida pero real: 31/33 frente a 32/33 en la verificación greedy con razonamiento activado, y un top-1 del 95,30 % en WikiText-2 frente a FP32.
- La model card no informa sobre idiomas soportados, sesgos ni tasas de alucinación del modelo base; se recomienda evaluar el modelo base antes de adoptar el paquete en producción.
- La ventana de contexto del ejemplo es de 1.024 tokens; si el modelo base admite más, no se documenta en este repositorio.
- El uso comercial está permitido por Apache 2.0, incluida la redistribución, siempre que se respete el aviso de licencia y las marcas de terceros (DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.).
- El proyecto es independiente y no está afiliado ni patrocinado por DEEPX; el rendimiento depende del firmware de la NPU y de la versión del runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se actualizó por última vez el 22 de diciembre de 2026; el soporte de la comunidad es mínimo.
- Requiere `pip install 'tokenizers<1'` para la tokenización descrita y aplicar manualmente la plantilla de chat del modelo base para conversaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DX-M1
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-deepx/
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE: referenciados en la model card, no verificados en esta consulta
