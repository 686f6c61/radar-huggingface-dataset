# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components

## Resumen

FLUX.2-klein-4B-Tenstorrent-Tensix-Components es un paquete de pesos parciales del modelo de difusion FLUX.2-klein-4B de Black Forest Labs, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo ni un checkpoint completo: contiene unicamente un subconjunto del denoiser en bfloat16 (7,41 GB) empaquetado como "model-components" con un loader en PyTorch y safetensors, mas las instrucciones para integrarlo en un pipeline de image-to-image ya existente.

Resuelve un problema de portabilidad: permite llevar un modelo de difusion de 4 mil millones de parametros a NPUs de Tenstorrent en lugar de GPUs NVIDIA/AMD, manteniendo los layouts de tensor documentados en `component.json`. Es relevante para desarrolladores que trabajan con hardware alternativo a CUDA y necesitan piezas de modelo listas para integrar en tt-metal.

La informacion disponible es la de la model card y los metadatos de Hugging Face; el autor no publica cifras de benchmarks, contexto (no aplica a un modelo de difusion) ni detalles de entrenamiento propios, porque el modelo base proviene de Black Forest Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser de FLUX.2-klein); arquitectura interna concreta no disponible en la informacion proporcionada |
| Parametros totales | 4B declarados en el nombre y en el modelo base; recuento exacto del paquete de pesos parciales no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen); no disponible |
| Tipos de cuantizacion | bfloat16 (unico formato suministrado); no se documentan otras cuantizaciones |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | Apache 2.0 (heredada del release fijado de Black Forest Labs) |
| Formato de pesos | safetensors (carpeta `denoiser-bf16/`, 7,41 GB) |

## Arquitectura y entrenamiento

El paquete contiene "selected denoiser weights" del modelo FLUX.2-klein-4B, es decir, una seleccion de pesos del denoiser en bfloat16 preparada para las NPUs Tensix de Tenstorrent (Wormhole y Blackhole). Los tensores se acompanan de un `component.json` que registra los layouts esperados y de un script `load_components.py` que expone la funcion `iter_component(folder, name)` para recorrer los componentes (por ejemplo `ctx_emb`) e inspeccionar nombre, forma y dtype. La integracion exige preservar esos layouts y aportar el resto de componentes de arquitectura y de pipeline que no vienen en el repositorio.

Al tratarse de una redistribucion de pesos y no de un reentrenamiento, no hay datos propios sobre tokens, composicion del dataset ni fases de RLHF/DPO. Las modificaciones respecto al modelo original se limitan al empaquetado, la conversion a BF16 y el adaptado de layouts para Tensix; todo ello se documenta en el archivo `NOTICE`. El loader de Xylolabs se distribuye bajo Apache 2.0 (`CODE_LICENSE`).

## Capacidades

- Generacion de imagenes en modo image-to-image (pipeline declarado: `image-to-image`) a partir de prompts en ingles.
- Paquete de componentes para integrar el denoiser de FLUX.2 klein 4B en un pipeline de difusion alojado en hardware Tenstorrent Tensix.
- Carga con PyTorch y safetensors, con introspeccion de tensores por nombre, forma y dtype.
- Ejecucion prevista sobre Wormhole y Blackhole via tt-metal.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio: es un componente de denoiser.
- Capacidades multilingues no disponibles (solo `en` declarado).

## Casos de uso

- Despliegue de image-to-image en NPUs Tenstorrent: permite ejecutar la fase de denoising de FLUX.2 klein 4B sobre Wormhole o Blackhole en lugar de GPU CUDA, usando los pesos BF16 ya adaptados.
- Integracion en pipelines con tt-metal: el script `load_components.py` y `component.json` permiten cargar el denoiser en un runtime propio y conectar el resto de componentes (VAE, text encoder) que el equipo ya tenga.
- Prototipado en centros de investigacion con hardware no NVIDIA: sirve para evaluar modelos de difusion de 4B en aceleradores Tensix sin necesidad de portar los pesos manualmente.
- Edicion de imagenes por lotes en entornos de bajo consumo energetico: el paquete esta pensado para NPUs, lo que resulta adecuado en despliegues en el borde o en servidores con tarjetas Tenstorrent.
- Automatizacion de flujos de trabajo creativos con agentes: la model card incluye un prompt listo para que un agente de codigo descargue los pesos y ejecute el "Slowstart for humans", facilitando la puesta en marcha.
- Reproducibilidad de pipelines de difusion: al fijar layouts y version de pesos con licencia y `NOTICE` claros, permite archivar y reproducir una configuracion concreta del denoiser.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 7,4 GB y la carpeta `denoiser-bf16/` 7,41 GB; se necesita espacio para esos ficheros y para el resto de componentes del pipeline.
- VRAM: no disponible; el paquete esta orientado a NPUs Tenstorrent, no a GPUs, por lo que no se documenta un requisito de VRAM en la model card.
- GPU recomendadas: no aplica segun la documentacion; el destino declarado son los aceleradores Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no documentada ni garantizada al estar el paquete parcialmente adaptado a Tensix.
- Opciones de despliegue: PyTorch + safetensors con el loader `load_components.py` y el runtime tt-metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix-Components | 4B (paquete parcial del denoiser) | no aplica | no disponible | Apache 2.0 | Hugging Face (Xylolabs) |
| black-forest-labs/FLUX.2-klein-4B | 4B | no aplica | no disponible en la informacion | Apache 2.0 | Hugging Face (modelo base) |
| Otros paquetes comunitarios para NPU (safetensors BF16) | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa se limita al modelo base del propio autor; no hay datos de rendimiento ni modelos alternativos equivalentes documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete incompleto: no incluye el modelo completo. Faltan el resto de componentes de arquitectura y de pipeline (VAE, text encoder, scheduler), que el usuario debe aportar.
- La integracion exige respetar exactamente los layouts de `component.json`; un cambio de forma o de dtype puede invalidar la carga.
- Unicamente bfloat16: no se ofrecen versiones cuantizadas (int8, fp8, GGUF) y no se documenta cuantizacion adicional.
- Solo ingles (`en`) en los prompts; el modelo base puede comportarse peor con otros idiomas.
- Riesgo de alucinacion visual y sesgos heredados del modelo de difusion de Black Forest Labs; no se documentan evaluaciones propias.
- Licencia Apache 2.0 con `NOTICE` sobre el codigo fuente original; conviene conservar ambos archivos al redistribuir.
- No hay vinculo oficial: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas registradas de dicha compania.
- Sin benchmarks publicados ni datos de latencia; la idoneidad para produccion no esta cuantificada.
- Reputacion limitada del repositorio: 56 descargas y 0 likes en la fecha de los metadatos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/flux.2-klein-4b-tenstorrent-tensix/
- Runtime Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio del loader: https://github.com/XylolabsInc/tensix-bfp-gptq
