# Walkowicz/kairos-archeion-1.0-moe-13b-mlx

## Resumen
Kairos Archeion 1.0 MoE 13B (MLX) es una edicion nativa para Apple Silicon, exportada en formato MLX, de Kairos Archeion 1.0, un "Small Database Model" bilingue (50/50 ingles y portugues de Brasil) desarrollado por Walkowicz. El modelo parte de IFM/K2-Horizon-7B y lo convierte ("upcycle") en una arquitectura MoE de 13,08B parametros totales con 9,00B activos, mediante una estructura Trailing-18L en la que las capas L0-L17 permanecen densas y las capas L18-L35 usan un esquema MoE de 1 experto compartido mas 4 enrutados.

Su proposito es asistir en tareas de bases de datos: generacion y revision de SQL y PostgreSQL, modelado NoSQL y operaciones con pgvector para busqueda vectorial. La relevancia de esta edicion concreta reside en que ofrece pesos en bf16, 8 bits y 5 bits con el formato de cuantizacion de MLX (group size 64), preservando sin cuantizar las 109 tensores protegidos (todas las normas 1D y las 36 compuertas de enrutamiento MoE), lo que permite ejecutarlo en Macs con Apple Silicon con una fidelidad numerica alta (paridad de 0,999598 en 8 bits y 0,998379 en 5 bits).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido "Trailing-18L" (L0-L17 densas, L18-L35 MoE 1+4 shared+routed) |
| Parametros totales | 13,08B |
| Parametros activos | 9,00B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits (g=64), 5 bits (g=64); normas y compuertas MoE sin cuantizar |
| Idiomas soportados | Ingles y portugues de Brasil (bilingue 50/50) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento
El modelo se construyo mediante un proceso de "upcycling" desde el modelo base IFM/K2-Horizon-7B: las primeras 18 capas (L0-L17) conservan el comportamiento denso del modelo original, mientras que las ultimas 18 (L18-L35), que suman un total de 36 capas, se transforman en capas de mezcla de expertos con 1 experto compartido y 4 enrutados. El reparto de parametros resultante es de 13,08B totales frente a 9,00B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de tamano equivalente.

La exportacion MLX cuantiza las matrices con group size 64 en 8 y 5 bits, pero mantiene en FP32/BF16 las 109 tensores sensibles: todas las normas 1D y las 36 compuertas de enrutamiento MoE. Esta decision preserva el comportamiento del enrutador y evita degradar la seleccion de expertos, algo critico en arquitecturas MoE. El autor etiqueta el proceso de entrenamiento con "unsloth", aunque la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La ficha de dataset asociada se enlaza como DATASET_CARD.md, pero su contenido no esta disponible en la informacion proporcionada.

## Capacidades
- Generacion de texto tecnico en ingles y portugues de Brasil, con entrenamiento bilingue equilibrado (50/50).
- Generacion de consultas SQL y especificas de PostgreSQL (consultas, vistas, funciones, migraciones).
- Modelado de esquemas de bases de datos relacionales.
- Operaciones con bases de datos NoSQL (diseno de documentos, consultas, agregaciones segun las etiquetas del modelo).
- Consultas y gestion de pgvector para recuperacion semantica y almacenamiento de embeddings.
- Razonamiento multi-paso orientado a tareas de datos.
- Especializacion declarada como "Small Database Model", segun el autor.
- No se declara soporte explicito de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso
- Generacion de consultas SQL en produccion: el modelo puede convertir descripciones en lenguaje natural en consultas SQL o PostgreSQL listas para revisar, aprovechando su entrenamiento especifico en bases de datos.
- Revision y optimizacion de consultas: dado un fragmento SQL, el modelo puede proponer reescrituras o indices, util en pipelines de revision de codigo de datos.
- Diseno de esquemas relacionales y NoSQL: a partir de requisitos funcionales, puede proponer tablas, relaciones o estructuras de documentos, siempre con revision humana.
- Busqueda vectorial con pgvector: puede asistir en la generacion de consultas con operadores de similitud sobre tablas con embeddings, en escenarios de recuperacion semantica.
- Asistencia a desarrolladores en contextos lusofonos: al estar entrenado 50/50 en ingles y portugues de Brasil, encaja en equipos de datos que trabajan en portugues de Brasil y necesitan respuestas tecnicas en ese idioma.
- Despliegue local en Apple Silicon: gracias a la cuantizacion MLX de 5 y 8 bits, es viable ejecutar el modelo en un Mac para prototipado en local sin enviar datos de bases de datos a la nube.
- Experimentacion en investigacion sobre MoE: la arquitectura Trailing-18L con enrutadores sin cuantizar permite estudiar el impacto de la cuantizacion de expertos en tareas acotadas de dominios de datos.

## Benchmarks y rendimiento
La model card incluye metricas propias de paridad numerica y una suite interna, no benchmarks academicos estandar:

| Metrica | Resultado |
|---|---|
| Paridad MLX 8 bits | 0,999598 (12,94 GiB, RMSE 0,000301) |
| Paridad MLX 5 bits | 0,998379 (8,37 GiB, RMSE 0,001544) |
| Suite interna "Real-World 40" | 88,9% |
| Suite interna con Q5_K_M (edicion GGUF) | 82,1% |
| Suite interna en portugues de Brasil | 91,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Inferencia en Apple Silicon con MLX: pesos de 12,94 GiB en 8 bits y 8,37 GiB en 5 bits, segun la model card.
- Tamanos del repositorio: 49,1 GB en total, al incluir las variantes bf16, 8 bits y 5 bits.
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente para el tamano de los pesos mas overhead de contexto y KV cache; no se listan modelos concretos de Mac en la informacion disponible.
- No esta pensado para GPU NVIDIA/AMD en esta edicion: emplea la libreria MLX (Apple Silicon). Para CUDA existe la edicion GGUF/Ollama enlazada por el autor.
- Despliegue: MLX (libreria declarada). El autor enlaza una edicion GGUF / Ollama como alternativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye benchmarks comparativos con modelos de tamano o tarea similares. Como referencia interna, el propio autor ofrece dos formatos del mismo modelo (MLX y GGUF/Ollama) con diferencias de rendimiento en su suite interna (88,9% frente a 82,1% en Q5_K_M). No se dispone de datos de otras alternativas de "Database Model" para comparar parametros, contexto, licencia y rendimiento.

## Limitaciones y advertencias
- Modelo especializado en bases de datos: su uso fuera de ese dominio puede degradarse respecto al modelo base IFM/K2-Horizon-7B, del cual no se dispone informacion detallada en la ficha.
- Riesgo de alucinacion en SQL: como todo modelo generativo, puede inventar columnas, funciones o sintaxis, especialmente en dialectos de bases de datos no vistas en el entrenamiento. Se recomienda siempre validar consultas antes de ejecutarlas.
- Idioma: solo ingles y portugues de Brasil; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada: limita la capacidad de procesar esquemas de bases de datos extensos o historiales de conversacion largos.
- Contexto de uso en Apple Silicon: la edicion MLX no es directamente portable a GPU NVIDIA; para esos entornos debe emplearse la edicion GGUF/Ollama.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base IFM/K2-Horizon-7B, cuya licencia propia no consta en la informacion disponible.
- Datos de entrenamiento no detallados: se desconoce el corpus, el numero de tokens y si se aplicaron RLHF o DPO, lo que dificulta evaluar sesgos y cobertura.
- Modelo con muy baja adopcion (0 descargas y 0 likes en el momento del registro): sin validacion por parte de la comunidad y sin pruebas independientes publicadas.

## Enlaces
- Hugging Face (edicion MLX): https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx
- Edicion GGUF / Ollama: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b
- BENCHMARK.md: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx/blob/main/BENCHMARK.md
- DATASET_CARD.md: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx/blob/main/DATASET_CARD.md
- Modelo base: IFM/K2-Horizon-7B (referido en la model card; sin enlace directo en la informacion proporcionada)
