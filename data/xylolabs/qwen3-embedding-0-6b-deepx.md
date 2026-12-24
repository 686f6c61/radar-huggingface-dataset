# Xylolabs/Qwen3-Embedding-0.6B-DEEPX

## Resumen

Qwen3-Embedding-0.6B-DEEPX es un paquete de pesos cuantizados en INT8 en formato DXNN v9 del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicado por Xylolabs y orientado a la inferencia sobre NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base cuenta con 0,6 mil millones de parametros y se utiliza para generar representaciones vectoriales de texto (embeddings).

Su relevancia reside en que traslada un modelo de embeddings de codigo abierto a un acelerador de borde (edge NPU) de bajo consumo, manteniendo la fidelidad numerica respecto a FP32 con una similitud coseno media de 0,9966. La model card indica que los 112 grafos de proyeccion por lotes (S=16) de las 28 capas se ejecutan en la NPU, mientras que los embeddings, la atencion y el pooling del ultimo token permanecen en el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Qwen3-Embedding-0.6B; el paquete DXNN v9 contiene 112 grafos de proyeccion S=16 en 28 capas |
| Parametros totales | 0,6 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | No disponibles oficialmente; los benchmarks cubren ingles, coreano y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (paquete pack/ y graphs/ para DEEPX DX-M1); no se distribuyen safetensors ni GGUF |
| Libreria | dxrt |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT8 del modelo de embeddings Qwen/Qwen3-Embedding-0.6B (revision 97b0c614be4d). Segun la model card, el paquete contiene 112 grafos de proyeccion con tamano de lote S=16 distribuidos en 28 capas, todos ejecutados en la NPU DX-M1. Las operaciones de embedding, atencion y pooling del ultimo token se realizan en el host, de modo que la inferencia reparte el grafo computacional entre NPU y CPU.

No se proporciona informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) ni sobre el procedimiento de cuantizacion aplicado. La model card solo indica que se trata de un cuantizado del modelo base y enlaza a la documentacion de runtime y a los benchmarks de paridad.

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion y similitud semantica.
- Tokenizacion con el tokenizer del modelo base Qwen3-Embedding-0.6B (tokenizer.json incluido en el paquete).
- Ejecucion de las proyecciones en NPU DEEPX DX-M1 con el runtime dx-open-runtime.
- Soporte de lotes de hasta S=16 en los grafos incluidos.
- Evaluacion de recuperacion top-1 en ingles, coreano y codigo con paridad coseno frente a FP32 (0,996603 de media).
- No se dispone de informacion sobre tool calling, agentes, vision, audio, modo de razonamiento ni capacidades multilingues adicionales.

## Casos de uso

- Recuperacion aumentada (RAG) en dispositivos de borde: el modelo genera embeddings de consultas y documentos en una NPU DX-M1, permitiendo busqueda semantica local con 2,34 embeddings por segundo a 128 tokens.
- Sistemas de busqueda local en kioscos o dispositivos embebidos: el paquete INT8 reduce el consumo de memoria a 0,415 GiB residentes en la NPU, lo que permite desplegar indexado vectorial en hardware de bajo consumo.
- Clasificacion y deduplicacion de contenido en el borde: los embeddings generados pueden alimentar clasificadores ligeros o deteccion de duplicados sin enviar datos a la nube.
- Moderacion de contenido en tiempo real: con una latencia de 427,44 ms para 128 tokens y 299,5 tokens por segundo, es adecuado para pipelines de filtrado que requieren respuesta subsegundo.
- Procesamiento multilingue en entornos con ingles, coreano y codigo: los benchmarks de recuperacion top-1 alcanzan 100 % (8/8) con un error maximo de similitud de 0,0195.
- Integracion en sistemas de busqueda de codigo: la evaluacion incluye elementos de codigo con recuperacion top-1 perfecta; valido para indexar repositorios y buscar fragmentos similares.
- Desarrollo de aplicaciones de asistencia sin conexion: al ejecutarse en NPU local, sirve como base para asistentes que generan embeddings de memoria o contexto en dispositivos sin acceso a internet.

## Benchmarks y rendimiento

Los datos medidos por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1_new_rt y el driver dxm1-open 3.0.0 son los siguientes:

| Metrica | Valor |
|---|---|
| Memoria residente en DX-M1 | 0,415 GiB (112 grafos S=16) |
| Latencia para 128 tokens | 427,44 ms en pared (100,84 ms en firmware NPU) |
| Rendimiento (128 tokens) | 299,5 tokens por segundo (2,34 embeddings/s) |
| Similitud coseno de 16 elementos frente a FP32 | 0,996603 de media (0,995427 minima) |
| Recuperacion top-1 en ingles, coreano y codigo | 8/8 (100,0 %, error maximo de similitud 0,0195) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria en NPU: 0,415 GiB residentes para los 112 grafos S=16.
- Hardware objetivo: tarjeta DEEPX DX-M1 M.2 con bus PCIe Gen3 x4 y firmware 2.7.6.
- Host de referencia: Ryzen 5 9600X; no se especifican requisitos minimos de CPU ni GPU.
- No cabe en GPU de consumo en este formato, ya que los pesos estan empaquetados para DXNN v9 y no para CUDA, ROCm o Metal.
- Despliegue: dx-open-runtime (version cpp-runtime-3.2.2) y driver dxm1-open 3.0.0; se compila src/dxm1_new_rt.cpp con g++ -O3 -std=c++20 -march=native -fopenmp.
- Latencia y rendimiento: 427,44 ms por 128 tokens y 299,5 tokens por segundo en la configuracion de referencia.
- Tokenizacion: se usa la libreria Python tokenizers (<1) con el tokenizer.json incluido en el paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-DEEPX | 0,6 mil millones (INT8) | No disponible | Apache 2.0 | DXNN v9 (NPU DX-M1) | DEEPX DX-M1 |
| Qwen/Qwen3-Embedding-0.6B | 0,6 mil millones | No disponible en la informacion | Apache 2.0 | safetensors/transformers | GPU, CPU |
| Alternativas de embeddings de 0,6B | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable identificable a partir de la informacion proporcionada es el modelo base Qwen/Qwen3-Embedding-0.6B, del cual este paquete es una cuantizacion INT8 destinada a NPU. No se dispone de datos de rendimiento del modelo base en la informacion recibida para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El paquete solo es ejecutable en NPU DEEPX DX-M1 con dx-open-runtime; no es utilizable directamente con frameworks convencionales como PyTorch, vLLM, llama.cpp u Ollama.
- La atencion, los embeddings y el pooling del ultimo token se ejecutan en el host, por lo que el rendimiento final depende tambien de la CPU anfitriona.
- La cuantizacion INT8 introduce una perdida de fidelidad respecto a FP32 (similitud coseno minima de 0,995427 y error maximo de similitud de 0,0195 en recuperacion).
- No se documentan sesgos conocidos, riesgos de alucinacion ni limitaciones de idioma o de contexto en la informacion disponible.
- Los benchmarks se limitan a 16 elementos (ingles, coreano y codigo) y 10 ejecuciones temporizadas de 128 tokens, por lo que la cobertura estadistica es reducida.
- La licencia Apache 2.0 proviene del modelo base Qwen; se recomienda revisar NOTICE y LICENSE incluidos en el repositorio para obligaciones de atribucion.
- El proyecto es independiente y no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de uso ni validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-embedding-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Benchmarks por elemento: BENCHMARKS.md (en el repositorio de Hugging Face)
- Datos de benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
