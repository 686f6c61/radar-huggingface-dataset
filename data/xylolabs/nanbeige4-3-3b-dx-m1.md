# Xylolabs/Nanbeige4.3-3B-DX-M1

## Resumen

Nanbeige4.3-3B-DX-M1 es un empaquetado cuantizado a INT8 del modelo Nanbeige/Nanbeige4.3-3B, publicado por Xylolabs y orientado especificamente a la inferencia en aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime y el formato DXNN v9. El modelo base es un transformer de 3.000 millones de parametros con arquitectura de "looped transformer": sus 22 capas unicas se ejecutan dos veces, dando lugar a 44 capas efectivas, y la cabeza de lenguaje (LM head) esta dividida en 21 fragmentos no atados que se ejecutan integramente en la NPU.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo de 3B completamente dentro de una NPU de borde (edge) con solo 3,421 GiB de memoria residente, manteniendo una fidelidad numerica alta frente a FP32 (KL de 0,01291 en WikiText-2 y 95,30% de coincidencia top-1) y una velocidad de decodificacion de 4,28 tokens por segundo. El paquete incluye los grafos compilados, el tokenizador y el codigo C++ de inferencia, y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (looped transformer): 22 capas unicas ejecutadas 2 veces (44 capas efectivas) |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de uso emplea --ctx 1024) |
| Tipos de cuantizacion | INT8 (formato DXNN v9 para NPU DEEPX DX-M1) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (grafos compilados para dx-open-runtime); tokenizer.json incluido |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de tipo looped transformer, en la que un conjunto reducido de 22 capas unicas se aplica de forma iterada dos veces para obtener 44 capas efectivas de profundidad. La cabeza de lenguaje no esta atada a los embeddings y se descompone en 21 fragmentos (shards) que se ejecutan tambien en la NPU. Esta variante DX-M1 es una cuantizacion post-entrenamiento a INT8 compilada al formato DXNN v9, disenada para ejecutarse integramente sobre el acelerador DEEPX DX-M1 sin descargar capas a CPU.

No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base recibio ajuste por RLHF o DPO. La innovacion tecnica destacable de este paquete es la ejecucion completa del grafo (incluida la LM head fragmentada) en la NPU, junto con una evaluacion de fidelidad numerica frente a FP32 que cuantifica la perdida de calidad introducida por la cuantizacion INT8.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (la evaluacion publicada usa decodificacion greedy).
- Modo de razonamiento con etiquetas think activado (la prueba de 33 items se ejecuta con "thinking on").
- Ejecucion de capas en bucle (reutilizacion de pesos en dos pasadas), lo que reduce el numero de parametros unicos a almacenar.
- Inferencia integra en NPU DEEPX DX-M1 sin intervencion de CPU para las capas del transformer.
- Soporte de contexto configurable en tiempo de ejecucion (el ejemplo usa 1024 tokens de contexto y hasta 512 tokens nuevos).
- No se documentan en la model card capacidades de tool calling, function calling, agentes, vision, audio ni multilingues.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el paquete se ejecuta integramente en la NPU con 3,421 GiB de memoria residente, lo que permite desplegar un modelo de 3B en hardware embebido sin GPU dedicada.
- Asistentes locales de texto en modo razonamiento: el modelo soporta etiquetas think y se ha validado con una prueba de 33 items en modo greedy (31/33 aciertos), adecuado para tareas de respuesta corta en local.
- Prototipado de pipelines de inferencia C++: el repositorio incluye src/dxm1_new_rt.cpp y el runtime dx-open-runtime, lo que facilita integrar el modelo en aplicaciones nativas compiladas con g++ y OpenMP.
- Evaluacion de cuantizacion INT8 frente a FP32: los datos de KL y top-1 (0,01291 / 95,30% en WikiText-2) permiten usar el paquete como referencia para medir el impacto de la cuantizacion en un modelo looped transformer.
- Despliegue en entornos con restricciones de memoria: al ocupar 3,421 GiB en la NPU, encaja en placas M.2 de bajo consumo donde no cabria un modelo de 3B en FP16/BF16.
- Investigacion sobre arquitecturas looped transformer: al ejecutar 22 capas unicas dos veces, sirve para estudiar el comportamiento de modelos con reutilizacion de pesos en hardware especializado.
- Benchmarking cross-NPU: el enlace a npu-benchmarks permite comparar el rendimiento de este paquete con el de otras NPU en condiciones equivalentes.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1_new_rt sobre dxm1-open 3.0.0, prompt de 128 tokens y 128 tokens de salida en modo greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 3,421 GiB |
| Velocidad de decodificacion (44 capas efectivas) | 4,28 tokens/s (233,49 ms TPOT) |
| WikiText-2 KL / top-1 frente a FP32 (4.088 filas) | 0,01291 / 95,30% |
| KL / top-1 en chat de 8 prompts frente a FP32 (494 filas) | 0,00674 / 94,94% |
| Prueba de respuesta greedy de 33 items (thinking on) | 31/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria NPU estimada: 3,421 GiB de memoria residente en la NPU DX-M1 para el paquete INT8 completo.
- Hardware objetivo: tarjeta DEEPX DX-M1 en formato M.2 con interfaz PCIe Gen3 x4 (firmware 2.7.6 en las pruebas publicadas).
- Host de referencia: Ryzen 5 9600X; el runtime dx-open-runtime se compila con g++ -O3 -std=c++20 -march=native -fopenmp.
- No cabe en GPU consumer ni en GPU de datacenter: el paquete esta compilado en formato DXNN v9 y requiere el runtime dx-open-runtime sobre NPU DEEPX.
- Opciones de despliegue: dxm1_new_rt (binario C++ incluido en el repo) sobre dx-open-runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 233,49 ms por token (TPOT) y 4,28 tokens/s en decodificacion con 44 capas efectivas; contexto de ejemplo de 1024 tokens y hasta 512 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DX-M1 (este) | 3B (22 capas unicas x2) | no disponible | INT8 DXNN v9 | Apache 2.0 | NPU DEEPX DX-M1 |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | FP32/BF16 (original) | Apache 2.0 | GPU/CPU generica |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion es frente al modelo base Nanbeige4.3-3B en FP32/BF16, con la fidelidad numerica ya recogida en la tabla de benchmarks (KL 0,01291 en WikiText-2 y 31/33 frente a 32/33 en BF16). No se proporcionan datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- El paquete esta acoplado al hardware DEEPX DX-M1 y al runtime dx-open-runtime (checkout 47ddb0f); no es portable a GPU o CPU sin reconvertir el modelo.
- La cuantizacion INT8 introduce perdida de calidad medible: KL de 0,01291 en WikiText-2 y 31/33 frente a 32/33 en BF16 en la prueba de razonamiento.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma; el campo de idiomas soportados figura como no disponible.
- La licencia Apache 2.0 proviene del modelo base Nanbeige4.3-3B; se debe consultar el archivo NOTICE para obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se documentan capacidades de tool calling, agentes, vision ni audio, lo que limita su uso en pipelines que requieran esas funciones.
- El contexto de ejemplo es de 1024 tokens; no se especifica la longitud maxima de contexto soportada por el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DX-M1
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nanbeige4.3-3b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DX-M1/blob/main/BENCHMARKS.md
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
