# Sifr-Dev/sifr-mistral5-nano-95b

## Resumen

Sifr-Dev/sifr-mistral5-nano-95b es un contenedor cuantizado en formato propietario SIFR-ENGINE del modelo base Mistral 5 Nano 95B-A6.7B (identificador `mistralai/NemoChonk-Nano-95B-A7B-Preview`), un modelo de lenguaje de tipo MoE disperso con 95.000 millones de parametros totales y aproximadamente 6,7-7 mil millones de parametros activos, desarrollado por Sifr-Dev sobre pesos de Mistral AI. El repositorio no contiene pesos en safetensors ni GGUF, sino un unico fichero `.sifr` de 54,009 GB con una media efectiva de 4,5386 bits por peso.

Su relevancia practica reside en que el contenedor esta disenado para ejecutarse mediante streaming desde NVMe dentro de un presupuesto de apenas 8 GB de VRAM y 10 GB de RAM, gracias a la combinacion de cuantizacion nativa MXFP4 en los expertos enrutados, INT8 por fila en el resto de la red y una cache de tres niveles (VRAM, RAM fijada y NVMe) gestionada por el motor SIFR-ENGINE, cuyo codigo es MIT. Esto permite, en teoria, servir un modelo de 95.000 millones de parametros en una GPU de consumo de gama media-alta.

El proyecto es muy reciente (repositorio creado el 21 de diciembre de 2026, actualizado el 25 de diciembre de 2026) y no publica aun resultados de benchmarks de capacidad ni cifras sobre el modelo base; las mediciones publicadas se limitan a paridad numerica del kernel, fidelidad de la cache KV y rendimiento de prefill y decodificacion bajo distintos presupuestos de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso sobre backbone hibrido: 40 bloques (32 capas recurrentes GDP y 8 capas de atencion SDSA), 28 capas MoE con 512 expertos y enrutamiento Top-10 |
| Parametros totales | 95B |
| Parametros activos | 6,7B (A6.7B segun el autor; el identificador del modelo base indica A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 nativo (bloques de 32 elementos con escalas E8M0, conservados textualmente del checkpoint); backbone, atencion y expertos compartidos en INT8 simetrico por fila (DP4A en GPU). Media efectiva: 4,5386 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (terminos de licencia de Mistral AI; el codigo del motor SIFR-ENGINE es MIT) |
| Formato de pesos | Fichero propietario `.sifr` (`mistral5_nano_v78_lossless_mxfp4_i8row.sifr`, 54.009 GB). No se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 89,8 GB |
| Checksum del fichero | SHA-256 `a287ab228416b77a7480a6b18abbfa924b4eb7c105bcf540db8e20577da691b5` |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Nano 95B combina un backbone con capas recurrentes y de atencion: de los 40 bloques, 32 son capas recurrentes GDP y 8 son capas de atencion SDSA. Sobre ese backbone se insertan 28 capas de mezcla de expertos con 512 expertos por capa y enrutamiento Top-10, lo que da lugar a una arquitectura MoE dispersa de 95B parametros totales con una fraccion activa de 6,7-7B por token. El contenedor SIFR-ENGINE no re-entrena ni re-cuantiza de forma aproximada: segun el autor, aplica un remapeo sin perdidas del checkpoint publicado, manteniendo los expertos enrutados en MXFP4 nativo y convirtiendo a INT8 por fila el backbone, la atencion y los expertos compartidos.

La innovacion tecnica diferencial no esta en el modelo base, sino en el motor de inferencia: streaming desde NVMe de solo los expertos activos por token mediante un pool de E/S dividida alineado con `O_DIRECT`, cache exclusiva de tres niveles (VRAM, RAM fijada y NVMe) para expertos calientes, prefill por grupos de expertos troceado y cache KV paginada en FP16 o INT8. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva en modelos MoE de 95B parametros, con 6,7-7B activos por token.
- Razonamiento y codigo: capacidades inferidas por la categoria del modelo base, no verificadas en este repositorio (los resultados de lm-eval y HumanEval+ estan marcados como en curso).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; los idiomas soportados no se indican.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion bajo presupuesto de memoria muy restringido: disenado para 8 GB de VRAM y 10 GB de RAM, con o sin cache de paginas de disco.
- Cache KV paginada en FP16 o INT8, seleccionable en tiempo de ejecucion.

## Casos de uso

- Servicio de un modelo de 95B en hardware de consumo: con streaming desde NVMe y el presupuesto de 8 GB de VRAM y 10 GB de RAM, el contenedor permite servir un MoE grande en GPU como la RTX 4060 Laptop de 8 GB, algo imposible con pesos en FP16 o BF16.
- Evaluacion e investigacion en entornos con VRAM limitada: util para probar comportamiento de modelos MoE de gran escala sin acceso a A100/H100, midiendo a la vez el impacto de la cache de tres niveles.
- Procesamiento por lotes con latencia no critica: con rendimiento de decodificacion de 3,44 tok/s en frio y 4,49 tok/s en caliente con `--no-page-cache` a 8 GB de VRAM, es adecuado para tareas offline tipo resumen, clasificacion o generacion de borradores.
- Prefill de prompts largos en memoria reducida: el prefill troceado alcanza 54,75 tok/s a 1.024 tokens de prompt (pico de 7.740 MiB) y 52,07 tok/s a 4.096 tokens (pico de 7.756 MiB) en una L4, lo que habilita tareas de lectura de documentos extensos con presupuesto acotado.
- Banco de pruebas para motores de inferencia: las mediciones de paridad numerica y fidelidad de la cache KV (variacion maxima de perplejidad del 0,8434% en FP16 y del 1,0012% en INT8 frente a referencia FP32) lo convierten en material de referencia para validar implementaciones de kernels, cuantizacion y cache.
- Prototipado de asistentes conversacionales con baja concurrencia: con 8,48 tok/s en caliente a 16 GB de VRAM y 10 GB de RAM, es viable para demos y pruebas internas de atencion al usuario, no para produccion de alto trafico.
- Despliegue con restricciones de licencia conocidas: al heredar la licencia de Mistral 5, resulta apto para uso interno y proyectos por debajo del umbral de ingresos de 1.000 millones de dolares y fuera de actividades de Model as a Service sin licencia comercial adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, ARC-Challenge, TruthfulQA) en la informacion disponible; el autor indica que las ejecuciones con lm-eval y HumanEval+ estan en curso. Las mediciones tecnicas verificadas y registradas por el autor son las siguientes.

| Medicion | Resultado |
|---|---|
| Coherencia de kernels CUDA y GEMV | 43/43 kernels correctos; 0 GEMV erroneos en 1.020 comprobaciones de control negativo |
| Paridad numerica CUDA de extremo a extremo | cos = 1,00000012; max_abs_diff = 2,86e-6; coincidencia exacta de argmax |
| Fidelidad de cache KV (WikiText-2, 6 ventanas, 256 y 1.024 tokens) | Peor variacion de perplejidad del 0,8434% (FP16) y del 1,0012% (INT8) frente a KV en FP32 |
| Paridad de prefill troceado | max_abs = 0,0 a 64, 512 y 2.048 tokens de prompt; argmax identico |
| Rendimiento de prefill troceado | 54,75 tok/s (5,84x, pico 7.740 MiB) a 1.024 tokens; 52,07 tok/s (5,36x, pico 7.756 MiB) a 4.096 tokens |
| Perplejidad WikiText-2 a 256 tokens (8 GB VRAM + 10 GB RAM) | 9,0936 frente a 8,6864 de la referencia en precision publicada; retencion del 95,31%; correlacion de log-probabilidad por token 0,99283 |
| Decodificacion con `--no-page-cache` | 3,44 tok/s en frio y 4,49 tok/s en caliente con 8 GB VRAM + 10 GB RAM; 3,02 tok/s en frio y 8,48 tok/s en caliente con 16 GB VRAM + 10 GB RAM |

La configuracion base de las mediciones de perplejidad y decodificacion es: este contenedor, decodificacion voraz de 48 tokens por pasada tras un prompt de 24 tokens, sobre NVIDIA L4 (sm_89). Las pruebas de kernels y cache se ejecutaron sobre una NVIDIA GeForce RTX 4060 Laptop GPU (sm_89, 8.188 MiB) con tensores sinteticos. No se publican cifras de escalado de E/S ni ablaciones adicionales en sm_89.

## Requisitos de hardware

- VRAM para inferencia: presupuesto objetivo de 8 GB de VRAM con 10 GB de RAM, o 16 GB de VRAM con 10 GB de RAM; pico medido de 7.740-7.756 MiB en prefill troceado de 1.024 a 4.096 tokens.
- Residencia en disco: no estrictamente obligatoria, pero el diseno asume streaming desde almacenamiento NVMe; el fichero `.sifr` ocupa 54.009 GB y el repositorio completo 89,8 GB.
- GPU recomendadas: NVIDIA L4 (sm_89, 23.024 MiB) fue el entorno de medida, y la RTX 4060 Laptop (sm_89, 8.188 MiB) el de validacion de kernels; el autor solo ha publicado datos para sm_89, sin ablaciones para otras arquitecturas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB de VRAM o mas que soporten sm_89, a costa de throughput muy bajo (3-8 tok/s).
- Opciones de despliegue: exclusivamente el motor SIFR-ENGINE (`sifr serve --model ... --vram-cap 8 --ram-cap 10 --no-page-cache --port 8000`), compilado con `make -j4 && make install` y `pip install -e ".[chat]"`. No hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI, y no existen pesos GGUF ni safetensors.
- Latencia y throughput: decodificacion de 3,44 tok/s en frio y 4,49 tok/s en caliente a 8 GB de VRAM; 3,02 tok/s en frio y 8,48 tok/s en caliente a 16 GB de VRAM. Prefill troceado de 54,75 tok/s a 1.024 tokens y 52,07 tok/s a 4.096 tokens. Estas cifras se midieron sobre el SSD virtualizado de una VM con L4, no sobre NVMe de consumo.
- Uso de disco: el motor usa E/S dividida alineada con `O_DIRECT`; la opcion `--no-page-cache` evita la cache de paginas del sistema.

## Comparativa con modelos similares

No hay en la informacion proporcionada datos comparativos propios frente a otros modelos de la misma categoria (MoE de ~95B, cuantizaciones de Mistral o motores de streaming desde disco), ni cifras de capacidad del modelo base. La comparativa se limita a dimensiones estructurales conocidas.

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato de pesos | Uso en 8 GB de VRAM |
|---|---|---|---|---|---|
| Sifr-Dev/sifr-mistral5-nano-95b | 95B / 6,7-7B | no disponible | Mistral 5 Ecosystem Open-Weight License | `.sifr` (MXFP4 + INT8, 54 GB) | Si, via streaming con SIFR-ENGINE |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B / 7B | no disponible | Mistral 5 Ecosystem Open-Weight License | no disponible en la informacion | No disponible |
| Cuantizaciones GGUF de MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El identificador del modelo base sugiere una variante de 7.000 millones de parametros activos frente a los 6,7 mil millones declarados por el autor del contenedor; esta discrepancia no se resuelve en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo: entre 3,0 y 8,5 tok/s de decodificacion, lo que descarta casos de uso interactivos en tiempo real con concurrencia.
- Dependencia total del motor propietario SIFR-ENGINE: los pesos no son utilizables con vLLM, llama.cpp, Ollama ni TGI, y no hay exportacion a GGUF o safetensors.
- Madurez: repositorio creado el 21 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; el propio autor declara pendientes las evaluaciones con lm-eval y HumanEval+ y los barridos de E/S en NVMe de consumo.
- Mediciones de throughput obtenidas sobre un SSD virtualizado en una VM con L4: el rendimiento real depende en gran medida del almacenamiento y puede degradarse en discos lentos o con I/O contendida.
- Perdida de precision en el modelo medido: retencion del 95,31% en perplejidad de WikiText-2 frente a la referencia en precision publicada, y hasta un 1,0012% de desviacion en la cache KV cuantizada a INT8.
- Riesgo de alucinacion: no cuantificado; no existen resultados publicados de MMLU, TruthfulQA, GSM8K ni HumanEval+ para este contenedor.
- Idiomas soportados no documentados, por lo que no puede garantizarse un comportamiento adecuado fuera del idioma o idiomas de entrenamiento del modelo base.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License es una licencia tipo MIT modificada que exige licencia comercial separada de Mistral AI para cualquier negocio de Model as a Service o para licenciatarios con ingresos agregados propios y de afiliadas superiores a 1.000 millones de dolares en 12 meses consecutivos. Verificar la licencia antes de cualquier despliegue comercial.
- Hardware: solo se han publicado mediciones para sm_89 (RTX 4060 Laptop, L4); no hay datos para arquitecturas anteriores o posteriores.
- No se proporciona informacion sobre sesgos, filtros de contenido, seguridad o longitud de contexto admisible, por lo que cualquier uso en produccion exige evaluacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Sifr-Dev/sifr-mistral5-nano-95b
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio del motor SIFR-ENGINE (codigo MIT, receipts y documentacion): https://github.com/Sifr-Dev/sifr-engine
