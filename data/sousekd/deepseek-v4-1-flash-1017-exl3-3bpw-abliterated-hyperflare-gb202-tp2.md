# sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2

## Resumen

Este repositorio contiene un paquete de inferencia en formato HyperFlare/EXL3 del modelo DeepSeek-V4.1-Flash, concretamente una cuantización a 3 bits por peso (3bpw) en formato EXL3 combinada con una edición "abliterated" (eliminación de rechazos) denominada WARMIND-1017 v1.1. El autor del paquete es el usuario de Hugging Face sousekd, que parte del checkpoint EXL3 de Diffbot y de la edición de jcartu, y lo empaqueta siguiendo las recetas de exportación TP2 de AzallazA y las recetas HyperFlare de Local Inference Lab. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue optimizado para hardware concreto.

El objetivo del paquete es permitir ejecutar un modelo de gran tamaño (el repo ocupa 336,6 GB) en dos GPU RTX PRO 6000 Blackwell de 96 GB cada una, con paralelismo tensorial de grado 2 (TP2) sobre arquitectura SM120 (GB202). La pipeline declarada es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen y salida texto, aunque la model card no detalla la arquitectura interna del modelo base.

La relevancia de esta ficha es acotada: se trata de un artefacto muy específico, con 81 descargas y 1 like en el momento de la consulta, orientado a un perfil de usuario con hardware muy concreto y con necesidad de un modelo sin filtros de rechazo. La información pública disponible es escasa y se limita a la model card del autor, que describe el proceso de empaquetado y ejecución, pero no las capacidades, el entrenamiento ni los benchmarks del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete es EXL3/HyperFlare; la arquitectura del modelo base no se detalla en la informacion proporcionada) |
| Parametros totales | 13.297.689 (dato de safetensors del repo; no coincide con el tamano del repo de 336,6 GB, por lo que se interpreta como un dato de cabecera del archivo de indices y no como el total real del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3 bits por peso (3bpw); el repo se etiqueta como 8-bit en los tags de Hugging Face |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato HyperFlare/EXL3) |

## Arquitectura y entrenamiento

La informacion proporcionada no describe la arquitectura del modelo base DeepSeek-V4.1-Flash. El paquete es un artefacto de cuantizacion y empaquetado: parte del checkpoint EXL3 de Diffbot a 3bpw y de la edicion WARMIND-1017 v1.1 de jcartu, y se exporta con la receta TP2 de AzallazA y las recetas HyperFlare de Local Inference Lab, con el runtime cachefix de WynnD. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

La innovacion tecnica destacable del paquete es el propio formato HyperFlare/EXL3 para SM120 (GB202), que permite cargar tablas Engram en RAM del host y usar decodificacion especulativa con MTP (multi-token prediction) configurable mediante flags como `--mtp-draft-tokens 5`, `--mtp-adaptive-verification` y `--mtp-max-verification-token-budget 32`. Tambien se menciona FlashInfer/b12x y una cache de prefijos con presupuesto de 8G en host y limite de disco a 0.

## Capacidades

- Generacion de texto e inferencia multimodal image-text-to-text segun la pipeline declarada.
- Edicion "abliterated": el modelo base ha sido modificado para reducir los rechazos, segun la denominacion del checkpoint.
- Decodificacion especulativa con MTP (multi-token prediction) configurable en el runtime.
- Cache de prefijos en host RAM y en disco (limite configurable).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible salvo la pipeline image-text-to-text.

## Casos de uso

- Despliegue en dos RTX PRO 6000 Blackwell de 96 GB: el paquete esta disenado especificamente para este hardware con TP2, por lo que su caso de uso principal es la inferencia local en ese perfil de estacion de trabajo.
- Servicio de inferencia multimodal en local: al declarar pipeline image-text-to-text, puede usarse para tareas que combinen imagen y texto, aunque la model card no detalla que tareas concretas soporta.
- Entornos de investigacion sin filtros de rechazo: la edicion abliterated esta orientada a estudios que requieren respuestas sin negativas del modelo, con las advertencias eticas correspondientes.
- Pruebas de rendimiento de formatos de cuantizacion: util para evaluar EXL3 a 3bpw frente a otras cuantizaciones en hardware Blackwell.
- Despliegue con Docker y runtime HyperFlare: la model card proporciona una imagen de contenedor y flags de ejecucion, lo que facilita reproducir el entorno en produccion o laboratorio.
- Evaluacion de decodificacion especulativa MTP: los flags de MTP permiten experimentar con distintos presupuestos de verificacion y drafts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un archivo BENCHMARKS.md en el repositorio, pero su contenido no se ha incluido en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el paquete esta pensado para dos GPU RTX PRO 6000 Blackwell de 96 GB (GB202, SM120) con TP2, es decir, 192 GB de VRAM totales.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (x2). No se indica compatibilidad con A100, H100 ni RTX 4090.
- Consumer GPU: no se indica que quepa en GPU de consumo; el diseno es para GPU profesional Blackwell.
- Almacenamiento: aproximadamente 314 GiB de disco para la descarga.
- Despliegue: imagen Docker `ghcr.io/wynnd/hyperflare-ds41-exl3:20261124-5ffe4d54-cachefix`, runtime HyperFlare con FlashInfer/b12x y cachefix de WynnD. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- RAM de host: las tablas Engram se cargan en RAM del host y el presupuesto de cache de prefijos es de 8G.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La informacion publica es muy escasa: no se detallan arquitectura, contexto, idiomas ni capacidades reales del modelo base.
- El dato de parametros totales de safetensors (13.297.689) no es coherente con el tamano del repo (336,6 GB), por lo que no debe interpretarse como el numero real de parametros del modelo.
- La edicion abliterated elimina los mecanismos de rechazo del modelo, lo que puede producir contenido inapropiado o danino; requiere supervision y filtros externos en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje.
- Restricciones de licencia: MIT segun los metadatos, pero la model card enlaza a un archivo LICENSE y a NOTICE de terceros que no se han incluido; conviene revisarlos antes de uso comercial.
- El paquete esta acoplado a un hardware y runtime muy concretos (RTX PRO 6000 Blackwell, TP2, HyperFlare); no es portable a otros entornos sin reempaquetado.
- La verificacion de pesos y firmas del publisher es un paso manual documentado; en ejecuciones desatendidas se usan flags `--dangerously-*` que reducen las garantias de seguridad.
- No se dispone de informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos del ingles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2
- Modelo base (EXL3 abliterated): https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated
- Cuantizacion EXL3 de Diffbot: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-EXL3-3bpw-2x-RTX-PRO-6000
- Edicion WARMIND-1017 de jcartu: https://huggingface.co/jcartu/WARMIND-1017/tree/a6382f222da49b7109586eecbe1e53a10a4e0637
- Receta TP2 de AzallazA: https://github.com/AzallazA/RTX-PRO-6000-TP3-Inference-Recipes/tree/bc4716dd66eff58151c2eccc60e77cb7c28fa327/DeepSeek-V4.1-Flash%20Hyperflare-tp2-exl3-20261124
- Recetas HyperFlare de Local Inference Lab: https://github.com/local-inference-lab/hyperflare-recipes
- FlashInfer/b12x: https://github.com/local-inference-lab/flashinfer
- Runtime cachefix de WynnD: https://github.com/WynnD/hyperflare-inference/compare/5ffe4d54...ds41-20261124-cachefix
- Benchmarks: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/BENCHMARKS.md
- Notas de build: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/BUILD.md
- Licencia del modelo: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/sousekd/DeepSeek-V4.1-Flash-1017-EXL3-3bpw-abliterated-HyperFlare-GB202-TP2/blob/main/NOTICE
