# Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components

## Resumen

Wan2.2 UMT5 para Tenstorrent Tensix es un paquete de pesos del codificador de texto UMT5 extraido del bundle Wan-AI/Wan2.2-TI2V-5B-Diffusers y reempaquetado por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo generativo completo: incluye unicamente los pesos del text encoder en precision BF16/FP32, mientras que el DiT, el VAE y el pipeline de video completo se omiten deliberadamente. El repositorio ocupa 11,4 GB y esta pensado para integrarse en flujos de inferencia text-to-video sobre hardware no-GPU.

La relevancia de esta publicacion es de infraestructura: permite desplegar la etapa de codificacion textual del pipeline Wan 2.2 sobre aceleradores Tensix, lo que habilita pipelines de generacion de video sin depender exclusivamente de GPUs NVIDIA. El modelo base Wan2.2-TI2V-5B es un sistema text-to-video de aproximadamente 5.000 millones de parametros desarrollado por Wan-AI (Alibaba), y este paquete aisla su componente de texto para facilitar el streaming por capas y la carga parcial de pesos.

La licencia es Apache 2.0 tanto por el bundle Wan como por la release original de Google UMT5, y el cargador de Xylolabs se distribuye bajo la misma licencia. El modelo no incluye arquitectura ejecutable ni tokenizer: el adaptador debe aportarlos, junto con la convencion de matrices NK con transposicion del operando derecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UMT5 (text encoder del pipeline Wan2.2); pesos empaquetados por componentes |
| Parametros totales | no disponible (el repo contiene solo los pesos del text encoder, 11,36 GB en BF16/FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona streaming de las primeras 4.096 filas de embedding) |
| Tipos de cuantizacion | BF16 y FP32 (no se publican pesos cuantizados) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP32), cargador PyTorch en `load_components.py` |

## Arquitectura y entrenamiento

El paquete contiene exclusivamente los pesos del codificador de texto UMT5, un transformer encoder multilingue desarrollado originalmente por Google (release google/umt5-xxl) y reutilizado por Wan-AI dentro de su pipeline text-to-video Wan2.2-TI2V-5B. No se publican detalles de entrenamiento propios: los pesos se heredan del bundle Wan y de la release UMT5, y no hay informacion sobre numero de tokens, composicion del dataset ni etapas de RLHF/DPO en la model card.

La innovacion tecnica del repositorio esta en el empaquetado: los tensores se organizan por componentes y se pueden transmitir por streaming mediante `iter_component`, lo que permite cargar solo fragmentos concretos (por ejemplo, las primeras 4.096 filas de la matriz de embedding) sin materializar los 11,36 GB completos. El adaptador debe concatenar los chunks de embedding en orden de filas, respetar la convencion de matrices NK con transposicion del operando derecho y aportar la arquitectura y el tokenizer, que no se incluyen.

## Capacidades

- Codificacion de texto multilingue como etapa previa a la generacion de video en el pipeline Wan2.2.
- Extraccion de embeddings de texto por streaming, con carga parcial de filas de embedding.
- Ejecucion sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante adaptador propio.
- Compatibilidad con PyTorch y safetensors como formato de pesos.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision: es un componente de codificacion, no un modelo generativo autonomo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No incluye tokenizer ni arquitectura ejecutable; el adaptador debe aportarlos.

## Casos de uso

- Despliegue de pipelines text-to-video sobre hardware Tenstorrent: el paquete permite ejecutar la etapa de codificacion textual del pipeline Wan2.2 en NPUs Wormhole o Blackhole, evitando depender de GPUs NVIDIA para esta fase.
- Inferencia con memoria limitada: el streaming por componentes permite cargar solo las filas de embedding necesarias (por ejemplo, las primeras 4.096) en lugar de los 11,36 GB completos, util en dispositivos con memoria restringida.
- Investigacion en aceleradores no-GPU: sirve como banco de pruebas para validar la convencion de matrices NK y la transposicion del operando derecho en adaptadores Tensix.
- Integracion en pipelines de generacion de video existentes: al conservar los pesos originales del bundle Wan, se puede sustituir el text encoder en despliegues Wan2.2 sin reentrenar el resto del sistema.
- Experimentacion multilingue en generacion de video: al ser un encoder multilingue, permite probar prompts en varios idiomas dentro de un pipeline text-to-video.
- Prototipado de cargadores por capas: el cargador `load_components.py` y la API `iter_component` sirven de referencia para implementar cargas parciales en otros componentes del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 11,36 GB para cargar el paquete completo en BF16/FP32; el streaming de las primeras 4.096 filas de embedding reduce sustancialmente la huella, aunque la cifra exacta no se publica.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole, Blackhole).
- GPU consumer: no es el objetivo del paquete; no se documenta compatibilidad con GPUs consumer.
- Despliegue: cargador PyTorch propio (`load_components.py`) con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components | no disponible (solo text encoder, 11,36 GB) | no disponible | Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | ~5.000 millones (pipeline completo) | no disponible | GPU (difusion) | Apache 2.0 | Hugging Face |
| google/umt5-xxl | no disponible en la informacion | no disponible | GPU/CPU | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: faltan el DiT, el VAE, la arquitectura, el tokenizer y el pipeline de video completo.
- El adaptador debe implementar la concatenacion de chunks de embedding en orden de filas y la convencion NK con transposicion del operando derecho; un error en esta logica produce embeddings incorrectos.
- Solo se documenta streaming de las primeras 4.096 filas de embedding; no se especifica el comportamiento para el resto.
- No hay informacion sobre sesgos, alucinacion o calidad de codificacion en la model card.
- La licencia Apache 2.0 se hereda del bundle Wan y de la release UMT5; conviene revisar `UPSTREAM_LICENSE_NOTE.txt` y `NOTICE` para obligaciones de atribucion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.
- El paquete fue renombrado el 2026-11-27 y los archivos se movieron a `text-encoder-bf16/`; las rutas antiguas pueden no funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Release UMT5 de Google: https://huggingface.co/google/umt5-xxl
- Repositorio del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
