# Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components

## Resumen

FLUX.2-klein-4B-Tenstorrent-Tensix-Components es un paquete de pesos parciales del modelo de difusion FLUX.2 klein 4B de Black Forest Labs, reempaquetado por Xylolabs para su ejecucion sobre NPUs Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo autonomo: el repositorio contiene unicamente un subconjunto de los pesos del denoiser en bfloat16, mientras que los operandos de condicionamiento y modulacion, el text encoder y el VAE han sido omitidos deliberadamente.

El modelo base FLUX.2 klein 4B es un modelo de difusion texto-a-imagen e imagen-a-imagen de aproximadamente 4.000 millones de parametros, orientado a generacion de imagenes de alta calidad. Este reempaquetado resuelve el problema de llevar ese modelo al hardware de inferencia de Tenstorrent, que no utiliza las pilas CUDA habituales y requiere disposiciones de tensor especificas documentadas en el fichero `component.json`.

Es relevante para desarrolladores que trabajen con aceleradores Tensix y necesiten integrar FLUX.2 klein en pipelines propios, aunque exige trabajo adicional: hay que aportar los componentes restantes de la arquitectura y respetar los layouts de tensor registrados. La licencia es Apache 2.0, heredada del release original de Black Forest Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser tipo transformer); pesos parciales del denoiser de FLUX.2 klein 4B |
| Parametros totales | no disponible (el modelo base se denomina 4B; el repo contiene solo pesos seleccionados del denoiser) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (bfloat16) unicamente en este repositorio |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), cargador PyTorch (`load_components.py`) |
| Tamano del repositorio | 7,4 GB |
| Hardware objetivo | NPUs Tenstorrent Tensix (Wormhole, Blackhole) |
| Pipeline | image-to-image |
| Modelo base | black-forest-labs/FLUX.2-klein-4B |

## Arquitectura y entrenamiento

El modelo base FLUX.2 klein 4B es un modelo de difusion para generacion y edicion de imagenes. Este repositorio no incluye informacion sobre el entrenamiento del modelo base ni sobre el numero de tokens, la composicion del dataset o el uso de RLHF/DPO; la model card solo describe el reempaquetado de pesos. El contenido concreto es un subconjunto de los pesos del denoiser en BF16, organizado en la carpeta `denoiser-bf16/`, acompanado de un fichero `component.json` que registra los layouts de tensor y de un cargador en Python (`load_components.py`) que permite iterar sobre los componentes mediante `iter_component(folder, nombre)`.

La innovacion tecnica de este release es el reempaquetado para NPUs Tensix: los pesos se han dispuesto para encajar en el modelo de ejecucion de Tenstorrent, que difiere del de las GPUs convencionales. La integracion exige preservar los layouts registrados en `component.json` y aportar por cuenta propia los operandos de condicionamiento y modulacion, el text encoder y el VAE, que no estan incluidos. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de imagenes a partir de texto (heredada del modelo base FLUX.2 klein 4B), aunque este repositorio no incluye los componentes de texto necesarios para ejecutarla de forma autonoma.
- Edicion imagen-a-imagen (pipeline declarado: image-to-image).
- Acondicionamiento y modulacion: los operandos correspondientes no estan incluidos y deben aportarse externamente.
- Codificacion de texto y decodificacion VAE: no incluidas; se requieren componentes externos.
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia de FLUX.2 klein 4B sobre NPUs Tenstorrent: el paquete permite cargar los pesos del denoiser en Wormhole o Blackhole y ejecutar el bucle de difusion en hardware Tensix, evitando la dependencia de GPUs NVIDIA.
- Investigacion en aceleracion de modelos de difusion: util para medir rendimiento y precision del denoiser en BF16 sobre Tensix frente a implementaciones en GPU.
- Integracion en pipelines propios de generacion de imagenes: el cargador `iter_component` facilita recorrer los tensores y ensamblarlos en una arquitectura propia que aporte text encoder y VAE.
- Desarrollo de herramientas de conversion de pesos: sirve como referencia de layouts de tensor para quien construya conversores entre safetensors y formatos nativos de Tensix.
- Edicion de imagenes en entornos de borde con aceleradores Tensix: adecuado para despliegues donde el consumo energetico o la disponibilidad de GPU son limitantes.
- Validacion de pipelines imagen-a-imagen: permite comparar la salida del denoiser reempaquetado con la del modelo original de Black Forest Labs para verificar la fidelidad de la conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el destino son NPUs Tensix, no GPUs. El repositorio ocupa 7,4 GB en BF16.
- GPU recomendadas: no disponible; el paquete esta pensado para Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no documentada. Los pesos en BF16 podrian cargarse en GPUs con suficiente memoria, pero faltan componentes para ejecutar el pipeline completo.
- Opciones de despliegue: carga mediante PyTorch y safetensors con el script `load_components.py` incluido; requiere aportar el resto de la arquitectura y del pipeline.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Tenstorrent-Tensix-Components (este) | pesos parciales del denoiser de un modelo 4B | no disponible | NPUs Tenstorrent Tensix | Apache 2.0 | Hugging Face, 0 descargas |
| black-forest-labs/FLUX.2-klein-4B | aproximadamente 4B | no disponible | GPU convencional | Apache 2.0 | Hugging Face (modelo base completo) |
| Otros modelos de difusion de ~4B | no disponible | no disponible | GPU convencional | variable | no disponible |

La comparativa se limita al modelo base, ya que en la informacion proporcionada no se detallan alternativas equivalentes para NPUs Tensix.

## Limitaciones y advertencias

- El repositorio no es un modelo ejecutable de forma autonoma: faltan el text encoder, el VAE y los operandos de condicionamiento y modulacion.
- Solo se incluyen pesos seleccionados del denoiser en BF16; no hay versiones cuantizadas en el repositorio.
- La integracion exige respetar los layouts de tensor de `component.json`; un ensamblado incorrecto produce resultados invalidos.
- El modelo base esta orientado a ingles; no se documenta soporte multilingue.
- Riesgo de sesgos y alucinacion visual heredado del modelo base, no evaluado en esta informacion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` para conocer el alcance de los cambios y del archivo reempaquetado.
- El repositorio tiene 0 descargas y 0 likes, y fue renombrado el 2026-11-27; su madurez y soporte comunitario son limitados.
- No se documentan requisitos de version de PyTorch, drivers de Tenstorrent ni procedimientos de validacion de calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix-Components
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Cargador de componentes: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix/blob/main/denoiser-bf16/load_components.py
- Licencia: https://huggingface.co/Xylolabs/FLUX.2-klein-4B-Tenstorrent-Tensix/blob/main/LICENSE
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
