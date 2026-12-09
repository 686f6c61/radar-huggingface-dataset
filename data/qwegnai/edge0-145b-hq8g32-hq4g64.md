# qwegnai/Edge0-145B-hq8g32-hq4g64

## Resumen

Edge0-145B-hq8g32-hq4g64 es un empaquetado de pesos cuantizados del modelo Edge0-145B-NVFP4, publicado por el usuario qwegnai para su uso exclusivo con el motor de inferencia Qwegn (version 0.20.0 o superior). No se trata de un modelo entrenado desde cero ni de un checkpoint estandar: es una conversion del modelo original a los contenedores propietarios QWP1 y QNGRAM v3, con cuantizacion mixta Hadamard (HQ8 en el tronco denso, HQ4 en los expertos enrutados del MoE) y una tabla de embeddings n-grama por capa en VQ2.

El modelo subyacente es un transformer hibrido de tipo MoE con 48 capas que combina 12 capas de Query-Aware Sparse Attention (QSA) y 36 capas de Gated-DeltaNet (GDN), 512 expertos (10 enrutados mas 1 compartido activos), Hyper-Connections de 4 ramas, embeddings por capa de 4-gramas, cabeza MTP y torre de vision. El contexto nativo declarado es de 262.144 tokens, aunque el autor documenta cualificacion hasta 1.048.576 tokens con YaRN y RoPE sin escalar.

Su relevancia practica es acotada pero muy especifica: permite ejecutar un modelo de 145B en un Mac de 128 GB de memoria unificada con pesos de 83,13 GiB en disco y entre 58 y 103 GiB residentes segun configuracion, algo inalcanzable con formatos convencionales. La contrapartida es que solo carga en Qwegn, no es compatible con safetensors, GGUF ni MLX, y depende de una herramienta de inferencia de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 12 capas QSA + 36 capas GDN, 512 expertos (10 enrutados + 1 compartido activos), Hyper-Connections de 4 ramas, MTP head, torre de vision |
| Parametros totales | 145B (segun denominacion del modelo base) |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | 262.144 tokens nativos; cualificado por el autor hasta 1.048.576 tokens |
| Tipos de cuantizacion | HQ8_G32 (tronco denso), HQ4_G64 (expertos MoE enrutados), BF16 (norms, routers, embeddings), VQ2_G32 (tabla PLE n-grama) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (model.qwp) + QNGRAM v3 (assets/ngram.bin); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina atencion dispersa sensible a consulta (QSA) en 12 capas con capas Gated-DeltaNet en las 36 restantes, un esquema hibrido que mezcla atencion clasica y mecanismos de estado recurrente para reducir coste en contextos largos. El MoE cuenta con 512 expertos, de los cuales 10 enrutados y 1 compartido se activan por token. Incorpora Hyper-Connections de 4 ramas, una cabeza de prediccion multi-token (MTP) usada para decodificacion especulativa, embeddings por capa de 4-gramas (PLE) y una torre de vision.

El empaquetado parte de Edge0/Edge0-145B-NVFP4 y aplica una desquantizacion de bloques NVFP4 en dos niveles (f8_e4m3 + f32) seguida de cuantizacion Hadamard mixta. El tronco denso se cuantiza a HQ8 con grupo 32 y los expertos enrutados a HQ4 con grupo 64, mientras que normas, routers y embeddings se mantienen en BF16. La tabla PLE se almacena como QNGRAM v3 VQ2_G32 con 320.001.536 filas de 160 dimensiones a 90 bytes por fila. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1M tokens cualificados).
- Razonamiento y resolucion de problemas: evaluaciones Code-10 y Core-10 con 9/10 en ambas a 16.384 tokens de contexto.
- Generacion de codigo y tareas de programacion.
- Capacidades de vision mediante torre dedicada (opcional, desactivable con `--no-load-vision`).
- Decodificacion especulativa mediante cabeza MTP, con incrementos de hasta 1,76x en servidor.
- Recuperacion de informacion en contexto largo: 3/3 needles en pruebas passkey a 16K, 128K y 300K.
- Soporte de agentes y razonamiento multi-paso: 7/8 en evaluacion agentica segun el autor.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos en local: con 1M tokens de contexto cualificado y 83 GiB en disco, permite analizar libros tecnicos, expedientes o bases de codigo completas en un unico Mac de 128 GB sin enviar datos a la nube.
- Asistencia de programacion en estaciones Apple Silicon: los 9/10 en Code-10 y la decodificacion especulativa de 67-116 tok/s lo hacen viable para autocompletado y refactorizacion en entornos con GPU integrada.
- Analisis de imagenes y texto combinados: la torre de vision permite tareas de descripcion, extraccion de datos de capturas o revision de diagramas, activable o desactivable segun memoria disponible.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para estudiar el impacto de HQ8/HQ4 y VQ2 en calidad y velocidad frente al checkpoint NVFP4 original.
- Despliegue con streaming desde NVMe: el modo `--stream-ngrams` reduce la residencia a 58,30 GiB a 4K tokens, habilitando inferencia en Macs de 64-96 GB con latencia adicional tolerable en tareas por lotes.
- Evaluacion de contextos ultra-largos: util para experimentos de recuperacion de agujas, resumen jerarquico y QA sobre corpus masivos, con throughput de prefill sostenido de 1.899 tok/s a 256K.
- Servicio multiusuario ligero: 102,6 tok/s agregados con 4 streams concurrentes permite atender a un pequeno equipo interno en una sola maquina.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Apple M5 Max (128 GB, GPU de 40 nucleos, 585 GB/s), con `--kv-mode q4` y temperatura 0:

| Metrica | Resultado |
|---|---|
| Prefill 4K / 8K | 2.572,0 / 2.568,4 tok/s |
| Prefill 32K / 65K / 131K / 256K | 2.291,8 / 2.132,3 / 2.051,7 / 1.899,3 tok/s |
| TTFT en frio / con cache caliente | 0,28 s / 8 ms (119,8x) |
| Decodificacion estandar | 44,19-44,74 tok/s |
| Decodificacion especulativa (MTP) | 67,59 tok/s CLI; 80,9 tok/s novedoso; 116,4 tok/s servidor (1,76x) |
| 4 streams concurrentes | 102,6 tok/s agregados |
| Conformidad / capacidad / fidelidad / agentica | 140/141 (99,3%) / 100% / 36/36 / 7/8 |
| Code-10 / Core-10 a 16.384 | 9/10 (90%) / 9/10 (90%) |
| Passkey 3 needles a 16K / 128K / 300K | 3/3 (100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 85,36 GiB planificados con PLE en GPU a 4K; 58,30 GiB con `--stream-ngrams` a 4K; 69,73 GiB con streaming a 1M; 102,99 GiB con PLE en GPU y KV q8 a 1M.
- Disco: 83,13 GiB (56,00 GiB de `model.qwp` + 27,13 GiB de `assets/ngram.bin`).
- GPU recomendadas: Apple Silicon con memoria unificada de 128 GB (probado en M5 Max); no hay soporte documentado para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: solo en configuraciones Apple Silicon de gama alta; no en GPUs discretas convencionales por el formato propietario.
- Despliegue: exclusivamente mediante el motor Qwegn v0.20.0+ (`qwg serve`, `qwg pull`); no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 2.572 tok/s a 4K, decodificacion de 44-116 tok/s segun modo, TTFT caliente de 8 ms; estado estacionario con 0 asignaciones de heap y 0 buffers Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0-145B-hq8g32-hq4g64 | 145B (MoE) | 262K nativo / 1M cualificado | QWP1 + QNGRAM v3 | Apache 2.0 | Solo Qwegn |
| Edge0-145B-NVFP4 (base) | 145B (MoE) | 262K | NVFP4 | Apache 2.0 | Motor compatible con NVFP4 |
| Alternativas de 145B en GGUF | no disponible | no disponible | GGUF | no disponible | llama.cpp, Ollama |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Dependencia total del motor Qwegn: los pesos en formato QWP1 y QNGRAM v3 no cargan en ninguna otra herramienta, lo que limita la portabilidad y crea riesgo de dependencia de un proyecto de nicho.
- Idiomas soportados no documentados: no hay garantia de calidad multilingue ni de cobertura fuera del ingles.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de veracidad factual.
- Sesgos desconocidos: la model card no documenta sesgos demograficos, culturales ni de dominio.
- Licencia Apache 2.0 permite uso comercial, pero el formato propietario y la dependencia del motor pueden condicionar el despliegue en produccion.
- Rendimiento medido unicamente en Apple M5 Max; no hay datos para otros chips Apple ni para GPUs discretas.
- El modo con streaming desde NVMe reduce memoria pero introduce latencia dependiente del almacenamiento.
- Evaluaciones propias del autor sin verificacion independiente; los benchmarks estandar (MMLU, HumanEval) no estan publicados.
- La tabla PLE de 27,13 GiB debe residir en GPU o transmitirse por NVMe; su gestion incorrecta puede provocar fallos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwegnai/Edge0-145B-hq8g32-hq4g64
- Modelo base: https://huggingface.co/Edge0/Edge0-145B-NVFP4
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
