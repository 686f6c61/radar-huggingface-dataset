# tahadhiab/hasm-decide-mobile

## Resumen

Hasm-decision Mobile (v1.0.0) es un clasificador de texto calibrado para enrutamiento semantico en arabe, con soporte especifico de arabe estandar moderno (MSA) y dialecto yemeni, exportado a ONNX para inferencia de baja latencia en CPU y dispositivos moviles. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (tahadhiab) y deriva del modelo base de embeddings `silma-ai/silma-embedding-matryoshka-v0.1`, empaquetado como un "pack" de decision con proposito acotado: asignar una etiqueta de decision valida a una consulta en lugar de generar texto libre.

Su relevancia practica esta en el nicho: los modelos conversacionales en arabe suelen ser pesados y con un control de formato poco fiable en despliegues periféricos. Este modelo declara una tasa de salidas fuera de esquema (`OOS`) de 0.0000 y una suite de evaluacion con 5 de 5 criterios SLA aprobados, lo que lo hace candidato para routers de intencion, clasificacion previa a un LLM y tareas de moderacion local en terminales con CPU.

El tamano del repositorio es de 0,6 GB y la licencia es Apache 2.0, sin restricciones comerciales. La informacion publicada no detalla el numero exacto de parametros ni la longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings (encoder tipo transformer) del base `silma-ai/silma-embedding-matryoshka-v0.1`, convertido a ONNX y rematado con una cabeza de clasificacion calibrada; detalles internos de capas no disponibles |
| Parametros totales | no disponible (tamano del repo ONNX: 0,6 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existen exportaciones ONNX; se citan dos lineas base, `oddadmix/laya-arabic` y `silma-ai/silma-embedding-matryoshka-v0.1`) |
| Idiomas soportados | arabe (`ar`, con MSA y arabe yemeni) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no publica detalles de la arquitectura interna mas alla de identificarlo como una variante compacta y "edge-ready" construida sobre `silma-ai/silma-embedding-matryoshka-v0.1`, con exportacion a ONNX Runtime y soporte declarado de runtime Tencent NCNN. El pipeline registrado es `text-classification`, y el objetivo declarado es el enrutamiento semantico calibrado: producir una decision de esquema valido en lugar de texto generativo. El repositorio ocupa 0,6 GB, coherente con un encoder pequeno con pesos en precision reducida, pero no se especifica si hubo destilacion, pruning o cuantizacion adicional.

En cuanto al entrenamiento, la unica evidencia disponible es la existencia de un conjunto de evaluacion propio, `tahadhiab/hasm-decision-eval-ar`, y la referencia a `nomeda-lab/arabic-decision-benchmark` como inspiracion de benchmarking. No se documentan numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF o DPO. El autor menciona calibracion como caracteristica tecnica destacable, lo que sugiere post-procesado de probabilidades para fiabilidad de umbral, pero sin especificar el metodo.

## Capacidades

- Clasificacion de texto con salida restringida a esquema (el autor reporta `OOS = 0.0000`), pensada para decisiones deterministas.
- Enrutamiento semantico: asignacion de consultas a multiples etiquetas o rutas de decision plausibles en el flujo de una aplicacion.
- Cobertura linguistica doble: arabe estandar moderno y arabe yemeni, en un mismo paquete, segun los tags declarados.
- Soporte de ingles (`en`) en la metainformacion del modelo.
- Ejecucion en CPU y entornos moviles mediante ONNX Runtime (y NCNN citado por el autor).
- Empaquetado con CLI: instalacion de `hasm_decision[core,server]` y despliegue de servidor HTTP sobre el pack ONNX.
- Calibracion de umbrales para fiabilidad en produccion segun la documentacion del autor.
- Generacion de texto, razonamiento abierto, codigo, matematicas, vision, audio, tool calling y capacidades de agentes: no disponibles o no declaradas en la informacion proporcionada.

## Casos de uso

- Router de intencion previo a un LLM en aplicaciones de atencion al cliente en arabe: el clasificador decide la ruta (consulta de pedido, queja, informacion) con salida controlada, evitando coste de tokens en el modelo generativo cuando la consulta no lo requiere.
- Moderacion y triaje en terminales de bajo recursos: la exportacion ONNX permite ejecutar el modelo en CPU local sin GPU, con latencias p50 de 193,94 ms en un entorno Linux de 4 hilos con n=50.
- Clasificacion de intenciones en aplicaciones moviles offline para usuarios de dialecto yemeni, habilitando una capa de decision sin conexion que filtra peticiones antes de la llamada de red.
- Integracion en pipelines de CI/CD para validar esquemas y rutas de una aplicacion: el CLI `hasm-decision serve` expone un servidor HTTP que se puede levantar dentro de un contenedor de pruebas.
- Filtro de entrada en sistemas de busqueda o FAQ: la clasificacion previa desvia consultas fuera de dominio con baja probabilidad de salida no conforme al esquema.
- Soporte para sistemas de dialogo hibridos donde un router asociado al base `silma-ai/silma-embedding-matryoshka-v0.1` decide si conviene recuperar documentos o invocar una accion.
- Punto de control de calidad sobre evaluaciones propias: el dataset `hasm-decision-eval-ar` permite comparar el comportamiento del modelo ante cambios de version y comprobar regresiones en la tasa OOS.

## Benchmarks y rendimiento

El autor publica una tabla de verificación de `v1.0.0` con los siguientes datos. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

| Metrica | Valor |
|---|---:|
| Suite A SLA Gates | 5 / 5 PASS |
| Linux CPU limpio (4 hilos, n=50), p50 | 193,94 ms |
| Linux CPU limpio (4 hilos, n=50), p95 | 354,10 ms |
| Linux CPU limpio (4 hilos, n=50), media | 220,92 ms |
| `peak_rss_mb` | 2324,09 MB |
| Out-of-Schema (`OOS`) | 0,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo esta pensado para CPU; no necesita GPU. El repositorio ONNX ocupa 0,6 GB. El pico de memoria RAM reportado es de 2324,09 MB (`peak_rss_mb`) en el entorno de referencia, por encima del tamano del repositorio, lo que indica overlays y copias en memoria del runtime.
- GPU recomendadas: no disponibles ni necesarias; el despliegue declarado es CPU y movil.
- Encaje en GPUs de consumo: si, dado que es un paquete ONNX de 0,6 GB orientado a CPU; no se recomienda GPU salvo paralelizacion del servidor. No hay datos de latencia en GPU.
- Opciones de despliegue: ONNX Runtime (runtime principal), Tencent NCNN (citado por el autor para moviles), y el servidor propio del proyecto (`hasm-decision serve --pack onnx --pack-dir ./models/mobile --port 8080`), instalado con `pip install "hasm_decision[core,server]"`. No se menciona soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: p50 193,94 ms, p95 354,10 ms, media 220,92 ms en Linux CPU de 4 hilos con n=50. Throughput no publicado.
- Consumo: ~2,3 GB de RAM en el entorno de referencia; para despliegues moviles habra que validar el presupuesto real, pues no se publican mediciones de memoria en dispositivo.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible. Como referencia de alternativas de la misma categoria (clasificacion multilingue/arabe con despliegue compacto), se indican dos puntos de comparacion, aunque sus metricas no son comparables con las del autor:

| Modelo | Tipo | Contexto | Rendimiento publicado | Licencia | Formatos |
|---|---|---|---|---|---|
| Hasm-decision Mobile v1.0.0 | Clasificador ONNX sobre embedding calibrado | no disponible | p50 193,94 ms en CPU; OOS 0,0000 | Apache 2.0 | ONNX |
| `silma-ai/silma-embedding-matryoshka-v0.1` (base) | Modelo de embeddings | no disponible | no disponible | no disponible | no disponible |
| `oddadmix/laya-arabic` (base citada) | Modelo arabe | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: aunque los tags declaran `ar` e `en`, la documentacion enfatiza arabe MSA y yemeni; no hay datos de cobertura real fuera de esos idiomas ni de dialectos arabes distintos.
- Contexto: no se especifica la longitud maxima de entrada; las consultas largas pueden quedar truncadas sin aviso.
- Cobertura de evaluacion: la verificacion publicada se limita a la Suite A del autor con n=50; no hay benchmark independiente, ni metricas habituales de clasificacion (F1, precision, recall, calibracion esperada - ECE).
- Sesgo y dominio: al ser una etiqueta de decision cerrada, las entradas fuera del esquema se fuerzan a una de las etiquetas disponibles; la cifra OOS=0,0000 indica ausencia de salida invalida, no ausencia de error de clasificacion.
- Calibracion: la calibracion reportada depende del entorno y del umbral de despliegue; debe revalidarse con datos propios antes de produccion.
- Repositorio joven: descargas registradas 0 y un solo "like" en el momento de la consulta, con commits muy recientes (25-28 de diciembre de 2026). No hay historial de mantenimiento ni de soporte.
- Memoria: el pico reportado de 2324,09 MB es alto para un modelo de 0,6 GB; verificar el presupuesto de memoria en dispositivos moviles.
- Licencia: Apache 2.0, sin restricciones para uso comercial; citar la fuente segun el BibTeX del autor.
- Dependencia de terceros: el despliegue usa el paquete `hasm_decision` del autor, de codigo no auditado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decide-mobile
- Repositorio GitHub: https://github.com/tahadeab-ai/Hasm-decision
- Demo (Space): https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Dataset de evaluacion: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Referencia de benchmarking citada: `nomeda-lab/arabic-decision-benchmark` (no se proporciona URL)
- Modelo base citado: `silma-ai/silma-embedding-matryoshka-v0.1` (no se proporciona URL)
- Modelo base citado: `oddadmix/laya-arabic` (no se proporciona URL)
- Runtimes citados: ONNX Runtime, Tencent NCNN (no se proporciona URL)
