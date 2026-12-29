# seanlab007/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video a partir de texto e imagen (text-image-to-video) desarrollado por Wan-AI (Alibaba) y replicado en el repositorio `seanlab007/Wan2.2-TI2V-5B`. Forma parte de la familia Wan2.2, que amplia la generacion de video con una arquitectura de mezcla de expertos (MoE) aplicada a modelos de difusion de video, datos de entrenamiento mas extensos y un VAE de alta compresion.

El modelo de 5B parametros emplea el Wan2.2-VAE, con un factor de compresion de 16x16x4, y soporta generacion de video 720P a 24 FPS tanto desde texto como desde imagen. Su relevancia actual radica en que cabe en una unica GPU de consumo (la model card menciona la RTX 4090) y es uno de los modelos 720P@24fps mas rapidos disponibles, lo que acerca la generacion de video de alta definicion a investigadores y desarrolladores sin infraestructura de datacenter.

La ficha corresponde a un repositorio secundario con 0 descargas y 0 likes, creado el 29 de diciembre de 2026, que replica los pesos del modelo original `Wan-AI/Wan2.2-TI2V-5B` bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (text/image-to-video) con VAE de alta compresion 16x16x4 |
| Parametros totales | 5B |
| Parametros activos | No aplica (el MoE corresponde a las variantes A14B; la variante 5B no se presenta como MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no aplica ventana de contexto en tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un modelo generativo de video de difusion con un VAE propio, Wan2.2-VAE, que logra un factor de compresion espacial-temporal de 16x16x4. Esta compresion reduce el coste computacional y de memoria, permitiendo generar video a 720P y 24 FPS en hardware de consumo. El repositorio corresponde a la variante TI2V-5B, que unifica generacion texto-a-video e imagen-a-video en un mismo modelo.

La familia Wan2.2 introduce una arquitectura Mixture-of-Experts (MoE) en los modelos de difusion de video (variantes A14B), separando el proceso de eliminacion de ruido en distintos timesteps mediante expertos especializados. Segun la model card, el entrenamiento se amplio respecto a Wan2.1 con un 65,6 % mas de imagenes y un 83,2 % mas de videos, y se incorporaron datos esteticos etiquetados con detalles de iluminacion, composicion, contraste y tono de color. No se dispone de datos concretos sobre numero de tokens, uso de RLHF/DPO ni detalles de la composicion del dataset para la variante de 5B.

## Capacidades

- Generacion de video texto-a-video (T2V) a 720P y 24 FPS.
- Generacion de video imagen-a-video (I2V) a 720P y 24 FPS.
- Generacion de movimiento complejo, con mejor generalizacion en movimiento, semantica y estetica que Wan2.1.
- Control estetico de estilo cinematografico (iluminacion, composicion, contraste, tono de color).
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Integracion con ComfyUI, Diffusers y el codigo de inferencia del repositorio Wan2.2.
- No es un modelo de lenguaje: no dispone de generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Prototipado rapido de anuncios y piezas cortas: el modelo genera video 720P@24fps desde prompts de texto en una sola GPU RTX 4090, lo que permite a equipos pequenos iterar sobre conceptos creativos sin infraestructura de datacenter.
- Generacion de video a partir de imagen de producto: la funcion I2V permite animar fotos de producto o cajas de embalaje para demos de comercio electronico, manteniendo la fidelidad de la imagen de entrada.
- Enriquecimiento de documentacion y presentaciones: convertir diapositivas o capturas en clips breves con movimiento para material de formacion interna, aprovechando la compresion 16x16x4 para reducir el coste por segundo generado.
- Creacion de fondos y transiciones de video para edicion: generar clips de fondo con estilos cinematograficos controlados para reutilizar en pipelines de postproduccion.
- Investigacion en modelos generativos de video: el 5B es un tamano manejable para experimentos academicos sobre difusion, VAE de alta compresion e inferencia en GPU de consumo.
- Evaluacion de integracion con ComfyUI: montar flujos de trabajo nodo a nodo para comparar y encadenar generacion T2V/I2V antes de pasar a las variantes A14B en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamano total del repositorio: 34,2 GB, lo que condiciona el espacio en disco y la descarga.
- La model card indica que el TI2V-5B puede ejecutarse en una unica GPU de consumo, mencionando explicitamente la RTX 4090.
- VRAM estimada exacta: no disponible en la informacion proporcionada.
- Otras GPUs recomendadas (A100, H100, etc.): no disponible.
- Opciones de despliegue: codigo de inferencia propio del repositorio Wan2.2, integracion en ComfyUI e integracion en Diffusers.
- Latencia y throughput: no disponible; la model card lo describe como uno de los modelos 720P@24fps mas rapidos disponibles, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Modo | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | T2V + I2V | 720P @ 24fps | Apache 2.0 | Hugging Face y ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | T2V | 480P y 720P | Apache 2.0 | Hugging Face y ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | I2V | 480P y 720P | Apache 2.0 | Hugging Face y ModelScope |
| Wan2.1 | No disponible en la informacion | T2V/I2V | No disponible | No disponible en la informacion | GitHub Wan-Video/Wan2.1 |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion visual y artefactos propios de los modelos de difusion de video; no se han publicado evaluaciones especificas en la ficha.
- Idiomas soportados limitados a ingles y chino (en, zh); los prompts en castellano no estan garantizados.
- Sesgos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0, permisiva para uso comercial; conviene verificar terminos de los pesos originales en `Wan-AI/Wan2.2-TI2V-5B`.
- El repositorio `seanlab007/Wan2.2-TI2V-5B` es una copia secundaria con 0 descargas y 0 likes; para produccion es preferible usar el repositorio oficial de Wan-AI.
- La model card original corresponde a la familia Wan2.2 completa; no detalla requisitos concretos de VRAM ni codigos de inferencia especificos de la variante 5B.
- Requiere `torch >= 2.4.0` segun las instrucciones de instalacion del repositorio oficial.

## Enlaces

- [Repositorio en Hugging Face (seanlab007/Wan2.2-TI2V-5B)](https://huggingface.co/seanlab007/Wan2.2-TI2V-5B)
- [Repositorio oficial en Hugging Face (Wan-AI)](https://huggingface.co/Wan-AI/)
- [Modelo oficial TI2V-5B en Hugging Face](https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B)
- [Modelo oficial TI2V-5B en ModelScope](https://modelscope.cn/models/Wan-AI/Wan2.2-TI2V-5B)
- [Repositorio GitHub Wan2.2](https://github.com/Wan-Video/Wan2.2)
- [Technical Report (arXiv:2503.20314)](https://arxiv.org/abs/2503.20314)
- [Sitio web oficial](https://wan.video)
- [Blog](https://wan.video/welcome?spm=a2ty_o02.30011076.0.0.6c9ee41eCcluqg)
- [Discord](https://discord.gg/AKNgpMK4Yj)
- [Repositorio Wan2.1](https://github.com/Wan-Video/Wan2.1)
