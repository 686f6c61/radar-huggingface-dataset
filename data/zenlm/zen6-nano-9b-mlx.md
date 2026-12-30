# zenlm/zen6-nano-9b-mlx

## Resumen

Zen 6 Nano 9B MLX es una distribucion cuantizada a 4 bits del modelo Zen 6 Nano 9B, publicado por zenlm (Zen LM, con sede en San Francisco y vinculada a Hanzo AI y Zoo Labs Foundation) para su ejecucion en Apple Silicon mediante la libreria MLX. El repositorio contiene pesos en safetensors cuantizados por defecto a 4 bits con grupos de 64, acompanados de un chat template Jinja, el config, el indice de tensores y una lista de verificacion SHA256. Su orientacion declarada es el despliegue en el borde ("edge") para generacion de texto conversacional.

Segun la configuracion incluida, el modelo tiene 32 capas, un tamano oculto de 4096 y 262144 posiciones de contexto. El indice de tensores mapea 1275 nombres de tensor repartidos en 4 shards que suman 6.436.808.672 bytes. La card indica ademas que existe una version hermana con pesos GGUF ternarios, Zen 6 Nano 9B, con requisitos de cualificacion propios.

Es relevante ahora porque combina una ventana de contexto muy amplia con un formato de pesos pensado para portatiles con chip Apple y una licencia permisiva Apache-2.0. No obstante, la propia card advierte de que la certificacion de formatos emparejados "remains unverified", de modo que los datos de calidad deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5 segun tags; 32 capas, hidden size 4096) |
| Parametros totales | No disponible (el recuento de parametros de la plataforma no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 posiciones |
| Tipos de cuantizacion | 4-bit con grupos de 64 (formato MLX); existe build hermano en GGUF ternario |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors cuantizados (MLX), 4 shards, 1275 tensores, 6.436.808.672 bytes, repositorio de 10,0 GB |

## Arquitectura y entrenamiento

La configuracion distribuida describe un transformer de 32 capas con dimension oculta de 4096 y 262144 posiciones de contexto. Los tags del repositorio identifican la familia como qwen3_5, lo que sugiere una arquitectura derivada o compatible con Qwen 3.5, aunque la card no documenta mecanismos de atencion concretos ni si hay componentes hibridos o capas recurrentes.

El repositorio no detalla volumen de tokens, composicion del dataset, ni si hubo etapas de RLHF, DPO o aprendizaje por refuerzo. La unica referencia al entrenamiento es el fichero de procedencia de datos incluido en `eval_receipts/data_provenance.json`, que describe las entradas publicadas. La card tambien aclara que la "paired-format certification remains unverified", es decir, que no se certifica la equivalencia numerica entre este build MLX de 4 bits y el build GGUF ternario.

## Capacidades

- Generacion de texto y conversacion multi-turno con el chat template Jinja incluido.
- Contexto de hasta 262144 posiciones, adecuado para documentos extensos y conversaciones largas.
- Capacidad multilingue declarada, con enfasis en ingles y chino.
- Inferencia en Apple Silicon mediante la libreria MLX.
- Ejecucion local en entornos de borde ("edge") gracias a la cuantizacion de 4 bits.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se carga con MLX y el chat template incluido, permitiendo conversaciones multi-turno sin salida a la nube thanks a la ventana de 262144 posiciones.
- Analisis de documentos largos en portatil: la ventana de contexto permite cargar contratos, informes o libros completos y hacer preguntas sobre ellos sin fragmentar en exceso.
- Aplicaciones de borde sin conexion: al caber en memoria unificada de Apple Silicon en cuantizacion de 4 bits, resulta adecuado para demos y prototipos en entornos desconectados.
- Generacion de texto en chino e ingles: util para productos con usuarios bilingues donde no se quiere instrumentar dos modelos.
- Indexado y resumen de repositorios: el contexto largo permite resumir conjuntos de archivos en una sola pasada.
- Pruebas de integracion en pipelines de evaluacion: la card incluye SHA256SUMS y comandos de descarga reproducible con `--revision`, lo que facilita fijar snapshots en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los pesos en safetensors de 4 bits suman 6.436.808.672 bytes (unos 6,44 GB) repartidos en 4 shards; el repositorio ocupado en disco es de 10,0 GB.
- Debe ejecutarse en equipos con Apple Silicon (M1/M2/M3/M4 y derivados) por el uso de MLX; no esta planteado para GPU NVIDIA o AMD.
- Para cargarlo comodamente conviene un Mac con memoria unificada de 16 GB o superior; 8 GB queda muy justo dado el tamano de los pesos mas overhead y cache KV para contextos largos.
- Despliegue previsto: libreria MLX y el lanzador `mlx_lm` con `hf download` para obtener los ficheros. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este build concreto.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de otros modelos que permitan una comparativa rigurosa. Se indica unicamente la alternativa documentada en la propia card:

| Modelo | Formato | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Zen 6 Nano 9B MLX (este) | safetensors MLX 4-bit | 262144 | Apache-2.0 | Build para Apple Silicon |
| Zen 6 Nano 9B | GGUF ternario | no disponible | Apache-2.0 (enlazado desde la card) | Requisitos de cualificacion propios |

No se han encontrado en la informacion proporcionada otros modelos comparables.

## Limitaciones y advertencias

- La card advierte explicitamente de que la certificacion de formatos emparejados ("paired-format certification remains unverified"), por lo que no esta garantizada la equivalencia con el build GGUF ternario.
- El recuento de parametros de la plataforma no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No se documentan datos de entrenamiento, volumen de tokens, composicion ni alineamiento, lo que dificulta evaluar sesgos.
- Las capacidades multilingues solo se declaran de forma generica (en, zh, multilingual) sin evaluaciones por idioma.
- No se documentan capacidades de tool calling, agentes ni razonamiento extendido; no debe asumirse su existencia.
- Al ser un build de 4 bits, es esperable cierta perdida de calidad frente a pesos de mayor precision, aunque no se aporta medicion.
- La licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion (ver NOTICE).
- La distribucion esta atada al ecosistema MLX; en plataformas no Apple no hay ruta de despliegue documentada.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Version GGUF ternaria: https://huggingface.co/zenlm/zen6-nano-9b
- Configuracion: https://huggingface.co/zenlm/zen6-nano-9b-mlx/blob/main/config.json
- Chat template: https://huggingface.co/zenlm/zen6-nano-9b-mlx/blob/main/chat_template.jinja
- Indice de tensores: https://huggingface.co/zenlm/zen6-nano-9b-mlx/blob/main/model.safetensors.index.json
- Checksums: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/SHA256SUMS
- Procedencia de datos: https://huggingface.co/zenlm/zen6-nano-9b-mlx/blob/main/eval_receipts/data_provenance.json
- Licencia: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-9b-mlx/raw/main/NOTICE
- Sitio del autor: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
