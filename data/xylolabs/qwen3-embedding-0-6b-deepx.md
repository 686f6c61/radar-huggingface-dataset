# Xylolabs/Qwen3-Embedding-0.6B-DEEPX

## Resumen

Xylolabs/Qwen3-Embedding-0.6B-DEEPX es un empaquetado en int8 (formato DXNN v9) del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, desarrollado por Xylolabs para ejecutarse en las NPU DEEPX DX-M1 a traves del runtime abierto dx-open-runtime. El modelo base es un transformer de 0.6 mil millones de parametros especializado en generacion de embeddings de texto, con capacidad de pooling por ultimo token y soporte para contextos de entrada largos (segun las especificaciones del modelo Qwen3-Embedding, no detalladas en la model card).

El pack distribuye 112 grafos de proyeccion batched con S=16 a lo largo de 28 capas, todos ejecutados en la NPU, mientras que las embeddings, la atencion y el pooling por ultimo token se mantienen en el host. El repositorio ocupa 0.8 GB e incluye el codigo C++ `src/dxm1_new_rt.cpp` y los grafos compilados para DX-M1.

Es relevante ahora porque permite desplegar un modelo de embeddings de calidad (la variante 0.6B de Qwen3-Embedding) en hardware edge con NPU, con 0.415 GiB de memoria residente en DX-M1 y una latencia de 427,44 ms para 128 tokens (100,84 ms en firmware NPU). La verificacion de paridad coseno frente a FP32 es de 0,996603 de media (0,995427 minimo), y la recuperacion top-1 en EN/KO/codigo alcanza 8/8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-0.6B), cuantizado a int8 con formato DXNN v9 |
| Parametros totales | 0.6B (según nombre del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible en la model card; los benchmarks cubren EN/KO/codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack propietario con grafos compilados); requiere dx-open-runtime |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-0.6B es un transformer denso de 0.6B parametros especializado en embeddings de texto. La model card de este pack no describe el proceso de entrenamiento del modelo base (datos, tokens, RLHF/DPO), por lo que esa informacion no esta disponible aqui. El empaquetado de Xylolabs convierte los pesos a int8 y los compila en 112 grafos de proyeccion con batch size S=16 distribuidos en 28 capas, optimizados para la NPU DEEPX DX-M1.

La innovacion tecnica principal es el particionado hibrido NPU/host: las proyecciones (Q/K/V/O, MLP) se ejecutan en la NPU DX-M1 via DXNN v9, mientras que la atencion, el calculo de embeddings y el pooling del ultimo token permanecen en el host. El pack incluye `src/dxm1_new_rt.cpp` como runtime de referencia compilable contra dx-open-runtime (tag cpp-runtime-3.2.2). No se menciona decodificacion especulativa ni tecnicas de atencion lineal en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion (retrieval).
- Soporte de entrada por IDs de tokens EOS-terminados; el modelo produce un embedding vectorial por secuencia.
- Procesamiento de contenido en ingles, coreano y codigo segun los benchmarks publicados (8/8 top-1 retrieval).
- Ejecucion en NPU edge DEEPX DX-M1 con memoria residente de 0.415 GiB.
- Compatibilidad con el runtime abierto dx-open-runtime y el driver dxm1-open 3.0.0.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento (es un modelo de embeddings).

## Casos de uso

- Busqueda semantica en dispositivos edge: el modelo genera embeddings en NPU con 427 ms por 128 tokens, adecuado para indexacion y consulta local en dispositivos con NPU DX-M1 sin depender de la nube.
- Recuperacion aumentada en entornos con recursos limitados: sirve como componente de retrieval en pipelines RAG desplegados en hardware edge, con 2.34 embeddings/s de throughput.
- Clasificacion y deduplicacion de documentos en tiempo real: los embeddings permiten agrupar o deduplicar textos cortos en memoria local con huella de 0.415 GiB.
- Sistemas de recomendacion de contenido local: calculo de similitud semantica entre items y consultas de usuario en dispositivos con NPU.
- Filtrado y moderacion de contenido en edge: embeddings multilingues (EN/KO/codigo) para detectar contenido similar a patrones conocidos sin enviar datos a servidores externos.
- Indexacion de codigo en entornos de desarrollo locales: los benchmarks muestran recuperacion top-1 correcta sobre fragmentos de codigo, util para busqueda semantica en repositorios pequenos.
- Pipeline de embeddings en produccion con requisitos de privacidad: al ejecutarse en NPU local, los textos no salen del dispositivo.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre driver dxm1-open 3.0.0, en 16 items EN/KO/codigo y 10 ejecuciones cronometradas de 128 tokens:

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 | 0.415 GiB (112 grafos S=16) |
| Latencia 128 tokens | 427.44 ms wall (100.84 ms NPU FW) |
| Throughput (128 tokens) | 299.5 tokens/s (2.34 embeddings/s) |
| Paridad coseno vs FP32 (16 items) | 0.996603 media, 0.995427 minimo |
| Top-1 retrieval EN / KO / codigo | 8/8 (100.0%, error maximo de similitud 0.0195) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4); 0.415 GiB de memoria residente para los 112 grafos S=16.
- Host: Ryzen 5 9600X (usado en benchmarks); requiere CPU con soporte C++20 y OpenMP para ejecutar `src/dxm1_new_rt.cpp`.
- VRAM/GPU: no aplica; el runtime es para NPU DX-M1. No se indica soporte en GPU consumer ni en A100/H100.
- Firmware: DX-M1 firmware 2.7.6; driver dxm1-open 3.0.0.
- Despliegue: dx-open-runtime (cpp-runtime-3.2.2) y dx-open-suite; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 427.44 ms por 128 tokens (100.84 ms en NPU), 299.5 tokens/s, 2.34 embeddings/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Embedding-0.6B-DEEPX | 0.6B | no disponible | Apache 2.0 | NPU DX-M1 (dx-open-runtime) | Empaquetado int8 DXNN v9 |
| Qwen/Qwen3-Embedding-0.6B | 0.6B | no disponible | Apache 2.0 | Host (transformers u otros) | Modelo base FP32/FP16 referenciado |
| Otras variantes cuantizadas de Qwen3-Embedding-0.6B | 0.6B | no disponible | Apache 2.0 | GPU/CPU segun runtime | No disponibles en la informacion proporcionada |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de soporte de runtimes estandar en este pack.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni razona; no admite tool calling, agentes ni vision.
- La cuantizacion INT8 introduce una deriva de hasta 0.0195 de error de similitud y paridad coseno minima de 0.995427; revisar umbrales de similitud en produccion.
- Requiere hardware DEEPX DX-M1 y librerias propietarias/abiertas especificas (dx-open-runtime, driver dxm1-open); no funciona en GPU ni CPU estandar.
- La model card no documenta sesgos, idiomas completos soportados ni tareas fuera de EN/KO/codigo.
- La atencion y el pooling se ejecutan en el host, por lo que la latencia total (427 ms) depende tambien del CPU.
- El repositorio tiene 0 descargas y 0 likes; sin evidencia de adopcion en produccion.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha compania.
- La licencia Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de atribucion del NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Run guide: https://modelzoo.xylolabs.com/m/qwen3-embedding-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks cruzados NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Instalador uv: https://astral.sh/uv/0.14.0/install.sh
