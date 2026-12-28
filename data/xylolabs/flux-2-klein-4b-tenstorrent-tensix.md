# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix

## Resumen

FLUX.2-klein-4B-Tenstorrent-Tensix es un paquete de pesos del modelo de difusion de imagenes FLUX.2 klein 4B, publicado por Xylolabs y preparado especificamente para los NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). Se trata de una extraccion parcial del denoiser original de Black Forest Labs (black-forest-labs/FLUX.2-klein-4B) en formato bfloat16, orientada a su carga en hardware de aceleracion Tensix mediante el stack tt-metal.

El repositorio no contiene un modelo autocontenido: incluye unicamente "selected denoiser weights" bajo el directorio `denoiser-bf16/` (7,41 GB), junto con un script `load_components.py` y metadatos `component.json` que describen los layouts de los tensores. El desarrollador debe aportar el resto de componentes de la arquitectura y del pipeline (encoder de texto, VAE, scheduler, etc.) a partir del modelo base original.

Su relevancia radica en habilitar la inferencia de un modelo de difusion de 4B parametros en silicio no GPU (NPU Tensix), un nicho hasta ahora dominado por CUDA. La licencia Apache 2.0 declarada por la release fijada de Black Forest Labs facilita el uso comercial, aunque el alcance real del artefacto queda limitado a los pesos del denoiser.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Denoiser de difusion (modelo base FLUX.2 klein 4B); artefacto parcial con pesos seleccionados |
| Parametros totales | Nominalmente 4B en el modelo base; no disponible en este repositorio (solo subconjunto del denoiser) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (bfloat16) en `denoiser-bf16/`; el tag `quantized` indica relacion con el modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con `component.json` describiendo layouts |

## Arquitectura y entrenamiento

El modelo procede de la familia FLUX.2 klein, un modelo de difusion de imagenes (pipeline `image-to-image`) con aproximadamente 4B parametros en su version completa. Este repositorio concreto no incluye el modelo completo, sino un subconjunto de pesos del denoiser extraidos del release original de Black Forest Labs, conservados en bfloat16 y reorganizados en componentes descritos por `component.json`. El loader `load_components.py` expone la funcion `iter_component(folder, "ctx_emb")`, que permite iterar tensores por nombre, forma y dtype; la integracion en un pipeline funcional exige respetar los layouts registrados y suministrar el resto de componentes de la arquitectura.

No se proporcionan detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del modelo base en la informacion disponible. El autor indica que la preparacion se realizo para NPU Tensix (Wormhole, Blackhole) y que el loader de Xylolabs (repositorio `tensix-bfp-gptq`) esta bajo Apache 2.0.

## Capacidades

- Generacion y transformacion de imagenes mediante pipeline image-to-image, dentro del ecosistema FLUX.2 klein.
- Denoising de difusion: el subconjunto de pesos corresponde al denoiser del modelo base.
- Carga en hardware Tenstorrent Tensix (Wormhole, Blackhole) a traves de tt-metal y del Model Zoo de Xylolabs.
- Compatibilidad con el formato safetensors y carga en PyTorch mediante el script de componentes incluido.
- Soporte linguistico declarado: ingles.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio (es un modelo de difusion de imagenes, no un LLM).

## Casos de uso

- Inferencia en NPU Tensix no GPU: despliegue de FLUX.2 klein 4B sobre Wormhole o Blackhole para generar o editar imagenes en entornos sin CUDA, usando tt-metal y el Model Zoo de Xylolabs.
- Investigacion sobre difusion en hardware emergente: evaluar el rendimiento de un denoiser de 4B parametros en silicio Tensix frente a GPU, gracias a los pesos ya preparados en bfloat16 y con layouts documentados.
- Edicion de imagenes image-to-image en pipelines internos: integrar el denoiser en flujos de retoque o variaciones a partir de una imagen de entrada, siempre que el equipo aporte los componentes restantes del pipeline.
- Prototipado de aplicaciones de generacion visual en ingles: casos como ilustracion, mockups o assets de diseno que requieran un denoiser de difusion estandar con licencia Apache 2.0.
- Reproducibilidad y auditoria de releases: el repositorio incluye `NOTICE` con la fuente, los cambios y el alcance del archivo, util para trazabilidad en entornos de investigacion.
- Evaluacion comparativa de cuantizacion/formato: comparar bfloat16 frente a otras preparaciones (el tag `quantized` y el proyecto `tensix-bfp-gptq` sugieren lineas de trabajo en cuantizacion) en la misma arquitectura base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamanosa del repositorio: 7,4 GB; el directorio `denoiser-bf16/` ocupa 7,41 GB en BF16.
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante tt-metal.
- VRAM en GPU: no aplica como requisito oficial; para inferencia del modelo base completo en GPU se necesitaria el resto de componentes, no disponibles en este repositorio.
- Cabe en GPU consumer: no consta; el artefacto esta orientado a NPU Tensix.
- Opciones de despliegue: tt-metal y el Model Zoo de Xylolabs (modelzoo.xylolabs.com); carga de tensores con PyTorch y safetensors mediante `load_components.py`.
- Latencia y throughput: no disponibles.
- Descarga: `hf download Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix --include "denoiser-bf16/*" --local-dir ...`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix (este) | Subconjunto del denoiser de 4B | No disponible | safetensors BF16 | Apache 2.0 | Hugging Face, 56 descargas | Solo pesos seleccionados del denoiser; para NPU Tensix |
| black-forest-labs/FLUX.2-klein-4B | 4B (nominal) | No disponible | No disponible | Apache 2.0 (segun la release fijada) | Hugging Face | Modelo base completo; referencia citada por el autor |
| Otras preparaciones de FLUX.2 klein para hardware no CUDA | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Artefacto incompleto: solo contiene pesos seleccionados del denoiser; no es un modelo ejecutable por si mismo y requiere aportar el resto de componentes de la arquitectura y del pipeline.
- Integracion manual: es obligatorio preservar los tensor layouts de `component.json`, lo que aumenta la probabilidad de errores si se modifica la disposicion de los pesos.
- Solo ingles declarado como idioma soportado.
- Sin benchmarks publicados, no es posible estimar calidad de generacion ni comparar con el modelo base en condiciones equivalentes.
- Riesgo de alucinacion visual inherente a los modelos de difusion (artefactos, incoherencias) no evaluado en este repositorio.
- Licencia Apache 2.0 declarada por la release fijada de Black Forest Labs; el autor incluye `NOTICE` con el alcance del archivo, pero la responsabilidad de cumplimiento recae en el usuario.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Descargas y adopcion muy bajas (56 descargas, 0 likes) en el momento de la consulta, lo que reduce la evidencia comunitaria de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/flux.2-klein-4b-tenstorrent-tensix/
- tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio del loader Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
