# qompass/Wan2.2-Animate-2-14B-Distilled-Diffusers

## Resumen

Wan2.2-Animate-2-14B-Distilled-Diffusers es un modelo de difusion para generacion de video (text-to-video-synthesis) publicado originalmente por Wan-AI y distribuido en este repositorio como espejo ("estate mirror") por el usuario qompass. Se trata de la variante "Distilled" del modelo Wan2.2-Animate-2-14B, es decir, una version destilada del modelo base de animacion de Wan 2.2, empaquetada en formato nativo de la libreria diffusers (pipeline `WanAnimate2Pipeline`).

El repositorio contiene el arbol completo en formato diffusers: transformer en 4 shards safetensors, text_encoder en 3 shards, image_encoder, VAE, tokenizer, image_processor, scheduler y ficheros de configuracion, sumando 31 ficheros y 45,9 GB en disco. El recuento real de parametros en safetensors es de 16.394.878.784 (aproximadamente 16,4 mil millones), aunque el nombre comercial del modelo hace referencia a "14B".

La relevancia de este repositorio es principalmente de disponibilidad y trazabilidad: es un espejo byte a byte del commit `59e4141466bcb1bf9733eca1bc78be6891c9fbdf` del repositorio upstream de Wan-AI, verificado por hash (sha256 para los 11 ficheros LFS y git blob id para los 20 ficheros pequenos) y publicado bajo licencia Apache-2.0. La model card original de Wan-AI no incluye descripcion tecnica detallada, por lo que la mayor parte de las especificaciones de esta ficha no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (pipeline diffusers `WanAnimate2Pipeline`); detalles internos del transformer no disponibles |
| Parametros totales | 16.394.878.784 (dato real de safetensors) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio distribuye pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato diffusers; 4 shards de transformer, 3 de text_encoder) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un modelo de difusion orientado a sintesis de video, empaquetado con la libreria diffusers y ejecutable mediante el pipeline `WanAnimate2Pipeline`. El arbol incluye los componentes habituales de un pipeline de difusion condicionado por texto e imagen: un transformer (4 shards), un text_encoder (3 shards), un image_encoder, un VAE, tokenizer, image_processor y scheduler.

No se dispone de informacion sobre el numero de tokens o horas de video empleados en el entrenamiento, la composicion del dataset, el proceso de destilacion aplicado (numero de pasos del profesor, metodo de destilacion, si se uso RLHF/DPO o tecnicas de reduccion de pasos de muestreo), ni innovaciones tecnicas especificas del transformer. La model card upstream de Wan-AI no aporta descripcion tecnica; unicamente declara la licencia, la libreria y la tarea. La unica informacion adicional del espejo es la verificacion de integridad byte a byte respecto al commit upstream.

## Capacidades

- Generacion de video a partir de texto (tarea declarada: `text-to-video-synthesis`).
- Animacion condicionada: por el nombre del modelo ("Animate") y la presencia de un `image_encoder` en el arbol, se infiere soporte de condicionamiento por imagen, aunque la model card no lo detalla explicitamente.
- Variante destilada: disenada para requerir menos pasos de muestreo que el modelo base, si bien no se especifica el numero de pasos en la informacion disponible.
- Integracion con diffusers: ejecutable mediante `WanAnimate2Pipeline`.
- Soporte de tool calling / function calling: no aplica (modelo generativo de video, no un LLM).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible mas alla del condicionamiento por imagen inferido.

## Casos de uso

- Generacion de clips de video a partir de descripciones textuales: el modelo puede producir secuencias de video partiendo de un prompt, adecuado para prototipado rapido de contenido audiovisual.
- Animacion de personajes a partir de una imagen de referencia: la presencia del `image_encoder` y la denominacion "Animate" sugieren el uso para dar movimiento a retratos o ilustraciones estaticas en flujos de produccion creativa.
- Previsualizacion de storyboards: generacion de borradores animados para equipos de cine, publicidad o videojuegos antes de la produccion final.
- Creacion de contenido para redes sociales: generacion de clips cortos a partir de texto en pipelines automatizados, aprovechando la variante destilada para reducir el coste de inferencia.
- Investigacion en difusion de video: el espejo byte a byte y la licencia Apache-2.0 facilitan la reproducibilidad de experimentos y la comparacion con el modelo base no destilado.
- Integracion en herramientas de edicion: uso como backend de generacion dentro de aplicaciones de edicion de video que consuman pipelines diffusers.
- Fine-tuning sobre dominios especificos: la licencia permisiva y el formato diffusers permiten adaptar el modelo a estilos o dominios concretos, siempre que se disponga del hardware adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de difusion de ~16,4 mil millones de parametros en precision fp16 requiere del orden de 30-35 GB solo para los pesos del transformer, a lo que hay que sumar text_encoder, VAE e image_encoder; el repo completo ocupa 45,9 GB. Estas cifras son estimaciones de orden de magnitud, no datos oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar GPUs de datacenter (A100 80 GB, H100) para ejecucion comoda en fp16; no confirmado.
- Cabe en GPU de consumo: no confirmado. Probablemente no en fp16 en GPUs de 24 GB o menos; requeriria cuantizacion o offloading, no documentado.
- Opciones de despliegue: diffusers (pipeline `WanAnimate2Pipeline`); otras opciones (vLLM, llama.cpp, Ollama, TGI) no aplican o no estan documentadas para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-Animate-2-14B-Distilled (este repo) | 16.394.878.784 | no disponible | text-to-video-synthesis | Apache-2.0 | Hugging Face (espejo) y ModelScope (upstream) |
| Wan2.2-Animate-2-14B (base, no destilado) | no disponible | no disponible | text-to-video-synthesis | Apache-2.0 (segun upstream) | Hugging Face (Wan-AI) |
| Otros modelos de difusion de video | no disponible | no disponible | text-to-video | no disponible | no disponible |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada. La unica comparacion documentada es con el modelo base `Wan2.2-Animate-2-14B`, del que esta variante es una version destilada.

## Limitaciones y advertencias

- La model card upstream no aporta descripcion tecnica, datos de entrenamiento ni evaluacion; la evaluacion del modelo queda enteramente a cargo del usuario.
- Riesgo de sesgos y alucinacion visual: no documentado; al ser un modelo generativo de video, puede producir contenido no fiel al prompt o artefactos visuales, pero no hay informacion oficial al respecto.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero el espejo solo afirma los terminos evidenciados en el repositorio upstream; se recomienda verificar la licencia en el repositorio original de Wan-AI antes de un despliegue en produccion.
- Este repositorio es un espejo no oficial (usuario qompass) del original de Wan-AI; para soporte, actualizaciones y documentacion debe consultarse el repositorio upstream.
- El nombre "14B" del modelo no coincide con el recuento real de parametros (16,4 mil millones); conviene tenerlo en cuenta al planificar recursos.
- No se especifican requisitos de hardware ni pasos de muestreo de la variante destilada, lo que dificulta la planificacion de costes de inferencia.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/qompass/Wan2.2-Animate-2-14B-Distilled-Diffusers
- Repositorio upstream en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers
- Repositorio upstream en ModelScope: https://www.modelscope.cn/models/Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers
- Documentacion de contribucion de ModelScope: https://modelscope.cn/docs/ModelScope%E6%A8%A1%E5%9E%8B%E8%B4%A1%E7%8C%AE%E6%96%87%E6%A1%A3
