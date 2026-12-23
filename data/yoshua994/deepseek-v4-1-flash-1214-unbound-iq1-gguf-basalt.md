# yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt es un empaquetado comunitario en formato Basalt de una cuantizacion IQ1_S (con 94 tensores promovidos a IQ1_M) de DeepSeek-V4.1-Flash-1214, un modelo de mezcla de expertos (MoE) con capacidad de vision y decodificacion especulativa DSpark. Lo publica el usuario yoshua994 y deriva de tres piezas previas: el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, el overlay de comportamiento "Unbound" de nokeepai y la cuantizacion GGUF de unsloth.

El pack esta disenado para un servidor con dos GPU de 16 GB y almacenamiento NVMe, usando colocacion de expertos en SSD (peer expert placement) y lectura directa de disco. Los dos ficheros Basalt suman 226,64 GiB e incluyen el proyector de vision BF16 y el drafter DSpark Q8_0. El modelo base tiene 14.225.362.146 parametros segun los metadatos del Hub y el repositorio ocupa 252,3 GB.

Su relevancia es practica: demuestra que un MoE de gran tamano puede servirse en hardware de consumo mediante cuantizacion extrema a 1 bit y paginacion de expertos desde SSD, a costa de latencia y de una calidad que el propio autor advierte que no esta medida frente a una referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con proyector de vision y drafter DSpark |
| Parametros totales | 14.225.362.146 (metadatos del Hub) |
| Parametros activos | no disponible (6 expertos seleccionados por token sobre 384 por capa) |
| Longitud de contexto | no disponible en el modelo; el ejemplo de servicio usa --max-context 8192 |
| Tipos de cuantizacion | IQ1_S base, 94 tensores en IQ1_M, Q8_0, IQ4_NL (tabla Engram), MXFP4 (drafter), BF16 y F32 |
| Idiomas soportados | no disponible |
| Licencia | other (mit-and-apache-2-0) |
| Formato de pesos | GGUF dentro de contenedor Basalt multiparte (.basalt) |
| Capas | 40 |
| Expertos por capa | 384, con 6 seleccionados por token |
| Tamano del pack | 226,64 GiB (dos partes) |
| Tamano del repositorio | 252,3 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Overlay | nokeepai/DeepSeek-V4.1-Flash-1214-Unbound |
| Cuantizacion de referencia | unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-IQ1_S) |
| Pipeline | image-text-to-text |
| Libreria | basalt |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 40 capas con 384 expertos por capa y enrutamiento top-6 por token. El pool de expertos enrutados ocupa 107,31 GiB y la tabla Engram cuantizada en IQ4_NL anade otros 103 GiB. El pack incluye dos componentes auxiliares: un proyector de vision BF16 de 298 tensores y un drafter DSpark Q8_0 de tres etapas con 78 tensores, que combina expertos MXFP4 con matrices Q8_0 y tensores BF16 y F32 para decodificacion especulativa.

No se dispone de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: la base es el UD-IQ1_S de Unsloth, con 94 tensores promovidos a IQ1_M (embedding de tokens, proyecciones de atencion seleccionadas y expertos compartidos), lo que anade unos 412 MiB. El overlay Unbound se aplico sobre CUDA a los tensores originales de DeepSeek: cambiaron los 1.941 tensores objetivo mientras las 1.912 escalas acompanantes quedaron identicas byte a byte. El GGUF codifica 27 salidas de atencion editadas y 29 proyecciones down compartidas como Q8_0, mantiene 29 sesgos de enrutamiento de texto en F32 y sustituye 64 slices de expertos down en cada una de las capas 10 a 38. El autor indica que ninguna cuantizacion de bajo bit fue recuantizada.

## Capacidades

- Generacion de texto conversacional multi-turno (tag conversational, endpoints_compatible).
- Comprension de imagen y texto (pipeline image-text-to-text, proyector de vision BF16).
- Razonamiento con modo de pensamiento: la model card menciona "thinking off" y "low reasoning effort", es decir, etiquetas think controlables.
- Decodificacion especulativa mediante el drafter DSpark, con 54 de 60 tokens propuestos aceptados en la prueba del autor.
- Capacidad de codigo y aritmetica limitada: en la validacion local supero 9 de 11 pruebas, fallando conteo de claves y aritmetica en Python, que si resolvio al activar razonamiento bajo.
- Capacidad multilingue: no disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Comportamiento de rechazo modificado por el overlay Unbound (el autor recomienda evaluar antes de exponerlo a usuarios).

## Casos de uso

- Servicio de vision-lenguaje en hardware de consumo: el pack incluye proyector BF16 y se ha probado con reconocimiento de texto en imagenes sobre dos RTX 5070 Ti de 16 GB, por lo que es adecuado para prototipos de OCR o descripcion de imagenes en estaciones locales.
- Investigacion de cuantizacion extrema: el repositorio publica tensor-policy.csv, build.json y validation.json, lo que permite reproducir y auditar el impacto de IQ1_S frente a IQ1_M en tensores concretos.
- Evaluacion de overlays de comportamiento: al incorporar el overlay Unbound con cambios verificados en 1.941 tensores, sirve para estudiar como afecta un ajuste de rechazo a un MoE cuantizado antes de llevarlo a produccion.
- Inferencia con paginacion de expertos en SSD: el ejemplo de servicio con --ple-io direct y colocacion peer demuestra un patron replicable para servir modelos mayores que la VRAM disponible usando NVMe local.
- Pruebas de decodificacion especulativa: el drafter DSpark Q8_0 embebido permite medir tasas de aceptacion de borradores en entornos con --spec 6 y --draft-experts 32.
- Laboratorio de agentes conversacionales con contexto moderado: con --max-context 8192 y KV en FP8, es viable para asistentes de un solo usuario (--max-running 1) en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aporta unicamente metricas internas:

| Metrica | Valor |
|---|---|
| Pruebas funcionales locales, thinking off | 9 de 11 superadas |
| Pruebas funcionales con razonamiento bajo | 2 de 2 superadas (repeticion de los fallos) |
| Preguntas adicionales, thinking off | 5 de 6 correctas |
| Tokens de borrador aceptados por DSpark | 54 de 60 |
| Error relativo L2 mediano de reconstruccion (S) | 3,65 % |
| Error relativo L2 mediano de reconstruccion (M) | 1,73 % (menor en 94 de 94 posiciones) |
| Proyeccion mediana del cambio desplegado sobre el nativo | 0,937 |
| Coseno mediano | 0,120 |
| Residual relativo mediano | 8,11 |
| KLD, top-1 agreement, ratio de perplejidad | no medidos (sin referencia BF16 emparejada) |
| Comparativa de velocidad controlada | no realizada |

El autor advierte que las muestras son demasiado pequenas para establecer calidad general y que la cuantizacion anade ruido considerable, por lo que el comportamiento puede diferir sustancialmente del overlay original.

## Requisitos de hardware

- VRAM: el pack completo ocupa 226,64 GiB; en la prueba del autor se colocaron 7.320 expertos (51,1 GiB) en SSD con dos GPU de 16 GB (32 GB de VRAM combinada).
- GPU probadas: dos RTX 5070 Ti de 16 GB con limites de 300 W y modo peer.
- RAM del host: 59,37 GiB en la prueba; el comando de ejemplo aplica MemoryHigh=52G y MemorySwapMax=0 con systemd-run.
- Almacenamiento: NVMe local obligatorio para ambas partes, con acceso continuo a SSD esperado en 32 GB de VRAM y 64 GB de RAM nominales.
- Cabe en GPU de consumo: si, en el sentido de que el modelo se ejecuta con dos GPU de 16 GB, pero con paginacion de expertos desde disco y latencia dependiente de los fallos de cache.
- Opciones de despliegue: servidor Basalt (rama especifica del repositorio jesdga95/basalt); los dos GGUF independientes en la raiz del repositorio son para uso separado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se realizo comparativa de velocidad controlada. El autor senala que con 32 GB de VRAM y 64 GB de RAM hay que esperar acceso continuo a SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 14.225.362.146 | no disponible | safetensors (original) | no disponible | Referencia BF16 sin cuantizar; requiere hardware muy superior |
| unsloth/DeepSeek-V4.1-Flash-1214-GGUF | no disponible | no disponible | GGUF (UD-IQ1_S) | no disponible | Cuantizacion de la que deriva este pack |
| nokeepai/DeepSeek-V4.1-Flash-1214-Unbound | no disponible | no disponible | no disponible | no disponible | Overlay de comportamiento de rechazo |
| Este pack (Basalt) | 14.225.362.146 | 8192 en el ejemplo de servicio | Basalt multiparte con GGUF | other (mit-and-apache-2-0) | Incluye proyector BF16 y drafter DSpark Q8_0 |

No se dispone de datos de rendimiento comparado entre estas variantes, por lo que la comparativa se limita a formato, empaquetado y requisitos de despliegue.

## Limitaciones y advertencias

- El overlay Unbound modifica el comportamiento de rechazo; el autor recomienda evaluar el modelo antes de exponerlo a usuarios.
- La cuantizacion IQ1_S introduce ruido considerable: coseno mediano de 0,120 y residual relativo mediano de 8,11 frente al cambio nativo en las ediciones enrutadas.
- No existe referencia BF16 emparejada de 1214 Unbound, por lo que KLD, top-1 agreement y ratio de perplejidad no estan medidos.
- La validacion funcional es muy reducida (11 + 6 preguntas) y fallo en conteo de claves y aritmetica en Python con thinking off.
- Con 32 GB de VRAM y 64 GB de RAM el rendimiento depende del acceso continuo a SSD; la colocacion de expertos varia con la memoria disponible.
- Las configuraciones exactas del codificador upstream de Unsloth son desconocidas, por lo que la diferencia desplegada incluye variacion del codificador.
- Licencia "other" con nombre mit-and-apache-2-0: es necesario revisar el fichero LICENSE antes de uso comercial.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Contexto maximo no documentado en el modelo; el ejemplo usa 8192 con KV en FP8 y un solo request concurrente.
- Riesgo de alucinacion no cuantificado; los fallos observados en aritmetica y conteo sugieren precisión limitada en tareas deterministas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt
- Ficheros Basalt: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/tree/main/basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Overlay Unbound: https://huggingface.co/nokeepai/DeepSeek-V4.1-Flash-1214-Unbound
- Cuantizacion Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Release GGUF intermedia: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF/tree/818a95547131896a308024f67253bd380ee7ef3f
- Servidor Basalt: https://github.com/jesdga95/basalt/tree/7b464b7274e017b09860ffa774bef4b0ef018c71
- Proyector de vision BF16: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/mmproj-BF16.gguf
- Drafter DSpark Q8_0: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf
- Politica de tensores: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/tensor-policy.csv
- Registro de compilacion: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/build.json
- Informe de validacion: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/validation.json
- Sumas SHA-256: https://huggingface.co/yoshua994/DeepSeek-V4.1-Flash-1214-Unbound-IQ1-GGUF-Basalt/blob/main/
- Sitio del autor del overlay: https://nokeep.ai
