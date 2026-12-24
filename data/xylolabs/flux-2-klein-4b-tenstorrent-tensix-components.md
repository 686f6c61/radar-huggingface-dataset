# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components

## Resumen

Este repositorio contiene un subconjunto de pesos del denoiser del modelo de difusion FLUX.2 klein 4B de Black Forest Labs, preparados por Xylolabs para su ejecucion en NPUs Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo autocontenido ni un checkpoint ejecutable de extremo a extremo: es un paquete de "componentes" en BF16 que debe integrarse con el resto de la arquitectura y del pipeline (codificador de texto, VAE, scheduler y demas piezas) para poder generar imagenes.

El modelo base FLUX.2 klein 4B es un modelo de difusion de 4.000 millones de parametros orientado a tareas de imagen a imagen, con pesos publicados en safetensors y bfloat16. La aportacion de Xylolabs es un trabajo de cuantizacion y reempaquetado (`base_model_relation: quantized`) cuyo objetivo es habilitar la inferencia de este denoiser sobre hardware de Tenstorrent, un ecosistema de aceleradores alternativo a GPU convencionales.

Es relevante ahora porque permite evaluar la viabilidad de modelos de difusion de gama 4B en NPUs Tensix, un nicho con soporte de software todavia limitado, y porque el repositorio se publica bajo Apache 2.0 con un loader propio tambien Apache 2.0, lo que facilita su inspeccion e integracion por parte de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser FLUX.2 klein); detalles internos de atencion no disponibles en la informacion |
| Parametros totales | 4 B (segun el nombre del modelo base FLUX.2 klein 4B); el repositorio solo incluye un subconjunto seleccionado de pesos del denoiser |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (los pesos se distribuyen en bfloat16; el repo se etiqueta como relacion `quantized` respecto al base) |
| Idiomas soportados | en (segun la model card; el modelo base es de difusion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `denoiser-bf16/`, 7,41 GB); incluye `component.json` con los layouts de tensor y un `load_components.py` |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2 klein 4B, un modelo de difusion de Black Forest Labs orientado a pipelines de imagen a imagen. El repositorio de Xylolabs no reentrena el modelo: extrae y reempaqueta un subconjunto de pesos del denoiser en BF16, con los tensores dispuestos segun los layouts registrados en `component.json`, para que puedan cargarse en NPUs Tenstorrent Tensix (Wormhole y Blackhole). El loader `load_components.py` expone una funcion `iter_component(folder, nombre_componente)` que devuelve nombre, forma y dtype de cada tensor, por ejemplo para el componente `ctx_emb`.

La model card advierte de que cualquier integracion debe preservar los layouts de tensor documentados y aportar el resto de componentes de la arquitectura y del pipeline. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste preferencial; tampoco se describen innovaciones tecnicas concretas del denoiser. El trabajo de Xylolabs se enmarca en el proyecto `tensix-bfp-gptq`, lo que sugiere un enfoque de cuantizacion post-entrenamiento orientado a Tensix, aunque el detalle del algoritmo no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de imagenes a partir de imagen (pipeline `image-to-image`) mediante el denoiser de FLUX.2 klein 4B.
- Componente de embedding de contexto (`ctx_emb`) accesible a traves del loader incluido.
- Carga de tensores BF16 en safetensors con layouts explicitos.
- Orientado a despliegue en NPUs Tenstorrent Tensix: Wormhole y Blackhole.
- Soporte de PyTorch como entorno de ejecucion (etiqueta `pytorch` y uso de `safetensors`).
- No se documentan capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso, vision de entrada arbitraria ni multilingue; el idioma declarado es unicamente en.

## Casos de uso

- Evaluacion de modelos de difusion en NPUs Tenstorrent: permite medir el rendimiento y compatibilidad del denoiser de FLUX.2 klein 4B sobre Wormhole y Blackhole sin tener que partir de los pesos completos del modelo base.
- Integracion en pipelines de imagen a imagen: el denoiser reempaquetado se puede incrustar en un pipeline existente que aporte codificador de texto, VAE y scheduler, preservando los layouts de `component.json`.
- Prototipado con el loader incluido: la funcion `iter_component` permite inspeccionar tensores por nombre, forma y dtype, util para validar conversiones antes de pasar a produccion.
- Investigacion sobre cuantizacion post-entrenamiento en Tensix: el repo forma parte del proyecto `tensix-bfp-gptq`, y sus pesos permiten reproducir y comparar esquemas de cuantizacion frente al checkpoint original en BF16.
- Pruebas de regresion de calidad de imagen: al comparar salidas del denoiser cuantizado contra las del modelo base `black-forest-labs/FLUX.2-klein-4B`, se puede cuantificar la perdida de fidelidad introducida por el reempaquetado.
- Guia de referencia para integradores de `tenstorrent/tt-metal`: el repositorio y la guia del Model Zoo de Xylolabs sirven como ejemplo practico de como estructurar componentes de difusion para el stack de Tenstorrent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 7,4 GB y la carpeta `denoiser-bf16/` 7,41 GB en BF16; el resto de componentes del pipeline anadiran memoria adicional.
- GPU recomendadas: no se indican GPU en la informacion; el destino declarado son NPUs Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU de consumo: no disponible; el paquete esta orientado a Tensix, no a CUDA.
- Opciones de despliegue: carga con PyTorch y safetensors mediante `load_components.py`; el repositorio enlaza la guia del Model Zoo de Xylolabs y `tenstorrent/tt-metal`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son stacks de LLM, no aplicables aqui).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components (este repo) | 4 B (subconjunto del denoiser) | no disponible | Componentes BF16 de FLUX.2 klein para Tensix | Apache 2.0 | Hugging Face, 29 descargas |
| black-forest-labs/FLUX.2-klein-4B | 4 B | no disponible | Modelo base de difusion imagen a imagen | Apache 2.0 (segun la release fijada) | Hugging Face |
| Otras variantes cuantizadas de FLUX.2 klein | no disponible | no disponible | Cuantizacion para otros aceleradores | no disponible | no disponible |

No hay en la informacion proporcionada datos de rendimiento comparativo entre estas variantes, por lo que la comparativa se limita a alcance, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo completo: solo incluye pesos seleccionados del denoiser en `denoiser-bf16/`. Requiere aportar el resto de la arquitectura y del pipeline para funcionar.
- La integracion debe respetar los layouts de tensor de `component.json`; ignorarlos puede producir cargas incorrectas silenciosas.
- El cuantizado/reempaquetado puede degradar la calidad de imagen frente al modelo base original; no se publican metricas que cuantifiquen esa perdida.
- El idioma declarado es solo ingles (`en`), lo que afecta a las indicaciones de texto que consuma el pipeline.
- No hay benchmarks, latencias ni throughput publicados; cualquier afirmacion de rendimiento en Tensix debe medirse en el entorno concreto.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc., y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Los datos de descargas (29) y likes (0) son muy bajos, por lo que el soporte comunitario y la madurez de la integracion son limitados.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero deben conservarse los avisos de `LICENSE` y `NOTICE` y se recomienda citar la release original de Black Forest Labs.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Guia de ejecucion del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/flux.2-klein-4b-tenstorrent-tensix/
- Proyecto Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio `tensix-bfp-gptq` de Xylolabs (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
