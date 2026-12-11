# Sexyprem1982/Wan2.2-I2V-A14B

## Resumen

Wan2.2-I2V-A14B es un modelo de difusion de video para la tarea de imagen-a-video (image-to-video) desarrollado por el equipo Wan-AI (Alibaba). Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de generacion de video Wan2.1. El modelo toma una imagen de entrada y un prompt textual y genera una secuencia de video coherente, soportando resoluciones de 480P y 720P.

La innovacion principal de esta version es la incorporacion de una arquitectura de mezcla de expertos (MoE) en el proceso de difusion: el proceso de eliminacion de ruido se separa por pasos temporales con expertos especializados, lo que amplia la capacidad total del modelo manteniendo el mismo coste computacional. El modelo se entrena con un volumen de datos significativamente mayor que Wan2.1 (+65,6 % de imagenes y +83,2 % de videos), lo que mejora la generalizacion en movimiento, semantica y estetica.

Este repositorio concreto (Sexyprem1982/Wan2.2-I2V-A14B) es una redistribucion no oficial de los pesos originales de Wan-AI, publicada bajo licencia Apache 2.0. El tamano del repositorio es de 126,2 GB y no registra descargas ni valoraciones en el momento de la consulta. La model card disponible corresponde a la documentacion oficial de la familia Wan2.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video con mezcla de expertos (MoE) |
| Parametros totales | 14B (designacion A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Resoluciones de salida | 480P y 720P |
| Tarea | image-to-video (I2V) |
| Libreria | wan2.2 / diffusers |

## Arquitectura y entrenamiento

Wan2.2-I2V-A14B emplea una arquitectura de difusion con mezcla de expertos (MoE). El proceso de eliminacion de ruido se divide por pasos temporales, asignando modelos expertos especializados a distintas fases del proceso. Esto permite aumentar la capacidad global del modelo sin incrementar el coste computacional de inferencia respecto a un modelo denso equivalente. El modelo se apoya en el VAE de Wan2.2, que alcanza una ratio de compresion de 16x16x4 (segun la model card oficial de la familia).

En cuanto al entrenamiento, la model card indica que Wan2.2 se entrena con un 65,6 % mas de imagenes y un 83,2 % mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para permitir un control estetico mas preciso. No se especifica en la informacion disponible el numero exacto de tokens o muestras de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion). La model card menciona que el modelo I2V-A14B logra una sintesis de video mas estable con movimientos de camara menos irreales y mejor soporte para escenas estilizadas diversas.

## Capacidades

- Generacion de video a partir de una imagen de entrada y un prompt textual (image-to-video).
- Soporte de resoluciones de 480P y 720P.
- Generacion de movimiento complejo gracias al mayor volumen de datos de entrenamiento.
- Control estetico cinematografico: iluminacion, composicion, contraste y tono de color ajustables mediante prompt.
- Mejor estabilidad de camara y reduccion de movimientos irreales respecto a Wan2.1.
- Soporte de escenas estilizadas diversas.
- Idiomas de prompt: ingles y chino.
- Integracion con ComfyUI y Diffusers.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento (no aplica a un modelo de difusion de video).

## Casos de uso

- Animacion de fotografias para redes sociales: a partir de una imagen fija se genera un clip de video de 480P o 720P con movimiento natural, util para contenido de marketing y publicaciones.
- Previsualizacion de storyboards en produccion audiovisual: convertir frames clave en clips animados para validar ritmo y composicion antes del rodaje.
- Creacion de contenido para e-commerce: animar imagenes de producto para fichas y anuncios, con control de iluminacion y tono mediante prompt.
- Generacion de material para videojuegos y prototipado: producir animaciones de referencia o texturas animadas a partir de arte conceptual.
- Efectos visuales y postproduccion: animar mate paintings o elementos estaticos de una escena para integrarlos en composiciones.
- Investigacion en generacion de video: servir como modelo base para experimentos de difusion con MoE, evaluacion de estabilidad temporal y control estetico.
- Educacion y divulgacion: animar ilustraciones o diagramas estaticos para explicaciones visuales dinamicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.2 alcanza un rendimiento "TOP" entre los modelos de codigo abierto y cerrado, pero no proporciona cifras concretas (FVD, VBench u otras metricas) en el material consultado.

## Requisitos de hardware

- El repositorio ocupa 126,2 GB en safetensors, por lo que se requiere almacenamiento amplio para descargar los pesos.
- VRAM estimada para inferencia: no disponible de forma explicita para el modelo A14B; la model card solo indica que el modelo TI2V-5B puede ejecutarse en tarjetas de consumo como la RTX 4090, no asi el A14B.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano (14B) se preve necesaria una GPU de datacenter (A100, H100) o configuraciones multi-GPU.
- Inferencia multi-GPU: la model card confirma que se publica codigo de inferencia multi-GPU para el modelo A14B.
- Opciones de despliegue: repositorio oficial Wan2.2 (GitHub), ComfyUI, Diffusers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B (este) | 14B (MoE) | 480P / 720P | image-to-video | apache-2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P / 720P | text-to-video | apache-2.0 | Hugging Face, ModelScope |
| Wan2.2-TI2V-5B | 5B | 720P @ 24fps | text+image-to-video | apache-2.0 | Hugging Face, ModelScope |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento (metricas) frente a modelos de otros desarrolladores.

## Limitaciones y advertencias

- Repositorio no oficial: se trata de una redistribucion por el usuario Sexyprem1982; los pesos y la documentacion originales pertenecen a Wan-AI.
- Sin validacion de la comunidad: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso ni verificacion por terceros.
- Idiomas limitados a ingles y chino en los prompts; no se documenta soporte de castellano.
- Riesgo de movimientos de camara irreales o artefactos temporales, aunque la model card afirma mejoras respecto a Wan2.1.
- Posibles sesgos en los datos de entrenamiento no documentados en la informacion disponible.
- Requisitos de hardware elevados: 126,2 GB de pesos y necesidad de configuracion multi-GPU para el modelo A14B.
- Aunque la licencia es Apache 2.0, conviene verificar los terminos del repositorio original de Wan-AI antes de uso comercial en produccion.
- No se documentan limitaciones de longitud de video ni de contexto en el material consultado.

## Enlaces

- Repositorio Hugging Face (este): https://huggingface.co/Sexyprem1982/Wan2.2-I2V-A14B
- Repositorio oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Version Diffusers I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog oficial: https://wan.video/welcome
- Sitio web: https://wan.video
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Documentacion ComfyUI (EN): https://docs.comfy.org/tutorials/video/wan/wan2_2
- Documentacion ComfyUI (CN): https://docs.comfy.org/zh-CN/tutorials/video/wan/wan2_2
- Discord: https://discord.gg/AKNgpMK4Yj
