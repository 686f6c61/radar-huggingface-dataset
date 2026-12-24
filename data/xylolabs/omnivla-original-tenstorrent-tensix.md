# Xylolabs/omnivla-original-Tenstorrent-Tensix

## Resumen

`Xylolabs/omnivla-original-Tenstorrent-Tensix` es un paquete de pesos de inferencia derivado de OmniVLA (`NHirose/omnivla-original`), una politica de navegacion robotica multimodal, preparado por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo de lenguaje general: es un conjunto de componentes de la politica de navegacion, empaquetados en un unico directorio `components-bf16/` de 15,01 GB en BF16/FP32 y safetensors.

El paquete incluye los extractores de caracteristicas visuales DINOv2 y SigLIP, las proyecciones de entrada de parches y de pose, el modulo de embedding, 32 bloques bidireccionales de prefijo de lenguaje, la normalizacion final y la cabeza de regresion de acciones. El modelo original combina un backbone visual con un backbone de lenguaje heredado de Llama 2, y la licencia resultante es una composicion de tres marcos: MIT de OmniVLA, el acuerdo comunitario de Llama 2 y Apache 2.0 para el backbone.

Es relevante porque demuestra un caso concreto de portabilidad de politicas de robotica VLA (vision-language-action) fuera de CUDA: el repositorio empieza a distribuir los pesos con un loader propio y una guia de ejecucion para `tt-metal`, lo que permite evaluar navegacion basada en instrucciones sobre hardware de Tenstorrent. El repositorio tiene 23 descargas y 0 likes desde su creacion el 14 de noviembre de 2026, por lo que se trata de un artefacto reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA multimodal: backbone visual DINOv2/SigLIP + 32 bloques de transformer de lenguaje bidireccional + cabeza de regresion de acciones |
| Parametros totales | no disponible (el repositorio se distribuye como componentes; no consta el recuento agregado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (directorio `components-bf16/`); el repo se etiqueta como `base_model_relation: quantized` respecto a NHirose/omnivla-original |
| Idiomas soportados | ingles (`en`) |
| Licencia | `omnivla-mit-llama2-apache2` (composicion: MIT de OmniVLA, acuerdo comunitario Llama 2 y Apache 2.0; el loader usa Apache 2.0 segun `CODE_LICENSE`) |
| Formato de pesos | safetensors, con script de carga `load_components.py` basado en PyTorch |
| Tamano del repositorio | 15,01 GB (`components-bf16/`) |
| Pipeline | robotics (navegacion) |
| Hardware objetivo | Tenstorrent Tensix NPU: Wormhole y Blackhole |

## Arquitectura y entrenamiento

La politica OmniVLA original es un modelo vision-language-action para navegacion robotica: recibe imagenes (procesadas con DINOv2 con registros y SigLIP ViT-SO400M patch14) y una instruccion o prefijo de lenguaje en ingles, y produce acciones mediante una cabeza de regresion. El paquete de Xylolabs desglosa esa arquitectura en componentes nombrados: extraccion de caracteristicas penultimas de DINOv2/SigLIP, entradas de parches, proyeccion multimodal y de pose, embedding, 32 bloques de lenguaje bidireccionales, normalizacion final y la cabeza de regresion de acciones.

Un detalle tecnico importante es que los bloques de lenguaje usan atencion bidireccional de prefijo, no causal, y que la integracion debe preservar el recorte original de tokens de accion (`action-token crop`). El model card advierte explicitamente que el archivo necesita la arquitectura original, el tokenizer, el procesador de imagenes y el mapeo de nombres de componentes. No se publican en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO; tampoco se describe ninguna innovacion de decodificacion especulativa.

## Capacidades

- Navegacion robotica guiada por instrucciones en ingles: prediccion de acciones a partir de observaciones visuales y un prefijo de lenguaje.
- Extraccion de caracteristicas visuales con DINOv2 (variante con registers, large) y SigLIP (ViT-SO400M, patch14, 224 px).
- Procesamiento de proyeccion de pose e integracion multimodal imagen-lenguaje-pose.
- Razonamiento de prefijo bidireccional en 32 bloques de lenguaje heredados de Llama 2.
- Regresion de acciones como salida final (no es un modelo de chat ni de generacion libre de texto).
- Ejecucion pensada para NPU Tenstorrent Tensix mediante `tt-metal`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, thinking mode, audio ni vision generativa en la informacion disponible.

## Casos de uso

- Navegacion de robots moviles en interiores: el modelo consume imagenes de camara y una instruccion en ingles ("ve a la cocina") y emite acciones de control; el paquete esta preparado para desplegarse en NPUs Tenstorrent Wormhole o Blackhole.
- Investigacion en VLAs con hardware no CUDA: permite reproducir una politica VLA publica sobre `tt-metal` y comparar su rendimiento frente a la ejecucion en GPU.
- Desarrollo de controladores de bajo consumo: al ejecutarse sobre NPUs Tensix, encaja en plataformas roboticas con restricciones termicas y de consumo donde no se quiere depender de CUDA.
- Benchmarking de portabilidad: el repositorio sirve como prueba de concepto de un pipeline de conversion de pesos safetensors bajo PyTorch a componentes por capas.
- Prototipado de navegacion basada en instrucciones en laboratorio: con 23 descargas y 0 likes es un artefacto joven, adecuado para entornos de investigacion mas que para produccion.
- Integracion como componente dentro de un pipeline mayor: el loader permite recorrer los tensores por componente (`llm_00`, etc.), lo que facilita reutilizar submodulos como el extractor DINOv2/SigLIP en otras tareas.
- Validacion de licencias en cadenas de suministro: el repositorio incluye `LICENSE` con el mapeo de ambitos y `NOTICE` con la atribucion obligatoria de Llama 2, util como ejemplo de cumplimiento en modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole, segun la model card.
- Tamano en disco: 15,01 GB para `components-bf16/` en BF16/FP32; no se publica cuantizacion int8 ni int4.
- VRAM estimada para GPU convencional: no disponible (el paquete no esta orientado a CUDA ni se publican cifras).
- GPU recomendadas: no disponibles; no se mencionan A100, H100 ni RTX 4090 en la documentacion proporcionada.
- Encaje en GPU de consumo: no disponible; dado el tamano de 15 GB en BF16, seria necesario un ajuste propio de cuantizacion, no soportado de forma nativa por el repositorio.
- Opciones de despliegue: `tt-metal` (tenstorrent/tt-metal) con la guia de Model Zoo en `modelzoo.xylolabs.com`; el archivo se descarga con `hf download` y se carga en PyTorch con safetensors mediante `load_components.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano/estructura | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/omnivla-original-Tenstorrent-Tensix | Politica VLA de navegacion, empaquetado por componentes | 32 bloques de lenguaje + DINOv2/SigLIP, 15,01 GB en BF16/FP32 | Tenstorrent Tensix (Wormhole, Blackhole) | omnivla-mit-llama2-apache2 | Hugging Face, 23 descargas |
| NHirose/omnivla-original | Politica VLA original | Misma arquitectura, no empaquetada por componentes | no disponible (modelo base de referencia) | MIT + Llama 2 + Apache 2.0 | Hugging Face y GitHub del proyecto |
| meta-llama/Llama-2-7b-hf | Modelo de lenguaje heredado | Transformer causal, 7B | GPU convencional | Llama 2 Community License | Hugging Face |
| facebook/dinov2-with-registers-large | Backbone visual | ViT con registers, large | GPU convencional | Apache 2.0 / licencia propia | Hugging Face |

No se dispone de una comparativa numerica de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia es una composicion de tres marcos (`omnivla-mit-llama2-apache2`) con atribucion obligatoria de Llama 2 en `NOTICE`; cualquier uso comercial debe revisar los ambitos mapeados en `LICENSE` y el acceptable-use policy de Llama 2.
- El paquete no es autocontenido: requiere la arquitectura original, el tokenizer, el procesador de imagenes y el mapeo de nombres de componentes de OmniVLA; usar solo los pesos no es suficiente.
- La integracion debe preservar la atencion bidireccional de prefijo y el recorte de tokens de accion; no hacerlo invalida la politica.
- No se publican benchmarks, latencias ni throughput, lo que impide estimar su rendimiento en produccion.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a esa empresa.
- El repo es muy reciente y de baja adopcion (23 descargas, 0 likes), por lo que el soporte de la comunidad y la validacion externa son escasos.
- Hardware objetivo limitado a NPUs Tensix; no hay soporte documentado para GPUs convencionales ni para runtimes de inferencia estandar.
- No se documentan sesgos conocidos ni comportamiento de alucinacion en la informacion disponible, pero al ser un modelo de accion basado en vision y lenguaje heredado de Llama 2, hereda los sesgos del backbone y del corpus visual de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/omnivla-original-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/NHirose/omnivla-original
- Proyecto OmniVLA: https://github.com/NHirose/OmniVLA
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/omnivla-original-tenstorrent-tensix/
- Runtime Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- DINOv2: https://huggingface.co/facebook/dinov2-with-registers-large
- SigLIP: https://huggingface.co/timm/vit_so400m_patch14_siglip_224.webli
