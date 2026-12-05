# Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix

## Resumen

Z-Image-Turbo-Tenstorrent-Tensix es una redistribucion parcial de pesos del modelo de difusion texto-a-imagen Z-Image-Turbo, desarrollado originalmente por Tongyi-MAI (equipo de Alibaba), preparada por Xylolabs para su ejecucion en aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). No se trata de un modelo completo, sino de un paquete de componentes: incluye unicamente los pesos del denoiser en bfloat16, mientras que el text encoder y el VAE no estan incluidos y deben obtenerse por separado.

El modelo base Z-Image-Turbo es un Diffusion Transformer de flujo unico (single-stream DiT) descrito en el informe tecnico arXiv:2511.22699, orientado a generacion de imagenes eficiente. Esta redistribucion concreta no anade capacidades nuevas: su proposito es facilitar el despliegue del denoiser sobre hardware Tenstorrent, un nicho de aceleracion alternativa a GPU que interesa a quienes buscan inferencia de difusion fuera del ecosistema CUDA.

La relevancia es acotada pero clara: es un artefacto de integracion para hardware especifico, con licencia Apache 2.0 y pesos en safetensors BF16. No es un modelo listo para usar de extremo a extremo sin el resto de componentes del pipeline original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer de flujo unico (single-stream DiT) del modelo base Z-Image-Turbo; este repo contiene solo el denoiser |
| Parametros totales | no disponible (el repo pesa 12,31 GB en BF16 solo para el denoiser) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (unico formato publicado en este repo) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con `component.json` que describe layouts de concatenacion, transposicion y reshape |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo emplea una arquitectura de Diffusion Transformer con flujo unico, segun el informe tecnico citado (arXiv:2511.22699). Este repositorio no incluye entrenamiento propio: es una conversion y empaquetado de pesos del denoiser original. Concretamente, `denoiser-bf16/` contiene 452 operadores procedentes de treinta capas principales, dos refinadores de contexto, dos refinadores de ruido, proyecciones de entrada de caption e imagen, proyecciones de timestep y una ruta de proyeccion final seleccionada.

Los pesos se distribuyen en BF16 y se acompanan de un cargador en Python (`load_components.py`) que reconstruye cada tensor publico a partir de sus fragmentos. El fichero `component.json` documenta para cada tensor fuente su concatenacion, transposicion o reshape, y la model card advierte que cualquier integracion debe preservar esos layouts. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), heredada del modelo base Z-Image-Turbo.
- Soporte de prompts en ingles y chino.
- Ejecucion del denoiser sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante el cargador proporcionado.
- Carga por componentes con layouts reproducibles (`component.json`), pensada para integracion en pipelines propios.
- No incluye text encoder ni VAE: estas capacidades del pipeline completo dependen de los componentes originales.
- Soporte de tool calling, agentes, vision o audio: no disponible (no es un modelo de lenguaje).
- Modo thinking: no aplica.

## Casos de uso

- Despliegue de difusion en hardware Tenstorrent: el paquete permite cargar el denoiser en NPU Wormhole o Blackhole sin pasar por CUDA, util para laboratorios que evaluan aceleradores alternativos.
- Investigacion en aceleracion no-NVIDIA: sirve como base para medir latencia y throughput del denoiser en Tensix frente a GPU.
- Integracion en pipelines propios de generacion de imagenes: combinando estos pesos con el text encoder y el VAE del release original de Tongyi-MAI se reconstruye el pipeline completo.
- Prototipado de herramientas de sintesis de imagen en entornos con restricciones de proveedor de hardware.
- Benchmarking de conversiones BF16: permite comparar la fidelidad numerica de los pesos empaquetados frente a los originales.
- Docencia y experimentacion: el cargador por componentes facilita inspeccionar tensores individuales del denoiser con fines formativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: el repo ocupa 12,31 GB en BF16 solo para el denoiser; el pipeline completo requiere ademas text encoder y VAE, no incluidos.
- Hardware objetivo: NPU Tenstorrent Tensix, familias Wormhole y Blackhole.
- GPU consumer: no es el objetivo del paquete; no se documenta soporte en RTX 4090 u otras GPU consumer.
- Despliegue: carga via PyTorch y safetensors con `load_components.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Tenstorrent-Tensix (este) | Denoiser DiT para NPU Tensix | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Tongyi-MAI/Z-Image-Turbo | Modelo completo text-to-image | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros text-to-image de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo completo: faltan text encoder y VAE, por lo que no genera imagenes por si solo.
- Solo se publican pesos BF16; no hay variantes cuantizadas en este repo.
- La integracion exige respetar los layouts de `component.json`; un reshape o transposicion incorrectos rompen la inferencia.
- Idiomas limitados a ingles y chino.
- Riesgo de sesgos y alucinacion visual heredado del modelo base, no evaluado en esta redistribucion.
- Uso comercial permitido por Apache 2.0, pero conviene revisar `NOTICE` y la licencia del release original para atribuciones.
- Sin benchmarks ni metricas de rendimiento publicadas para esta conversion.
- Hardware muy especifico (Tenstorrent); la comunidad y el soporte son reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Informe tecnico: https://arxiv.org/abs/2511.22699
- Repositorio del cargador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix/blob/main/LICENSE
- Cargador de componentes: https://huggingface.co/Xylolabs/Z-Image-Turbo-Tenstorrent-Tensix/blob/main/denoiser-bf16/load_components.py
