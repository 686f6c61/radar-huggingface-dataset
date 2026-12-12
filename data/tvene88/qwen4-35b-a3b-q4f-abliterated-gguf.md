# Tvene88/Qwen4-35B-A3B-Q4F-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-Q4F-Abliterated-GGUF es una compilacion GGUF del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Tvene88. No se trata de un modelo entrenado desde cero, sino de un ensamblaje por transplante de tensores: combina el tronco abliterado (sin rechazos) en 8 bits de SC117, los expertos compartidos en BF16 y los expertos enrutados en cuantizacion mixta Q4_K/Q5_K de Unsloth. El objetivo declarado es ofrecer una ventana de contexto de 524.288 tokens en una unica GPU de 32 GB.

La arquitectura subyacente es `qwen4exp`, un transformer hibrido con 41 bloques: atencion lineal con estado recurrente que alterna con atencion dispersa seleccionada por un indexador (un bloque de atencion de cada cuatro), y una capa feed-forward de mezcla de expertos con 256 expertos enrutados (8 activos) mas un experto compartido. Incluye cuatro flujos de hiperconexion y una tabla de embeddings de n-gramas hasheada de 20.500 millones de parametros. El bloque 40 es una cabeza de prediccion multi-token (MTP).

El modelo es relevante para quienes necesitan contexto extremadamente largo en hardware de consumo o de una sola tarjeta, a costa de asumir el comportamiento abliterado (sin las barreras de rechazo originales de Qwen) y de una licencia Apache 2.0 que permite uso comercial. Es texto unicamente: no incluye proyector de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (transformer hibrido: atencion lineal + atencion dispersa con indexador, MoE) |
| Parametros totales | 56.376.690.560 (56,38 mil millones) |
| Parametros activos | 8 de 256 expertos enrutados por token (mas experto compartido); total activo no disponible |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | Q4F: expertos enrutados IQ4_XS/Q4_K/Q5_K, tronco Q8_0, expertos compartidos BF16, routers/norms/SSM F32, tabla n-gramas IQ4_NL |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards: Q4F-00001-of-00002.gguf y Q4F-00002-of-00002.gguf) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea la arquitectura `qwen4exp` con 41 bloques. Los bloques 0-39 forman la pila principal, en la que la atencion lineal con estado recurrente de tamano fijo alterna con atencion dispersa autoseleccionada mediante un indexador: hay un bloque de atencion de cada cuatro, diez en total, con 2 cabezas KV y un top-k del indexador de 2.048. La capa feed-forward es una mezcla de 256 expertos enrutados (8 activos por token) mas un experto compartido. El modelo incorpora ademas cuatro flujos de hiperconexion y una tabla de embeddings de n-gramas hasheada de 20.500 millones de parametros (entrada por capa). El bloque 40 es una cabeza de prediccion multi-token (MTP) de un solo bloque.

Esta build concreta no fue entrenada ni afinada: es un ensamblaje por transplante de tensores. Cada tensor del shard 1 se copio byte a byte de un fichero donante, salvo 192 tensores del tronco que una build local anterior recuantizo de BF16 a Q8_0. Los expertos enrutados (18,52 GiB) proceden sin cambios de Unsloth UD-Q4_K_S; el tronco (proyecciones de atencion, atencion lineal, hiperconexion y proyecciones clave/valor de n-gramas) en Q8_0, los expertos compartidos y el indexador de atencion dispersa en BF16, y routers, norms y parametros SSM en F32 proceden de SC117 UD-Q8_K_XL. El comportamiento abliterado (eliminacion de rechazos) tambien procede de SC117, incluidos los 78 tensores de los bloques 8-33 que la abliteracion edito. La tabla de n-gramas (shard 2) va en IQ4_NL. El diseno se apoya en que los expertos suponen el 86 % del shard 1 pero solo 8 de 256 se ejecutan por token, mientras que el tronco (3,27 GB) se ejecuta para cada token.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta multi-turno con contexto muy largo (hasta 524.288 tokens).
- Comportamiento abliterado: responde sin las barreras de rechazo del modelo Qwen original.
- Cabeza MTP (prediccion multi-token) para decodificacion especulativa, con 15-45 % mas de velocidad de decodificacion que sin ella entre 25K y 510K tokens.
- Soporte de decodificacion con cache de contexto larga (q4_0) en una sola GPU de 32 GB.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No incluye vision: el build no trae proyector `mmproj`, aunque los repos base y donante sean image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Analisis de documentos extensos: con 524.288 tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin truncar, manteniendo el tronco en la GPU y la tabla de n-gramas en memoria host.
- Asistentes conversacionales de contexto largo: gestiona conversaciones multi-turno con historial muy extenso gracias a la ventana de 512K y a la decodificacion rapida (102-154 tokens/s segun profundidad de contexto en el host de referencia).
- Generacion de texto sin filtros para investigacion: al estar abliterado, es adecuado para estudios sobre comportamiento de modelos sin barreras de rechazo, analisis de sesgos o evaluacion de seguridad, siempre con supervision humana.
- Despliegue en una sola GPU de 32 GB: permite servir un modelo de 56 mil millones de parametros con contexto largo en hardware de una tarjeta (por ejemplo, una GPU profesional de 32 GB), reduciendo costes de infraestructura frente a despliegues multi-GPU.
- Procesamiento por lotes de textos largos: la velocidad de decodificacion sostenida a profundidades de 318K-510K tokens lo hace viable para tareas de resumen o extraccion sobre corpus de gran tamano.
- Experimentacion con decodificacion especulativa: la cabeza MTP integrada permite probar y medir aceleraciones de decodificacion en pipelines de llama.cpp sin hardware adicional.
- Prototipado local con llama.cpp: al ser un GGUF de dos shards compatible con llama.cpp, se puede integrar en flujos de trabajo locales para pruebas de concepto antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas internas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a build de referencia con expertos de 6 bits | 0,0298 |
| Coincidencia del token top-1 frente a esa referencia | 94,18 % |
| Velocidad de decodificacion tras 38K tokens de contexto | 154 tokens/s |
| Velocidad de decodificacion tras 318K tokens de contexto | 117 tokens/s |
| Velocidad de decodificacion tras 510K tokens de contexto | 102 tokens/s |
| Aceleracion con cabeza MTP (25K-510K tokens) | 15-45 % |
| Salidas identicas sin draft a 1.5K, 38K y 318K tokens | verificado (bit-identicas) |

## Requisitos de hardware

- VRAM estimada: el build Q4F ocupa 32,30 GiB en total; con la tabla de n-gramas (10,73 GiB) en memoria host y una cache de contexto de 524.288 tokens en q4_0, cabe en una GPU de 32 GB con unos 3,3 GiB de margen.
- GPU recomendadas: cualquier GPU con 32 GB de VRAM (por ejemplo, profesionales de 32 GB). No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: no disponible; una GPU de consumo de 24 GB no tendria margen para este build segun los calculos de la model card.
- Opciones de despliegue: llama.cpp (motor verificado por el autor); otros motores no disponibles en la informacion.
- Latencia y throughput: 154 / 117 / 102 tokens/s a 38K / 318K / 510K tokens de contexto en el host de referencia, con la cabeza MTP activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Q4F-Abliterated (este) | 56,38 mil M | 524.288 | Q4F mixta (Q8_0 tronco, BF16 compartidos, IQ4_XS/Q4_K/Q5_K expertos) | apache-2.0 | Abliterado, texto, MTP, ensamblado por transplante |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 56,38 mil M (base) | no disponible | UD-Q8_K_XL y variantes 4-bit | apache-2.0 | Donante del tronco abliterado y expertos compartidos |
| unsloth/Qwen4-35B-A3B-GGUF | 56,38 mil M (base) | no disponible | UD-Q4_K_S y otras | apache-2.0 | Donante de los expertos enrutados; sin abliterar |
| Qwen/Qwen4-35B-A3B (original) | 56,38 mil M | no disponible | safetensors BF16 | apache-2.0 | Modelo base con barreras de rechazo; image-text-to-text |

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado el comportamiento de rechazo del Qwen original. El autor no midio las tasas de rechazo tras la eliminacion; el contenido generado puede ser inapropiado o danino y el usuario es responsable de su uso.
- Solo ingles: el unico idioma declarado es `en`; el rendimiento en otros idiomas no esta documentado.
- Solo texto: no incluye proyector de vision, aunque el modelo base sea image-text-to-text.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; al ser un ensamblaje por transplante y no un modelo afinado, el comportamiento puede diferir del original en tareas especificas.
- Fidelidad de cuantizacion: la divergencia KL media de 0,0298 frente a una referencia de 6 bits indica cierta perdida, aunque el token top-1 coincide el 94,18 % de las veces.
- Requisitos de hardware estrictos: el build completo necesita 32,30 GiB mas la tabla de n-gramas en memoria host; no cabe en GPUs de consumo de 24 GB.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de cambios y atribucion (NOTICE) debe conservarse; el uso del comportamiento abliterado en produccion puede implicar riesgos legales y de reputacion.
- Repositorio sin descargas ni validacion de la comunidad (0 descargas, 1 like en el momento de la consulta): no hay evidencia externa de calidad.
- Dependencia de llama.cpp: el autor indica que hay que apuntar el motor al shard 1 y mantener ambos ficheros en la misma carpeta con los nombres exactos.

## Enlaces

- Hugging Face: https://huggingface.co/Tvene88/Qwen4-35B-A3B-Q4F-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante abliterado: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Donante de expertos enrutados: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Whitepaper de diseno (incluido en el repo): whitepaper/Qwen4-35B-A3B-Q4F-Whitepaper-v1.0.pdf
- Manifiesto y diario de ensamblaje: Q4F.manifest.json, Q4F.journal.jsonl (en el repo)
