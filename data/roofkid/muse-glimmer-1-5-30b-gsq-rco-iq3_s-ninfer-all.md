# roofkid/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-NInfer-all

## Resumen

Muse Glimmer 1.5 30B GSQ-RCO IQ3_S para NInfer-all es una conversion cuantizada del modelo multimodal denso Muse Glimmer 1.5 30B de Meta, que procesa texto, imagenes y video. La pieza original la produce el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria, que aplica sus tecnicas de cuantizacion GSQ y RCO sobre los pesos del modelo para reducirlos a una media de 3,24 bits por peso (excluyendo el embedding del tokenizador). Sobre esa build GGUF, el usuario roofkid realiza la conversion al formato propietario `.ninfer` v4 mediante el conversor `ninfer-v4`.

El artefacto empaqueta en un unico fichero de 15,89 GiB el modelo de lenguaje, la torre de vision de Meta y el drafter DFlash2, junto con el tokenizador, la plantilla de chat y las configuraciones de generacion y procesador. La configuracion de lanzamiento incluida apunta a una tarjeta grafica de 16 GB con una ventana maxima de 167.936 tokens y KV cache en int8. Es relevante ahora porque demuestra que un modelo de 30.000 millones de parametros con capacidad multimodal y contexto de hasta un millon de posiciones puede ejecutarse en hardware de consumo mediante cuantizacion agresiva, manteniendo segun las mediciones del autor original un 98,8 % del rendimiento de la version BF16 en una tarea compuesta de razonamiento y codigo.

La ficha describe el artefacto cuantizado y su ecosistema de ejecucion (NInfer-all), no el modelo base sin cuantizar, cuyas especificaciones completas de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision) con drafter DFlash2 para decodificacion especulativa; texto: `MuseGlimmerForCausalLM` (52 capas, hidden size 6.656, intermediate size 19.968, 32 cabezas de atencion / 2 KV heads, head dim 128, ventana deslizante 2.048 con patron 3 capas deslizantes + 1 de atencion completa, RoPE theta 500.000) |
| Parametros totales | 30.000 millones (modelo base); el artefacto empaquetado ocupa 15,89 GiB en disco |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1.048.576 posiciones (`max_position_embeddings`); la configuracion incluida fija `max-context = 167936` con KV cache int8 |
| Tipos de cuantizacion | GSQ-RCO IQ3_S con asignacion mixta de precision en GGUF (dominada por bloques `gguf_iq3_s`, `gguf_iq3_xxs`, `gguf_iq2_s` y `gguf_q3_k`, con K/V y normas en mayor precision); media de 3,24 bits por peso; KV cache en int8 |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` v4 (fichero unico de 15,89 GiB con texto, vision, drafter, tokenizador y configuraciones incrustadas); el GGUF de origen esta en el repositorio de ISTA-DASLab |

Componentes adicionales de la arquitectura incluyen la torre de vision `MuseGlimmerVisionModel` (50 capas, hidden size 1.536, intermediate size 8.960, patch size 14) y el drafter `MuseGlimmerDFlash2` (5 capas, block size 16, capas objetivo 2, 14, 26, 38 y 50).

## Arquitectura y entrenamiento

El modelo de lenguaje sigue un patron de transformer denso con atencion hibrida local/global: tres capas con ventana deslizante de 2.048 tokens seguidas de una capa de atencion completa, lo que reduce el coste de atencion en contextos largos mientras mantiene acceso global periodico. El vocabulario tiene 202.048 tokens (rellenado a 202.112) y la codificacion posicional usa RoPE con theta 500.000, coherente con la ventana declarada de 1.048.576 posiciones. La parte visual emplea un codificador tipo ViT con patch size 14 que proyecta las imagenes al espacio del modelo de lenguaje.

Los pesos de texto se cuantizan con las tecnicas GSQ y RCO de DASLab (articulos arXiv:2604.18556 y arXiv:2605.00649), que asignan precision de forma diferenciada por tensor y bloque, manteniendo en mayor precision las claves, valores y normalizaciones. La vision y el drafter provienen de las versiones NVFP4 de Meta. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La conversion a `.ninfer` se realizo localmente en CPU con la receta `muse_glimmer_gguf` del conversor `ninfer-v4`.

## Capacidades

- Generacion de texto con razonamiento extenso; el artefacto soporta un parametro `--reasoning-effort` con niveles (por ejemplo `low`, `xhigh`).
- Procesamiento multimodal de entrada: texto, imagenes y video (`pipeline_tag: image-text-to-text`).
- Generacion de codigo y resolucion de tareas de programacion competitiva y agentica, segun los benchmarks reportados por ISTA-DASLab (LiveCodeBench v6, DeepSWE 1.1).
- Razonamiento matematico y cientifico evaluado en AIME25 y GPQA-Diamond.
- Decodificacion especulativa mediante el drafter DFlash2 incrustado en el fichero `.ninfer`.
- Contexto largo de hasta 167.936 tokens en la configuracion incluida y hasta 1.048.576 en la arquitectura.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; no se detallan idiomas soportados.

## Casos de uso

- Analisis de documentos e imagenes en una sola pasada: el modelo acepta hasta 167.936 tokens de contexto en la configuracion incluida, lo que permite procesar informes extensos con figuras incrustadas sin trocear el contenido.
- Revision de codigo sobre repositorios medianos: con contexto de seis digitos y capacidad de razonamiento, se puede cargar un fichero o conjunto de ficheros completo y pedir reestructuraciones o deteccion de errores, integrando el ejecutable `ninfer` en un pipeline de CI.
- Asistente de programacion en estacion de trabajo local: el fichero de 15,89 GiB cabe en una GPU de 16 GB, de modo que un desarrollador con una tarjeta de consumo puede ejecutar el modelo sin depender de la nube.
- Razonamiento matematico asistido: los resultados reportados en AIME25 (99,38 en la version cuantizada) lo sitúan como candidato para tutoria o verificacion de pasos en problemas de competicion.
- Preguntas y respuestas sobre video: la entrada de video junto con el contexto largo permite resumir clips o localizar eventos descritos en lenguaje natural.
- Evaluacion de modelos cuantizados: este artefacto sirve como caso de estudio de perdida de calidad por cuantizacion a 3,24 bits frente al modelo BF16 de referencia, util para quien investigue tecnicas GSQ/RCO.
- Despliegue en entornos con VRAM limitada: el ajuste de `max-context` y `kv-dtype` permite reducir la huella para tarjetas mas pequenas que 16 GB, segun indica la documentacion de NInfer-all.

## Benchmarks y rendimiento

Las mediciones disponibles provienen de ISTA-DASLab, realizadas sobre el GGUF original en llama.cpp con `reasoning-effort` en `xhigh`, temperatura 1,0, top-p 0,95 y top-k 64. No se han repetido en NInfer-all.

| Build | bpw | AIME25 | GPQA-Diamond | LiveCodeBench v6 | Media de tareas | vs BF16 base |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 3,24 | 99,38 | 88,72 | 90,29 | 92,80 | 98,8 % |
| BF16 base | 16,00 | 100,00 | 90,74 | 91,05 | 93,93 | 100 % |

En el benchmark de programacion agentica DeepSWE 1.1 (ejecucion unica), ISTA-DASLab registro 72,57 para IQ3_S frente a 67,26 para la base. Los autores advierten que las ejecuciones unicas varian varios puntos, por lo que la cifra es solo indicativa.

## Requisitos de hardware

- VRAM estimada: 16 GB para la configuracion incluida (`max-context = 167936`, `kv-dtype = int8`, `vision = true`); el fichero pesa 15,89 GiB y se requiere ademas 2,5 GiB de memoria de host para la tabla de tokens (`embedding-residency = host`).
- En tarjetas con menos VRAM que 16 GB puede necesitarse mas memoria de host para la torre de vision, segun la nota de la model card; conviene reducir `max-context` o el formato de KV.
- GPUs recomendadas: no se detalla una lista de GPU de datacenter; la documentacion se centra en una unica GPU NVIDIA con 16 GB. La imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` cubre CUDA 13.4 y `cuda12.9` cubre Pascal y Volta.
- Compatibilidad con GPU de consumo: si, toda tarjeta NVIDIA de 16 GB o mas de VRAM esta dentro del perfil objetivo.
- Opciones de despliegue: exclusivamente NInfer-all, mediante el binario `ninfer` o el servidor `ninfer-serve` con el fichero de configuracion `configs/muse-glimmer-iq3_s.ini`; no es compatible con llama.cpp, vLLM, Ollama ni TGI, ya que el formato `.ninfer` es propietario.
- Latencia y throughput: no disponibles; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares

No se han aportado datos sobre modelos comparables de la misma categoria en la informacion disponible. La unica referencia interna es el propio modelo en BF16 (16 bits por peso frente a 3,24 bpw), que sirve como linea base del efecto de la cuantizacion: 93,93 frente a 92,80 de media en las tres tareas evaluadas.

| Modelo | bpw | Media de tareas | Formato de ejecucion | Licencia |
|---|---:|---:|---|---|
| Muse Glimmer 1.5 30B GSQ-RCO IQ3_S (NInfer) | 3,24 | 92,80 | `.ninfer` (NInfer-all) | Apache-2.0 |
| Muse Glimmer 1.5 30B BF16 base | 16,00 | 93,93 | BF16 | Apache-2.0 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dependencia de runtime especifico: el fichero `.ninfer` solo funciona con NInfer-all en una build reciente (se cita la 2026-12-27.13 para Linux y Windows); cualquier otra herramienta de inferencia no podra cargarlo.
- Perdida de precision por cuantizacion: la propia comparativa muestra diferencias de hasta 1,5 puntos en GPQA-Diamond frente al BF16; en tareas sensibles a precision numerica hay que validar los resultados.
- Mediciones no reproducidas: los benchmarks provienen del GGUF original en llama.cpp, no de NInfer-all; el dato de DeepSWE 1.11 es de una unica ejecucion y con variabilidad reconocida de varios puntos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasa de alucinacion en la informacion disponible.
- Idiomas: no se especifica la lista de idiomas soportados, por lo que no se puede asumir cobertura multilingue sin probarla.
- Sesgos conocidos: no disponibles; no se documentan analisis de sesgo en la informacion proporcionada.
- Limitacion de hardware: el perfil embarcado exige 16 GB de VRAM mas memoria de host adicional; en tarjetas menores hay que recortar contexto y revisar la residencia de vision.
- Licencia: Apache-2.0, permisiva para uso comercial, pero las licencias de los componentes de vision y drafter provienen de las versiones NVFP4 de Meta y no se detalla su estado en la informacion disponible.
- Repositorio con cero descargas y cero likes en el momento de la consulta; conviene verificar `SHA256SUMS` y el registro de conversion antes de desplegarlo en produccion.

## Enlaces

- Hugging Face (artefacto NInfer): https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-NInfer-all
- GGUF de origen (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Version NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Articulo GSQ: https://arxiv.org/abs/2604.18556
- Articulo RCO: https://arxiv.org/abs/2605.00649
- Pesos `.ninfer`: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-ninferall-v4.ninfer
- Registro de conversion: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-NInfer-all/blob/main/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-ninferall-v4.ninfer.conversion.json
- Checksums: https://huggingface.co/roofkid/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_S-NInfer-all/blob/main/SHA256SUMS
