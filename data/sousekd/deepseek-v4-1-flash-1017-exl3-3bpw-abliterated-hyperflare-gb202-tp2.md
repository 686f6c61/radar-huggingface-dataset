# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2

## Resumen

DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2 es un paquete de inferencia publicado por el usuario sousekd que empaqueta una cuantizacion EXL3 de 3 bits por peso del modelo DeepSeek-V4.1-Flash, previamente sometido a una edicion "abliterated" (eliminacion de rechazos de seguridad) por jcartu bajo el nombre WARMIND-1017 v1.1. El paquete esta especificamente preparado para ejecutarse en dos GPU RTX PRO 6000 Blackwell de 96 GB mediante el runtime HyperFlare, un stack de serving propietario distribuido como imagen de contenedor.

El modelo subyacente es un transformer multimodal de tipo image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. El checkpoint esta cuantizado a 3 bits por peso con el formato EXL3 y ocupa aproximadamente 336,6 GB en el repositorio, requiriendo unos 314 GiB de disco para su descarga. El paquete incluye recetas de exportacion TP2 (tensor parallelism de grado 2), tablas Engram cargadas en RAM del host y un runtime con cache de prefijos y verificacion criptografica de pesos.

La relevancia de este artefacto es acotada: no es un modelo entrenado desde cero ni una publicacion de investigacion, sino un empaquetado de despliegue para un hardware muy concreto (GB202, SM120) y un runtime especifico. Resulta util unicamente para quienes dispongan del hardware exacto y acepten las dependencias del ecosistema HyperFlare.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 13.297.689 (segun safetensors del repo; discrepante con el tamano del checkpoint, ver advertencias) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3bpw); el repo se etiqueta como 8-bit en metadatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetado HyperFlare/Flare) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash en la documentacion proporcionada. La model card describe exclusivamente el proceso de empaquetado: combinacion de la cuantizacion EXL3 de Diffbot (3 bits por peso, orientada a dos RTX PRO 6000) con la edicion WARMIND-1017 v1.1 de jcartu, y exportacion mediante las recetas TP2 de AzallazA y las recetas HyperFlare de Local Inference Lab.

El paquete incorpora componentes tecnicos propios del runtime: tablas Engram almacenadas en RAM del host, cache de prefijos con presupuesto de 8 GB, decodificacion especulativa multipunto (MTP) con 5 tokens de borrador y verificacion adaptativa, y un planificador con politicas de ordenacion TTFT y fusion de prefill. No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text (segun el pipeline declarado).
- Procesamiento de entradas que combinan imagenes y texto.
- Servido como API compatible con OpenAI a traves del runtime HyperFlare en el puerto 8000.
- Soporte de cache de prefijos para conversaciones multi-turno.
- Decodificacion especulativa MTP para reducir latencia.
- Edicion "abliterated": el modelo ha sido modificado para eliminar rechazos de seguridad, lo que afecta a su comportamiento en consultas sensibles.
- Capacidades de tool calling, agentes, matematicas o codigo: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en laboratorio: el paquete esta disenado para ejecutarse en dos RTX PRO 6000 Blackwell de 96 GB mediante el runtime HyperFlare, con lo que se puede servir el modelo como endpoint local compatible con OpenAI para experimentacion con entradas de imagen y texto.
- Evaluacion de cuantizacion EXL3 a 3 bits: util para investigadores que quieran medir la degradacion de calidad de un modelo grande comprimido a 3 bits por peso frente al checkpoint original.
- Estudio de ediciones abliterated: permite analizar el comportamiento de un modelo sin rechazos de seguridad en entornos controlados de investigacion sobre alineamiento y seguridad.
- Benchmarking de hardware Blackwell: el paquete incluye un archivo BENCHMARKS.md y recetas TP2, por lo que sirve para medir throughput y latencia en configuraciones GB202 con tensor parallelism de grado 2.
- Pruebas de stacks de serving alternativos: el runtime HyperFlare con cache de prefijos, MTP y planificador interactivo puede compararse con vLLM o TGI en cargas multimodales.
- Reproducibilidad de pipelines de cuantizacion: las recetas de exportacion TP2 y los scripts de descarga permiten reproducir el empaquetado para otros checkpoints del mismo linaje.

## Benchmarks y rendimiento

El repositorio incluye un archivo BENCHMARKS.md, pero su contenido no se ha proporcionado en la informacion disponible. No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la documentacion accesible.

## Requisitos de hardware

- VRAM: el paquete esta pensado para dos GPU RTX PRO 6000 Blackwell de 96 GB cada una (192 GB totales en TP2).
- GPU recomendadas: exclusivamente RTX PRO 6000 Blackwell (arquitectura GB202, SM120). No hay soporte declarado para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU consumer; el checkpoint ocupa 336,6 GB y el diseno exige el runtime HyperFlare sobre GB202.
- Disco: aproximadamente 314 GiB libres para la descarga.
- RAM del host: necesaria para alojar las tablas Engram y un presupuesto de cache de prefijos de 8 GB.
- Despliegue: imagen Docker `ghcr.io/wynnd/hyperflare-ds41-exl3:20261124-5ffe4d54-cachefix`, con flags de linea de comandos para TP2, MTP y planificador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (HyperFlare GB202 TP2) | 13.297.689 declarados | no disponible | MIT | Hugging Face, 156 descargas | Requiere 2x RTX PRO 6000 Blackwell y runtime HyperFlare |
| sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated (modelo base) | no disponible | no disponible | MIT | Hugging Face | Checkpoint del que deriva este paquete |
| diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000 | no disponible | no disponible | no disponible | Hugging Face | Cuantizacion EXL3 original de Diffbot |
| jcartu/WARMIND-1017 (v1.1) | no disponible | no disponible | no disponible | Hugging Face | Edicion abliterated incorporada |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- El dato de parametros totales del safetensors (13.297.689) es incoherente con el tamano del repositorio (336,6 GB) y con el hecho de que el modelo base es DeepSeek-V4.1-Flash; probablemente refleja solo un subconjunto de tensores o un error de metadatos. No debe tomarse como el numero real de parametros.
- La edicion "abliterated" elimina los rechazos de seguridad del modelo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado. No es apta para produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta cuantizacion.
- La cuantizacion a 3 bits por peso puede degradar la calidad respecto al checkpoint original; no hay datos de evaluacion que lo cuantifiquen.
- Dependencia de un runtime propietario (HyperFlare) y de hardware muy especifico (GB202, SM120); no es portable a otros stacks ni GPUs.
- El proceso de descarga y ejecucion incluye verificacion criptografica de pesos y aprobacion de publisher; saltarse estos pasos con flags `--dangerously-*` elimina las comprobaciones de integridad.
- La licencia MIT del paquete no necesariamente cubre las obligaciones de licencia del modelo base DeepSeek ni de las ediciones intermedias; conviene revisar el archivo NOTICE y la licencia del modelo original.
- Idiomas soportados no declarados; el comportamiento multilingue es incierto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2
- Modelo base: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated
- Cuantizacion EXL3 de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Edicion WARMIND-1017 v1.1: https://huggingface.co/jcartu/WARMIND-1017/tree/a6382f222da49b7109586eecbe1e53a10a4e0637
- Recetas TP2 de AzallazA: https://github.com/AzallazA/RTX-PRO-6000-TP3-Inference-Recipes/tree/bc4716dd66eff58151c2eccc60e77cb7c28fa327/DeepSeek-V4.1-Flash%20Hyperflare-tp2-exl3-20261124
- Recetas HyperFlare: https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer/b12x: https://github.com/local-inference-lab/flashinfer
- Runtime cachefix de WynnD: https://github.com/WynnD/hyperflare-inference/compare/5ffe4d54...ds41-20261124-cachefix
- Paquete WARMIND DUO: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-WARMIND-DUO-HyperFlare-GB202-TP2
- Benchmarks: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/BENCHMARKS.md
- Notas de build: BUILD.md (en el repositorio)
- Licencia: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/NOTICE
