# ProprietaryLegal/dsv41-offload

## Resumen

`ProprietaryLegal/dsv41-offload` es un snapshot de integración publicado el 27 de octubre de 2026 por PLI Labs (el brazo de investigación abierta de Proprietary Legal Intelligence). No contiene pesos: es un archivo de código, scripts de lanzamiento, páginas KV empaquetadas y herramientas de medición para servir el modelo DeepSeek-V4.1-Flash sobre dos nodos DGX Spark (GB10) con un host x86 dotado de dos RTX 3090 que actúa como servidor de tablas Engram y ejecutor del drafter DSpark.

La relevancia técnica del repositorio está en las técnicas de offload que documenta: descarga de tablas Engram a RAM del host sobre RDMA, decodificación especulativa con drafter remoto, cuantización EXL3 y empaquetado de páginas KV. Según el autor, estas técnicas elevan el pool KV de 989.460 a 2.502.600 tokens y reducen el tiempo hasta el primer token un 5,4-5,7 % respecto a la ejecución local.

El propio autor marca este despliegue como retirado el 5 de noviembre de 2026, en favor de la build posterior DGX 2X AmPLIfy. La librería declarada es `vllm` y la licencia del repositorio es Apache 2.0. No se declaran parámetros, longitud de contexto del modelo base ni idiomas soportados; el contexto máximo de petición que sí aparece en las mediciones es de 327.680 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe la del modelo base; el repo sólo documenta el stack de offload sobre vLLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como spec del modelo; máximo de petición medido en producción: 327.680 tokens (pool KV de 2.502.600 tokens) |
| Tipos de cuantizacion | EXL3, con pesos del modelo a 2,75 bpw mencionados en el repositorio de pesos asociado; expertos EXL3 K2 en el drafter remoto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo no incluye pesos; remite a `DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura ni el entrenamiento del modelo base. Lo que describe es el sistema de servicio: dos DGX Spark en paralelo de tensor en dos vías (TP2, rango 0 como head y rango 1 como worker), un host x86 con dos RTX 3090 unidas por NVLink que sirve las tablas Engram desde RAM y ejecuta el drafter DSpark, y transporte RDMA RC/TCP para la comunicación entre nodos.

Las innovaciones documentadas son de inferencia y no de modelado: decodificación especulativa con drafter remoto (56,0 frente a 41,9 tok/s en prompt corto; 64,6 frente a 41,0 tok/s a 32K), empaquetado de páginas KV (6 GiB por rango, 55,9 % más de tokens en el pool), transporte remoto byte-exacto de tablas Engram (−5,4 a −5,7 % en tiempo hasta el primer token) y reasignación de la reserva de firmware del rango 0 de 2 GB a 512 MiB, lo que libera 1.532 MiB de memoria utilizable. No hay datos de tokens de entrenamiento, composición del dataset, RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento en streaming: medido a 57,5 / 51,8 / 51,7 tok/s (prompt corto / 32K / 150K) por petición individual.
- Concurrencia modesta: 30,2 tok/s con 3 usuarios simultáneos y 24,8 tok/s con 4 usuarios a 32K.
- Contexto largo: prefill a 150K tokens a ~2.170 tok/s con un tiempo hasta el primer token de ~69 s; petición máxima de 327.680 tokens.
- Decodificación especulativa mediante drafter DSpark en host x86, con código de referencia de drafting muestreado y herramienta de entrenamiento del drafter (D2).
- Gestión de KV: páginas empaquetadas, conmutadores de memoria por cabecera (K1), almacén de prefijos por niveles y caso de uso de caché de expedientes (MC1) en una rama aparte.
- Evaluación legal: runner, scorers y regla de aprobación preregistrada en la rama `lane/lsuite` (sin los datos de tareas).
- Auditorías de numérica y RNG incluidas en `offload/audit/`.
- No se declara soporte de vision, audio, tool calling, function calling ni modo de razonamiento con etiquetas think.

## Casos de uso

- Explotación a coste mínimo de un modelo de frontera en hardware compacto: el sistema permite ejecutar DeepSeek-V4.1-Flash cuantizado a 2,75 bpw sobre dos DGX Spark más un host x86, con un techo medido de 57,5 tok/s para un único stream; es adecuado para laboratorios con presupuesto limitado que censuran, intentan reproducir o evalúan despliegues en hardware propio.
- Razonamiento sobre documentos muy largos: el pool KV de 2.502.600 tokens y la petición máxima de 327.680 tokens permiten procesar expedientes o dossiers completos en una sola llamada, a cambio de ~69 s de tiempo hasta el primer token a 150K.
- Análisis legal asistido: la rama `lane/lsuite` incluye runner, scorers y una regla de aprobación preregistrada para evaluar tareas legales, de modo que el modelo puede usarse como base de un banco de pruebas reproducible antes de pasar a producción.
- Servicio conversacional de baja concurrencia: con 3 usuarios simultáneos todavía entrega 30,2 tok/s a 32K, cifra suficiente para asistencia interactiva de un equipo interno pequeño; no es adecuado para cargas multiusuario amplias.
- Caché de prefijos por expediente: el componente MC1 y el almacén de prefijos permiten reutilizar la KV de un mismo asunto legal entre consultas repetidas, un patrón habitual en revisión documental iterativa.
- Investigación en decodificación especulativa: al incluir el drafter DSpark, su política de profundidad, código de referencia y utilities de entrenamiento (D2), sirve de banco de pruebas para medir aceptación por prompt, presupuesto de tokens, segmento, lote y ventana.
- Reproducción de una build de producción concreta: ficheros `serve.sh`, `start.sh`, `stop.sh`, `dsv41.env`, `RUNBOOK.md` y `reports/build/BUILD.md` documentan versiones exactas y ajustes de servicio para replicar el despliegue del 27 de octubre de 2026.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las únicas cifras proporcionadas son de rendimiento de servicio, etiquetadas por el autor como MEASURED, ESTIMATED o UPSTREAM:

| Metrica | Valor | Etiqueta |
|---|---|---|
| Decode single-stream (prompt corto / 32K / 150K; medianas de 38 / 38 / 14 ejecuciones) | 57,5 / 51,8 / 51,7 tok/s | MEDIDA |
| Decode por petición con 3 / 4 usuarios concurrentes a 32K | 30,2 / 24,8 tok/s | MEDIDA |
| Prefill a 150K tokens | ~2.170 tok/s; TTFT ~69 s | MEDIDA |
| Especulación activada frente a desactivada (drafter DSpark local, 22 de octubre) | 56,0 frente a 41,9 tok/s en corto; 64,6 frente a 41,0 tok/s a 32K | MEDIDA |
| Pool KV tras mover el drafter y ampliar el presupuesto | 989.460 a 1.604.926 tokens (+62 %) | MEDIDA |
| Pool KV con empaquetado de páginas a 6 GiB por rango | 1.604.926 a 2.502.600 tokens (+55,9 %), máximo 327.680 | MEDIDA |
| Engram remoto (RAM x86 sobre RDMA) | byte-exacto; −5,4 a −5,7 % en TTFT | MEDIDA |
| Reserva de firmware del rango 0: 2 GB a 512 MiB | +1.532 MiB utilizables | MEDIDA |
| Decode de prosa con V4.1-Flash sobre dos Spark reportado por terceros (octubre de 2026) | 56,8-59,3 tok/s | UPSTREAM |

## Requisitos de hardware

- Dos nodos DGX Spark (GB10) como sustrato principal del modelo en TP2; el rango 0 actúa como head y el rango 1 como worker.
- Host x86 con dos RTX 3090 unidas por NVLink para el drafter DSpark (expertos EXL3 K2, CUDA graphs, TP2 sobre NVLink) y para alojar las tablas Engram en RAM.
- Interconexión RDMA entre el host x86 y los DGX Spark: el transporte `ofl` implementa RDMA RC y TCP de petición/respuesta.
- VRAM por GPU: no disponible; el repositorio esgrime un presupuesto de 6 GiB por rango para las páginas KV empaquetadas y una reserva de firmware de 512 MiB en el rango 0.
- Pegada en consumidor: ejecutable en dos DGX Spark más dos RTX 3090, configuración que no corresponde a una GPU doméstica aislada; no se indican cifras para unidades de una sola GPU.
- Despliegue: vLLM (librería declarada), con imágenes de servicio propias y scripts de lanzamiento de dos nodos; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 57,5 tok/s en stream único y TTFT de ~69 s a 150K; prefill de ~2.170 tok/s.

## Comparativa con modelos similares

| Aspecto | dsv41-offload | DGX 2X AmPLIfy | Otros despliegues V4.1-Flash en dos DGX Spark |
|---|---|---|---|
| Naturaleza | Repo de integración y scripts (sin pesos) | Build posterior, vigente | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Hardware | 2 DGX Spark (GB10) + host x86 con 2 RTX 3090 | 2 DGX Spark | 2 DGX Spark |
| Big 1 / drafter | Offload de Engram a RAM x86 y drafter remoto | no disponible | no disponible |
| Decode a 32K | 51,8 tok/s en stream único (64,6 con especulación) | no disponible | 56,8-59,3 tok/s en prosa (UPSTREAM) |
| Estado | Retirado el 5 de noviembre de 2026 | Activo | no disponible |

## Limitaciones y advertencias

- El repositorio no incluye pesos: la ejecución exige descargar por separado los archivos EXL3 a 2,75 bpw del modelo asociado y no se especifica su licencia individual.
- Estado retirado: el autor declara cerrado el despliegue DGX sPLIce y recomienda la build DGX 2X AmPLIfy; el código documenta un punto en el tiempo y no recibe mantenimiento previsible.
- Requisitos exóticos: la configuración depende de dos DGX Spark, dos RTX 3090 con NVLink y RDMA entre nodos; no hay ruta de ejecución descrita para GPUs aisladas ni para Docker convencional.
- Cuantización agresiva (2,75 bpw): aunque los resultados de decodificación son medidos, no hay evaluaciones de calidad ni de degradación numérica respecto al modelo en precisión base.
- Rendimiento en concurrencia degradado: de 51,8 tok/s con un usuario a 32K se baja a 30,2 con tres y 24,8 con cuatro; no apto para servir a decenas de usuarios simultáneos.
- En los archivos, wolf 1 activa el offload de tabla Engram y el drafter remoto y viene acompañada de su propio aviso de que el contenido de la model card (avisos incluidos) se toma sólo como referencia.
- Sesgos, riesgo de alucinación, cobertura idiomática: no disponible; no hay documentación al respecto.
- No se ofrecen garantías de producción: las cifras son de un único despliegue, y el propio autor separa explícitamente las mediciones propias (MEASURED) de las cifras de terceros (UPSTREAM).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-offload
- Pesos asociados: https://huggingface.co/ProprietaryLegal/DeepSeek-V4.1-Flash-1017-EXL3-2.75bpw-LegalWeighted-DGX-Spark
- Build vigente: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Colección: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Código y documentación: https://github.com/ProprietaryLegal/dsv41-offload
- Despliegue DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Registro de progreso: https://github.com/ProprietaryLegal/deepseek-v41-flash-2x-dgx-spark-progress
- Hub de PLI Labs: https://github.com/ProprietaryLegal/pli-labs
- Sitio del editor: https://proprietarylegal.ai y https://proprietarylegal.ai/labs.html
