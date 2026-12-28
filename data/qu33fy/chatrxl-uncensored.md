# qu33fy/ChatrXL-Uncensored

## Resumen

ChatrXL Uncensored es un modelo de generacion de imagenes texto-a-imagen de la familia SDXL/Pony, publicado por el usuario qu33fy en Hugging Face bajo la licencia chatrlabs-model-license-1.0. Se distribuye como dos checkpoints completos en FP16 (6,94 GB cada uno): una version de calidad orientada a 20 pasos de muestreo y una version acelerada DMD2 orientada a 8 pasos. Ambos incluyen el VAE y los dos codificadores de texto, por lo que funcionan como modelos independientes de un solo archivo sin necesidad de descargar el modelo base.

El modelo se presenta explicitamente como "uncensored": la publicacion no incorpora filtro de prompts ni verificador de seguridad de salida, lo que lo orienta a creadores que quieren control total sobre la generacion local. Es relevante ahora porque combina la linea de modelos Pony (prefijo de puntuacion `score_9, score_8_up, score_7_up`) con tecnicas de aceleracion por destilacion (DMD2 y LCM) y con flujos de trabajo listos para ComfyUI y Diffusers.

La ficha se basa unicamente en la model card disponible; la informacion sobre entrenamiento, datos y benchmarks no esta publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente tipo SDXL (familia SDXL/Pony), UNet con VAE y dos text encoders |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); resoluciones recomendadas 768x1152, 832x1216 y 1024x1024 |
| Tipos de cuantizacion | FP16 en los archivos publicados; no se indican otras cuantizaciones oficiales |
| Idiomas soportados | no disponible (los prompts se muestran en ingles) |
| Licencia | chatrlabs-model-license-1.0 (license: other) |
| Formato de pesos | safetensors (checkpoints de 6,94 GB cada uno) y embeddings en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre el entrenamiento en la model card: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o un ajuste equivalente (en modelos de difusion seria mas habitual el ajuste fino con pares de preferencia, pero el autor no lo documenta).

Lo que si se explicita es la base tecnica: el modelo pertenece a la familia SDXL/Pony y se publica en dos variantes. La version de calidad corresponde a la linea v3.3 y se recomienda con 20 pasos, CFG 5,0 y el sampler `euler_a` (en ComfyUI, `euler_ancestral`). La version rapida se basa en la linea v3.2 DMD2 y emplea 8 pasos con CFG 1,1 y el sampler `LCM`. El autor aclara que la version DMD2 no es una destilacion de la version de calidad v3.3, por lo que pueden aparecer pequenas diferencias de composicion entre ambas. Ademas, el modelo requiere un prefijo de puntuacion estilo Pony y dos embeddings propios (positivo y negativo) que se distribuyen en el repositorio. Se recomienda tambien un IP-Adapter opcional con escala 0,1.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de hasta 1024x1024, y de tipo retrato en 768x1152 o 832x1216.
- Control de calidad mediante el prefijo Pony (`score_9, score_8_up, score_7_up`) y embeddings especificos para positivos y negativos anatomicos.
- Generacion en modo rapido con 8 pasos (DMD2/LCM) y en modo calidad con 20 pasos.
- Flujos de trabajo probados en ComfyUI 0.43.0 con nodos nativos, incluyendo versiones en formato API.
- Compatibilidad con Diffusers mediante `StableDiffusionXLPipeline`, `EulerAncestralDiscreteScheduler` y `LCMScheduler`.
- Integracion opcional de IP-Adapter para condicionamiento por imagen de referencia.
- Prompting sin filtros ni verificador de seguridad de salida por parte del publicador.
- No se documentan capacidades de razonamiento, codigo, matematicas, audio, vision (mas alla del IP-Adapter) ni tool calling, al tratarse de un modelo texto-a-imagen.

## Casos de uso

- Iteracion rapida de conceptos visuales: con la version DMD2 a 8 pasos y CFG 1,1 se pueden generar varias propuestas por minuto para explorar direcciones creativas antes de refinarlas con la version de calidad a 20 pasos.
- Produccion local con ComfyUI: los workflows incluidos y probados con ComfyUI 0.43.0 permiten montar pipelines de generacion reproducibles usando solo nodos nativos, con el checkpoint, los dos embeddings y el sampler configurados.
- Retratos y fotografia generada: las resoluciones 768x1152 y 832x1216 junto con el embedding negativo anatomico estan pensados para este tipo de salida; el autor indica que valores de CFG mas bajos (alrededor de 4) producen resultados mas suaves y fotograficos.
- Estilizado guiado por referencia: con un IP-Adapter a escala 0,1 y los prompts de la familia Pony se puede mantener una identidad o estilo visual consistente en series de imagenes.
- Prototipado de contenido creativo sin restricciones de prompting: al no incluir filtro de prompts ni verificador de salida, encaja en entornos de investigacion o creacion controlada donde el operador asume la responsabilidad editorial.
- Integracion programatica en aplicaciones Python: via Diffusers con `StableDiffusionXLPipeline` y `LCMScheduler` se puede servir generacion en un backend propio, eligiendo entre calidad y latencia segun la variante cargada.
- Evaluacion de tecnicas de aceleracion: disponer de dos checkpoints equivalentes en enfoque (20 pasos frente a 8 pasos DMD2) facilita comparar coste y calidad percibida en un mismo flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge datos de configuracion de muestreo (pasos, CFG, sampler) y tamanos de archivo.

## Requisitos de hardware

- VRAM estimada: no se publica una cifra oficial. Con checkpoints FP16 de 6,94 GB que incluyen VAE y dos text encoders, el peso en memoria supera ligeramente los 7 GB; en la practica el consumo real dependerá de la resolucion de salida y del backend, y las comparaciones con SDXL en rama FP16 suelen situarse en torno a 10-12 GB de VRAM.
- La model card no recomienda GPU concretas; no hay datos para A100, H100 ni RTX 4090 en el material disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible. Dado el tamano de checkpoint, las tarjetas de mas de 8 GB de VRAM son el minimo razonable, pero el autor no lo especifica.
- Opciones de despliegue documentadas: ComfyUI 0.43.0 (workflows incluidos, tanto en formato interfaz como API) y Diffusers (`StableDiffusionXLPipeline` con `EulerAncestralDiscreteScheduler` o `LCMScheduler`, instalando torch, diffusers, transformers, accelerate, safetensors y pillow). No se mencionan vLLM, TGI, llama.cpp ni Ollama, que no aplican o no estan documentados para este tipo de modelo.
- Latencia y throughput: no disponibles; solo se conocen los pasos de muestreo recomendados (20 en calidad, 8 en DMD2).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas por el autor con otros modelos de la familia SDXL/Pony (por ejemplo, otros checkpoints Pony o SDXL). La comparativa interna posible es entre los dos builds del propio modelo:

| Caracteristica | Build de calidad (v3.3) | Build DMD2 (v3.2 DMD2) |
|---|---|---|
| Pasos recomendados | 20 | 8 |
| CFG | 5,0 | 1,1 |
| Sampler | `euler_a` / `euler_ancestral` | `LCM` |
| Tamano | 6,94 GB | 6,94 GB |
| Linea base | v3.3 | v3.2 DMD2 |
| Relacion | Referencia de calidad | Aceleracion; no es destilacion del build de calidad |

## Limitaciones y advertencias

- Ausencia deliberada de filtro de prompts y de verificador de seguridad de salida: cualquier contenido generado es responsabilidad del operador, y el modelo no incorpora salvaguardas del publicador.
- La etiqueta `not-for-all-audiences` y la naturaleza "uncensored" implican que puede producir contenido sensible; conviene restringir su uso en entornos de produccion abiertos.
- Licencia `chatrlabs-model-license-1.0` (en el campo de Hugging Face aparece como `other`): no se han detallado en la informacion disponible las condiciones para uso comercial, redistribucion ni atribucion; es obligatorio revisar el archivo LICENSE antes de usarlo en produccion.
- No hay datos publicados sobre sesgos, composicion del dataset de entrenamiento ni evaluaciones de calidad objetivas; existe riesgo de sesgo y de alucinacion visual sin cuantificar.
- El uso del modelo depende de un prefijo de puntuacion concreto (`score_9, score_8_up, score_7_up`) y de dos embeddings propios; omitirlos puede degradar la calidad, y la configuracion recomendada esta atada a esas piezas.
- El modelo solo procesa prompts en ingles en todos los ejemplos publicados; el soporte multilingue no esta documentado.
- Diferencias de composicion entre el build de calidad y el DMD2: no son intercambiables sin reajustar prompts y expectativas.
- Requisitos de hardware no documentados: hay que validar localmente VRAM y latencia antes de comprometerse a un despliegue.
- El repositorio aparece con 0 descargas y 1 like en el momento de la consulta; el modelo se publico y actualizo el 2026-12-27, por lo que hay poco historial de uso comunitario y de incidencias conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/qu33fy/ChatrXL-Uncensored
- Playground del autor: https://thechatr.ai/playground
- Checkpoint de calidad: https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-fp16.safetensors
- Checkpoint DMD2: https://huggingface.co/chatrlabs/ChatrXL-Uncensored/resolve/main/chatrxl-uncensored-dmd2-fp16.safetensors
- Repositorio GitHub con codigo y workflows: https://github.com/chatrlabs/ChatrXL-Uncensored
- Licencia: LICENSE dentro del repositorio de Hugging Face (chatrlabs-model-license-1.0)
