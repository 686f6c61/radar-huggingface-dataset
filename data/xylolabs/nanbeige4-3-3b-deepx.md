# Xylolabs/Nanbeige4.3-3B-DEEPX

## Resumen

Nanbeige4.3-3B-DEEPX es un empaquetado cuantizado en INT8 del modelo base Nanbeige4.3-3B, desarrollado por Xylolabs (proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd.). Emplea un formato propio de grafos DXNN v9 y la librería de ejecución dxrt para ejecutarse íntegramente sobre aceleradores NPU DEEPX DX-M1 (formato M.2). Incluye 21 shards de cabeza de salida (LM head) no atados, de forma que tanto el corpus de capas como la proyección final se ejecutan en la NPU, sin repartir carga entre CPU y acelerador.

El modelo hereda la arquitectura looped transformer de Nanbeige4.3-3B: 22 capas únicas de Transformer que se aplican dos veces, equivalentes a 44 capas efectivas. Este diseño reduce el número de parámetros almacenados mientras mantiene la profundidad efectiva, lo que encaja con un presupuesto de 3.421 GiB de memoria residente en DX-M1. Según los datos de la model card, la cuantización a INT8 preserva una fidelidad alta frente al modelo en FP32: KL de 0.01291 y 95.30 % de coincidencia top-1 sobre 4.088 filas de WikiText-2.

La relevancia práctica radica en que ofrece inferencia de un modelo de 3B fuera de GPU, en hardware de bajo consumo de tipo edge NPU, con un runtime C++ mínimo (`dxm1_new_rt`) y licencia Apache 2.0 heredada del modelo base. El contexto de ejecución del ejemplo es de 1.024 tokens y la velocidad medida es de 4,28 tokens por segundo con 233,49 ms de TPOT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (22 capas únicas repetidas 2 veces, 44 capas efectivas; LM head no atada en 21 shards) |
| Parametros totales | no disponible (modelo base de 3B; empaquetado INT8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en el ejemplo de ejecución del runtime; no se documenta el máximo del modelo base |
| Tipos de cuantizacion | INT8 (grafos DXNN v9); se mencionan baselines GGUF en BENCHMARKS.md |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack de grafos propietario de la librería dxrt) y tokenizer en `pack/tokenizer.json`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El empaquetado conserva la arquitectura del modelo base Nanbeige/Nanbeige4.3-3B (revisión `2840e39d4ab7`): un transformer con esquema de repetición de capas (looped transformer) en el que 22 capas únicas se recorren dos veces, lo que resulta en 44 capas efectivas por token. La cabeza de salida (LM head) no está atada a los embeddings y se divide en 21 shards, todos ellos ejecutados en la NPU.

Xylolabs no detalla el proceso de cuantización más allá de etiquetarlo como INT8 y de referirse a su línea de trabajo `tensix-bfp-gptq` en GitHub. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset, RLHF/DPO ni si hubo destilación. La validación se limita a métricas de fidelidad frente al modelo en FP32 y BF16 descritas en el apartado de benchmarks.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy en el runtime documentado (`--max-new`, `--ctx`).
- Modo de razonamiento: la model card menciona la etiqueta think (33-item greedy answer check con "thinking on"), por lo que el modelo base soporta ese modo.
- Ejecución íntegra en NPU DX-M1: 44 capas efectivas más 21 shards de LM head.
- Aplicación de plantilla de chat por parte del usuario antes de la tokenización (el runtime consume token IDs, no texto).
- Tokenización mediante `pack/tokenizer.json` de la librería `tokenizers` (versión <1).
- No se documentan capacidades de tool calling, visión, audio, agentes, ni multilingüismo en la información disponible.

## Casos de uso

- Despliegue edge sin GPU: ejecutar un modelo conversacional de 3B en un M.2 de bajo consumo mediante DX-M1, útil en mini-PC, cajas industriales o dispositivos embebidos donde no cabe una RTX y no se quiere depender de servicios en la nube.
- Asistentes locales con contexto moderado: el runtime trabaja con `--ctx 1024`, suficiente para diálogos conversacionales cortos o tareas de resumen de fragmentos reducidos.
- Procesamiento offline de texto: generación por lotes en entornos sin conectividad, con el binario `dxm1_new_rt` consumiendo ficheros de token IDs y escribiendo la salida.
- Pipelines de CI internos con modelos locales: útil si se requiere un generador de texto reproducible, sin llamadas a APIs externas, en máquinas con NPU DX-M1.
- Investigación sobre cuantización INT8 en NPU: el pack incluye métricas de fidelidad frente a FP32 y BF16 y se apoya en `BENCHMARKS.md` con ablaciones, lo que facilita reproducción y comparación entre aceleradores.
- Evaluación de razonamiento breve: con la etiqueta think activada, puede emplearse en comprobaciones de respuesta greedy sobre conjuntos pequeños (el autor reporta 31/33 correctas frente a 32/33 en BF16).
- Educación y prototipado: el montaje con `uv`, clonado del runtime y compilación con `g++` pasa por ser un ejemplo didáctico de inferencia propia en hardware especializado.

## Benchmarks y rendimiento

Medidas en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre `dxm1-open 3.0.0`, prompt de 128 tokens y 128 tokens de salida greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Memoria residente en DX-M1 | 3.421 GiB |
| Velocidad de decodificacion (44 capas efectivas) | 4,28 tokens/s (233,49 ms TPOT) |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,01291 / 95,30 % |
| KL / top-1 en chat de 8 prompts frente a FP32 (494 filas) | 0,00674 / 94,94 % |
| Comprobacion greedy de 33 items (thinking on) | 31/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Acelerador obligatorio: NPU DEEPX DX-M1 en formato M.2, conectada por PCIe Gen3 x4. El pack DXNN v9 no está pensado para GPU.
- Memoria: 3.421 GiB residentes en la NPU según la medición del autor.
- CPU host: se ha validado con Ryzen 5 9600X; el runtime se compila con `-march=native -fopenmp`, por lo que la CPU participa en orquestación y tokenización.
- GPU recomendadas: no aplica; el modelo no se distribuye en formato utilizable en GPU (no hay safetensors ni GGUF en este repo).
- Cabe en consumer GPU: no, el pack es exclusivo de DX-M1.
- Opciones de despliegue: `dx-open-runtime` (rama `cpp-runtime-3.2.2`), compilando `src/dxm1_new_rt.cpp`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con estos pesos.
- Latencia y throughput: 233,49 ms por token y 4,28 tokens/s para el ejemplo de 128+128 tokens.
- Software auxiliar: `huggingface-hub` (vía `uvx`), `tokenizers<1` para tokenizar y `g++` con C++20.

## Comparativa con modelos similares

No se han documentado comparaciones con otros empaquetados DXNN ni con cuantizaciones GGUF de Nanbeige4.3-3B en la información disponible, más allá de la mención a baselines GGUF en `BENCHMARKS.md`.

| Modelo | Parametros | Contexto | Acelerador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-DEEPX | base de 3B en INT8 | 1.024 en ejemplo de ejecución | DEEPX DX-M1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la ficha) |
| Nanbeige/Nanbeige4.3-3B | 3B | no disponible | GPU/NPU genérica | Apache 2.0 | Hugging Face (repo base) |
| Otras cuantizaciones GGUF del base | no disponible | no disponible | CPU/GPU | Apache 2.0 (base) | citadas en BENCHMARKS.md, no publicadas aquí |

## Limitaciones y advertencias

- Dependencia de hardware: el pack solo se ejecuta en DX-M1 con el runtime dxrt y grafos DXNN v9; no hay soporte CUDA, ROCm ni Metal.
- Ecosistema inmaduro: 0 descargas y 0 likes en el momento de la ficha, y la librería dxrt no es estándar; la integración exige compilar C++ y seguir el procedimiento "Slowstart" manualmente.
- Contexto reducido en los ejemplos: el runtime muestra `--ctx 1024`, por lo que tareas de contexto largo quedan fuera salvo que se amplíe y se verifique.
- Idiomas: no se especifican idiomas soportados; no hay garantía de rendimiento en castellano.
- Riesgo de alucinación: heredado del modelo base de 3B y de la cuantización INT8; el 95,30 % de coincidencia top-1 frente a FP32 implica desviaciones acumulables en generaciones largas.
- Ausencia de benchmarks estándar: no hay MMLU, HumanEval ni GSM8K publicados para este empaquetado.
- Tool calling, agentes, visión y audio: no documentados; no deben asumirse.
- Licencia Apache 2.0 heredada del base con NOTICE adicional: revisar el NOTICE antes de redistribuir, y recordar que el proyecto no está afiliado ni respaldado por DEEPX Co., Ltd. (marcas registradas de terceros).
- Madurez de la cuantización: el autor reconoce que no se ha publicado el detalle del proceso más allá de la etiqueta INT8 y referencias a tensix-bfp-gptq.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DEEPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-deepx/
- Suite de código abierto: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantización Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y NOTICE/LICENCIA: dentro del propio repositorio de Hugging Face
