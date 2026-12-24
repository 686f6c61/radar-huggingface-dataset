# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix

## Resumen
FLUX.2-klein-4B-Tenstorrent-Tensix es un paquete de pesos parciales del modelo de difusion FLUX.2-klein-4B de Black Forest Labs, preparado por Xylolabs para ejecutarse en aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole). No es un modelo independiente ni un checkpoint completo: contiene unicamente pesos seleccionados del denoiser en precision bfloat16 (BF16), empaquetados en safetensors dentro de la carpeta `denoiser-bf16/`, con una carga estimada de 7,41 GB sobre un repositorio de 7,4 GB.

El modelo resuelve un problema de despliegue: adaptar un modelo de difusion de generacion y edicion de imagenes de 4.000 millones de parametros a hardware Tensix, que no sigue el paradigma CUDA/GPU convencional. Su relevancia actual es acotada: el repositorio tiene 29 descargas, 0 likes y fue creado el 14 de noviembre de 2026, con ultima actualizacion el 23 de diciembre de 2026. La integracion exige respetar los layouts de tensor registrados en `component.json` y aportar el resto de componentes de arquitectura y pipeline, por lo que no es un artefacto plug-and-play sino una pieza de un flujo de despliegue especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser de FLUX.2-klein-4B); pesos parciales del denoiser |
| Parametros totales | 4B (modelo base FLUX.2-klein-4B); el repo contiene solo pesos seleccionados del denoiser |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BP16 (bfloat16) en los pesos incluidos; no se documentan otros formatos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), en `denoiser-bf16/` |

## Arquitectura y entrenamiento
Se trata de una adaptacion del denoiser del modelo de difusion FLUX.2-klein-4B (Black Forest Labs), un modelo de 4B parametros orientado a image-to-image. Xylolabs ha publicado unicamente pesos seleccionados del denoiser en BF16, junto con un cargador (`load_components.py`) y metadatos de layout (`component.json`) que describen la disposicion de cada tensor. No se documenta en la informacion disponible ningun reentrenamiento, destilacion ni proceso de cuantizacion adicional mas alla del empaquetado en BF16 para Tensix.

El uso previsto es la ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tenstorrent/tt-metal` y la guia de Model Zoo de Xylolabs. La integracion requiere preservar los layouts de tensor registrados y suministrar por separado el resto de componentes de arquitectura y pipeline del modelo base; no se ofrece informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, al ser un artefacto derivado de un modelo ya entrenado por terceros.

## Capacidades
- Generacion y edicion de imagenes en modo image-to-image, heredadas del pipeline del modelo base FLUX.2-klein-4B.
- Carga de pesos seleccionados del denoiser en BF16 mediante PyTorch y safetensors, con iteracion por componentes (`iter_component`) sobre nombres como `ctx_emb`.
- Despliegue en NPUs Tensix (Wormhole, Blackhole) a traves de `tenstorrent/tt-metal`.
- No se documentan capacidades de texto, razonamiento, codigo, matematicas, tool calling, agentes ni audio en la informacion disponible.
- Soporte multilingue limitado al ingles (`en`) segun los metadatos.
- No hay modo thinking ni etiquetas think documentadas.

## Casos de uso
- Edicion de imagenes en entornos Tenstorrent: el paquete permite cargar el denoiser de FLUX.2-klein-4B en Wormhole o Blackhole y ejecutar pipelines image-to-image sobre hardware NPU, evitando GPUs CUDA.
- Investigacion de portabilidad de modelos de difusion: util para estudiar como se mapean pesos BF16 de un denoiser de 4B a la arquitectura Tensix y validar layouts de tensor en `component.json`.
- Prototipado de pipelines en Model Zoo: siguiendo la guia de Xylolabs, se puede montar un flujo completo de edicion de imagenes sustituyendo el denoiser por estos pesos seleccionados.
- Desarrollo de cargadores personalizados: el script `load_components.py` sirve como referencia para integrar los pesos en aplicaciones PyTorch que necesiten inspeccionar o transformar tensores concretos (`ctx_emb`, etc.).
- Evaluacion de requisitos de memoria en NPU: los 7,41 GB de pesos BF16 permiten estimar el presupuesto de memoria del denoiser en implementaciones sobre Blackhole o Wormhole.
- Base para trabajos de cuantizacion posterior: al disponer de pesos BF16 de referencia, se puede partir de ellos para generar versiones de menor precision orientadas a despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria: los pesos BF16 ocupan 7,41 GB en disco; la memoria necesaria en NPU depende de los componentes adicionales del pipeline, no documentados.
- Hardware objetivo: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole, segun la model card.
- GPU consumer: no procede; el paquete esta preparado para NPU Tensix, no para GPUs CUDA.
- Despliegue: PyTorch y safetensors con `load_components.py`, mas `tenstorrent/tt-metal` y la guia de Model Zoo de Xylolabs. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix (este) | 4B (pesos parciales del denoiser) | no disponible | NPU Tensix (Wormhole, Blackhole) | apache-2.0 | Hugging Face, 29 descargas |
| black-forest-labs/FLUX.2-klein-4B | 4B | no disponible | GPU convencionales | apache-2.0 (segun el repo derivado) | Modelo base completo en Hugging Face |
| Otras adaptaciones de FLUX.2-klein-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene un modelo completo: solo pesos seleccionados del denoiser. Sin el resto de componentes de arquitectura y pipeline no se puede ejecutar una generacion de imagenes.
- La integracion exige respetar los layouts de tensor de `component.json`; ignorarlos produce resultados incorrectos o fallos de carga.
- Idioma limitado al ingles segun los metadatos; no se garantiza el comportamiento con prompts en otros idiomas.
- Licencia Apache 2.0 declarada, heredada del release fijado de Black Forest Labs; el archivo `NOTICE` detalla origen, cambios y alcance del archivo. El cargador de Xylolabs tiene su propia `CODE_LICENSE` Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No hay benchmarks publicados, por lo que no se puede evaluar la fidelidad de la salida frente al modelo base.
- Repositorio con muy poca traccion (29 descargas, 0 likes) y actualizado por ultima vez el 23 de diciembre de 2026; el soporte y mantenimiento no estan garantizados.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/flux.2-klein-4b-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio del cargador (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
