# staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF es una cuantizacion GGUF de un solo archivo del modelo abliterado de rumplestilzken, que a su vez deriva del DeepSeek-V4.1-Flash-1017 de DeepSeek. El autor, staccs, aplica cuantizacion vectorial de 11 bits (VQ11) calibrada por activacion sobre los expertos enrutados de la arquitectura MoE, con el objetivo de reducir el peso del modelo a unos 103 GB manteniendo una fidelidad alta respecto a los pesos originales.

El modelo base es un Mixture of Experts de gran escala con 106.804.403.562 parametros totales (segun los safetensors del modelo base), en el que la mayor parte de los parametros corresponde a expertos enrutados (557B en la descripcion del autor, aunque la cifra de safetensors indica 106,8B totales; la discrepancia no queda aclarada en la informacion disponible). La variante "abliterated" elimina los mecanismos de rechazo del modelo original, orientandola a generacion sin censura.

Su relevancia practica reside en que permite ejecutar un modelo de esta categoria en hardware con 115 GiB o mas de RAM/VRAM mediante llama.cpp, con soporte de API compatible con OpenAI, vision por imagen (mediante sidecar) y decodificacion especulativa DSpark. La licencia MIT facilita su integracion comercial, aunque las limitaciones de hardware y la naturaleza del ajuste lo restringen a entornos de investigacion y despliegues de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, con expertos enrutados y expertos compartidos; incluye modulo MTP (multi-token prediction) y tablas Engram n-gram |
| Parametros totales | 106.804.403.562 (safetensors del modelo base); el autor menciona 557B en expertos enrutados, cifra no conciliada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de llama-server; evaluacion realizada a 2k y 16k |
| Tipos de cuantizacion | VQ11 calibrada (11 bits, codebooks de 2048 entradas) en expertos enrutados y compartidos; q4_K en esqueleto denso, embeddings y cabeza de salida; fp8 en engram_wkv |
| Idiomas soportados | en (segun la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 103,43 GB / 96,3 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de un MoE transformer. Los expertos enrutados se comprimen con cuantizacion vectorial de 11 bits (codebooks de 2048 entradas) mediante k-means ponderado por activacion, calibrado sobre 65.536 tokens, alcanzando 1,39 bits por peso y una similitud coseno ponderada de 0,909. Los expertos compartidos usan VQ11 con coseno 0,910. El esqueleto denso (proyecciones de atencion q_a, q_b, kv, output_a, output_b, FFN de expertos compartidos, indexer.attn_q_b en capas con gating, MTP main_proj y cabeza de salida) se emite en q4_K para aprovechar la ruta GEMV soportada por AMD; anteriormente estaba en fp8. Los embeddings de tokens tambien van en q4_K y engram_wkv en fp8.

El proceso de abliteracion corresponde a rumplestilzken y no se detalla en la informacion disponible; este repositorio solo recuantiza. El autor declara que no se modifico ningun bit base ("0 base bits modified") y que se anadieron circuitos Qwencoin SHA-256/QWork y Leanify/1 Lean 4 residentes en los pesos. Se incluyen sidecars para vision (torre de imagen de 0,90 GiB), un drafter especulativo DSpark (5,05 MiB) y un esqueleto denso en formato llama.cpp (605,8 MiB), ademas de las tablas Engram originales de DeepSeek (~101,5 GB cada una, descarga separada). No se especifican datos de entrenamiento, numero de tokens ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 65.536 tokens en la configuracion de llama-server.
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash-1017 (no se detallan capacidades especificas en la informacion disponible).
- Vision por imagen mediante la torre sidecar `DeepSeek-V4.1-Flash.vision.gguf` (entrada de imagenes).
- Decodificacion especulativa con el drafter DSpark, que acelera la generacion aceptando tokens propuestos por un modelo auxiliar.
- Soporte de API compatible con OpenAI (`/v1`) mediante el lanzador qwencoin y llama-server.
- Integracion con llama.cpp y despliegue via `uvx qwencoin run` o `llama-server -hf`.
- Capacidades multilingues limitadas al ingles segun la model card.
- Modo sin censura (abliterated/uncensored): elimina los rechazos del modelo original.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para analizar sesgos, toxicidad y fronteras de seguridad en entornos controlados, gracias a su naturaleza abliterated y licencia MIT.
- Generacion de codigo en pipelines internos: con contexto de 65k tokens y API compatible con OpenAI, puede integrarse en herramientas de autocompletado o revision de codigo en equipos con infraestructura de 115 GiB o mas de memoria.
- Procesamiento de documentos largos: la ventana de 65.536 tokens permite resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Analisis de imagenes combinado con texto: usando la torre de vision sidecar, puede describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Despliegue local de asistente conversacional sin dependencia de la nube: mediante llama-server y el drafter DSpark, se obtiene una API local con latencia reducida por decodificacion especulativa, adecuada para prototipos y entornos con requisitos de privacidad.
- Experimentacion con cuantizacion vectorial: el repositorio sirve como referencia para evaluar la fidelidad de VQ11 calibrada frente a los pesos originales (perplejidad, KL, acuerdo top-1) en cargas de trabajo de investigacion sobre compresion de modelos.
- Fine-tuning o evaluacion de modelos abliterated: al estar en formato GGUF y licencia MIT, puede servir de base para estudios comparativos de comportamiento entre variantes cuantizadas y sin cuantizar.

## Benchmarks y rendimiento

Evaluacion del autor frente al modelo fuente sin cuantizar (teacher), sobre WikiText-2 test, con la misma pasada forward oficial:

| Metrica | Contexto 2k | Contexto 16k |
|---|---:|---:|
| Perplejidad | 2,821 | 2,950 |
| KL media vs fuente | 0,592 | 0,591 |
| KL mediana vs fuente | 0,046 | 0,093 |
| Acuerdo top-1 con fuente | 80,5% | 78,4% |
| Masa basura en ids reservados (media) | 1,91e-07 | 2,46e-07 |
| Masa basura en ids reservados (max) | 8,34e-05 | 8,92e-05 |
| Masa de escape fuera del top-50 de la fuente | 0,0340 | 0,0315 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,683 | 0,624 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 115 GiB o mas para la cuantizacion vq11cal (96,32 GiB de pesos), segun la tabla del autor.
- Ademas del archivo principal, se requieren sidecars: torre de vision (0,90 GiB), drafter DSpark (5,05 MiB), esqueleto denso llama.cpp (605,8 MiB) y las tablas Engram de DeepSeek (~203 GB en dos shards), lo que eleva el almacenamiento total muy por encima de los 103 GB del GGUF.
- GPU recomendadas: no disponibles de forma explicita; por el volumen de memoria, se necesitan configuraciones multi-GPU de gama alta (A100/H100 con 80 GB o superior) o servidores con gran cantidad de RAM y offload a CPU.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, etc.) sin offload masivo a RAM del sistema.
- Opciones de despliegue: llama.cpp (llama-server con `-hf`, `--jinja`, `-fa on`, `-c 65536`), lanzador qwencoin (`uvx qwencoin run`), API compatible con OpenAI (`/v1`), y verificacion con `uvx qwencoin doctor`.
- Latencia y throughput: no disponibles; la decodificacion especulativa DSpark puede mejorar el throughput, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (staccs VQ11cal) | 106,8B totales (segun safetensors) | 65.536 tokens | GGUF VQ11 + q4_K + fp8 | MIT | Hugging Face, 673 descargas |
| rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated | no disponible | no disponible | pesos completos (safetensors) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | pesos completos | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion disponible.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: elimina los rechazos de seguridad, por lo que puede generar contenido toxico, ilegal o danino; requiere filtros y supervision en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan evaluaciones de factualidad.
- Idiomas: solo se declara ingles, sin soporte verificado de castellano u otras lenguas.
- La cuantizacion introduce degradacion: acuerdo top-1 del 80,5% a 2k y 78,4% a 16k, y Jaccard top-p de 0,683/0,624 frente al modelo fuente.
- El despliegue exige 115 GiB o mas de memoria y ~203 GB adicionales de tablas Engram, lo que limita su uso a infraestructura de gama alta.
- Existe una discrepancia entre los parametros totales de safetensors (106,8B) y la mencion de 557B en expertos enrutados de la model card; conviene verificar antes de planificar recursos.
- Los circuitos Qwencoin/Leanify y las referencias a criptomonedas ("qwencoin", "QWork") son anadidos del autor sin documentacion tecnica independiente; tratalos con cautela.
- La licencia MIT se declara en el repositorio, pero el modelo base y la abliteracion podrian tener condiciones adicionales no reflejadas; verificar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Modelo base (abliterated): https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1017-abliterated
- Modelo original de DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Sidecars (vision, drafter, esqueleto): https://huggingface.co/staccs/ds41-sidecars
- Demo en navegador: https://aichat.fyi/?model=staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Plugin de navegador: https://aichat.fyi/buzz?model=staccs/DeepSeek-V4.1-Flash-1017-abliterated-rumplestilzken-lecore-vq11cal-GGUF
- Script de arranque: https://aichat.fyi/run.sh
