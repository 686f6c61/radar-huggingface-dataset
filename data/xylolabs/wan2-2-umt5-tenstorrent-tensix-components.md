# Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components

## Resumen

Este repositorio no contiene un modelo generativo completo, sino un conjunto de componentes de pesos del codificador de texto UMT5 extraidos de Wan-AI/Wan2.2-TI2V-5B-Diffusers y preparados por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). La relevancia practica reside en que permite portar la etapa de codificacion de prompts de un pipeline text-to-video (Wan 2.2 TI2V 5B) a hardware NPU de Tenstorrent, algo que normalmente exige adaptar formatos y convenciones de matriz.

El paquete incluye unicamente los pesos del text encoder en la carpeta `text-encoder-bf16/` (11,36 GB en BF16/FP32), junto con un cargador auxiliar (`load_components.py`) que permite recorrer los tensores por componentes. No se incluye el modelo difusor de video, ni el tokenizador, ni la arquitectura, que el integrador debe aportar.

Es un artefacto de nicho, orientado a ingenieros que trabajan con el stack `tt-metal` de Tenstorrent y necesitan pesos UMT5 en convencion compatible con Tensix. La licencia Apache 2.0 de los pesos originales de Wan y de UMT5 se mantiene, con notas de cambios en `NOTICE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto UMT5 (familia T5 encoder-only), pesos extraidos de Wan2.2-TI2V-5B-Diffusers; no se documenta la arquitectura Tensix de ejecucion |
| Parametros totales | no disponible (el repo pesa 11,4 GB en BF16/FP32; el recuento exacto de parametros no se indica) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16 y FP32; no se documenta cuantizacion GPTQ/BFP aunque el repo upstream se llame `tensix-bfp-gptq`) |
| Idiomas soportados | multilingue (etiqueta `multilingual`; sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 y FP32), mas `load_components.py` en PyTorch |

## Arquitectura y entrenamiento

El componente corresponde al codificador de texto UMT5 (Unified Multilingual T5) empleado por Wan 2.2 TI2V 5B para convertir prompts textuales en embeddings que alimentan al difusor de video. UMT5 es un transformer encoder de la familia T5 con tokenizador SentencePiece multilingue; en este repositorio solo se distribuyen sus pesos, no la definicion del modelo ni el tokenizador, que el usuario debe obtener por separado.

Los pesos estan organizados como componentes descargables por nombre (por ejemplo `embedding.000000`) para permitir streaming parcial: la model card muestra como cargar solo las primeras 4.096 filas de la matriz de embeddings. El adaptador debe concatenar los fragmentos en orden de filas, respetar la convencion de matrices NK con transposicion del operando derecho y aportar arquitectura y tokenizador. No se documentan detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; se remite a las publicaciones originales de Wan y de Google UMT5.

## Capacidades

- Codificacion de prompts textuales multilingues a embeddings para pipelines text-to-video basados en Wan 2.2 TI2V 5B.
- Carga parcial por componentes y streaming de tensores, pensada para entornos con memoria limitada o para integracion en runtimes de Tenstorrent.
- Compatibilidad con el stack `tt-metal` y las familias de NPU Wormhole y Blackhole de Tenstorrent.
- No es un modelo de generacion de texto: no se documentan capacidades de razonamiento, codigo, matematicas, tool calling, agentes ni thinking mode.
- No se documentan capacidades de vision, audio ni generacion de video propiamente dicha (el difusor no esta en este repo).

## Casos de uso

- Portar Wan 2.2 TI2V 5B a Tenstorrent: usar estos pesos como etapa de codificacion de texto en una implementacion del pipeline sobre Wormhole o Blackhole, sustituyendo la ejecucion en GPU.
- Streaming de embeddings en memoria limitada: cargar solo un subconjunto de filas (por ejemplo 4.096) con `iter_component` para validar el pipeline antes de desplegar los 11,36 GB completos.
- Validacion de convenciones NK: comprobar que el adaptador transpone correctamente el operando derecho comparando salidas con la implementacion de referencia en PyTorch/GPU.
- Benchmark de rendimiento de UMT5 en NPU: medir latencia y throughput del encoder en Tensix frente a A100/H100 para decidir el hardware de inferencia de un servicio text-to-video.
- Integracion en un servidor de generacion de video: combinarlo con el difusor Wan 2.2 TI2V 5B y un tokenizador UMT5 para atender peticiones de prompt a video en produccion.
- Investigacion sobre cuantizacion en NPU: partir de los pesos BF16/FP32 como baseline para experimentos de cuantizacion (GPTQ/BFP, segun el nombre del repo upstream) y medir el impacto en la calidad de los videos generados.
- Reproducibilidad de pipelines: fijar una version concreta de los pesos del text encoder para comparar resultados de generacion entre versiones de Wan 2.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput para este componente.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 11,4 GB en disco (BF16 y FP32); el requisito exacto de memoria en inferencia no esta documentado.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole con el stack `tt-metal`.
- GPUs consumer: no se documenta soporte ni requisitos en GPU; los pesos son safetensors PyTorch y podrian cargarse en GPU, pero no es el proposito del repositorio.
- Opciones de despliegue: descarga con `hf download`, carga en PyTorch con `safetensors` y el script `load_components.py`, ejecucion en Tenstorrent via `tt-metal` (ver guia en `modelzoo.xylolabs.com`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components | no disponible (11,4 GB en BF16/FP32) | no disponible | Apache 2.0 | Hugging Face, 60 descargas | Solo pesos del text encoder para Tensix |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face | Bundle completo original (text encoder + difusor) |
| google/umt5-xxl | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face | UMT5 original de Google en formato T5 |

## Limitaciones y advertencias

- No se puede usar como modelo autonomo: requiere arquitectura UMT5, tokenizador y el difusor Wan 2.2 TI2V 5B para producir video.
- El enlace de quickstart de la model card apunta a `Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix`, un nombre distinto del ID de este repositorio (`Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components`); conviene verificar el repo correcto antes de descargar via `hf download`.
- Los 11,4 GB incluyen pesos duplicados en BF16 y FP32; el espacio real necesario depende de los archivos que se descarguen.
- La convencion NK y la transposicion del operando derecho son responsabilidad del adaptador; un error en este punto produce embeddings incorrectos y video de baja calidad sin errores evidentes.
- Riesgo de alucinacion y sesgos: no evaluables directamente en este componente; dependen del codificador UMT5 y del pipeline original de Wan.
- No se documentan idiomas concretos ni cobertura multilingue verificada mas alla de la etiqueta `multilingual`.
- Licencia Apache 2.0 para pesos y cargador, pero existen notas (`UPSTREAM_LICENSE_NOTE.txt`, `NOTICE`) que conviene revisar antes de uso comercial.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por Tenstorrent Inc.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- UMT5 original de Google: https://huggingface.co/google/umt5-xxl
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/wan2.2-ti2v-5b-tenstorrent-tensix/
- Repositorio `tt-metal` de Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio con scripts de carga: https://github.com/XylolabsInc/tensix-bfp-gptq
