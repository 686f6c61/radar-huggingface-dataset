# Xylolabs/Qwen3-Embedding-0.6B-DX-M1

## Resumen

Qwen3-Embedding-0.6B-DX-M1 es un paquete cuantizado en INT8 del modelo de embeddings Qwen3-Embedding-0.6B de Qwen, preparado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime `dxrt` y el formato DXNN v9. El modelo original es un transformer de 0,6 mil millones de parametros especializado en generacion de representaciones vectoriales para busqueda semantica, recuperacion de informacion y ranking, con contexto de 32.000 tokens segun la documentacion de Qwen.

La aportacion de esta variante no es la arquitectura, que se mantiene identica a la del modelo base, sino la portabilidad a hardware edge: los 112 grafos de proyeccion por lotes (`S = 16`) repartidos en 28 capas se ejecutan en la NPU, mientras que los embeddings, la atencion y el pooling de ultimo token permanecen en el host. El paquete compilado ocupa 0,415 GiB de memoria residente en DX-M1 y el repositorio completo pesa 0,8 GB.

Es relevante ahora porque permite desplegar un encoder de embeddings de calidad competitiva en placas M.2 de bajo consumo (DX-M1, PCIe Gen3 x4) con licencia Apache 2.0, sin depender de GPU de datacenter. Los datos publicados por el autor indican una latencia de 427,44 ms para 128 tokens y una fidelidad de coseno media de 0,996603 frente al modelo FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3-Embedding-0.6B) compilado a grafos DXNN v9 |
| Parametros totales | 0,6 miles de millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.000 tokens en el modelo base Qwen3-Embedding-0.6B (no verificado en la model card de esta variante) |
| Tipos de cuantizacion | INT8 (pesos cuantizados por el pack DXNN; no se detalla si per-tensor o per-channel) |
| Idiomas soportados | No disponibles en la ficha; los benchmark del autor cubren ingles, coreano y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack DXNN v9 (`pack/` + `graphs/`) para la NPU DX-M1; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card de esta variante no describe el entrenamiento del modelo base. Lo que documenta es el proceso de compilacion: se parte del checkpoint `Qwen/Qwen3-Embedding-0.6B` en el commit `97b0c614be4d` y se generan 112 grafos de proyeccion batcheados con `S = 16` distribuidos a lo largo de 28 capas, que se descargan en la NPU DX-M1. Los calculos de atencion, la formacion de embeddings y el pooling por ultimo token se ejecutan en CPU a traves de `dx-open-runtime`, por lo que el modelo no es completamente offloaded: el host asume una parte sustancial del grafo.

No hay informacion en la fuente sobre tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones de atencion del modelo original; esos datos corresponden a la ficha de Qwen/Qwen3-Embedding-0.6B, no a esta. La innovacion tecnica distintiva de este paquete es la cadena de herramientas: cuantizacion INT8, compilacion a DXNN v9 y un runtime C++ portable (`dxm1_new_rt.cpp`) que consume IDs de token terminados en EOS y devuelve el vector de embedding.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa y busqueda semantica.
- Similitud coseno entre consultas y documentos; el autor reporta divergencia maxima de 0,0195 en similitud frente a FP32.
- Soporte multilingue parcial verificado en los benchmark del autor: ingles, coreano y codigo.
- Procesamiento de entradas de codigo, util para indexacion de repositorios.
- Ejecucion en NPU edge con memoria residente de 0,415 GiB.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-step.
- No dispone de modo thinking ni capacidades de vision o audio.
- Longitud de secuencia efectiva limitada por el diseño de los grafos (`S = 16` en los lotes de proyeccion) y por el pooling de ultimo token en host.

## Casos de uso

- Busqueda semantica on-premise en dispositivos edge: el modelo puede indexar y consultar documentos localmente en una placa DX-M1 con 0,415 GiB de memoria, sin salida a la nube, adecuado para entornos con requisitos de privacidad o conectividad intermitente.
- Motor de RAG en appliances industriales: genera embeddings de consultas y fragmentos en el propio dispositivo a unos 2,34 embeddings por segundo (secuencias de 128 tokens), suficiente para busquedas interactivas con un corpus moderado.
- Clasificacion y deduplicacion de documentos: la similitud coseno permite agrupar tickets, correos o incidencias con umbrales calibrados gracias a la fidelidad de 0,996603 respecto a FP32.
- Indexacion de codigo en herramientas de desarrollo: los benchmark del autor cubren entradas de codigo con 100% de acierto top-1 en recuperacion, por lo que encaja en busqueda de fragmentos de codigo en repositorios internos.
- Filtrado previo en pipelines de recomendacion: calcular embeddings de candidatos en NPU libera la GPU principal para el modelo de ranking; el throughput de 2,34 embeddings/s sirve para refrescos incrementales de catalogo.
- Deteccion de contenido duplicado o plagio en almacenes documentales: comparar vectores de documentos nuevos contra un indice existente sin infraestructura de GPU.
- Procesamiento multilingue EN/KO: el autor valida 8/8 aciertos top-1 en recuperacion con mezcla de ingles y coreano, aplicable a soporte tecnico en esos idiomas.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre el driver `dxm1-open 3.0.0`, en 16 elementos EN/KO/codigo y 10 ejecuciones cronometradas de 128 tokens:

| Metrica | Valor |
|---|---|
| Memoria residente DX-M1 | 0,415 GiB (112 grafos `S = 16`) |
| Latencia para 128 tokens | 427,44 ms wall (100,84 ms firmware NPU) |
| Throughput (128 tokens) | 299,5 tokens por segundo (2,34 embeddings/s) |
| Coseno medio vs FP32 (16 elementos) | 0,996603 (minimo 0,995427) |
| Recuperacion top-1 EN / KO / codigo | 8/8 (100,0%, error maximo de similitud 0,0195) |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, BEIR, HumanEval) en la informacion disponible; las cifras anteriores son metricas comparativas frente al modelo FP32 en una muestra reducida de 16 elementos.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, en formato tarjeta M.2 con enlace PCIe Gen3 x4 y firmware 2.7.6.
- Memoria en NPU: 0,415 GiB residentes para los 112 grafos de proyeccion.
- Host: CPU x86-64 con OpenMP (la compilacion de referencia usa `-O3 -std=c++20 -march=native -fopenmp`); el benchmark se realizo con un Ryzen 5 9600X.
- Almacenamiento: repositorio de 0,8 GB.
- No cabe en GPU consumer: no se distribuyen pesos en safetensors ni GGUF, por lo que no es ejecutable en RTX 4090 ni similares con las herramientas habituales.
- Opciones de despliegue: exclusivamente `dx-open-runtime` (rama `cpp-runtime-3.2.2`) mas el binario `dxm1_new_rt` compilado desde `src/dxm1_new_rt.cpp`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 427,44 ms por embedding de 128 tokens; 2,34 embeddings/s. El desglose indica 100,84 ms en el firmware NPU, de modo que la mayor parte del tiempo se consume en host y transferencias.
- Dependencia de tokenizacion: se requiere `tokenizers<1` en Python para generar el fichero `query.ids` con los IDs de token terminados en EOS.
- Driver: `dxm1-open` 3.0.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Embedding-0.6B-DX-M1 | 0,6B | No disponible en la ficha (32.000 en el base) | DXNN v9 INT8, NPU DX-M1 | Apache 2.0 | Variante edge; coseno 0,9966 vs FP32 |
| Qwen/Qwen3-Embedding-0.6B | 0,6B | 32.000 tokens (segun Qwen) | safetensors FP/BF16, GPU/CPU | Apache 2.0 | Modelo base; necesario para generar este pack |
| DEEPX stock model zoo (otros encoders) | No disponible | No disponible | DXNN, NPU DX-M1 | No disponible | No hay datos comparables en la informacion suministrada |
| Encoders de embeddings de ~0,3-0,6B (p. ej. e5-small, bge-base) | 0,1-0,6B | 512-8.192 tokens | safetensors, GGUF | MIT / Apache 2.0 | Sin datos de rendimiento en NPU DX-M1 en la fuente |

La comparativa significativa debe hacerse contra el propio modelo base: el pack DX-M1 mantiene 0,996603 de coseno medio frente a FP32 con un coste de latencia de 427,44 ms por secuencia de 128 tokens. Frente a encoders genericos de tamano similar no hay mediciones publicadas en esta fuente.

## Limitaciones y advertencias

- Cobertura linguistica limitada en los datos publicados: solo ingles, coreano y codigo; no hay evaluacion en castellano ni en el resto de idiomas del modelo base.
- Muestra de evaluacion pequena (16 elementos, 10 ejecuciones): las cifras de fidelidad y throughput no son extrapolables a corpus de produccion sin validacion propia.
- Dependencia dura de hardware y software propietarios: sin DX-M1 ni `dx-open-runtime` 3.2.2 no se puede ejecutar; no hay ruta alternativa en GPU/CPU por falta de pesos en otro formato.
- La mayor parte de la latencia (427,44 ms wall frente a 100,84 ms en NPU) se consume fuera de la NPU, por lo que el rendimiento real esta dominado por el host y las transferencias.
- El pooling de ultimo token y la atencion se calculan en host; secuencias mucho mayores que las probadas pueden degradar el rendimiento de forma no documentada.
- No es un modelo generativo: no puede usarse para chat, agentes ni razonamiento; solo produce embeddings.
- Riesgo de alucinacion no aplica en sentido generativo, pero la recuperacion puede fallar silenciosamente si los umbrales de similitud se fijan sin recalibrar frente a FP32.
- Licencia Apache 2.0 heredada del modelo base, con obligaciones de atribucion y NOTICE; el proyecto es independiente y no esta afiliado a DEEPX Co., Ltd., cuyas marcas se mencionan solo a titulo identificativo.
- Es un repositorio reciente (creado el 2026-12-14) con 0 descargas y 0 likes en Hugging Face: no hay validacion de la comunidad.
- La cuantizacion INT8 puede introducir sesgos sutiles en el espacio de embeddings; se recomienda comprobar el ranking con un conjunto propio antes de sustituir al modelo FP32.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-Embedding-0.6B-DX-M1](https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DX-M1)
- [Modelo base: Qwen/Qwen3-Embedding-0.6B (commit 97b0c614be4d)](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3)
- [Guia de ejecucion en Model Zoo](https://modelzoo.xylolabs.com/m/qwen3-embedding-0.6b-deepx/)
- [XylolabsInc/dx-open-suite](https://github.com/XylolabsInc/dx-open-suite)
- [XylolabsInc/dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [XylolabsInc/dx-open-driver](https://github.com/XylolabsInc/dx-open-driver)
- [XylolabsInc/npu-benchmarks](https://github.com/XylolabsInc/npu-benchmarks)
- [XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
