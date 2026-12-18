# Zenifica/Swift-Qwen4-35B-A3B-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GGUF es una cuantizacion GGUF de precision mixta del modelo Swift-Qwen4-35B-A3B, publicada por Zenifica. El modelo base fue entrenado por UkisAI sobre Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con aproximadamente 35.900 millones de parametros totales y 3.000 millones de parametros activos por token (la denominacion "A3B" del nombre indica 3B activos). La cuantizacion se calibro en ingles y espanol y se diseno especificamente para ejecutarse en una estacion de trabajo con una unica GPU de 24 GiB (RTX 3090), manteniendo una ventana de contexto de hasta 262.144 tokens.

El principal interes de esta ficha es que documenta una receta de cuantizacion mixta (4,5828 bits por peso en el payload principal) con mediciones reproducibles de rendimiento, perplejidad y fidelidad frente al checkpoint BF16. El modelo emplea pesos externos de embeddings por capa (PLE, *per-layer embeddings*) en Q8_0, una tabla de embeddings Q8_0 en disco y un proyector de vision BF16 opcional, por lo que la inferencia requiere varios archivos complementarios y una version reciente de llama.cpp con soporte para `qwen4exp` y `--ple`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Multi-Token Prediction (MTP) nativo |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | 3B (segun la denominacion "A3B"; dato no detallado en la informacion disponible) |
| Longitud de contexto | 262.144 tokens (256 Ki) |
| Tipos de cuantizacion | GGUF de precision mixta: IQ4_XS (gate y up de expertos enrutados), Q4_K (proyecciones down), Q5_K (expertos MTP), mayor precision en atencion, tensores recurrentes y salida; PLE en Q8_0; embeddings Q8_0; proyector de vision BF16 |
| Idiomas soportados | Ingles y espanol |
| Licencia | Apache 2.0 (con licencia Qwen adicional para componentes derivados) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura Mixture-of-Experts derivada de Qwen4-35B-A3B, con 35,9B de parametros totales y 3B activos por token. Incluye cabezas de Multi-Token Prediction (MTP) nativas, que se conservan en la cuantizacion con Q5_K, y embeddings por capa (PLE) almacenados de forma externa en un archivo Q8_0 independiente (`ple/Swift-PLE-Q8_0.gguf`). La cuantizacion se calibro con una matriz de importancia (imatrix) generada en ingles y espanol, y aplica precision mixta diferenciada por tipo de tensor: IQ4_XS para las proyecciones gate y up de los expertos enrutados, Q4_K para las proyecciones down, Q5_K para los expertos MTP y mayor precision para tensores seleccionados de atencion, recurrentes y de salida.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; la model card remite a la ficha del modelo upstream Swift-Qwen4-35B-A3B de UkisAI. La cuantizacion reporta un tamano de payload principal de 4,5828 bits por peso, con una tabla de embeddings Q8_0 adicional en disco y un proyector de vision BF16 opcional para entrada de imagenes.

## Capacidades

- Generacion de texto conversacional en ingles y espanol.
- Razonamiento de multiples pasos, con modo de esfuerzo alto que puede consumir presupuesto de tokens en razonamiento (etiquetas think).
- Capacidad de vision opcional mediante el proyector `mmproj-BF16.gguf` (solo para imagenes).
- Recuperacion de informacion en contextos muy largos: en una prueba de recuperacion a 262.049 tokens recupero un codigo del centro del contexto en 3 de 3 intentos.
- Soporte de concurrencia: hasta 4 clientes simultaneos con ventana de 262.144 tokens y KV en Q4.
- Generacion con decodificacion MTP nativa (pesos MTP incluidos en el archivo principal).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con 19,16 GiB de pesos principales mas 20,27 GiB de PLE en SSD local, el modelo cabe en una RTX 3090 de 24 GiB con KV en Q4 y deja margen para el escritorio; es adecuado para un asistente personal con ventana de 256k tokens.
- Analisis de documentos largos y recuperacion de informacion: la ventana de 262.144 tokens y la prueba de recuperacion a 262.049 tokens lo hacen apto para localizar datos concretos en repositorios de codigo, expedientes o informes extensos.
- Atencion al cliente multilingue (ingles/espanol): el modelo esta calibrado en ambos idiomas y soporta conversaciones multi-turno con contexto largo.
- Servicio concurrente de baja latencia: con 4 clientes simultaneos reporta 321,9 tokens/s agregados en modo directo y 306,9 tokens/s en modo de esfuerzo alto, adecuado para un pequeno equipo de desarrollo.
- Razonamiento matematico asistido: en 12 problemas con 3 semillas acerto el entero inicial en 33 de 36 intentos, con 4,71 s de media por tarea; util para verificacion de calculos con validacion humana.
- Procesamiento de imagenes con el proyector BF16: para tareas de descripcion o extraccion de informacion de imagenes en local, descargando el archivo `mmproj-BF16.gguf` de 0,84 GiB.
- Evaluacion e investigacion de cuantizacion: la receta, la imatrix y las mediciones publicadas permiten reproducir y comparar estrategias de precision mixta en llama.cpp.

## Benchmarks y rendimiento

Mediciones publicadas por el autor con PLE Q8_0 comun, Strata 0.2.34, limite de 262.144 tokens, KV en Q4, lote de 4 y tope de 12 GiB de memoria del host:

| Metrica | Zenifica 4.58 bpw | UkisAI IQ4_XS |
|---|---:|---:|
| 1 cliente, directo, tokens/s | 168,4 | 159,1 |
| 4 clientes, directo, tokens/s agregados | 321,9 | 318,0 |
| 4 clientes, esfuerzo alto, tokens/s agregados (incluye razonamiento) | 306,9 | 284,8 |
| Entero inicial correcto, 12 problemas x 3 semillas | 33/36 | 32/36 |
| Segundos medios por tarea de razonamiento | 4,71 | 4,69 |
| Perplejidad, 765 posiciones (menor es mejor) | 5,1785 | 5,0742 |
| Coincidencia top-1 con BF16 | 596/765 | 594/765 |
| VRAM libre minima durante la ejecucion emparejada | 3.070 MiB | 3.115 MiB |

El autor advierte que la perplejidad de IQ4_XS fue menor, que la diferencia de una respuesta correcta no establece ventaja de calidad y que la prueba de velocidad en esfuerzo alto a menudo agoto el presupuesto de tokens durante el razonamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el payload principal ocupa 19,16 GiB y el PLE Q8_0 20,27 GiB; el autor lo ejecuta en una RTX 3090 de 24 GiB con KV en Q4 y un tope de 12 GiB de memoria del host, con 3.070 MiB de VRAM libre minima en la ejecucion emparejada.
- GPU recomendadas: RTX 3090 de 24 GiB (configuracion objetivo); no se documentan pruebas en A100, H100 ni otras GPU.
- GPU de consumo: si cabe en GPU de consumo de 24 GiB (RTX 3090, 4090); no se documenta en GPU de 16 GiB o menos.
- Opciones de despliegue: llama.cpp con soporte para `qwen4exp` y `--ple` (probado con build 12977 en Linux) y el runtime Strata 0.2.34 para el perfil de 256k. El autor advierte que un cliente que solo acepte un archivo de modelo y no pueda adjuntar el PLE no funcionara.
- Latencia y throughput: 168,4 tokens/s con 1 cliente y 321,9 tokens/s agregados con 4 clientes en modo directo; 4,71 s de media por tarea de razonamiento.
- Almacenamiento: ambos archivos de texto deben residir en un SSD local; el repo completo ocupa 43,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zenifica Swift-Qwen4-35B-A3B-GGUF (4.58 bpw) | 35,9B totales / 3B activos | 262.144 | 321,9 tokens/s (4 clientes); perplejidad 5,1785 | Apache 2.0 | GGUF en Hugging Face |
| UkisAI Swift-Qwen4-35B-A3B-GGUF (IQ4_XS) | 35,9B totales / 3B activos | 262.144 | 318,0 tokens/s (4 clientes); perplejidad 5,0742 | No disponible en la informacion | GGUF en Hugging Face |
| Swift-Qwen4-35B-A3B (BF16, upstream) | 35,9B totales / 3B activos | No detallado en la informacion | Referencia de fidelidad top-1 | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion puede alterar las salidas respecto al modelo BF16; el autor recomienda validar codigo y datos estructurados generados antes de usarlos.
- La perplejidad de esta cuantizacion (5,1785) es peor que la de IQ4_XS (5,0742); la ventaja de velocidad no implica ventaja de calidad.
- Requiere dos archivos obligatorios (modelo principal y PLE) mas archivos complementarios; un cliente que solo acepte un archivo unico no funcionara.
- Requiere una version reciente de llama.cpp con soporte para `qwen4exp` y `--ple`; las pruebas se hicieron en Linux con el build 12977.
- La tabla de embeddings Q8_0 vive en disco y debe descargarse aparte.
- La licencia Apache 2.0 se acompana de una licencia Qwen adicional para componentes derivados; revisar `LICENSE-Qwen` antes de uso comercial.
- Solo se documentan ingles y espanol como idiomas soportados.
- No se documenta soporte de tool calling, function calling ni agentes en la informacion disponible.
- Riesgo de alucinacion y sesgos no cuantificados en la informacion disponible; la prueba de esfuerzo alto agoto el presupuesto de tokens durante el razonamiento en varios casos.
- El rendimiento depende de la VRAM disponible, la memoria del host, la velocidad del almacenamiento y la carga de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/Zenifica/Swift-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion IQ4_XS de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/660ec6cb76afef682697c24d03c331ee2d9c0d05/IQ4_XS
- Build de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/1579b02545274244eb159d204218d8dfab37baf0
- Documentacion de la ficha: README.es.md, BENCHMARKS.md, RECIPE.md, STRATA.md, LICENSE, LICENSE-Qwen, NOTICE (en el repositorio de Hugging Face)
