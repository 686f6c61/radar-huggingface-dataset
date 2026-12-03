# samsungzone/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video desarrollado por el equipo Wan (Wan-AI, vinculado a Alibaba) y distribuido en este repositorio por el usuario samsungzone. Forma parte de la familia Wan2.2, una actualizacion de los modelos fundacionales de video de Wan que introduce una arquitectura de mezcla de expertos (MoE) en el ambito de la difusion de video. Esta variante concreta, de 5.000 millones de parametros, esta disenada para generacion texto-a-video e imagen-a-video en resolucion 720P a 24 fotogramas por segundo.

El modelo destaca por emplear un VAE de alta compresion (Wan2.2-VAE) con ratio de compresion 16x16x4, lo que reduce de forma notable el coste computacional y permite ejecutarlo en una unica GPU de consumo como la RTX 4090. Segun la model card, es uno de los modelos 720P@24fps mas rapidos disponibles en abierto, cubriendo tanto necesidades industriales como academicas.

La relevancia actual radica en que combina generacion de video de alta definicion con requisitos de hardware asequibles, algo poco habitual en modelos de difusion de video, y se integra con ComfyUI y Diffusers. El repositorio ocupa 34,2 GB y los pesos estan en formato safetensors bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video con VAE de alta compresion (Wan2.2-VAE, ratio 16x16x4); la familia Wan2.2 emplea MoE, esta variante TI2V-5B es un modelo denso de 5B |
| Parametros totales | 5.000 millones (5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a difusion de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de video | 720P a 24 fps |
| Modalidades | texto-a-video e imagen-a-video (TI2V) |
| Libreria | wan2.2 (con integracion en Diffusers y ComfyUI) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para video construido sobre un VAE de alta compresion con ratio 16x16x4, que comprime las representaciones espaciotemporales de forma agresiva para reducir el coste de computo durante el proceso de denoising. La familia Wan2.2 introduce una arquitectura de mezcla de expertos (MoE) que separa el proceso de denoising a traves de los pasos temporales con modelos expertos especializados, ampliando la capacidad total del modelo sin incrementar el coste computacional. Esta variante concreta de 5B se presenta como un modelo compacto orientado a eficiencia, capaz de generar 720P@24fps en una sola GPU de consumo.

En cuanto a los datos de entrenamiento, la model card indica que Wan2.2 se entreno con un volumen significativamente mayor que Wan2.1, con un 65,6% mas de imagenes y un 83,2% mas de videos. Ademas, se incorporaron datos esteticos curados con etiquetas detalladas de iluminacion, composicion, contraste y tono de color, lo que permite un control mas preciso del estilo cinematografico. No se detalla en la informacion disponible el numero exacto de tokens ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en 720P y 24 fps.
- Generacion de video a partir de una imagen (image-to-video) en 720P y 24 fps.
- Generacion hibrida texto-imagen-a-video (TI2V) en un unico modelo.
- Control de estetica cinematografica mediante etiquetas de iluminacion, composicion, contraste y tono.
- Generacion de movimiento complejo gracias al mayor volumen de datos de entrenamiento respecto a Wan2.1.
- Soporte de los idiomas ingles y chino.
- Integracion con ComfyUI y Diffusers para flujos de trabajo de generacion.
- Ejecucion en GPU de consumo (RTX 4090) segun la model card.

## Casos de uso

- Generacion de clips publicitarios: el modelo produce video 720P@24fps a partir de descripciones textuales, adecuado para prototipado rapido de anuncios y contenido de marketing sin necesidad de rodaje.
- Animacion de imagenes de producto: mediante image-to-video, se pueden animar fotografias de producto para crear demos y videos de catalogo con movimiento controlado.
- Previsualizacion de storyboards: los estudios pueden convertir guiones y bocetos en clips de video para validar escenas antes de la produccion final, gracias al control de estetica cinematografica.
- Creacion de contenido para redes sociales: generacion de videos cortos en 720P a 24fps en una sola GPU de consumo, lo que permite iterar rapidamente en un equipo de escritorio.
- Investigacion en generacion de video: el modelo sirve como base para experimentacion academica al ser abierto (Apache 2.0) y ejecutable en hardware asequible.
- Prototipado en pipelines de ComfyUI y Diffusers: integrable en flujos de trabajo existentes para automatizar la generacion de video dentro de herramientas de diseno.
- Generacion de video educativo o divulgativo: a partir de texto o imagenes de referencia, se pueden crear animaciones explicativas con estilo controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 34,2 GB en pesos, por lo que se requiere almacenamiento equivalente y VRAM suficiente para cargar el modelo (la model card afirma que funciona en una RTX 4090, con 24 GB de VRAM).
- GPU recomendadas: RTX 4090 (validada por el autor para ejecucion en GPU de consumo); para mayor holgura, GPU profesionales como A100 o H100.
- Cabe en GPU de consumo: si, segun la model card, en una RTX 4090.
- Opciones de despliegue: repositorio oficial Wan2.2 (GitHub), Diffusers, ComfyUI, descarga via huggingface-cli o modelscope-cli.
- Latencia y throughput estimados: no disponible; la model card lo describe como uno de los modelos 720P@24fps mas rapidos disponibles, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720P @ 24fps | T2V + I2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480P y 720P | T2V | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480P y 720P | I2V | Apache 2.0 | Hugging Face, ModelScope |

La variante TI2V-5B se posiciona como la opcion mas ligera de la familia Wan2.2, con menor numero de parametros y orientada a ejecucion en GPU de consumo, frente a las variantes A14B que emplean MoE y requieren mayor capacidad de computo. No se dispone de datos de benchmarks para comparar el rendimiento cualitativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; como modelo entrenado con datos web a gran escala, es probable que herede sesgos de representacion, pero no se detallan.
- Riesgo de alucinacion: al ser un modelo generativo de video, puede producir contenido fisicamente inconsistente o no fiel al prompt; no se cuantifica en la model card.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento subyacentes.
- Caveat de produccion: el repositorio es una redistribucion por el usuario samsungzone (52 descargas, 0 likes); conviene verificar la integridad de los pesos frente al repositorio oficial Wan-AI/Wan2.2-TI2V-5B.
- Requisitos de hardware: aunque la model card indica ejecucion en RTX 4090, el tamano del repositorio (34,2 GB) exige almacenamiento y gestion de memoria cuidadosa.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre latencia real en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/samsungzone/Wan2.2-TI2V-5B
- Repositorio oficial Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- GitHub oficial: https://github.com/Wan-Video/Wan2.2
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Informe tecnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog oficial: https://wan.video/welcome
- Sitio web Wan: https://wan.video
- Discord: https://discord.gg/AKNgpMK4Yj
