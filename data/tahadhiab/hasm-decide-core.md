# tahadhiab/hasm-decide-core

## Resumen

Hasm-decision Core (v1.0.0) es un paquete de clasificacion de texto destinado a la toma de decisiones semanticas y el enrutado de herramientas (*tool routing*) en arabe, desarrollado por Taha Mohammed Mohammed Saleh Dhiab (usuario `tahadhiab`). Se construye sobre el modelo base `oddadmix/laya-arabic` y se distribuye como un export ONNX en precision fp32 (`model_fp32.onnx`, 1,20 GiB), acompanado de una cabeza de clasificacion opcional en safetensors (`head_weights.safetensors`, 57,11 MiB). El modelo cubre tanto arabe estandar moderno (MSA) como arabe yemení, ademas de admitir ingles en las etiquetas de idioma declaradas.

El problema que aborda es el de convertir entradas de texto en decisiones calibradas y enrutamientos hacia herramientas MCP (*Model Context Protocol*) dentro de flujos de agentes y *computer-use*. Su principal apuesta tecnica es la calibracion de umbrales globales (pasando de `T_global=3.4051` a `T_global=1.2933`, con `min_T=1.0`) para reducir falsos positivos en decisiones de alta precision. La relevancia actual reside en la escasez de soluciones especificamente calibradas para arabe dialectal en tareas de enrutado de herramientas para agentes, un nicho poco cubierto por los modelos generalistas publicados hasta la fecha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `oddadmix/laya-arabic` (arquitectura interna no detallada) con cabeza de clasificacion adicional |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (export ONNX); la model card no documenta otros formatos cuantizados |
| Idiomas soportados | Arabe (MSA y yemení) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`) y safetensors (`head_weights.safetensors`) |
| Tamano del repositorio | 1,4 GB |
| Libreria | ONNX |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de `oddadmix/laya-arabic` como base y anade una cabeza de pesos separada en safetensors, con un resultado de exportacion ONNX verificado de `0 / 300` paridad en flips respecto a PyTorch. El modelo tambien cita `silma-ai/silma-embedding-matryoshka-v0.1` en sus creditos, aunque no se detalla su rol concreto en el pipeline.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card si documenta que el ajuste de umbrales globales se optimizo contra el dataset `tahadhiab/hasm-decision-eval-ar`, con metricas verificadas de calibracion (ver seccion de benchmarks). El runtime previsto son ONNX Runtime y Tencent NCNN.

## Capacidades

- Clasificacion de texto y decision semantica en arabe (MSA y yemení) e ingles.
- Enrutado de herramientas (*tool routing*) compatible con MCP (*Model Context Protocol*), pensado para seleccionar la herramienta adecuada en un agente.
- Decision calibrada con umbrales configurables orientados a controlar falsos positivos en decisiones de alta precision (`opt_10 FAR`).
- Uso en flujos de *computer-use* y agentes multi-paso, segun la model card.
- Inferencia sobre CPU Linux (metricas reportadas en CPU con 4 hilos).
- Salida compatible con la cabeza de clasificacion en safetensors y export ONNX para despliegue.

No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio ni un modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en agentes conversacionales en arabe: el modelo clasifica la intencion y selecciona la herramienta MCP adecuada, con calibracion de umbral para limitar llamadas erroneas.
- Filtrado de decisiones en pipelines de automatizacion: concede umbrales globales (`T_global`) configurable para decidir si una accion de cierta precision debe ejecutarse, reduciendo falsos positivos `opt_10 FAR`.
- Atencion al cliente en dialecto yemení: util para clasificar consultas y derivar al departamento o flujo correspondiente en un mercado poco cubierto por modelos generalistas.
- Capa de decision en agentes de *computer-use*: ante una entrada textual, el modelo actua como clasificador intermedio que decide la siguiente accion o herramienta.
- Sistemas de triaje documental en arabe: clasificacion rapida de entradas para posterior enrutado a procesos o colas.
- Despliegue local en servidor Linux sin GPU: el paquete ofrece latencia `p50` de 270,42 ms en CPU con 4 hilos (`n=50`), adecuado para backends modestos con la libreria `onnxruntime`.
- Integracion en entornos MCP: el autor publica un comando de arranque (`hasm-decision serve --pack onnx`) para exponer el modelo como servidor en el puerto elegido.

## Benchmarks y rendimiento

| Metrica | Antes (`T_global=3.4051`) | Despues (`T_global=1.2933`, `min_T=1.0`) |
|---|---:|---:|
| Precision MSA (Suite A) | 0,9000 | 0,9083 |
| Precision yemení (Suite A) | 0,8857 | 0,8857 |
| `opt_10 FAR` | 0,4583 | 0,3750 |
| Paridad ONNX vs PyTorch (flips) | 0 / 300 | 0 / 300 |
| CPU Linux limpio (4 hilos, `n=50`) | p50 270,42 ms | p95 441,34 ms |
| `peak_rss_mb` | — | 2324,09 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en GPU: no disponible. El export documentado es fp32 ONNX de 1,20 GiB, por lo que cabe en GPUs consumer con al menos ~2-3 GB disponibles si se usa GPU; no se ha detallado la conversion a int8/fp16.
- Memoria en CPU: el autor reporta `peak_rss_mb` de 2324,09 MB en CPU Linux con 4 hilos.
- GPU recomendadas: no especificadas. Por tamano del artefacto, cualquier GPU con 4 GB o mas de VRAM seria suficiente en fp32; no hay datos publicados sobre A100, H100 ni RTX 4090.
- Consumer GPU: factible en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 o superiores por tamano del ONNX fp32, si bien el autor solo verifica metricas en CPU.
- Opciones de despliegue: ONNX Runtime (documentado) y Tencent NCNN (listado en creditos); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 270,42 ms y p95 441,34 ms en CPU Linux con 4 hilos para `n=50`.
- Throughput: no disponible (solo se publican latencias).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enrutado / clasificacion arabe calibrada |
|---|---|---|---|---|
| Hasm-decision Core (este) | No disponible (ONNX 1,2 GiB fp32) | No disponible | Apache-2.0 | Si, calibracion `T_global` y soporte MCP documentado |
| `oddadmix/laya-arabic` (base) | No disponible | No disponible | No disponible en la informacion | No consta cabeza de decision calibrada ni soporte MCP |
| `silma-ai/silma-embedding-matryoshka-v0.1` (citado) | No disponible | No disponible | No disponible en la informacion | Modelo de embeddings, no decision calibrada para tool routing |
| `nomeda-lab/arabic-decision-benchmark` | No disponible | No disponible | No disponible en la informacion | Benchmark de referencia, no modelo comparable directo |

No se identifican en la informacion proporcionada otros modelos publicados especificamente orientados a *decision-making calibrado* en arabe con soporte MCP y dialecto yemení.

## Limitaciones y advertencias

- Sin datos publicados sobre sesgos; al tratarse de un modelo centrado en dialecto yemení y MSA, puede tener cobertura desigual en otros dialectos arabes (magrebi, levantino, golfo).
- Riesgo de alucinacion no evaluado en la model card; el modelo es de clasificacion y no genera texto libre, pero las decisiones de enrutado pueden ser incorrectas en entradas fuera de dominio.
- El `opt_10 FAR` de 0,3750 tras calibracion sigue siendo algo elevado para decisiones sensibles; conviene revisar umbrales y monitorizar en produccion.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la licencia del modelo base `oddadmix/laya-arabic`, que no se detalla en la informacion proporcionada.
- El numero de descargas y likes es 0 en el momento de la consulta; el proyecto esta recien publicado (`2026-12-24`) y su soporte comunitario es reducido.
- Documentacion de arquitectura interna y parametros totales inexistente; la integracion en pipelines puede requerir inspeccion directa del artefacto ONNX.
- No se documentan cuantizaciones oficiales (int8, fp16); el despliegue en entornos con poca memoria debe hacer su propia conversion asumiendo riesgo de perdida de precision.
- El modelo solo cubre arabe (MSA, yemení) e ingles; otras lenguas no estan soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/hasm-decision-core
- Repositorio GitHub: https://github.com/tahadeab-ai/Hasm-decision
- Space de demostracion: https://huggingface.co/spaces/tahadhiab/hasm-decision-studio
- Dataset de evaluacion: https://huggingface.co/datasets/tahadhiab/hasm-decision-eval-ar
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Modelo base citado: `oddadmix/laya-arabic` (no se dispone de URL directa en la informacion proporcionada)
- Modelo de embeddings citado: `silma-ai/silma-embedding-matryoshka-v0.1` (no se dispone de URL directa en la informacion proporcionada)
- Benchmark de referencia citado: `nomeda-lab/arabic-decision-benchmark` (no se dispone de URL directa en la informacion proporcionada)
