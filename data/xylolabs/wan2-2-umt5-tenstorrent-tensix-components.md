# Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components

## Resumen

Wan2.2 UMT5 para Tenstorrent Tensix es un paquete de pesos del codificador de texto UMT5 extraido del modelo Wan-AI/Wan2.2-TI2V-5B-Diffusers, preparado por Xylolabs para su ejecucion en NPUs Tensix de Tenstorrent (Wormhole y Blackhole). El repositorio no contiene un modelo autonomo de generacion de texto, sino los componentes del text encoder (pesos en bfloat16 y float32) empaquetados como safetensors, con un cargador propio escrito en PyTorch.

La relevancia de esta publicacion es de infraestructura: permite ejecutar la fase de codificacion de prompts del pipeline text-to-video Wan 2.2 en aceleradores Tensix en lugar de GPUs, un paso necesario para portar el flujo completo a hardware alternativo. El paquete incluye los pesos del encoder en 11,36 GB y un script de carga que expone fragmentos por bloques (por ejemplo, las primeras 4.096 filas de la matriz de embeddings), pero no incluye la arquitectura ni el tokenizador, que el adaptador debe aportar.

Dado su caracter de componente, su uso previsto es dentro de un pipeline de inferencia multimodal ya integrado con tt-metal o con el Model Zoo de Xylolabs, no como un modelo de chat o generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto UMT5 (transformer encoder) extraido de Wan-AI/Wan2.2-TI2V-5B-Diffusers |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 y float32 (etiqueta base_model_relation: quantized) |
| Idiomas soportados | multilingue (segun metadatos del UMT5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `text-encoder-bf16/`, 11,36 GB) |

## Arquitectura y entrenamiento

El componente corresponde al codificador UMT5 del pipeline Wan2.2 (variante text/image-to-video de 5.000 millones de parametros) original de Wan-AI. UMT5 es un transformer encoder multilingue desarrollado por Google, publicado originalmente como `google/umt5-xxl`. En el pipeline Wan, este codificador transforma los prompts textuales en representaciones que condicionan el modelo de difusion de video.

Xylolabs no entrena ni ajusta el modelo: reorganiza los pesos para Tenstorrent Tensix (Wormhole y Blackhole) y proporciona un cargador en PyTorch (`load_components.py`) que itera sobre los tensores de los safetensors. El README advierte que un adaptador debe concatenar los bloques de embeddings en orden de filas, respetar la convencion de matrices NK con transposicion del operando derecho, y aportar la arquitectura y el tokenizador, que no se incluyen en el repositorio. No hay informacion en la ficha sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), puesto que se heredan del original Wan y del UMT5, no verificables aqui.

## Capacidades

- Codificacion de prompts textuales multilingues para el pipeline text-to-video Wan2.2-TI2V-5B.
- Generacion de embeddings de texto en bfloat16 y float32 (no genera texto de forma autoregresiva).
- Compatibilidad con la convencion de matrices NK y fragmentos de embedding por bloques (por ejemplo, filas `embedding.000000`).
- Integracion con el Model Zoo de Xylolabs y con tenstorrent/tt-metal para ejecucion en NPUs Tensix.
- No incluye tokenizador, arquitectura ni cabezal de decodificacion: debe combinarse con el resto del pipeline Wan.
- No tiene capacidades de tool calling, agentes, razonamiento multi-paso ni vision; esas tareas residen en otros componentes del sistema.

## Casos de uso

- Portar el pipeline Wan2.2-TI2V-5B a NPUs Tenstorrent: el paquete aporta los pesos del text encoder para ejecutar la fase de prompt encoding en Wormhole o Blackhole junto con la parte de difusion portada.
- Inferencia text-to-video en entornos sin GPU: sustituye el encoder en BF16/FP32 en servidores con NPU Tensix para la generacion de clips a partir de descripciones textuales.
- Reproduccion de referencia del pipeline Wan: sirve para validar en PyTorch que las salidas de embeddings en NPU coinciden con las de la ejecucion original en GPU.
- Investigacion en cuantizacion sobre NPUs: como modelo base para estudiar efectos de BF16 frente a FP32 y de futuros esquemas de cuantizacion en Tensix.
- Evaluacion comparativa de hardware: permite medir latencia del codificador de prompts en Wormhole/Blackhole frente a A100 o H100 en el flujo de Wan2.2.
- Integracion con tt-metal: desarrollo de kernels y adaptadores que consuman directamente los bloques de safetensors y expongan el encoder al resto del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 11,4 GB en disco; la carpeta `text-encoder-bf16/` ocupa 11,36 GB.
- Inferencia prevista en NPUs Tenstorrent Tensix: Wormhole y Blackhole (sin datos de latencia ni throughput en la ficha).
- No se indica soporte ni requisitos para GPU consumer (RTX 4090, etc.); el README solo hace mencion a PyTorch y safetensors para cargar los pesos.
- Herramientas: `hf download` para descargar la carpeta, PyTorch y safetensors; integracion adicional con el Model Zoo de Xylolabs y tenstorrent/tt-metal.
- Memoria necesaria: no disponible, aunque los 11,36 GB de pesos en BF16/FP32 dan una cota inferior para la VRAM/DRAM requerida.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components | Text encoder UMT5 empaquetado para Tensix | 11,36 GB (BF16/FP32) | Apache 2.0 | Hugging Face, 24 descargas |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | Pipeline completo text/image-to-video | Modelo base original | Apache 2.0 | Hugging Face, difundido |
| google/umt5-xxl | Encoder UMT5 original (multilingue) | XXL | Apache 2.0 | Hugging Face |
| tenstorrent/tt-metal | Runtime/kernels para NPUs Tensix | no disponible | acuerdo Tenstorrent | GitHub |

Los tres ultimos son referencias de origen o infraestructura; este repositorio es una reorganizacion de pesos para NPU. No hay comparativa publicada de rendimiento en la ficha.

## Limitaciones y advertencias

- No es un modelo autonomo: faltan arquitectura y tokenizador, por lo que requiere el pipeline Wan o un adaptador compatible.
- La licencia Apache 2.0 se hereda del bundle Wan y del UMT5; el fabricante incluye `UPSTREAM_LICENSE_NOTE.txt` y `NOTICE`, pero el cumplimiento de los terminos del upstream Wan debe verificarse antes de uso comercial.
- El proyecto es independiente y no esta afiliado a Tenstorrent; las marcas Tenstorrent, Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos ni riesgo de alucinacion del encoder; al ser multilingue, la calidad puede variar por idioma.
- El adaptador tiene que aplicar correctamente la convencion NK con transposicion del operando derecho; un error produce embeddings incorrectos sin aviso.
- Sin datos de rendimiento ni benchmarks publicados; no hay garantias de paridad numerica con la ejecucion GPU sin una comparativa oficial.

## Enlaces

- [Hugging Face: Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components](https://huggingface.co/Xylolabs/Wan2.2-UMT5-Tenstorrent-Tensix-Components)
- [Wan-AI/Wan2.2-TI2V-5B-Diffusers](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers)
- [google/umt5-xxl](https://huggingface.co/google/umt5-xxl)
- [Model Zoo de Xylolabs (guia de ejecucion)](https://modelzoo.xylolabs.com/m/wan2.2-ti2v-5b-tenstorrent-tensix/)
- [tenstorrent/tt-metal](https://github.com/tenstorrent/tt-metal)
- [Repositorio de cargador Xylolabs/tensix-bfp-gptq (referencia de assets)](https://github.com/XylolabsInc/tensix-bfp-gptq)
