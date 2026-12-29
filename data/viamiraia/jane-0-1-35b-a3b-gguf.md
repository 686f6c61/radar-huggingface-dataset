# viamiraia/Jane-0.1-35B-A3B-GGUF

## Resumen

Jane-0.1-35B-A3B-GGUF es la cuantizacion en formato GGUF del modelo multimodal Jane-0.1-35B-A3B, desarrollado por el usuario viamiraia. Se trata de un modelo de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto conversacional e interpretacion de imagenes (pipeline image-text-to-text). El repositorio ofrece una cuantizacion `Q4_K_M` acompanada de un proyector multimodal `mmproj` en BF16, pensada para su uso en LM Studio, llama.cpp y Strata.

Su relevancia practica radica en la estrategia de offload mixta que propone: manteniendo los 256 expertos enrutados por capa en RAM del sistema y la parte densa (atencion, estado recurrente Gated-DeltaNet, expertos compartidos y cache KV) en GPU, el modelo puede ejecutarse con tan solo unos 4,2 GiB de VRAM y unos 26,1 GiB de RAM. Esto permite desplegar un modelo de 35B en equipos portatiles con 8 GB de VRAM y 64 GB de RAM, algo inviable con un modelo denso de ese tamano.

El modelo tiene una ventana de contexto configurable de hasta 65.536 tokens (y 131.072 en configuraciones con 32 GB o mas de VRAM), soporta modo de razonamiento configurable mediante `reasoning_effort` y conserva en BF16 los componentes sensibles del router y los gates para no degradar la calidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: atencion + capas recurrentes Gated-DeltaNet, con expertos enrutados y expertos compartidos; componentes sensibles (mixers de hyper-connection de bajo rango, routers MoE, gates alpha/beta, indexadores de atencion) en BF16 |
| Parametros totales | 55.518.065.792 (metadatos del Hub, en BF16); 35B segun la model card |
| Parametros activos | ~3,0B por token |
| Longitud de contexto | 65.536 tokens por defecto; hasta 131.072 con 32 GB o mas de VRAM |
| Tipos de cuantizacion | `Q4_K_M` (modelo principal), con routers y gates en BF16 y PLE (per-layer embeddings) en `IQ4_NL`; `mmproj` en BF16; formatos alternativos `Basalt`/`Basalt-Ada` (NVFP4 con MTP) y BF16 `.safetensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 con avisos de terceros (`apache-2.0-and-third-party-notices`); ver LICENSE y NOTICE.md |
| Formato de pesos | GGUF (llama.cpp), `mmproj` GGUF BF16; `.safetensors` BF16 en el repo canonico |

## Arquitectura y entrenamiento

La arquitectura combina capas de atencion con capas recurrentes Gated-DeltaNet y un diseno MoE con 256 expertos enrutados por capa, ademas de expertos compartidos y embeddings n-gram por capa (PLE). La model card destaca que se preservan en BF16 los parametros mas sensibles al ruido de cuantizacion: mixers de hyper-connection de bajo rango, gates del router MoE, gates `alpha`/`beta` de Gated-DeltaNet y indexadores de atencion. Se menciona tambien la existencia de un drafter especulativo MTP en el formato Basalt.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. Tampoco se detalla el procESO de entrenamiento multimodal, mas alla de la inclusion del proyector de vision `mmproj` que habilita las tareas image-text-to-text.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 65.536 tokens, ampliable a 131.072).
- Comprension de imagenes mediante el proyector multimodal `mmproj` (pipeline image-text-to-text).
- Modo de razonamiento configurable con `reasoning_effort` en tres niveles (low, medium, high), util para equilibrar latencia y profundidad.
- Razonamiento matematico y algoritmico, con presets de muestreo especificos para pruebas de varios pasos y algoritmos complejos.
- Generacion de codigo; la model card recomienda `repeat_penalty = 1.0` para no distorsionar identificadores de codigo y variables matematicas.
- Soporte de tool calling y function calling segun la model card (el preset Balanced se recomienda para coding, math, tool calling y uso general).
- Capacidades multilingues: no disponible.
- Encaje en flujos de agentes con varios pasos: el control de `reasoning_effort` fijo por conversacion permite mantener caliente la cache KV.

## Casos de uso

- Asistente de programacion en portatil: con 8 GB de VRAM y 64 GB de RAM, el modelo `Q4_K_M` puede generar codigo, explicar funciones y revisar parches localmente gracias a la offload de expertos en RAM; su soporte de tool calling permite integrarlo en editores y clientes compatibles con la API de llama-server.
- Atencion al cliente automatizada multi-turno: la ventana de 65.536 tokens permite mantener historiales largos sin truncar; el preset "Fast QA & long context" prioriza respuestas factibles rapidas.
- Analisis de documentos largos con preguntas factuales: con contexto ampliado a 131.072 tokens en equipos con 32 GB o mas de VRAM, se pueden procesar informes extensos en una sola pasada.
- Descripcion y respuesta sobre imagenes: el `mmproj` BF16 habilita tareas de image-text-to-text como responder preguntas sobre capturas, diagramas o fotos en local, opcionalmente sin cargar el proyector si solo se necesita texto.
- Razonamiento matematico y pruebas: el preset "Deep reasoning" (`reasoning_effort = high`, temperatura 0.15, top_k 48) esta orientado a demostraciones de varios pasos y algoritmos complejos.
- Prototipado de agentes con pasos multiples: fijando `reasoning_effort` a medium o low en toda la conversacion se mantiene la cache KV calida y se reducen la latencia y las alucinaciones por cambios de regimen.
- Despliegue en CPU/GPU mixto en entornos sin GPU grande: la combinacion `-ngl 99 -ot "\.ffn_.*_exps\.=CPU" -fa on` permite servir el modelo en un servidor `llama-server` con solo ~4,22 GiB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye cifras de MMLU, HumanEval, GSM8K, Vision Bench ni comparaciones con modelos similares. Solo se aportan datos de memoria y consumo: ~4,22 GiB de VRAM y ~26,14 GiB de RAM en la configuracion de offload mixto con cache KV de 64K, y 31,33 GiB para el archivo `Q4_K_M` en disco; el `mmproj` BF16 ocupa 861 MiB.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,22 GiB de VRAM con offload mixto (`-ngl 99 -ot "\.ffn_.*_exps\.=CPU"`) y ~26,1 GiB de RAM del sistema; el modelo completo en GPU o memoria unificada ocupa 31,3 GiB.
- Configuracion minima recomendada: portatil con GPU de 8 a 16 GB de VRAM (por ejemplo RTX 4060 Laptop) y 64 GB de RAM, con el preset `lmstudio_jane_preset.json`.
- Configuracion recomendada para rendimiento completo: 32 GB o mas de VRAM (por ejemplo RTX 5090) o Mac con memoria unificada >= 48 GB, ejecutando `-ngl 99 -fa on -c 131072` sin offload de expertos.
- Formatos y motores de despliegue: GGUF para llama.cpp y LM Studio; el repo menciona tambien Strata; para GPU RTX 40/50 series se ofrece el formato Basalt/Basalt-Ada en NVFP4 con drafter MTP.
- Latencia y throughput estimados: no disponibles.
- Nota de memoria: si solo se necesita texto, omitir `--mmproj` ahorra ~860 MiB.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos MoE u otras quantizaciones alternativas, y en el repositorio no se aportan resultados que permitan situarlo frente a modelos de tamano o categoria equivalentes.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad, benchmarks ni estudios de sesgos; su uso en produccion exige validacion propia.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no disponibles; no hay confirmacion de cobertura multilingue.
- La licencia se declara como Apache 2.0 con avisos de terceros; antes de uso comercial hay que revisar LICENSE y NOTICE.md por las atribuciones obligatorias.
- La cuantizacion `Q4_K_M` con PLE en `IQ4_NL` puede degradar metricas respecto al BF16 canonico; los componentes mas sensibles se mantienen en BF16, pero no se publican cifras de perdida de precision.
- El codigo de muestra usa una configuracion muy especifica de `llama-server` (flag `-ot` para expertos en CPU); cambios en esa configuracion pueden alterar drasticamente la VRAM y la latencia.
- La identidad del autor (`viamiraia`) y la ausencia de descargas y likes en el momento de la ficha no permiten verificar la procedencia ni la continuidad del proyecto.
- Etiquetas think: la model card menciona el modo de razonamiento mediante `reasoning_effort` y `reasoning_budget_tokens`, pero no detalla la estructura de las etiquetas internas ni su comportamiento en distintos clientes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B
- Variante Basalt (NVFP4 con MTP drafter): https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-Basalt
- Avisos de licencia: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-GGUF/blob/main/NOTICE.md
- Licencia: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-GGUF/blob/main/LICENSE
