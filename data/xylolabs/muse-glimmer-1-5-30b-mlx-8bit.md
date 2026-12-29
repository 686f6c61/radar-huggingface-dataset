# Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026. La conversión la firma Xylolabs, que aplica cuantización de grupo de tamano 64 con escalas FP16 sobre los pesos del transformer y mantiene los 809 pesos del codificador visual, adaptador y proyeccion en BF16. El resultado ocupa 33,4 GB y se ejecuta con la libreria `mlx-vlm` sobre Apple Silicon.

El modelo original es un transformer causal denso de unos 29,6B de parametros con un codificador perceptivo ViT-G/14 de 1,8B, disenado para flujos agenticos y generacion de codigo con despliegue local eficiente. Admite entradas de texto, imagen y video, y un contexto de mas de 1M de tokens gracias a un patron de atencion local/global repetido con ventana deslizante de 2048.

Es relevante porque combina tres cosas poco frecuentes en la misma ficha: licencia Apache 2.0, multimodalidad nativa y una ventana de contexto superior al millon de tokens en un checkpoint de 30B ejecutable en un Mac de 48 GB o mas. La cuantizacion de 8 bits conserva el 98,26% de acuerdo top-1 con el BF16 original segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador perceptivo (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador visual) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | 8 bits MLX, grupo de 64, escalas FP16; pesos de vision en BF16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repo de 33,5 GB |
| Dimensión oculta | 6656 |
| Capas | 52 |
| Patron de atencion | [Local, Local, Local, Global] repetido; ventana deslizante 2048 |
| Cabezas Q / KV | 32 / 2 (GQA 16:1), dimension de cabeza 128 |
| FFN | SwiGLU, dimension intermedia 19.968 |
| Codificacion posicional | RoPE (θ = 500.000), solo capas locales |
| Codificador visual | ~1,8B, ViT-G/14, 50 capas, ancho 1536, patch 14 |
| Vocabulario | 202.048 (200.000 BPE + 2.048 especiales) |
| Tokens visuales por imagen | maximo 4.096 |
| Modalidades | Entrada: texto, imagen, video; salida: texto |
| Atencion con compuerta | Si |
| Biblioteca | mlx / mlx-vlm |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 52 capas con dimension oculta 6656 y FFN SwiGLU de 19.968 dimensiones intermedias. La atencion alterna bloques locales y globales en el patron [Local, Local, Local, Global], con ventana deslizante de 2048 tokens en las capas locales, y usa atencion con compuerta y GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave-valor). La codificacion posicional RoPE con θ = 500.000 se aplica solo en las capas locales, lo que permite escalar la ventana mas alla del millon de tokens apoyandose en las capas globales para agregar informacion de largo alcance.

El componente multimodal es un codificador perceptivo ViT-G/14 de 50 capas, ancho 1536 y patch de 14, de unos 1,8B de parametros, referenciado en el paper arXiv:2504.13181. En la cuantizacion de Xylolabs los 809 tensores del codificador, adaptador y proyeccion se mantienen en BF16 para no degradar la entrada visual. El entrenamiento usa contenido multimodal de datos publicos, datos de terceros y de los productos y servicios de Meta; la model card esta truncada y no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Si se menciona el uso de destilacion con conciencia de cuantizacion y decodificacion especulativa para acelerar la inferencia local, pero sin cifras publicadas en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con trazas de razonamiento mas cortas que la version 1.0.
- Generacion y edicion de codigo, orientada a flujos agenticos complejos.
- Uso de herramientas: llamadas a funciones y secuencias de tool-call mas concisas que reducen el coste computacional.
- Entrada multimodal: imagenes y video, con hasta 4096 tokens visuales por imagen.
- Contexto largo sostenido de 1M+ tokens para tareas de codigo y agentes de larga duracion.
- Decodificacion especulativa para acelerar la inferencia en hardware de consumo compatible.
- Idiomas: no disponibles en la informacion proporcionada.
- Salida solo de texto: el modelo no genera imagenes ni audio.

## Casos de uso

- Revisio de codigo sobre repositorios grandes: con 1M+ tokens de contexto se puede cargar un arbol de codigo completo, los diffs de un PR y el historial de issues en un unico prompt para pedir un analisis de impacto cruzado sin trocear manualmente.
- Agentes de navegacion y automatizacion: el soporte de tool calling y las trazas de herramienta compactas reducen el numero de tokens por paso, lo que baja coste y latencia en bucles agenticos que ejecutan decenas de llamadas seguidas.
- Asistente de escritorio con captura de pantalla en macOS: al estar en MLX y ejecutarse en Apple Silicon, se puede integrar en una app local que recibe capturas (imagen) y devuelve texto sin enviar datos a un servicio externo.
- Analisis de video y transcripcion asistida: la entrada de video permite resumir tutoriales tecnicos, detectar cambios visuales entre fotogramas o generar documentacion a partir de grabaciones de productos.
- Atencion al cliente multimodal: un flujo que combina el contexto largo para recuperar el historial completo del cliente con la entrada de imagenes para interpretar capturas de error o fotos de productos.
- Modificacion de codigo en pipelines de CI/CD: integrado en un runner con GPU o Mac Studio, el modelo puede revisar fallos de build, proponer parches y verificar con salida estructurada, sin salir de la red interna.
- Prototipado en portatiles con memoria unificada: con la variante de 8 bits en 33,4 GB cabe en un Mac de 48 GB o mas, lo que permite desarrollo sin conexion y sin facturas de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente al BF16, medidas sobre WikiText-2, chat y texto reservado (troceado de 512 tokens):

| Cuantizacion | Pesos (GB) | KL media | Top-1 medio | Notas |
|---|---:|---:|---:|---|
| Xylolabs MLX 3-bit | 16,033 | 0,124522 | 87,11% | por debajo de 4,5 bpw; para entornos con poca memoria |
| Xylolabs MLX 4-bit | 19,514 | 0,036091 | 93,13% | |
| Xylolabs MLX 6-bit | 26,478 | 0,004168 | 97,79% | |
| Xylolabs MLX 8-bit (esta ficha) | 33,441 | 0,001223 | 98,26% | |

## Requisitos de hardware

- Memoria recomendada por el autor: Apple Silicon con 48 GB o mas de memoria unificada.
- El repo pesa 33,5 GB, de modo que 8 bits encaja en Mac de 48 GB y deja margen para contexto y tokens visuales; en 36 GB es ajustado y en 32 GB no es viable con el codificador en BF16.
- GPU recomendadas: Apple Silicon (M-series Pro/Max/Ultra con 48 GB+). El autor menciona mediciones de accuracy realizadas sobre NVIDIA GB10, pero la ejecucion de esta build es MLX, por lo que el despliegue natural es en Mac.
- Modelos de cuantizacion mas baja del mismo autor (4 bits, 19,5 GB; 3 bits, 16,0 GB) permiten ejecutar en Mac de 24-32 GB con perdida apreciable de fidelidad (93,13% y 87,11% de top-1 respectivamente).
- Despliegue: `mlx-vlm` y `mlx-lm`; no hay conversiones GGUF, vLLM ni TGI de esta build publicadas en la informacion disponible.
- Latencia y throughput: no disponibles; el autor solo afirma que la decodificacion especulativa acelera la inferencia en hardware de consumo compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-8bit (Xylolabs) | ~29,6B (incluye vision) | 1M+ | Apache 2.0 | Apple Silicon (MLX) | 8 bits, 33,4 GB, codificador en BF16 |
| Muse-Glimmer-1.5-30B-MLX-4bit (Xylolabs) | ~29,6B | 1M+ | Apache 2.0 | Apple Silicon (MLX) | 19,5 GB, 93,13% top-1 frente a BF16 |
| Muse-Glimmer-1.5-30B-MLX-3bit (Xylolabs) | ~29,6B | 1M+ | Apache 2.0 | Apple Silicon (MLX) | 16,0 GB, 87,11% top-1 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Apache 2.0 | Generica | Precision completa, mayor huella de memoria |

No se dispone en la informacion proporcionada de alternativas de otros fabricantes para comparar parametros ni rendimiento.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre evaluaciones de sesgo; los datos de entrenamiento provienen en parte de productos y servicios de Meta, con el sesgo asociado.
- Riesgo de alucinacion: como cualquier LLM de 30B, puede inventar referencias y codigo; no hay publicadas tasas de alucinacion ni de adherencia a citas.
- Idiomas: la informacion no detalla que idiomas estan cubiertos de forma fiable.
- Contexto: 1M+ tokens anunciado, pero no hay evaluaciones publicadas de recuperacion en aguja dentro de la informacion disponible; los bloques locales de 2048 con RoPE solo en capas locales pueden degradar el uso preciso de posiciones muy alejadas.
- Licencia: pesos originales Apache 2.0, con un `USAGE_POLICY.md` adicional que conviene revisar antes de un despliegue comercial. Los checkpoints cuantizados tienen copyright de Jiyong Youn (hletrd) y Xylolabs Inc.
- La cuantizacion es solo para MLX y Apple Silicon: no portar el checkpoint directamente a CUDA ni esperar equivalencia de rendimiento con el BF16 en otras plataformas.
- Los pesos de vision (809 tensores) estan en BF16, asi que el ahorro de memoria de los 8 bits no aplica al codificador visual.
- El recuento de parametros del repo (30B en el nombre) no esta verificado por la plataforma; las cifras de VRAM se derivan del tamano del repo, no del nombre.
- La model card original esta truncada, por lo que puede faltar informacion sobre datos de entrenamiento, idiomas y evaluaciones.
- La libreria `mlx-vlm` y el soporte de Muse Glimmer 1.5 en motores upstream son recientes; la propia model card advierte de que la integracion nativa aun no estaba disponible en el momento de publicacion.

## Enlaces

- [Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit en Hugging Face](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-MLX-8bit)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Coleccion Muse Glimmer 1.5](https://huggingface.co/collections/meta-models/muse-glimmer-15)
- [Guia de inicio de Muse Glimmer 1.5](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md)
- [Model Zoo run guide de Xylolabs](https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mlx-8bit/)
- [Neywa-Labs/mlx-vlm (GitHub)](https://github.com/Neywa-Labs/mlx-vlm)
- [Paper del codificador perceptivo (arXiv:2504.13181)](https://arxiv.org/abs/2504.13181)
- [Paper adicional referenciado (arXiv:2609.19969)](https://arxiv.org/abs/2609.19969)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
