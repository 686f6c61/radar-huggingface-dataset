# Spark-NYX/SparkQ1-Beta

## Resumen
SparkQ1-Beta es una cuantizacion del modelo Qwen4-35B-A3B, un transformer MoE hibrido (DeltaNet + QSA) con 256 expertos, orientado a generacion de codigo y flujos agénticos con tool calling. Lo publica el usuario Spark-NYX en Hugging Face bajo licencia Apache 2.0 y en un formato binario propietario `.q4core` (11,19 GB) que solo funciona con su motor CUDA propio, `q4engine-cuda` V6.1, incluido en el repositorio.

La propuesta es comprimir un MoE de 35 mil millones de parametros totales (A3B: unos 3 mil millones activos) a 2,50 bits por peso mediante cuantizacion asimetrica por bloques de 64, partiendo de pesos `Q8_0`, y mantener los 256 expertos sin podar. El objetivo declarado es ejecutar 64K de contexto en una GPU de portatil de 8 GB manteniendo en torno al 50 % de los expertos residentes en VRAM.

Su relevancia es acotada pero tecnica: documenta tecnicas poco comunes en modelos abiertos pequenos (cache KV hibrida K8V4, decodificacion flash Split-K, cabecera MTP especulativa, deduplicacion Pair-MoE) con mediciones concretas en una RTX 4060 Laptop. Como contrapartida, no es compatible con llama.cpp, Ollama ni vLLM, y el repositorio tiene 0 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido DeltaNet + QSA (base Qwen4-35B-A3B, 256 expertos) |
| Parametros totales | No disponible explicitamente; el nombre del modelo base indica 35B |
| Parametros activos | No disponible explicitamente; el sufijo A3B del modelo base indica ~3B |
| Longitud de contexto | Hasta 65.536 tokens (`--ctx 65536 --kv-type k8v4`) |
| Tipos de cuantizacion | Pesos `Q2_64` (2,50 bpw asimetrico, bloques de 64, origen `Q8_0`); cache KV `K8V4` (por defecto), `Q8_32` y `Q4_32` |
| Idiomas soportados | Ingles (en) e indonesio (id) segun la model card; la metadata de Hugging Face no lista idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | `.q4core` propietario (archivo `qwen4_35b_256e_q2_64_q8_0src.q4core`, 11,19 GB) |
| Libreria / motor | `q4engine-cuda` V6.1 (fuente en `engine/`) |
| Tokenizador | BPE oficial de Qwen4 (`vocab.tsv` + `merges.txt`, 247.587 merges) |
| Repositorio | 12,0 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen4-35B-A3B: un MoE de 256 expertos con atencion hibrida que combina DeltaNet (atencion lineal con estado recurrente) y QSA. SparkQ1-Beta no reentrena el modelo: solo cuantiza los pesos `Q8_0` originales a `Q2_64`, manteniendo los 256 expertos completos sin poda. Incluye ademas una cabecera MTP (`blk.40`) para decodificacion especulativa, con tasa de aceptacion declarada del 85-91 % y rollback de la cache KV cuando se rechaza.

Las innovaciones destacadas pertenecen al motor de inferencia mas que al modelo: cache KV contiguo alineado a 16 bytes por bloques de 32 (modo `K8V4`, con claves en INT8 y valores en 4 bits asimetrico, 9,28 KiB por token), decodificacion flash Split-K en 64 bloques, prefill con 8 cabeceras Q compartidas por cabecera KV, muestreo Top-256 en GPU, penalizacion de repeticion de 256 tokens en GPU, prefill troceado en bloques de 512 tokens, GEMM en tensor cores FP16 via cuBLAS, gestion de DeltaNet en 64 KB de memoria compartida y deduplicacion Pair-MoE sin sincronizacion. En la parte de runtime se incluye el pre-tokenizador oficial de Qwen4, ajustes de muestreo del modo thinking (`temp=0.60, top_p=0.95, top_k=20, min_p=0.05`) y un cortador de bucles n-grama a nivel de token que cierra automaticamente la etiqueta think tras 16 tokens de repeticion literal.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si hubo RLHF o DPO; esos datos pertenecen al modelo base y no se reproducen aqui.

## Capacidades
- Generacion de texto en ingles e indonesio.
- Generacion de codigo en Python y C++ con evaluacion declarada de 8/12 en Pass@1 (5/8 en Python, 3/4 en C++ compilado con `g++ -O2`).
- Depuracion y parcheo de codigo: 5/5 en la bateria de evaluacion del autor.
- Tool calling nativo con API compatible con OpenAI (`tools` / `tool_calls`) y coercion estricta de tipos JSON (enteros para `start_line` / `end_line`).
- Razonamiento agéntico de varios pasos con bucle anti-repeticion y cierre automatico de la etiqueta think.
- Recuerdo en contexto largo: 3/3 en la prueba de agujas a ~13,5K tokens y 100 % de recuerdo declarado en la comprobacion en vivo a 13.916 tokens.
- Cache de estado de prefijo (`StateSnapshot`) para reutilizar prefijos entre peticiones.
- Decodificacion especulativa integrada mediante cabecera MTP `blk.40`.
- Tokenizacion correcta de CSS, HTML, JS y rutas con guiones (mas de 18.000 tokens nativos segun la model card).
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso
- Asistente de codigo en portatil de 8 GB: ejecutar `q4engine-cuda` con `--ctx 65536 --kv-type k8v4` permite mantener un proyecto mediano en contexto y generar o parchear en Python y C++ a 74,9 tok/s de decodificacion con MTP en una RTX 4060 Laptop.
- Agente autonomo con herramientas: la API `tools` / `tool_calls` compatible con OpenAI y la coercion estricta de enteros permiten agentes que leen rangos de lineas de un archivo, aplican parches y verifican resultados sin fallos de esquema.
- Depuracion automatica en CI: la tasa declarada de 5/5 en depuracion y parcheo lo hace apto para tareas de correccion de errores de compilacion o tests fallidos en pipelines internos, siempre con verificacion posterior.
- Procesamiento de repositorios y documentacion extensa: con 64K de contexto y 100 % de recuerdo en agujas a ~13,5K tokens, sirve para preguntas sobre ficheros de configuracion, CSS y rutas de proyecto donde otros modelos pequenos fragmentan tokens.
- Atencion al cliente tecnica en indonesio e ingles: el soporte bilingue declarado y el contexto largo permiten conversaciones multi-turno con historial extenso, aunque la calidad fuera de esos dos idiomas no esta garantizada.
- Investigacion sobre cuantizacion extrema: el repositorio incluye el codigo del motor y los resultados de evaluacion (`eval_v4_results.json`), lo que permite reproducir y comparar tecnicas de cuantizacion a 2,50 bpw con cache KV hibrida.
- Evaluacion de decodificacion especulativa: la cabecera MTP con 85-91 % de aceptacion y rollback de KV es un banco de pruebas util para estudiar aceleracion especulativa en MoE de 256 expertos.

## Benchmarks y rendimiento
El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K) en el repositorio. Los datos disponibles son mediciones propias de velocidad y una evaluacion cualitativa interna.

Velocidad en RTX 4060 Laptop 8 GB (`sm_89`, 15 GiB RAM), prompt de 1.546 tokens, configuracion Auto Max Speed con 7.505,9 MiB de VRAM y 56,8 % de expertos en GPU:

| Configuracion | Prefill | Decode | Aceptacion MTP | Acierto de cache |
|---|---|---|---|---|
| V3 sin MTP | 2.562,2 ms (603,4 tok/s) | 52,83 tok/s | — | 83,1 % |
| V4 sin MTP | 2.491,4 ms (620,5 tok/s) | 57,30 tok/s | — | 83,5 % |
| V3 con MTP `blk.40` | 2.474,2 ms (624,8 tok/s) | 73,40 tok/s | 30/33 (90,9 %) | 92,1 % |
| V4 con MTP `blk.40` | 2.405,2 ms (642,8 tok/s) | 74,91 tok/s | 29/34 (85,3 %) | 91,5 % |

Otras mediciones declaradas: 98,29 tok/s de decode con prompt corto y MTP `blk.40`; 44,17 tok/s de decode a 13.916 tokens de contexto con `K8V4` y 7.506 MiB de VRAM totales (5.332/10.496 expertos en VRAM); 594 MiB de cache KV a 64K en modo `K8V4` (748 MiB en `q8`, 440 MiB en `q4`).

Evaluacion de calidad en `q4_server_cuda` (`--vram-mb 5000 --ctx 16384`, temperatura 0,0):

| Categoria | Resultado | Notas |
|---|---|---|
| Programacion Pass@1 (Python y C++) | 8/12 (66,7 %) | 5/8 Python, 3/4 C++, con tests unitarios y compilacion |
| Depuracion y parcheo | 5/5 (100 %) | Correcciones validas a la primera en Python y C++ |
| Tool calling agéntico (`tools`) | 6/8 (75,0 %) | 8/8 JSON valido; coercion estricta de enteros corregida |
| Recuerdo en contexto largo (~13,5K) | 3/3 (100 %) | Agujas al inicio, en medio y al final |
| Global | 22/28 (78,6 %) | Instantanea previa a la correccion: 21/28 (75,0 %) |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: el archivo de pesos ocupa 11,19 GB, por lo que no cabe completo en GPUs de consumo; el motor descarga expertos a RAM y mantiene en VRAM aproximadamente entre el 34 % y el 57 % segun `--vram-mb` (por ejemplo `--vram-mb 5000` da un 34,4 % de expertos residentes; 7.505,9 MiB dan un 56,8 %).
- Cache KV: 594 MiB a 64K en `K8V4`, 748 MiB en `q8` y 440 MiB en `q4`.
- GPU objetivo declarada: RTX 4060 Laptop (8 GB GDDR6, `sm_89`, 24 SM) con 15 GiB de RAM de sistema.
- Cabe en GPU de consumo de 8 GB con la configuracion descrita, pero exige el motor propietario compilado para `sm_89` y suficiente RAM host.
- No es compatible con llama.cpp, Ollama, vLLM ni TGI; el unico despliegue soportado es `q4engine-cuda` V6.1 con el servidor `q4_server_cuda`.
- Rendimiento observado: hasta 642,8 tok/s de prefill y 74,91 tok/s de decode con MTP en la configuracion de maximo uso de VRAM; 44,17 tok/s de decode a ~14K de contexto.
- No hay datos de latencia o throughput para GPUs de datacenter (A100, H100) ni para tarjetas consumer de gama alta con 16-24 GB.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SparkQ1-Beta (Qwen4-35B-A3B, Q2_64) | 35B totales / ~3B activos (segun nombre base) | 65.536 | 8/12 Pass@1 en codigo; 78,6 % global en evaluacion propia; 74,91 tok/s en RTX 4060 Laptop | Apache 2.0 | Hugging Face, 0 descargas, 1 like; solo motor `q4engine-cuda` |
| Qwen4-35B-A3B original | 35B totales / ~3B activos | No disponible en esta informacion | No disponible | No disponible | No disponible en esta informacion |
| Otros modelos cuantizados GGUF compatibles con llama.cpp / Ollama | No disponible | No disponible | No disponible | No disponible | Amplia, pero no comparable directamente por formato |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria para construir una comparativa numerica fiable.

## Limitaciones y advertencias
- Formato propietario `.q4core` con dependencia unica de un motor CUDA casero; no se puede usar con el ecosistema estandar (llama.cpp, Ollama, vLLM, TGI) ni en entornos sin CUDA.
- Cuantizacion agresiva a 2,50 bpw: la perdida de calidad frente al modelo `Q8_0` original no se mide con benchmarks estandar; las evaluaciones del autor son internas y sobre 28 elementos.
- Solo se declaran ingles e indonesio; el rendimiento en castellano u otros idiomas no esta evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no publica condiciones adicionales sobre el reparto del motor incluido en `engine/`; conviene revisar su contenido antes de integrarlo en produccion.
- Riesgo de alucinacion propio de un modelo de 3B activos en tareas complejas; la evaluacion de codigo es de 8/12 y la de tool calling de 6/8, con un fallo de coercion de enteros reconocido y corregido en el motor.
- El bucle anti-repeticion y el cierre automatico de la etiqueta think pueden truncar razonamientos legitimamente repetitivos a los 16 tokens.
- Modelo marcado como Beta, actualizado apenas cinco dias despues de su creacion (15 a 20 de diciembre de 2026), con 0 descargas y 1 like: no hay validacion externa ni comunidad que lo respalde.
- Los requisitos de VRAM asumen descarga parcial de expertos a RAM; en maquinas con menos de 15 GiB de RAM el comportamiento no esta documentado.
- No hay datos sobre sesgos, filtrado de seguridad ni comportamientos en dominios sensibles.

## Enlaces
- Hugging Face: https://huggingface.co/Spark-NYX/SparkQ1-Beta
- Repositorio con motor incluido: carpeta `engine/` dentro del repositorio de Hugging Face
- Resultados de evaluacion: `eval_v4_results.json` en el repositorio de Hugging Face
- No se han encontrado papers, blogs, demos ni repositorios externos adicionales en la informacion disponible.
