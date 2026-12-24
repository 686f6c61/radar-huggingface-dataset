# ToRealU/MultiLive

## Resumen

MultiLive es un modelo de generacion de video multi-vista condicionado por texto, camara y, opcionalmente, acciones, desarrollado por ToRealU (con codigo en el repositorio de VAST-AI-Research). Su objetivo es producir videos sincronizados desde cuatro puntos de vista (4-view, 81 fotogramas a 832x480) en solo 4 pasos de denoising, resolviendo el problema de generar coherencia multi-camara sin disponer de datos de entrenamiento de video multi-vista.

La propuesta tecnica clave es la destilacion on-policy de dos priors aprendidos por separado (un prior de video y un prior multi-vista) hacia un unico generador. El modelo se distribuye en dos checkpoints sobre backbones Wan: una variante de 1.3B (texto a multi-vista, T2MV) y otra de 5B (texto + accion a multi-vista, TA2MV), ambas con pesos BF16 en safetensors.

Es relevante por su eficiencia (4 pasos frente a los 25-50 habituales en difusion de video) y por habilitar generacion multi-camara desde texto sin datasets multi-vista, lo que reduce la barrera de entrada para aplicaciones de reconstruccion 3D, simulacion y edicion de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video destilada sobre backbones Wan (Wan2.1-T2V-1.3B y Wan2.2-TI2V-5B) |
| Parametros totales | 1.3B (checkpoint T2MV) / 5B (checkpoint TA2MV) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion generativa); genera hasta 81 fotogramas por inferencia |
| Tipos de cuantizacion | BF16 safetensors en los checkpoints publicados; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (condicionado por texto via encoder T5) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); VAE y encoder T5 se cargan de los repos Diffusers de Wan-AI |

Detalles adicionales de los checkpoints:

| Checkpoint | Backbone | Tarea / Resolucion | Tamano |
|---|---|---|---|
| `multilive_t2mv_wan21_1.3b_81f.safetensors` | Wan2.1-T2V-1.3B-Diffusers | T2MV 4 pasos, 81f, 4 vistas, 832x480 | 3.4 GB |
| `multilive_ta2mv_wan22_5b.safetensors` | Wan2.2-TI2V-5B-Diffusers | TA2MV (texto + accion) 4 pasos, 81f, 4 vistas, 832x480 | 13.4 GB |

## Arquitectura y entrenamiento

MultiLive es un generador de difusion para video que parte de los backbones Wan (familia de modelos text-to-video de Alibaba). La innovacion principal descrita por los autores es la destilacion on-policy de dos priors: por un lado un prior de video aprendido de datos de video convencionales y, por otro, un prior multi-vista, ambos destilados en un unico generador. Este esquema permite obtener generacion multi-vista sincronizada sin requerir datasets de video multi-vista, que son costosos de capturar y anotar.

El resultado es un modelo que opera en 4 pasos de denoising (frente a los decenas de pasos de los modelos de difusion de video estandar). El checkpoint T2MV trabaja con condicionamiento de texto y parametros de camara (incluye rigs de 4 vistas personalizados y camaras orbitales procedurales segun el repositorio), mientras que el checkpoint TA2MV anade secuencias de acciones como condicionamiento. No se han detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO; al tratarse de un modelo de difusion, estas tecnicas no son el mecanismo habitual de alineamiento.

## Capacidades

- Generacion texto a video multi-vista: produce 4 vistas sincronizadas de 81 fotogramas a 832x480 a partir de una descripcion textual.
- Condicionamiento por camara: soporta rigs de 4 vistas personalizados y camaras orbitales procedurales.
- Condicionamiento por acciones: el checkpoint TA2MV acepta secuencias de acciones junto al texto (texto + accion a multi-vista).
- Generacion en 4 pasos de denoising, lo que reduce el coste computacional frente a modelos de difusion de video con 25-50 pasos.
- Coherencia multi-camara sin datos multi-vista, gracias a la destilacion de priors.
- Integracion con los VAE y encoders T5 de Wan-AI cargados automaticamente en inferencia.
- Capacidades multilingues: no disponibles (dependen del encoder T5 de Wan, no se documentan idiomas).

## Casos de uso

- Generacion de video multi-camara para reconstruccion 3D: las 4 vistas sincronizadas de 81 fotogramas a 832x480 pueden alimentar pipelines de fotogrametria neural o 4D reconstruction a partir de una simple descripcion textual.
- Previsualizacion de escenas para cine y animacion: un guionista o realizador describe una escena y obtiene simultaneamente cuatro angulos de camara, acelerando el storyboard antes del rodaje.
- Simulacion de camaras orbitales para producto y publicidad: el modelo ofrece camaras orbitales procedurales, utiles para generar tomas giratorias de un objeto con coherencia entre vistas.
- Generacion condicionada por acciones para robos o agentes encarnados: el checkpoint TA2MV permite generar video multi-vista condicionado por secuencias de acciones, util para datos sinteticos en aprendizaje por refuerzo o planificacion.
- Creacion de datasets sinteticos multi-vista: reduce la dependencia de capturas reales multi-camara para entrenar modelos de vision multi-vista o de estimacion de profundidad.
- Prototipado rapido de experiencias interactivas: en 4 pasos de denoising, la generacion es lo bastante rapida para iterar en herramientas de diseno o demos web (con hardware adecuado).
- Aumento de datos para modelos de video: se pueden generar variaciones multi-vista de escenas descritas textualmente para ampliar datasets de entrenamiento sin infraestructura de captura multi-camara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (sin cuantizacion adicional):
  - Checkpoint T2MV (1.3B, pesos de 3.4 GB): aproximadamente 10-16 GB de VRAM, considerando pesos, VAE, encoder T5 y buffers de difusion para 81 fotogramas a 832x480 y 4 vistas.
  - Checkpoint TA2MV (5B, pesos de 13.4 GB): aproximadamente 24-40 GB de VRAM para la misma configuracion.
- GPU recomendadas:
  - T2MV (1.3B): cabe en GPUs consumer de gama alta (RTX 4090 de 24 GB) y en A100-40GB, L40S o H100.
  - TA2MV (5B): requiere A100-40GB/80GB, H100 o L40S; en consumer de 24 GB es posible con cuantizacion o reduccion de resolucion/fotogramas, aunque no se documenta soporte oficial.
- Opciones de despliegue: el repositorio oficial de GitHub (VAST-AI-Research/MultiLive) proporciona scripts de inferencia; no se documentan integraciones oficiales con vLLM, llama.cpp, Ollama o TGI (son motores orientados a modelos de lenguaje, no a difusion de video). El entrenamiento multi-GPU se soporta via FSDP.
- Latencia y throughput estimados: no disponibles; la generacion en 4 pasos de denoising reduce sustancialmente el coste frente a modelos de difusion de video de 25-50 pasos, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MultiLive T2MV | 1.3B | 81 fotogramas, 4 vistas, 832x480 | Difusion destilada multi-vista (4 pasos) | Apache-2.0 | Hugging Face + GitHub |
| MultiLive TA2MV | 5B | 81 fotogramas, 4 vistas, 832x480 | Difusion destilada multi-vista + accion (4 pasos) | Apache-2.0 | Hugging Face + GitHub |
| Wan2.1-T2V-1.3B (backbone) | 1.3B | Video de una vista | Difusion texto-video | Apache-2.0 | Hugging Face |
| Wan2.2-TI2V-5B (backbone) | 5B | Video de una vista (texto/imagen a video) | Difusion texto/imagen-video | Apache-2.0 | Hugging Face |
| Otros modelos multi-vista | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos publicados en la informacion suministrada; la comparativa se limita a parametros, tarea y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre datos de video y texto, es esperable heredar sesgos de los backbones Wan y de los datasets subyacentes, pero no se documentan.
- Riesgo de alucinacion: como modelo generativo de difusion, puede producir contenido visual inconsistente con la descripcion textual o incoherencias entre vistas, especialmente con descripciones ambiguas o camaras no entrenadas.
- Limitaciones de contexto o idioma: no se documentan los idiomas soportados; el condicionamiento textual depende del encoder T5 de Wan. La salida esta fijada a 81 fotogramas, 4 vistas y 832x480 en los checkpoints publicados; no se documentan otras resoluciones o numero de vistas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los backbones Wan-AI, del VAE y del encoder T5 cargados en inferencia por si imponen condiciones adicionales.
- Caveats para produccion: el modelo tiene pocas descargas y likes en Hugging Face y fue publicado recientemente (diciembre de 2026), por lo que la madurez y el soporte comunitario son limitados. La cuantizacion no esta documentada oficialmente; el despliegue en GPUs consumer para el checkpoint de 5B puede requerir ajustes no soportados. No hay benchmarks publicados que permitan validar calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ToRealU/MultiLive
- Paper (arXiv): https://arxiv.org/pdf/2612.33958
- Project page: https://vast-eden.ai/?p=multilive
- GitHub: https://github.com/VAST-AI-Research/MultiLive
- Backbone Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
