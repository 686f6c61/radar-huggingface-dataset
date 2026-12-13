# Nikhil34567/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusion de video para la tarea de imagen a video (image-to-video, I2V) desarrollado por el equipo Wan (Alibaba). Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de generacion de video Wan2.1, e incorpora una arquitectura de mezcla de expertos (MoE) aplicada a modelos de difusion de video. El modelo genera secuencias de video a partir de una imagen de entrada y una descripcion textual, con soporte para resoluciones de 480P y 720P.

La innovacion principal es el uso de una arquitectura MoE que separa el proceso de eliminacion de ruido (denoising) a lo largo de los pasos temporales mediante modelos expertos especializados, lo que amplia la capacidad total del modelo manteniendo un coste computacional similar. Ademas, se ha entrenado con un volumen de datos significativamente mayor que Wan2.1 (+65.6 % de imagenes y +83.2 % de videos), lo que mejora la generalizacion en movimiento, semantica y estetica.

Este repositorio concreto es una copia alojada por el usuario Nikhil34567 del modelo oficial Wan-AI/Wan2.2-I2V-A14B, con licencia Apache 2.0 y un tamano de repositorio de 126.2 GB. Es relevante para desarrolladores e investigadores que necesitan generar video a partir de imagen con control estetico y movimiento complejo, si bien conviene acudir al repositorio oficial para garantizar la procedencia y actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video con arquitectura Mixture-of-Experts (MoE) |
| Parametros totales | 14B (denominacion A14B; desglose exacto por experto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de difusion de video); no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers / wan2.2) |

## Arquitectura y entrenamiento

Wan2.2 introduce una arquitectura MoE en modelos de difusion de video. El proceso de denoising se divide por pasos temporales y se asignan modelos expertos especializados a cada tramo, lo que incrementa la capacidad global del modelo sin aumentar proporcionalmente el coste computacional. El modelo I2V-A14B esta disenado especificamente para generacion de imagen a video, con soporte de 480P y 720P, y produce una sintesis de video mas estable con menos movimientos de camara irreales, ademas de mejor soporte para escenas estilizadas.

El entrenamiento incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color, lo que permite un control estetico cinematografico mas preciso. Respecto a Wan2.1, se ha entrenado con un 65.6 % mas de imagenes y un 83.2 % mas de videos. No se dispone en la informacion proporcionada del numero exacto de tokens, de la composicion detallada del dataset ni de si se emplearon tecnicas de RLHF o DPO. La familia incluye tambien un modelo TI2V-5B con un VAE de alta compresion (ratio 16x16x4) que alcanza 720P a 24fps en tarjetas de consumo como la RTX 4090, aunque ese modelo es distinto del A14B aqui descrito.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con resoluciones de 480P y 720P.
- Generacion de movimiento complejo y estable, con reduccion de movimientos de camara irreales respecto a versiones anteriores.
- Control estetico cinematografico: iluminacion, composicion, contraste y tono de color etiquetados.
- Soporte de escenas estilizadas diversas.
- Idiomas de prompt: ingles y chino.
- Integracion con ComfyUI y Diffusers.
- Inferencia multi-GPU mediante el codigo oficial.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento (thinking).

## Casos de uso

- Previsualizacion de video publicitario: a partir de una imagen de producto se generan clips de 480P o 720P con control de iluminacion y composicion para iterar conceptos antes del rodaje.
- Animacion de storyboards: convertir ilustraciones o frames clave en secuencias animadas con movimiento coherente para presentaciones a clientes.
- Creacion de contenido para redes sociales: generar clips cortos a partir de fotos con estetica cinematografica controlable mediante etiquetas de tono y contraste.
- Prototipado en produccion audiovisual: usar el modelo para generar planos de referencia estilizados que guien al equipo de VFX.
- Investigacion en generacion de video: servir como base para experimentos academicos sobre difusion con MoE y control estetico, gracias a la licencia Apache 2.0.
- Automatizacion de catalogos visuales: animar imagenes de producto o inmuebles para fichas interactivas con movimiento de camara estable.
- Integracion en pipelines creativos con ComfyUI: encadenar el modelo con otros nodos de edicion y postprocesado para flujos de trabajo reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma un rendimiento "TOP" entre modelos abiertos y cerrados, pero no aporta cifras concretas que puedan tabularse.

## Requisitos de hardware

- El repositorio ocupa 126.2 GB en pesos, lo que exige almacenamiento considerable y, en inferencia, multiples GPU para el modelo A14B a resolucion 720P.
- Se recomienda inferencia multi-GPU (el codigo oficial la soporta); no se especifican modelos de GPU concretos para el A14B en la informacion disponible.
- Para el modelo hermano TI2V-5B la model card indica que puede ejecutarse en tarjetas de consumo como la RTX 4090 a 720P y 24fps; el A14B no se declara apto para GPU de consumo en la informacion proporcionada.
- Opciones de despliegue: codigo oficial del repositorio Wan2.2, Diffusers y ComfyUI.
- Latencia y throughput del A14B: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B (este) | 14B (A14B) | 480P y 720P | Difusion MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (A14B) | 480P y 720P | Difusion MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P a 24fps | Difusion con VAE 16x16x4 | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Difusion | no disponible | Hugging Face, GitHub |

La comparativa se limita a la propia familia Wan2.2 y a Wan2.1, ya que la informacion proporcionada no incluye datos de otros modelos de imagen a video de la competencia.

## Limitaciones y advertencias

- El repositorio es una copia no oficial (usuario Nikhil34567) con 0 descargas y 0 likes; conviene verificar la integridad de los pesos frente al repositorio oficial Wan-AI/Wan2.2-I2V-A14B.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos de difusion de video; la model card no documenta tasas de fallo.
- Sesgos de los datos de entrenamiento no documentados en la informacion disponible.
- Soporte de idioma limitado a ingles y chino para los prompts.
- Requisitos de hardware elevados para el A14B; no se declara ejecutable en GPU de consumo.
- Aunque la licencia es Apache 2.0, debe revisarse el cumplimiento de las condiciones de uso del modelo oficial y de los datos subyacentes antes de uso comercial.
- No se documentan limitaciones especificas de contexto ni de duracion de los clips generados en la informacion disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Nikhil34567/Wan2.2-I2V-A14B
- Hugging Face oficial (I2V-A14B): https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Hugging Face oficial (I2V-A14B Diffusers): https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Hugging Face oficial (T2V-A14B Diffusers): https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B-Diffusers
- Hugging Face oficial (TI2V-5B Diffusers): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Hugging Face organizacion Wan-AI: https://huggingface.co/Wan-AI/
- ModelScope (I2V-A14B): https://modelscope.cn/models/Wan-AI/Wan2.2-I2V-A14B
- GitHub: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog: https://wan.video/welcome
- Sitio web: https://wan.video
- Documentacion ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentacion ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
