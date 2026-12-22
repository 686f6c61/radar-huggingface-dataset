# YTan2000/Muse-Glimmer-1.5-30B-TQ

## Resumen

Muse-Glimmer-1.5-30B-TQ es una coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario YTan2000 bajo el esquema TurboQuant (TQT v2). El paquete incluye cuatro variantes de cuantizacion del modelo de texto (TQ_XS, TQ_S, TQ_M y TQ_L), un proyector de vision de 50 capas en BF16 y dos drafters especulativos DFlash2 (Q8_0 y Q4_0) para acelerar la decodificacion. El modelo base lo desarrolla meta-models y esta orientado a tareas image-text-to-text en ingles.

La relevancia de esta publicacion radica en la eficiencia: con la variante TQ_L (15,12 GB, 4,34 bits por peso) se obtiene un KLD medio de 0,03788 frente a la referencia BF16 y un 95,20% de coincidencia top-1, lo que permite ejecutar un modelo de 30.000 millones de parametros en una unica GPU de 24 GB con contexto de 64K en KV de 8 bits, o de hasta 1.048.576 tokens con KV de 4 bits. El repo ocupa 59,8 GB en total y requiere tqLLM 3.5.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de texto + proyector de vision de 50 capas ViT) |
| Parametros totales | 2.772.159.744 (segun metadatos del Hub); el nombre del modelo indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens con KV en q4_0; 65.536 con KV q8_0 en 24 GB |
| Tipos de cuantizacion | TQT v2: TQ_XS (3,39 bpw), TQ_S (3,44 bpw), TQ_M (3,60 bpw), TQ_L (4,34 bpw); Q8_0 y Q4_0 para el drafter; BF16 para el mmproj |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0, sujeta a los terminos del modelo base |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal que combina un modelo de lenguaje con un proyector de vision de 50 capas (ViT + projector) exportado en `Muse-Glimmer-1.5-30B-mmproj-BF16.gguf` (3,85 GB, cos_sim 0.999542 frente a la referencia). Las cuantizaciones TQT v2 aplican un esquema de cuantizacion de texto propietario de TurboQuant con cuatro niveles de calidad y bits por peso crecientes. El paquete incorpora ademas dos drafters DFlash2 con `block_size=16` para decodificacion especulativa: uno en Q8_0 (2,95 GB, recomendado) y otro en Q4_0 (1,56 GB, compacto).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card se centra en las cuantizaciones y no en el entrenamiento del modelo base. La innovacion tecnica destacable es la verificacion especulativa con DFlash2, que produce salida greedy identica byte a byte en codigo C++ corto mientras acelera la decodificacion hasta 5,71x en RTX 3090 y 6,79x en DGX Spark GB10.

## Capacidades

- Generacion de texto y razonamiento en ingles, con evaluaciones en GSM8K y GPQA Diamond.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de vision de 50 capas.
- Contexto largo: hasta 1.048.576 tokens con KV en 4 bits, verificado con una prueba de passkey de 248.347 tokens.
- Decodificacion especulativa con DFlash2 (`-md`) para acelerar la generacion.
- Modo de razonamiento y generacion de codigo (evaluado en tareas de codigo C++).
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla o imagenes junto con texto en conversaciones de hasta 64K tokens en una GPU de 24 GB, gracias al proyector de vision y al KV en 8 bits.
- Analisis de documentos largos con imagenes: con contexto de 1.048.576 tokens en KV de 4 bits, es adecuado para revisar informes extensos que incluyan figuras o diagramas.
- Generacion de codigo en produccion: la decodificacion especulativa DFlash2 acelera la generacion de codigo hasta 5,71x en RTX 3090 manteniendo salida greedy identica, lo que lo hace viable en pipelines de CI/CD.
- Razonamiento matematico y cientifico: los resultados de 196/200 en GSM8K-200 y 90,91% en GPQA Diamond lo respaldan para tareas de resolucion de problemas con verificacion.
- Despliegue en hardware de gama consumer: la variante TQ_L cabe en una RTX 3090 de 24 GB con 19,8 GB de pico de memoria, permitiendo inferencia local de un modelo de 30B.
- Procesamiento por lotes en DGX Spark GB10: con 128 GB de memoria unificada y contexto de 1M en q8_0, es adecuado para cargas de trabajo de contexto largo con throughput de 105 tok/s en decodificacion.
- Evaluacion de cuantizaciones en investigacion: las cuatro variantes TQT v2 con metricas KLD y top-1 publicadas sirven para estudiar el compromiso entre tamano y calidad.

## Benchmarks y rendimiento

| Metrica | TQ_L | TQ_M | TQ_S | TQ_XS |
|---|---:|---:|---:|---:|
| Tamano (GB) | 15,12 | 12,52 | 11,97 | 11,80 |
| Bits por peso | 4,34 | 3,60 | 3,44 | 3,39 |
| KLD medio vs BF16 | 0,03788 | 0,07286 | 0,10399 | 0,10554 |
| Top-1 vs BF16 (%) | 95,20 | 92,18 | 89,94 | 89,85 |
| GSM8K-200 | 196/200 | 196/200 | 196/200 | 196/200 |
| GPQA Diamond | 180/198 (90,91%) | - | - | - |

Rendimiento verificado con tqLLM 3.5.0, greedy y `--np 1`:

| Hardware | Configuracion | Contexto y KV | Decode codigo (tok/s) | Decode razonamiento (tok/s) | Prefill (tok/s) | Memoria pico |
|---|---|---|---:|---:|---:|---:|
| 1x RTX 3090 (24 GB) | TQ_L + DFlash2 Q8_0 | 32.768 (bf16) | 273,88 (47,98 sin drafter) | 202,85 | 2.535,9 | 19.865 MiB |
| 1x RTX 3090 (24 GB) | TQ_L + DFlash2 Q8_0 | 65.536 (q8_0) | 271,15 | - | 2.494,3 | 19.893 MiB |
| 1x RTX 3090 (24 GB) | TQ_L + DFlash2 Q8_0 | 131.072 (q4_0) | 270,73 | - | 2.204,7 | 19.915 MiB |
| 1x RTX 3090 (24 GB) | TQ_S..TQ_L + DFlash2 Q8_0 + mmproj | 8.192 (bf16) | 112,22 - 155,85 | - | 2.436,9 - 2.482,9 | 18.194 - 20.594 MiB |
| 1x RTX 3090 (24 GB) | TQ_S sin drafter, passkey de 248.347 tokens | 1.048.576 (q4_0) | 18,62 (tras 248K) | - | 980,97 | 18.313 MiB |
| 2x RTX 3090 (48 GB) | TQ_L + DFlash2 Q8_0 (auto-split) | 262.144 (q8_0) | 288,89 | - | 2.302,2 | 23.659 MiB |
| 2x RTX 3090 (48 GB) | Q8_0 (29,61 GB) + DFlash2 Q8_0 | 131.072 (q8_0) | 152,59 | 119,9 | 1.718,7 | 36.609 MiB |
| DGX Spark GB10 (128 GB) | TQ_L + DFlash2 Q8_0 | 1.048.576 (q8_0) | 105,47 | 81,60 | 1.056,8 | 35.290 MiB |
| Tesla V100 (16 GB) | TQ_XS + DFlash2 Q4_0 | hasta 147.456 (294.912 plano) | 28,04 | - | 810,72 | 16.097 MiB |
| Apple M5 Pro (48 GiB) | MLX Q4-g64 + head Q8-g64 | 8.192 (bf16) | 15,28 | - | 349,3 - 458,4 | 12,70 GiB RSS |

## Requisitos de hardware

- VRAM estimada: 11,80-15,12 GB para las variantes TQT v2 de texto, mas 3,85 GB si se usa el proyector de vision y 2,95 GB (Q8_0) o 1,56 GB (Q4_0) para el drafter DFlash2.
- GPU recomendadas: RTX 3090 (24 GB) para TQ_L con contexto de 64K-131K; 2x RTX 3090 para 262K; DGX Spark GB10 (128 GB) para 1M con KV q8_0; Tesla V100 (16 GB) con TQ_XS y drafter Q4_0.
- Cabe en GPU consumer de 24 GB (RTX 3090) con pico de 19,9 GB; tambien en Apple M5 Pro de 48 GiB mediante MLX (12,70 GiB RSS).
- Opciones de despliegue: tqLLM 3.5.0 o superior (binario `tqserve`, wheel Python o imagen Docker `ytan2000/tqllm:latest`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato TQT.
- Latencia y throughput: decodificacion de hasta 273,88 tok/s en RTX 3090 con DFlash2 Q8_0 (47,98 tok/s sin drafter), prefill de 2.535,9 tok/s; en DGX Spark GB10, 105,47 tok/s de decode y 1.056,8 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TQ (este) | ~30B (2,77B en metadatos) | hasta 1.048.576 | Apache-2.0 | GGUF TQT v2 | Cuantizacion turboquant con DFlash2 |
| Muse-Glimmer-1.5-30B (base) | ~30B | no disponible | Apache-2.0 | safetensors/BF16 | Referencia BF16 del que deriva |
| Muse-Glimmer-1.5-30B Q8_0 (en el mismo repo) | ~30B | 131.072 | Apache-2.0 | GGUF Q8_0 (29,61 GB) | Mayor tamano, 152,59 tok/s en 2x RTX 3090 |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- No se documentan sesgos conocidos ni tasas de alucinacion en la model card.
- Requiere tqLLM 3.5.0 o superior; no es compatible con motores GGUF estandar como llama.cpp u Ollama segun la informacion disponible.
- La licencia Apache-2.0 esta sujeta a los terminos y politica de uso de los modelos base `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-assistant`, que deben revisarse antes de uso comercial.
- El contexto de 1.048.576 tokens solo es viable con KV en q4_0 y con throughput reducido (18,62 tok/s tras 248K tokens en RTX 3090).
- Los metadatos del Hub indican 2.772.159.744 parametros, en discrepancia con el nombre del modelo (30B); debe verificarse antes de planificar el despliegue.
- El uso del proyector de vision reduce el throughput de decodificacion (112-156 tok/s frente a 273 tok/s solo texto) y aumenta el pico de memoria hasta 20,6 GB.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base assistant: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio tqLLM: https://github.com/turbo-tan/tqllm
- Instalador tqLLM: https://tqllm.com/install.sh
