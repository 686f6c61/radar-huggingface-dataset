# Nondual-Observer/Qwen3.5-0.8B-SGNE-CC

## Resumen

Qwen3.5-0.8B-SGNE-CC es un checkpoint derivado de Qwen/Qwen3.5-0.8B (873 millones de parametros) publicado por el autor independiente Igor M. Zhuk bajo el identificador Nondual-Observer. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es el resultado de una edicion directa de pesos (weight editing) mediante la tecnica SGNE-CC (Spherical Gated Norm-preserving Edit, Column-Constrained), que modifica un subconjunto muy pequeno de matrices del modelo base sin cambiar su arquitectura ni su tokenizador.

La propuesta del autor es que este tipo de edicion en el espacio de pesos puede mejorar el razonamiento matematico y de sentido comun sin reentrenamiento, y el repositorio incluye tanto el checkpoint BF16 listo para usar (model.safetensors) como un parche compacto de 3,13 MiB (sgne_cc_dna_delta.npz) que puede aplicarse sobre los pesos oficiales de Qwen3.5-0.8B para verificar la geometria del cambio. El modelo hereda la arquitectura hibrida de Qwen3.5, con capas de atencion y capas recurrentes GatedDeltaNet, y soporta contexto de hasta 32.768 tokens nuevos.

Es relevante ahora por dos motivos: por un lado, es un ejemplo practico y reproducible de edicion de pesos verificable criptograficamente (SHA-256) y numericamente (FP64); por otro, el autor publica una comparacion contra otra tecnica de edicion de pesos (MIT-p50c) en cinco suites de benchmark bajo dos configuraciones de decodificacion, lo que permite evaluar el metodo con cierto rigor. La licencia es no comercial y restringida a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion y capas recurrentes GatedDeltaNet (arquitectura Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nuevos (limite de evaluacion; contexto nativo del modelo base no detallado) |
| Tipos de cuantizacion | BF16 (checkpoint publicado); cuantizaciones GGUF no disponibles en el repo |
| Idiomas soportados | en, zh, ru, de, es, fr, ja, ar |
| Licencia | dot-sgne-non-commercial-research-1.0 (solo investigacion, no comercial) |
| Formato de pesos | safetensors (BF16) + parche NPZ de 3,13 MiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer hibrido que combina capas de atencion con capas recurrentes GatedDeltaNet (mecanismo de atencion lineal recurrente con compuertas). SGNE-CC no reentrena el modelo: aplica una edicion en el espacio de pesos sobre dos tipos de matrices. Segun la model card, se modifican 802 columnas de mlp.down_proj en 15 capas feed-forward y 1.182 columnas de linear_attn.out_proj en 9 capas recurrentes GatedDeltaNet, ademas de una unica fila de compuerta recurrente (fila 12, capa 16, coseno 0,986582). Las capas de atencion quedan intactas.

La edicion afecta a 2.032.640 escalares (0,270% de los pesos de texto; 1.993.382 cambiados a nivel de bit en BF16). El autor afirma tres propiedades verificables: preservacion de la norma de columna dentro del redondeo BF16 (ratio en [0,998375, 1,001620]), distribucion del cambio entre capas feed-forward y recurrentes (participacion del primer modo singular del 67,58% en la capa 15, 73,43% en la 19 y 55,92% en la 23) y un unico desplazamiento de fila de compuerta. No se detalla en la informacion proporcionada el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el metodo es de edicion post-entrenamiento, no de entrenamiento adicional.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso, heredadas de Qwen3.5-0.8B.
- Razonamiento matematico y resolucion de problemas tipo MATH-500 y GSM8K (evaluado en la model card).
- Razonamiento de sentido comun y tareas de benchmark tipo BBH-160.
- Soporte multilingue en ocho idiomas: ingles, chino, ruso, aleman, espanol, frances, japones y arabe.
- Capacidad de imagen-a-texto declarada en los tags del repositorio (image-text-to-text), aunque la model card se centra en texto.
- Compatible con tool calling y function calling en la medida en que lo sea el modelo base (no se detalla en la informacion disponible).
- Compatible con motores de inferencia estandar (Transformers, vLLM, SGLang) sin cambios en el codigo.
- Modo de decodificacion determinista (greedy, T=0, pp=0) y modo con ajustes de model card (T=0.6, pp=1.5).

## Casos de uso

- Investigacion en edicion de pesos: el repositorio permite reproducir el experimento aplicando el parche de 3,13 MiB sobre Qwen3.5-0.8B y verificando SHA-256 y geometria en FP64 con apply_dna_patch.py.
- Evaluacion comparativa de tecnicas de weight-space programming: util para contrastar SGNE-CC con MIT-p50c en las cinco suites publicadas bajo decodificacion greedy y con sampling.
- Experimentos de razonamiento matematico en entornos con recursos limitados: al ser un modelo de 0,8B en BF16, cabe en GPUs de consumo y permite iterar rapidamente sobre MATH-500.
- Docencia y formacion en interpretabilidad: sirve para mostrar como un cambio de 0,27% de los pesos afecta al comportamiento en benchmarks, con trazabilidad completa.
- Validacion de pipelines de auditoria de modelos: el parche NPZ y el verificador offline son utiles para probar flujos de verificacion de integridad de pesos.
- Prototipado multilingue de bajo coste: cubre ocho idiomas con un modelo pequeno, adecuado para demos y pruebas de concepto internas.
- Reproduccion de resultados cientificos: los 38 ficheros de traza y 52 ficheros con SHA-256 del repositorio GitHub permiten replicar los experimentos del preprint.

## Benchmarks y rendimiento

La model card reporta resultados parciales de una matriz 5 x 2 (cinco suites, dos configuraciones de decodificacion) con limite de 32.768 tokens nuevos. Los datos numericos completos no estan incluidos en la informacion proporcionada; solo se citan los siguientes:

| Benchmark | Configuracion | SGNE-CC | MIT-p50c (referencia) |
|---|---|---|---|
| MATH-500 | Greedy (T=0, pp=0) | no disponible en detalle | 25/500 (5,00%) |
| MATH-500 | Model card (T=0.6, pp=1.5) | no disponible en detalle | 259/500 (51,80%) |
| BBH-160 | ambas | no disponible en detalle | no disponible en detalle |
| Resto de suites (5 de 5) | ambas | superior a MIT-p50c segun el autor | inferior |

El autor afirma que SGNE-CC supera a MIT-p50c en las 5 de 5 suites bajo decodificacion greedy. No se han publicado en la informacion disponible los valores absolutos de SGNE-CC por suite ni comparaciones con el modelo base Qwen3.5-0.8B sin editar.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,8 GB para los pesos (873M parametros x 2 bytes) mas overhead de activaciones y cache KV para 32.768 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 con contexto completo; A100, H100 o L40S para mayor throughput.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes.
- Opciones de despliegue: vLLM (vllm serve ... --language-model-only --max-model-len 32768), Transformers con device_map="auto", SGLang. No se documenta soporte GGUF/llama.cpp en el repo, aunque existe una replicacion independiente en llama.cpp citada por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-0.8B-SGNE-CC | 873M | 32.768 | No comercial, solo investigacion | Checkpoint editado con SGNE-CC |
| Qwen/Qwen3.5-0.8B (base) | 873M | no disponible | Segun Qwen (no detallada aqui) | Modelo original sin editar |
| DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 | 1,5B | no disponible | No comercial, solo investigacion | Misma tecnica aplicada a otro base |
| MIT-p50c (tecnica de edicion) | sobre Qwen3.5-0.8B | 32.768 | no disponible | Tecnica competidora comparada en el paper |

No se dispone de datos de rendimiento absoluto de SGNE-CC frente a Qwen3.5-0.8B base en la informacion proporcionada, por lo que la comparativa de calidad queda incompleta.

## Limitaciones y advertencias

- Licencia dot-sgne-non-commercial-research-1.0: prohibido el uso comercial; solo investigacion.
- El metodo es una edicion de pesos sobre un modelo base; los sesgos y riesgos de alucinacion del modelo original se heredan y no se documentan mitigaciones especificas.
- La mejora reportada se limita a cinco suites y dos configuraciones de decodificacion; no hay evaluacion en tareas abiertas, agenticas ni de codigo.
- El autor es un investigador independiente; los resultados no han sido replicados de forma independiente salvo la replicacion en llama.cpp citada (Uhlemann, v0.5).
- El limite de contexto evaluado es de 32.768 tokens nuevos; no se detalla el comportamiento mas alla de ese limite.
- El soporte de imagen-a-texto aparece en los tags pero no se documenta en la model card; tratarlo como no verificado.
- No se publican datos de sesgo, toxicidad ni evaluaciones de seguridad.
- La trazabilidad depende de ficheros externos (GitHub, Zenodo, Hexagon); la verificacion requiere descargar el parche y ejecutar apply_dna_patch.py.

## Enlaces

- Hugging Face: https://huggingface.co/Nondual-Observer/Qwen3.5-0.8B-SGNE-CC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Preprint SGNE-CC v1+v2: https://hexagonmath.org/abs/2611.00955v1 (PDF: https://hexagonmath.org/pdf/2611.00955v1)
- Repositorio GitHub del estudio: https://github.com/Nondual-Observer/dna-weight-editing
- Deposito Zenodo: https://doi.org/10.5281/zenodo.24235218
- Follow-up SGNE-CC v2 (DeepSeek-R1-Distill-Qwen-1.5B): https://huggingface.co/Nondual-Observer/DeepSeek-R1-Distill-Qwen-1.5B-SGNE-CC-v2 y https://github.com/Nondual-Observer/deepseek-r1-1.5b-sgne-cc-v2 (DOI: https://doi.org/10.5281/zenodo.24398165)
- Replicacion independiente en llama.cpp (Uhlemann): https://doi.org/10.5281/zenodo.24420522
- Marco teorico DOT, Parte I: https://hexagonmath.org/abs/2612.00140v1 (PDF: https://hexagonmath.org/pdf/2612.00140v1)
- Marco teorico DOT, Parte II: https://hexagonmath.org/abs/2612.00141v1 (PDF: https://hexagonmath.org/pdf/2612.00141v1)
- Repositorio DOTheory: https://github.com/Nondual-Observer/DOTheory (DOI concepto: https://doi.org/10.5281/zenodo.23481643)
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
- Blog de referencia sobre weight-space programming (MIT CSAIL): https://rikiyat.github.io/blog/weight-space-programming/
