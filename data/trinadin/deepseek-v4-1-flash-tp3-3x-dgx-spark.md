# trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark

## Resumen
DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark es una receta de despliegue (serving recipe) publicada por el usuario trinadin, no un modelo entrenado desde cero. Empaqueta la configuracion necesaria para servir el checkpoint MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored con vLLM 0.35 en un patron de paralelismo tensorial de grado 3 (TP=3) repartido entre tres nodos NVIDIA DGX Spark, manteniendo la longitud de contexto completa de 1.048.576 tokens y hasta 64 secuencias concurrentes.

El objetivo del repositorio es doble: fijar un perfil de servicio reproducible (shape de lane, puertos, alias, capa de control de memoria, valvula de page cache y registro de validacion) y documentar el rendimiento medido sobre tres DGX Spark. La relevancia de la receta esta en que demuestra como llevar un modelo de contexto de un millon de tokens a hardware compacto de sobremesa sin cambiar kernel, driver, swap ni THP en los nodos anfitrion, aplicando solo configuracion y una capa ligera de gestion de memoria en contenedor.

La ficha se centra en la informacion disponible en el repositorio; los datos del modelo base (parametros, arquitectura, datos de entrenamiento) no estan publicados en esta informacion y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se documenta para el checkpoint base; el servicio usa vLLM 0.35) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | no disponible (la receta selecciona la imagen spark-ds41f:1221 y el kernel de 4 KiB por defecto; no se detallan formatos cuantizados) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento
El objeto publicado no contiene pesos ni un proceso de entrenamiento propio: es una capa de configuracion sobre el proyecto de referencia spark-ds41f, que construye y supervisa la imagen Docker y los contenedores, y sobre el fork upstream de vLLM 0.35 (`spark-ds41f:1221`, commit 4167330a5ed427130c5c40873842bafc83b9b189). El modelo servido es el checkpoint MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored, sin cambios de calidad respecto a versiones anteriores de la receta.

La configuracion de servicio fija: `--max-num-seqs 64`, batch 4096, techo de CUDA graph en 64 filas (escalera dispersa de 17 tamanos hasta 384 filas), `--long-prefill-token-threshold` en 3072, pool de KV cache de 5,27 GB, admision en el front-door con umbral de 2500 MiB y espera maxima de 1800 s, recorte forzado del API server cada 60 s con techo de 64 activas y memguard por nodo a 2 GiB en arranque y 1 GiB en regimen estable con linea de aviso a 2 GiB. Se anaden una valvula de page cache del anfitrion con suelo de 1400 MiB de headroom real, DSpark k=5 adaptativo (decodificacion especulativa con drafter) y un hilo de tokenizer para el renderer. Toda la capa permanece sobre Spark estandar: kernel de 4 KiB, driver de stock, sin cambios de swap, THP, MOK ni perfil de kernel.

## Capacidades
- Generacion de texto y razonamiento en contexto largo: la receta soporta la ventana completa de 1.048.576 tokens por peticion.
- Prefill de alta longitud: umbral de prefill largo en 3072 tokens y prefill frio medido a ~6.600 tok/s en un prompt de 1M.
- Decodificacion especulativa mediante DSpark k=5 adaptativo, con presupuesto de draft que puede ser cero.
- Concurrencia de hasta 64 secuencias simultaneas servidas en un unico despliegue con TP=3.
- Servicio mediante API compatible con vLLM (protocolo verificado en las validaciones descritas: "live protocol").
- Capacidades multimodales, tool calling, agentes, audio o vision: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito: no se menciona en la informacion disponible.

## Casos de uso
- Analisis de repositorios o documentos extensos: con 1M de contexto se puede cargar el codigo o la documentacion completa de un proyecto y hacer preguntas sobre el conjunto, evitando troceado y recuperacion; el prefill frio de ~158 s a 1M es aceptable en tareas por lotes.
- Resumen y revision de expedientes largos: el modelo admite prompts de cientos de miles de tokens con cuatro o cinco peticiones simultaneas validadas (4x200K, 5x1M), adecuado para procesar contratos, informes o normativa.
- Backend de chat o asistente con concurrencia media: a 16 secuencias la receta mide ~627 tok/s y a 32 ~718 tok/s, suficiente para un servicio interno con decenas de usuarios activos sobre hardware de sobremesa.
- Evaluacion de despliegue en borde con DGX Spark: la receta sirve como plantilla para replicar un perfil TP=3 funcional con configuracion de memoria y validaciones asociadas, reduciendo el trabajo de puesta en marcha.
- Generacion de codigo a demanda: el endpoint estandar de vLLM permite conectarlo a herramientas de asistencia o pipelines de integracion continua para completar o explicar fragmentos, siempre que se verifique la calidad del checkpoint base (no evaluada en esta informacion).
- Pruebas de carga y ajuste de memoria: el registro de validacion (warnings de 2 GiB, caidas de la valvula, headroom minimo de ~660 MiB) sirve de referencia para calibrar presupuestos de memoria en entornos con contenedores y page cache compartida.
- Investigacion sobre decodificacion especulativa en hardware compacto: el uso de DSpark k=5 adaptativo y su guarda de copia para el camino de un token permiten estudiar latencia y rendimiento en contextos de 1M.

## Benchmarks y rendimiento

Medidos sobre tres NVIDIA DGX Spark, con thinking desactivado, segun la informacion del repositorio:

| Metrica | Resultado |
|---|---|
| Throughput c1 (1 secuencia) | ~65 tok/s (mediana) |
| Throughput c4 | ~225 tok/s |
| Throughput c8 | ~406 tok/s |
| Throughput c16 | ~627 tok/s |
| Throughput c32 | ~718 tok/s |
| Throughput c64 | ~935 tok/s |
| Prefill frio 940K | ~7.935 tok/s |
| Prefill tibio 420K | ~8.318 tok/s |
| Prefill 64K | ~8.436 tok/s |
| Decode a 1M de contexto | ~70 tok/s; primer token ~158 s; tiempo total ~165 s (frente a ~272 s en la version anterior) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

| Elemento | Detalle |
|---|---|
| Hardware probado | 3 x NVIDIA DGX Spark en TP=3 |
| VRAM por nodo | no disponible; el despliegue usa 5,27 GB de pool de KV para 64 secuencias y 1M de contexto |
| Memoria de host | memguard por nodo: 2 GiB en arranque, 1 GiB en regimen estable, aviso a 2 GiB; valvula de page cache con suelo de 1400 MiB |
| GPU consumer | no disponible; el caso documentado es DGX Spark |
| Frameworks de despliegue | vLLM 0.35 (imagen spark-ds41f:1221), contenedores Docker; llama.cpp, Ollama y TGI no estan documentados en la receta |
| Configuracion clave | `--max-num-seqs 64`, batch 4096, techo de CUDA graph 64 filas, `--long-prefill-token-threshold 3072`, admision 2500 MiB |
| Latencia y throughput | ver tabla de benchmarks: ~65 tok/s en un flujo y ~935 tok/s en 64 secuencias |

## Comparativa con modelos similares
No se han documentado modelos comparables en la informacion disponible. La propia receta se compara con sus versiones anteriores:

| Version | Configuracion destacada | Rendimiento descrito |
|---|---|---|
| 1.x | fork b12x, 1M de contexto | linea base; c1/c4/c8 ~1,4x / 2,2x / 3,5x inferiores a 2.3.0 |
| 2.2.0 | concurrency 16 -> 64, grafo 384 filas | c16 ~595, c32 ~800, c64 ~1050 tok/s |
| 2.2.1 | guarda de copia-draft, cadencia de guarda 30 s | c1/c4/c8 ~70/~226/~398; 1M ~73 tok/s |
| 2.3.0 | referencia 1221, umbral prefill largo 3072 | c1/c4/c8/c16/c32/c64 ~65/225/406/627/718/935 tok/s |

## Limitaciones y advertencias
- El repositorio no contiene pesos (tamano 0,0 GB): es una capa de configuracion y requiere descargar el checkpoint base MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored por separado.
- El checkpoint es una variante "uncensored": conviene evaluar alineacion, seguridad y sesgos antes de usarlo en produccion.
- El margen de memoria es estrecho: en la ejecucion con 64 secuencias se registraron seis avisos de 2 GiB y cuatro caidas de la valvula, con headroom real minimo de unos 660 MiB. Las celdas de decode a 1M y de alta concurrencia varian entre ejecuciones y los margenes son descriptivos, no umbrales rigidos.
- La configuracion usa `--max-num-seqs 64` como techo arrancable; superarlo no esta validado.
- El rendimiento comunicado corresponde a thinking desactivado; no se reporta el impacto de activar modo de razonamiento.
- No se documentan idiomas soportados ni calidad de generacion; el checkpoint no ha sido evaluado con benchmarks de calidad en esta informacion.
- Los resultados dependen de mantener el kernel de 4 KiB y el driver de stock; el archivo del proyecto de referencia con kernel de 64 KiB y ahorro de memoria no se utiliza y requeriria cambios en el anfitrion.
- Se exige el uso de un drafter (DSpark) con k adaptativo; la guarda instalada en 2.2.1 corrige un fallo latente en c64 que podria aparecer en versiones sin dicho parche.
- Licencia MIT aplicable al repositorio de receta; la licencia del checkpoint base no se detalla en esta informacion.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/trinadin/DeepSeek-V4.1-Flash-TP3-3x-DGX-Spark
- Modelo base: https://huggingface.co/MoonMath-ai/DeepSeek-V4.1-Flash-1214-uncensored
- Proyecto de referencia spark-ds41f: https://github.com/christopherowen/spark-ds41f
- Commit fijado de la referencia: https://github.com/christopherowen/spark-ds41f/commit/4167330a5ed427130c5c40873842bafc83b9b189
- vLLM (proyecto upstream, mencionado en la model card como base): https://github.com/vllm-project/vllm
