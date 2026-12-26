# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision `a9904d24`), publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. Su proposito es acercar al ecosistema Mac un modelo de arquitectura Nemotron H (identificada en los tags del repositorio como `nemotron_h`) con nomenclatura 30B-A3B, es decir, un modelo de tipo Mixture of Experts con parametros totales y activos diferenciados, sin que la model card publique cifras verificadas de parametros ni longitud de contexto del modelo original.

La version cuantizada ocupa 34,98 GB en disco y se distribuye con pesos safetensors compatibles con MLX, junto a una variante de 4 bits publicada por el mismo autor como alternativa de menor huella. La cuantizacion emplea un esquema afin de 8 bits con grupo de 64 y normas, escalas y sesgos en BF16, y el autor documenta su fidelidad frente al BF16 de referencia: divergencia KL de 0,004752 y acuerdo top-1 del 97,17 % en WikiText-2.

Es relevante ahora porque permite ejecutar inferencia local de un modelo MoE de gama alta en equipos Mac con memoria unificada de 48 GB o superior, con soporte de decodificacion especulativa MTP en oMLX, algo poco habitual en el catalogo MLX para modelos de esta clasificacion. El repositorio tiene 428 descargas y ningun "like" en el momento de la consulta, y fue creado el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (tag `nemotron_h`); no se detalla en la informacion disponible si es transformer, MoE o hibrida |
| Parametros totales | No disponible (la nomenclatura 30B-A3B sugiere 30B totales, dato no verificado) |
| Parametros activos | No disponible (la nomenclatura sugiere 3B activos, dato no verificado) |
| Longitud de contexto | No disponible en la model card; el autor tabula 8K en 48 GB y 32K desde 64 GB |
| Tipos de cuantizacion | 8 bits afin con grupo de 64 (normas, escalas y sesgos en BF16); variante 4 bits OBS publicada por separado |
| Idiomas soportados | No disponible |
| Licencia | other (hereda la del modelo base; no se detalla el texto) |
| Formato de pesos | safetensors para MLX; tamano del repositorio 35,0 GB |

## Arquitectura y entrenamiento

El repositorio es una cuantizacion post-entrenamiento de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. El tag `nemotron_h` apunta a la familia Nemotron H de NVIDIA, pero la model card no documenta la arquitectura interna, el numero de capas, la composicion de expertos ni el mecanismo de atencion. Tampoco se indica el regimen de entrenamiento del modelo original: no hay datos de tokens de preentrenamiento, composicion del corpus, ni si se aplicaron fases de RLHF o DPO.

La contribucion tecnica verificable es la propia cuantizacion: pesos categoricos de 8 bits con escala y sesgo por grupo de 64 parametros, manteniendo normas y metadatos en BF16 para reducir perdida de precision. El autor ofrece una tabla de fidelidad medida contra el BF16 original en WikiText-2 y en prosa reservada, y menciona soporte de decodificacion especulativa MTP (multi-token prediction) cuando se sirve con oMLX 0.8.6rc1 o superior mediante el ajuste `mtp_enabled = true`.

## Capacidades

- Generacion de texto en modo conversacional, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Ejecucion local en Apple Silicon mediante mlx-lm y oMLX.
- Decodificacion especulativa MTP con oMLX 0.8.6rc1 o posterior, lo que reduce la latencia por token en hardware Apple.
- Compatibilidad con prompt de "slowstart" y con la guia de Model Zoo de Xylolabs para agentes de programacion.
- No hay informacion disponible sobre soporte de tool calling, function calling, uso como agente multi-paso, capacidades multimodales (vision o audio) ni modo de razonamiento explicito.
- No hay informacion disponible sobre cobertura multilingue; el repositorio no declara idiomas.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede servirse con `mlx_lm.generate` o `omlx serve` sobre un Mac de 64 GB o mas y usarse como backend de un agente de codigo en red local, sin coste de API.
- Procesamiento de documentos de hasta 32K tokens en Mac Studio: encaja para resumir contratos, informes tecnicos o documentacion extensa manteniendo todo el contexto en memoria unificada.
- Prototipado de aplicaciones conversacionales en entornos sin GPU dedicada: con 48 GB de memoria unificada el modelo cabe con contexto de 8K, suficiente para pruebas de integracion de interfaces de chat.
- Evaluacion de calidad de cuantizacion en pipelines de investigacion: los datos de KL y acuerdo top-1 del autor permiten comparar 8 bits frente a 4 bits y frente a BF16 en la misma tarea sin montar infraestructura de servidor.
- Generacion de codigo asistida en equipos de desarrollo pequenos: al ser un peso abierto descargable, el equipo puede fijar la revision concreta del modelo y auditar los pesos utilizados.
- Servicio de chat de baja latencia en intranet mediante oMLX con MTP activado, aprovechando la decodificacion especulativa para mejorar el tiempo por token en hardware Apple.
- Inferencia por lotes sobre prosa o texto tecnico: el autor valida el modelo en WikiText-2 y en un conjunto de prosa reservado, lo que lo hace adecuado como referencia reproducible para experimentos de compresion.

## Benchmarks y rendimiento

Metricas de fidelidad frente al BF16 de referencia publicadas por el autor (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin, g=64) | 34,98 GB | 0,004752 | 97,17 % | 0,005568 | 97,06 % |
| Xylolabs MLX 4-bit (OBS) | 20,29 GB | 0,019470 | 94,25 % | 0,019010 | 94,65 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Huella en disco: 34,98 GB para la version de 8 bits; 20,29 GB para la variante de 4 bits del mismo autor.
- Memoria unificada y contexto segun la tabla del autor: 48 GB permite contexto de 8K; 64 GB, 128 GB y 256 GB permiten contexto de 32K.
- Equipos mediante citados: MacBook Pro, Mac mini, Mac Studio y Mac Studio Ultra.
- Solo Apple Silicon: es un formato MLX, no hay versiones GGUF ni safetensors para CUDA en este repositorio. No aplica directamente a A100, H100 ni RTX 4090.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), oMLX 0.8.6rc1 o superior para decodificacion especulativa MTP.
- Las cifras de latencia y throughput dependen del chip concreto y no se proporcionan en la informacion disponible; un MacBook Pro o Mac mini con 48 GB de memoria unificada es el minimo para 8K de contexto.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 8-bit (este) | 34,98 GB | 32K en 64 GB+ (8K en 48 GB) | KL 0,004752 y 97,17 % top-1 en WikiText-2 | other | MLX, Hugging Face, 428 descargas |
| Xylolabs MLX 4-bit (OBS) | 20,29 GB | no disponible | KL 0,019470 y 94,25 % top-1 en WikiText-2 | other | MLX, Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | no disponible | no disponible | Referencia BF16 de la que derivan las cuantizaciones | no disponible | Hugging Face, formatos no MLX |
| Alternativas en la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: incluso en 8 bits el acuerdo top-1 con el BF16 es del 97,17 % en WikiText-2, lo que implica un 2,83 % de tokens donde el modelo difiere de referencia y puede degradar tareas sensibles.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base; el autor se limita a informar de fidelidad numerica.
- Riesgo de alucinacion desconocido: no hay benchmarks de razonamiento, ataques de prompt ni evaluaciones factuales en la model card.
- Idiomas soportados no disponibles; no se garantiza calidad en castellano ni en otros idiomas distintos del ingles.
- Licencia "other": el texto no esta en la informacion disponible, y las condiciones del modelo base de NVIDIA deben revisarse antes de cualquier uso comercial.
- Requiere decodificacion especulativa MTP con oMLX 0.8.6rc1 o superior, version en estado release candidate; sin ese flag la latencia sera mayor.
- Confinado a Apple Silicon; para CUDA, vLLM o llama.cpp hay que usar otros pesos.
- El recuento de parametros no esta verificado; no conviene dimensionar infraestructura a partir de la nomenclatura 30B-A3B.
- Repositorio con muy poca traccion (0 likes, 428 descargas) y sin revision independiente publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante 4 bits: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-mlx-8bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
