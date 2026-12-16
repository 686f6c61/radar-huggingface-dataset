# Nondual-Observer/Qwen3.5-0.8B-SGNE-CC

## Resumen

Qwen3.5-0.8B-SGNE-CC es un checkpoint derivado de Qwen/Qwen3.5-0.8B, publicado por el autor independiente Nondual-Observer (Igor M. Zhuk), que aplica una edicion de pesos en espacio de pesos bautizada como SGNE-CC (Spherical Gated Norm-preserving Edit, Column-Constrained). No es un fine-tuning clasico sobre datos nuevos: el repositorio distribuye un checkpoint BF16 listo para usar (`model.safetensors`) mas un parche compacto de 3,13 MiB (`sgne_cc_dna_delta.npz`) que modifica un subconjunto muy pequeno de los pesos del modelo base (0,270% de los pesos de texto).

El modelo conserva la arquitectura y el tamano del base: 873.438.784 parametros, ventana de contexto de 32.768 tokens y arquitectura hibrida con capas recurrentes GatedDeltaNet, segun los tags y la documentacion del repositorio. El objetivo declarado de la edicion es mejorar el razonamiento bajo decodificacion greedy pura (T = 0, pp = 0), un regimen en el que, segun el autor, otras ediciones de pesos comparables (MIT-p50c) se degradan de forma severa.

Su relevancia es fundamentalmente metodologica: propone una tecnica de edicion de pesos verificable (con auditoria SHA-256 y geometria en FP64) y una licencia de investigacion no comercial. No es un modelo pensado para produccion comercial, sino para experimentacion reproducible en edicion de pesos y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas recurrentes GatedDeltaNet y atencion (familia Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (limite de evaluacion declarado; `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (checkpoint en BF16) |
| Idiomas soportados | en, zh, ru, de, es, fr, ja, ar |
| Licencia | dot-sgne-non-commercial-research-1.0 (licencia `other`, solo investigacion no comercial) |
| Formato de pesos | safetensors (BF16) + parche NPZ de 3,13 MiB (`sgne_cc_dna_delta.npz`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 873 millones de parametros con una arquitectura hibrida que combina capas de atencion con capas recurrentes GatedDeltaNet (el repositorio menciona explicitamente `linear_attn.out_proj` en 9 capas recurrentes GatedDeltaNet). No se ha realizado un entrenamiento nuevo sobre corpus adicional: la modificacion consiste en una edicion de pesos en espacio de pesos ("weight-space programming") aplicada sobre el checkpoint oficial.

La edicion SGNE-CC modifica 2.032.640 escalares (0,270% de los pesos de texto; 1.993.382 cambiados bit a bit en BF16) distribuidos en 802 columnas de `mlp.down_proj` en 15 capas feed-forward y 1.182 columnas de `linear_attn.out_proj` en 9 capas recurrentes, mas una unica fila de compuerta recurrente (fila 12 de la capa 16, coseno 0,986582). Las capas de atencion no se tocan. La propiedad geometrica clave es la preservacion de normas de columna dentro del redondeo BF16 (como maximo 0,1625% de desviacion, ratio en [0,998375, 1,001620]), con un angulo de rotacion mediano de 8,8 grados y maximo de 93,7 grados. El primer modo singular concentra el 67,58% (capa 15), 73,43% (capa 19) y 55,92% (capa 23) de la energia de actualizacion.

El autor reporta que, al eliminar muestreo aleatorio y penalizacion de presencia (decodificacion greedy, T = 0, pp = 0), la edicion MIT-p50c cae de 259/500 (51,80%) a 25/500 (5,00%) en MATH-500 con cortes del 95%, mientras que SGNE-CC supera a MIT-p50c en las 5 de 5 suites evaluadas. No se detallan en la informacion disponible los datos de preentrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento multi-paso, con enfasis declarado en el regimen de decodificacion greedy puro.
- Razonamiento matematico (evaluado en MATH-500) y logico (evaluado en BBH-160).
- Capacidad multimodal declarada en los metadatos del Hub (`image-text-to-text`, tag `image-text-to-text`), aunque la model card se centra en texto y el quickstart usa `AutoModelForCausalLM`.
- Soporte multilingue en 8 idiomas: ingles, chino, ruso, aleman, espanol, frances, japones y arabe.
- Compatible con endpoints del Hub (`endpoints_compatible`) y con inferencia estandar en Transformers, vLLM y SGLang sin cambios en el codigo de inferencia.
- Capacidad de auditoria y reconstruccion local del parche mediante `apply_dna_patch.py` (verificacion SHA-256 y geometria de pesos en FP64).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible en edicion de pesos: el repositorio permite verificar el parche con `apply_dna_patch.py --verify-only` y comparar geometria de pesos en FP64 contra el modelo oficial, lo que lo hace adecuado para estudios academicos sobre weight-space programming.
- Evaluacion de robustez bajo decodificacion greedy: util para medir como se comportan ediciones de pesos cuando se elimina el muestreo aleatorio y la penalizacion de presencia, un escenario relevante para sistemas deterministas.
- Razonamiento matematico de baja latencia en entornos de investigacion: con 873 millones de parametros y contexto de 32.768 tokens, puede ejecutarse en GPU de consumo para experimentos de MATH-500 y BBH-160.
- Prototipado de asistentes multilingues en laboratorio: cubre 8 idiomas (incluido espanol) y permite validar pipelines de generacion conversacional antes de escalar a modelos mayores.
- Banco de pruebas para tecnicas de cuantizacion: al ser un checkpoint BF16 pequeno, sirve para medir el impacto de cuantizaciones posteriores sobre pesos editados con normas de columna preservadas.
- Educacion y divulgacion tecnica: el material incluye preprint, 38 ficheros de traza, 20 graficos y un verificador offline en CPU, lo que facilita reproducir resultados en docencia o seminarios.
- Replicacion independiente en llama.cpp: existe una replicacion externa documentada (Dave Uhlemann, *Knowing Is Not Committing v0.5*, secciones 3.13-3.14), lo que permite validar el comportamiento en motores locales.

## Benchmarks y rendimiento

La informacion proporcionada menciona evaluaciones en una matriz de 5 suites x 2 configuraciones de decodificacion (greedy T = 0, pp = 0 y ajustes de model card T = 0,6, pp = 1,5) con limite de 32.768 tokens nuevos, pero solo se detallan cifras concretas para MATH-500 y la comparacion contra MIT-p50c. No se han publicado en la informacion disponible las cifras completas de SGNE-CC por suite.

| Benchmark | Configuracion | MIT-p50c | SGNE-CC |
|---|---|---|---|
| MATH-500 (estricto) | Greedy T = 0, pp = 0 | 25/500 (5,00%) | no disponible en cifras; supera a MIT-p50c en 5/5 suites |
| MATH-500 (estricto) | Model card T = 0,6, pp = 1,5 | 259/500 (51,80%) | no disponible |
| BBH-160 | Greedy y model card | no disponible | no disponible en cifras |
| Resto de suites (3) | Greedy y model card | caida de 2,2x a 13,5x | supera a MIT-p50c en 5/5 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8 GB de pesos mas overhead de activaciones y cache KV; el tamano del repositorio es de 1,8 GB.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en BF16 (por ejemplo RTX 3050, RTX 4060, RTX 4090); con cuantizacion a 8 o 4 bits cabria en GPUs de 2-3 GB, aunque no se documentan recetas de cuantizacion.
- GPU recomendadas para produccion o evaluacion a contexto completo de 32.768 tokens: A100, H100 o L40S por margen de memoria para cache KV; en consumer, RTX 4090 o RTX 3090.
- Opciones de despliegue documentadas: vLLM (`vllm serve ... --language-model-only --max-model-len 32768`), Transformers con `dtype=torch.bfloat16` y `device_map="auto"`, SGLang y replicacion en llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Verificacion del parche: puede ejecutarse en CPU (`apply_dna_patch.py --verify-only`), sin GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-SGNE-CC | 873.438.784 | 32.768 | Edicion de pesos SGNE-CC sobre Qwen3.5-0.8B | dot-sgne-non-commercial-research-1.0 (no comercial) | Hugging Face, 777 descargas |
| Qwen/Qwen3.5-0.8B | no disponible en la informacion | no disponible en la informacion | Modelo base oficial | no disponible en la informacion | Hugging Face (oficial) |
| MIT-p50c (edicion de pesos sobre el mismo base) | mismo base | 32.768 en la evaluacion | Edicion de pesos alternativa | no disponible | Referenciado en el preprint del autor |
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1.500 millones (aprox., segun nombre) | no disponible | Seguimiento de SGNE-CC v2 | no disponible | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- Licencia estrictamente no comercial: `dot-sgne-non-commercial-research-1.0` prohibe el uso comercial; debe revisarse el fichero LICENSE antes de cualquier despliegue en produccion.
- El modelo es una edicion de pesos de un modelo base de terceros; los sesgos y riesgos de alucinacion heredados de Qwen3.5-0.8B no se han reevaluado en la informacion disponible.
- El enfasis en decodificacion greedy (T = 0, pp = 0) sugiere que el comportamiento puede diferir de forma notable con muestreo aleatorio o penalizacion de presencia; no se documentan curvas completas para SGNE-CC.
- No hay cifras publicadas en la informacion disponible para la mayoria de suites de benchmark, solo la comparacion relativa frente a MIT-p50c.
- El autor es un investigador independiente y el material esta vinculado a un marco teorico propio (Distinction Observable Theory) y a preprints alojados en hexagonmath.org; conviene tratar los resultados como no replicados de forma independiente salvo la replicacion parcial en llama.cpp citada.
- La model card declara capacidad image-text-to-text en los metadatos, pero el quickstart y la documentacion se centran en texto; la multimodalidad no esta verificada en la informacion disponible.
- El contexto maximo documentado en la evaluacion es de 32.768 tokens nuevos; no se especifica el contexto nativo maximo del modelo base.
- No se documentan recetas de cuantizacion (GGUF, AWQ, GPTQ) ni su efecto sobre los pesos editados.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Preprint combinado SGNE-CC v1 + v2: https://hexagonmath.org/2611.00955v1
- Repositorio GitHub del estudio: https://github.com/Nondual-Observer/dna-weight-editing
- Deposito Zenodo: https://doi.org/10.5281/zenodo.24235218
- Seguimiento SGNE-CC v2 en Hugging Face: https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2
- Seguimiento SGNE-CC v2 en GitHub: https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2
- Zenodo del seguimiento: https://doi.org/10.5281/zenodo.24398165
- Replicacion independiente en llama.cpp: https://doi.org/10.5281/zenodo.24420522
- Marco teorico DOT, parte I: https://hexagonmath.org/2612.00140v1
- Marco teorico DOT, parte II: https://hexagonmath.org/2612.00141v1
- GitHub DOTheory: https://github.com/Nondual-Observer/DOTheory
- Zenodo Concept DOI: https://doi.org/10.5281/zenodo.23481643
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
- Referencia MIT-p50c (blog weight-space programming): https://rikiyat.github.io/blog/weight-space-programming/
