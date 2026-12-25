# OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock

## Resumen

OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock es una cuantizacion de precision mixta publicada por OmenWorks sobre el modelo base sergiogmn/Muse-Glimmer-1.5-30B-Cyber, un modelo multimodal de tipo imagen-texto-a-texto orientado a ciberseguridad y red-teaming. La publicacion convierte el checkpoint original en un formato `EUQ-NVFP4-Stock` de 4,50 bits por peso (`compressed-tensors` W4A16 `nvfp4-pack-quantized`), generado con la herramienta Eureka Quant (EUQ v2.1), con el objetivo de reducir el espacio en disco y la huella de memoria para servir el modelo en GPU de consumo.

El checkpoint conserva la torre de vision en BF16 (3,58 GiB) y cuantiza 416 matrices (25,16B parametros) con 1.020 tensores exentos en BF16, incluyendo el plegado de 52 RMSNorms y 104 escalas globales compartidas por grupos de fusion (52 QKV y 52 de MLP Gate+Up). El resultado ocupa 21,80 GiB en disco en 6 shards, o 18,18 GiB en modo solo texto con `--language-model-only`.

Es relevante porque permite ejecutar un modelo de 25B+ parametros en configuraciones de 24 GiB de VRAM (RTX 3090/4090) en modo texto y de 32 GiB o mas con la torre de vision completa, algo que el checkpoint original en BF16 no permite. La verificacion de dequantizacion por SHA-256 de los 416 shards paso con un error absoluto maximo de 5,96e-08 y SQNR ponderado de 22,626 dB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia muse_glimmer, transformer multimodal; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 25,16B en matrices cuantizadas segun la model card; tamano nominal del modelo base "30B" (etiqueta) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EUQ-NVFP4-Stock: 4,50 bpw `compressed-tensors` W4A16 `nvfp4-pack-quantized`; 1.020 tensores exentos en BF16; 8-bit (tag de repo) |
| Idiomas soportados | Ingles (en), castellano (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 6 shards; compatible con transformers y vLLM |

## Arquitectura y entrenamiento

La informacion disponible describe unicamente el proceso de cuantizacion, no la arquitectura ni el entrenamiento del modelo base. El checkpoint usa `nvfp4-pack-quantized` con esquema `compressed-tensors` (compatible con vLLM), con calibracion mediante estadisticas RMS de activacion por canal en BF16 completo, utilizando 51.200 tokens del fichero `Muse-Glimmer-1.5-30B-Cyber-imatrix.gguf`. Se cuantizaron 416 de 416 matrices y se exentaron 1.020 tensores en BF16; se plegaron 52 RMSNorms de tipo `pre_feedforward_layernorm` con desplazamiento unitario y se compartieron 104 escalas globales en grupos de fusion.

La verificacion del checkpoint indica una recarga por shard con coincidencia SHA-256 en 416/416 casos y un `max_abs_err` de 5,96e-08. El SQNR ponderado es de 22,626 dB y el no ponderado de 21,490 dB. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni sobre innovaciones tecnicas del modelo base. El etiquetado "abliterated" en los tags sugiere que el modelo base incorpora pesos modificados para reducir rechazos de seguridad, pero no se detalla el procedimiento.

## Capacidades

- Pipeline multimodal image-text-to-text: acepta imagenes junto con texto (torre de vision en BF16 de 3,58 GiB en el checkpoint completo).
- Generacion de texto conversacional en ingles y castellano (idiomas declarados).
- Orientacion a ciberseguridad y red-teaming segun los tags del modelo.
- Tag "abliterated": el modelo base aparece con pesos modificados para reducir rechazos de seguridad (sin detalle del metodo).
- Etiqueta "reasoning_tags": no consta mention a etiquetas de razonamiento en la model card proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Servicio de chat multimodal en una RTX 4090 de 24 GiB: con `vllm serve ... --language-model-only` el checkpoint carga 18,18 GiB de pesos y deja margen para la cache KV, permitiendo atender conversaciones de texto sin depender de A100/H100.
- Analisis de imagenes en pantallas de seguridad: la torre de vision en BF16 (3,58 GiB) permite enviar capturas de phishing o errores de configuracion y obtener explicaciones en castellano o ingles, siempre que la GPU disponga de 32 GiB o mas.
- Entrenamiento y simulacion de red-teaming: el modelo base esta orientado a ciberseguridad y los tags incluyen red-teaming; se puede usar para generar escenarios de ataque simulados en laboratorios aislados.
- Integracion como endpoint compatible con API: el tag `endpoints_compatible` indica exposicion via endpoints estilo OpenAI a traves de vLLM, facilitando su inclusion en herramientas internas de analisis.
- Evaluacion comparativa de cuantizaciones: sirve como referencia de calidad (SQNR 22,626 dB) frente a la variante EUQ-4 del mismo autor (23,992 dB y 15,05 GiB), para elegir entre menor huella o mayor fidelidad.
- Asistente tecnico multilingue para equipos bilingues en castellano e ingles, apoyado en la ventana de contexto que proporcione el modelo base (no documentada en el repositorio).
- Generacion aumentada por recuperacion con imagenes (p. ej. isologos, diagramas de red) en entornos on-premise donde no se permite enviar datos a APIs externas, gracias al despliegue via vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de cuantizacion: SQNR ponderado de 22,626 dB, SQNR no ponderado de 21,490 dB, error absoluto maximo de dequantizacion de 5,96e-08 y verificacion SHA-256 en 416/416 shards.

## Requisitos de hardware

- VRAM estimada (solo pesos): 21,80 GiB para el VLM completo; 18,18 GiB en modo `--language-model-only`; la alternativa EUQ-4 del mismo autor ocupa 15,05 GiB en GPU y 13,76 GiB en build con embeddings en CPU.
- La torre de vision en BF16 suma 3,58 GiB si se activa el modo multimodal.
- GPU recomendadas por la model card: RTX 3090 o RTX 4090 (24 GiB) para el modo solo texto; GPU de 32 GiB o mas para el VLM completo.
- Cabe en GPU de consumo (24 GiB) en modo texto; el VLM completo requiere 32 GiB o mas (p. ej. RTX A6000, A100, H100).
- Despliegue: vLLM (`vllm serve`), formato `compressed-tensors` compatible con vLLM; tambien etiquetado para usar con transformers (`library_name: transformers`, safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El recuento de parametros del repositorio es de 25,16B segun la model card, pero el tamano de pesos y VRAM deben guiarse por las cifras de disco reportadas, no por la etiqueta "30B".

## Comparativa con modelos similares

| Modelo | Parametros / formato | Tamano en disco | SQNR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock (este) | 25,16B cuantizados (4,50 bpw, W4A16) | 21,80 GiB VLM / 18,18 GiB texto | 22,626 dB (ponderado) | Apache 2.0 | Hugging Face, 4 descargas, 0 likes |
| OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-4 | Mismo base, 4 bits | 15,05 GiB GPU / 13,76 GiB CPU-embed | 23,992 dB | No disponible en la informacion | Hugging Face (mencionado en la model card) |
| sergiogmn/Muse-Glimmer-1.5-30B-Cyber | Modelo base, BF16 | No disponible | No disponible | No disponible en la informacion | Hugging Face |

El checkpoint analizado pierde 1,366 dB de SQNR frente a la variante EUQ-4 a cambio de un esquema NVFP4 compatible nativamente con el backend de cuantizacion de vLLM. Los dos repositorios pertenecen al mismo autor y al mismo modelo base, por lo que en la practica la eleccion se reduce a decidir entre la ruta NVFP4 con vLLM y la ruta de 4 bits mas fiel en calidad numerica.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: 22,626 dB de SQNR ponderado frente a 23,992 dB del checkpoint EUQ-4 del mismo autor; no se han publicado evaluaciones de calidad de texto o multimodal tras la cuantizacion.
- El modelo base esta marcado como "abliterated", lo que reduce los rechazos de seguridad del modelo y puede facilitar la generacion de contenido restringido; su uso en produccion requiere filtros externos.
- La orientacion a ciberseguridad y red-teaming exige evaluar la exposicion legal y de compliance si se usa fuera de entornos controlados.
- La model card no documenta la longitud de contexto, el tamano real de parametros del modelo base, ni el contenido del dataset de entrenamiento, por lo que no se puede planificar un despliegue en funcion de la ventana de contexto.
- El tag del repositorio "30B" no coincide con los 25,16B reportados en la tabla de cuantizacion; no se debe inferir VRAM a partir del recuento de parametros sin verificar.
- El checkpoint completo con torre de vision no cabe en GPUs de 24 GiB; en ese caso es obligatorio el modo `--language-model-only` y se pierden las capacidades de imagen.
- Con solo 4 descargas y 0 likes, el modelo es de publicacion reciente (24-25 de diciembre de 2026) y no tiene evidencia comunitaria de estabilidad en produccion.
- La verificacion de dequantizacion cubre tolerancias numericas, no el comportamiento funcional del modelo tras la cuantizacion.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-NVFP4-Stock
- Modelo base: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- Variante EUQ-4 del mismo autor: https://huggingface.co/OmenWorks/Muse-Glimmer-1.5-30B-Cyber-EUQ-4
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
