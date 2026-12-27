# Sakura7758/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video a partir de texto o imagen (text-image-to-video) desarrollado por Wan-AI (Alibaba) y redistribuido en este repositorio por el usuario Sakura7758. Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de generacion de video de Alibaba que incorpora una arquitectura Mixture-of-Experts (MoE) en los modelos grandes y un VAE de alta compresion en la variante de 5B.

La relevancia de esta variante concreta radica en su eficiencia: con 5.000 millones de parametros y un VAE con ratio de compresion 16x16x4, genera video a 720P y 24 FPS y, segun la model card, puede ejecutarse en una unica GPU de consumo como la RTX 4090. Frente a los modelos A14B de la misma familia, ofrece un equilibrio entre calidad y requisitos de hardware que lo hace accesible para investigacion academica y despliegues industriales con presupuesto de computo limitado.

El modelo soporta tanto text-to-video como image-to-video en un unico checkpoint, con prompts en ingles y chino, y se distribuye bajo licencia Apache 2.0 con integracion en Diffusers y ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (diffusion transformer) para video, con VAE de alta compresion (ratio 16x16x4) |
| Parametros totales | 5B |
| Parametros activos | No aplica (la variante 5B no es MoE; el MoE se emplea en los modelos A14B de la familia) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el limite practico lo marca la resolucion y duracion del video) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Resolucion de salida | 720P a 24 FPS |
| Tarea | Text-to-video e image-to-video (TI2V) |
| Tamano del repositorio | 34,2 GB |
| Libreria | wan2.2 (con soporte para Diffusers y ComfyUI) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video construido sobre un VAE propietario de Wan2.2 que alcanza un ratio de compresion de 16x16x4, lo que reduce drasticamente la carga computacional del proceso de denoising y permite operar a 720P y 24 FPS en hardware de consumo. A diferencia de las variantes A14B (T2V-A14B e I2V-A14B), que emplean una arquitectura Mixture-of-Experts con expertos especializados por rango de timesteps para ampliar la capacidad manteniendo el coste computacional, la variante 5B es un modelo denso centrado en la eficiencia.

Segun la model card, la familia Wan2.2 se entreno con un 65,6 % mas de imagenes y un 83,2 % mas de videos que Wan2.1, e incorpora datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color para permitir un control mas preciso del estilo cinematografico. No se detallan en la informacion disponible el numero exacto de tokens o clips de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion de video). El informe tecnico asociado es arXiv:2503.20314.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720P y 24 FPS.
- Generacion de video a partir de una imagen inicial (image-to-video), con soporte TI2V en un unico checkpoint.
- Generacion de movimiento complejo, con mejoras de generalizacion en movimiento, semantica y estetica respecto a Wan2.1.
- Control estetico cinematografico mediante etiquetas de iluminacion, composicion, contraste y tono de color.
- Soporte multilingue de prompts en ingles y chino.
- Integracion con Diffusers y ComfyUI para flujos de trabajo de generacion.
- Inferencia multi-GPU mediante el codigo de inferencia oficial.
- No se dispone de informacion sobre tool calling, modo agente, vision de entrada mas alla de la imagen inicial ni capacidades de audio.

## Casos de uso

- Prototipado rapido de video publicitario: el modelo genera clips 720P a 24 FPS desde un prompt o una imagen de producto, lo que permite iterar conceptos creativos en una RTX 4090 sin depender de infraestructura de centro de datos.
- Efectos de transicion en postproduccion: el modo image-to-video permite animar fotogramas clave concretos para generar transiciones o planos intermedios que se integran en una linea de montaje.
- Generacion de material para redes sociales: la combinacion de resolucion 720P, 24 FPS y bajo coste de inferencia lo hace adecuado para producir clips verticales u horizontales a escala en pipelines automatizados.
- Investigacion academica en difusion de video: al ser un checkpoint de 5B con licencia Apache 2.0, sirve como base para fine-tuning, ablaciones de VAE o estudios de eficiencia en generacion de video.
- Creacion de contenido educativo y divulgativo: a partir de una imagen de referencia (diagrama, ilustracion cientifica) se pueden generar animaciones explicativas con control de estilo.
- Previsualizacion de escenas en produccion audiovisual: guionistas y directores pueden visualizar storyboards animados a partir de imagenes clave antes de rodar.
- Generacion de datasets sinteticos de video: el modelo puede producir clips etiquetados para entrenar otros sistemas de vision por computador, con la ventaja de su licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que la familia Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models", pero no incluye tablas numericas de metricas como FVD, VBench, MMLU u otras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 34,2 GB en safetensors, por lo que la inferencia en precision completa requeriria del orden de 30-40 GB de VRAM, aunque la model card indica que puede ejecutarse en una RTX 4090 (24 GB), lo que sugiere mecanismos de offloading, precision reducida o cuantizacion no detallada.
- GPU recomendadas: RTX 4090 para consumo; GPUs de centro de datos (A100, H100) para inferencia multi-GPU o mayor velocidad.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 4090.
- Opciones de despliegue: codigo oficial de Wan2.2 (inferencia multi-GPU), Diffusers, ComfyUI. No se menciona soporte explicito de vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no a difusion de video).
- Latencia y throughput: no disponibles numericamente; la model card lo describe como "one of the fastest 720P@24fps models currently available".

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / FPS | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P @ 24 FPS | T2V + I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | A14B (MoE) | 480P y 720P | T2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | A14B (MoE) | 480P y 720P | I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | No disponible en la informacion | No disponible | T2V / I2V | No disponible | GitHub Wan-Video/Wan2.1 |

La ventaja diferencial del TI2V-5B frente a los A14B es la eficiencia: un modelo denso de 5B ejecutable en GPU de consumo, frente a los MoE de 14B activos que requieren mas recursos pero ofrecen mayor capacidad. Frente a Wan2.1, la familia Wan2.2 incorpora el VAE 16x16x4, el MoE (en los modelos grandes) y datos de entrenamiento ampliados.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; como modelo de difusion entrenado con datos web, es previsible que herede sesgos de representacion y estilo de dichos datos.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir artefactos, incoherencias temporales o contenido fisicamente implausible, especialmente en movimientos complejos o escenas con muchos objetos.
- Limitaciones de idioma: solo se declaran prompts en ingles y chino; el rendimiento con otros idiomas no esta documentado.
- La model card no especifica la duracion maxima de los clips generados ni el numero de frames por defecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del proyecto original Wan-AI y de los modelos base empleados por el redistribuidor.
- Este repositorio concreto (Sakura7758/Wan2.2-TI2V-5B) es una redistribucion con 0 descargas y 0 likes; para produccion se recomienda usar el repositorio oficial Wan-AI/Wan2.2-TI2V-5B.
- Requiere torch >= 2.4.0 segun el README.
- La informacion disponible no detalla si el modelo aplica filtros de seguridad o moderacion de contenido.

## Enlaces

- Repositorio Hugging Face (redistribucion): https://huggingface.co/Sakura7758/Wan2.2-TI2V-5B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo en ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Sitio web del proyecto: https://wan.video
- Blog: https://wan.video/welcome?spm=a2ty_o02.30011076.0.0.6c9ee41eCcluqg
- Discord: https://discord.gg/AKNgpMK4Yj
- GitHub de Wan2.1: https://github.com/Wan-Video/Wan2.1
- Demo de video: https://cloud.video.taobao.com/vod/4szTT1B0LqXvJzmuEURfGRA-nllnqN_G2AT0ZWkQXoQ.mp4
