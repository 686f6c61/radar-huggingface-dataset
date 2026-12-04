# typealias/Kandinsky-ImageSR-2.0-MLX

## Resumen

Kandinsky-ImageSR-2.0-MLX es una version cuantizada y adaptada a MLX (el framework de Apple para silicio propio) del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, desarrollado originalmente por Kandinsky Lab. La adaptacion la firma el usuario typealias y su objetivo es ejecutar restauracion y escalado de imagen en iPhone, iPad y Mac aprovechando el kernel Metal fusionado `quantizedMatmul` de MLX, sin necesidad de GPU dedicada ni de servidores en la nube.

El modelo parte de un transformer DiT (Diffusion Transformer) de 7,4 GiB en BF16, con modulacion horneada y 50 bloques DiT, que se usa junto al VAE de 16 canales de FLUX.1-schnell para codificar y decodificar imagenes. La aportacion tecnica principal es la aplicacion de una pre-rotacion ortogonal Regular Hadamard `H_256` (ConvRot) antes de cuantizar, lo que aplana los valores atipicos por canal y permite bajar a 4, 3 e incluso precision mixta 3/4 bits con perdidas de calidad medibles y contenidas.

Se ofrecen tres checkpoints cuantizados (2,1 GiB en Q4, 1,8 GiB en mixto Q3/Q4 y 1,7 GiB en Q3) que soportan restauracion a resolucion nativa (x1) y superresolucion x2 y x4 en los 9 niveles de creatividad calibrados (0 a 8, con 26 pasos de tiempo horneados). Es relevante porque demuestra que un modelo de difusion de superresolucion de calidad puede correr de forma local en hardware Apple consumer con un peso de menos de 2,2 GiB, algo poco habitual en esta categoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con modulacion horneada, 50 bloques DiT, acoplado a VAE FLUX.1-schnell de 16 canales |
| Parametros totales | no disponible (peso BF16 original de 7,4 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | 4-bit affine (g64), 3-bit affine (g64), mixta 3-bit FFN / 4-bit atencion, todas con pre-rotacion ConvRot H_256 |
| Idiomas soportados | no disponible (modelo de imagen, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX (transformer-mlx-q4-convrot, transformer-mlx-q3q4-mixed-convrot, transformer-mlx-q3-convrot, flux1-schnell-vae) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Diffusion Transformer con modulacion horneada (baked modulation) que opera sobre representaciones latentes de 16 canales producidas por el `AutoencoderKL` de FLUX.1-schnell. El transformer consta de 50 bloques DiT con atencion y FFN; la model card menciona 300 proyecciones visuales cuantizadas en total. El modelo soporta restauracion a resolucion nativa (x1) y superresolucion x2 y x4, con 9 niveles de creatividad (0 a 8) y 26 pasos de tiempo horneados en la tabla de modulacion temporal.

La innovacion tecnica de esta adaptacion es ConvRot: antes de cuantizar, las filas de pesos se pre-rotan con la matriz ortogonal Regular Hadamard `H_256` (`H_4^{⊗4} / 16`), lo que aplana los valores atipicos por canal del DiT y mejora sustancialmente la precision de la cuantizacion. La rotacion se aplica tambien a las activaciones en tiempo de inferencia, de modo que el producto se ejecuta directamente en el kernel Metal fusionado `quantizedMatmul` de MLX sin buffers BF16 transitorios. Cada checkpoint incluye un tensor marcador `convrot_groupsize = [256]`. Ciertas capas se mantienen en mayor precision: `visual_embeddings.in_layer`, `out_layer.out_layer`, `query_norm`, `key_norm` y `visual_modulation_table` en BF16; `time_embed_table`, `xattn_bias_table` y `out_layer.modulation.out_layer` en FP32. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO), que corresponden al modelo base de Kandinsky Lab.

## Capacidades

- Restauracion de imagen a resolucion nativa (x1) y superresolucion x2 y x4.
- Control de "creatividad" en 9 niveles (0 a 8) con 26 pasos de tiempo horneados, lo que permite ajustar el equilibrio entre fidelidad al original y detalle generado.
- Ejecucion nativa en MLX y MLX Swift, pensada para iPhone, iPad y Mac con aceleracion Metal.
- Cuantizacion mixta configurable: atencion en 4 bits y FFN en 3 bits en el checkpoint mixto, para minimizar huella de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de imagen, no de lenguaje.
- No tiene capacidades multilingues ni de texto; su dominio es exclusivamente visual.
- Compatible con el VAE de FLUX.1-schnell (16 canales, BF16, Apache-2.0) incluido en el repositorio.

## Casos de uso

- Restauracion de fotos antiguas o de baja resolucion en el dispositivo: el checkpoint Q4 (2,1 GiB) permite escalar x2 o x4 imagenes de 512x512 a 1024x1024 o 2048x2048 en un iPhone o iPad sin enviar datos a la nube, preservando la privacidad.
- Escalado de miniaturas y assets en apps iOS/macOS: integrable via MLX Swift para aumentar la resolucion de imagenes de catalogo o galeria en tiempo de visualizacion, con latencia controlada por el kernel Metal fusionado.
- Preprocesado para pipelines de vision por computador: usar la salida x2/x4 como entrada de modelos de deteccion o segmentacion que se benefician de mayor resolucion, ejecutando todo el pipeline localmente en Apple Silicon.
- Edicion fotografica profesional en Mac: restaurar recortes o zonas ampliadas de una fotografia antes de imprimir, ajustando el nivel de creatividad para controlar cuanto detalle se inventa frente al original.
- Prototipado e investigacion en difusion de superresolucion: el repositorio ofrece tres niveles de cuantizacion con metricas PSNR/MAE/MSE frente a BF16, lo que facilita estudiar el impacto de ConvRot y de la precision mixta en un entorno reproducible.
- Aplicaciones de realidad aumentada o visualizacion en iOS: escalar texturas o frames capturados por la camara en el propio dispositivo, sin round-trip a servidor, gracias al peso reducido (1,7-2,1 GiB) y a la ejecucion Metal.
- Distribucion de contenido de bajo ancho de banda: enviar imagenes comprimidas o de baja resolucion y restaurarlas en el cliente con el modelo, reduciendo el trafico de red en apps moviles.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo sobre una fotografia real (`promo_poster.png`, 512x512 a 1024x1024, x2, Creatividad 4, con VAE encode de FLUX.1-schnell, 50 bloques DiT y decode) frente al transformer BF16 original de 7,4 GiB:

| Fichero | Cuantizacion | Tamano | PSNR RGB vs BF16 | MAE (/255) | MSE |
|---|---|---|---|---|---|
| transformer-mlx-q4-convrot.safetensors | ConvRot H_256 + 4-bit MLX affine (g64) en las 300 proyecciones | 2,1 GiB | 38,24 dB | 1,67 | 9,74 |
| transformer-mlx-q3q4-mixed-convrot.safetensors | ConvRot H_256 + mixta: 4-bit atencion (Q/K/V/O), 3-bit FFN (in/out) | 1,8 GiB | 34,43 dB | 2,60 | 23,47 |
| transformer-mlx-q3-convrot.safetensors | ConvRot H_256 + 3-bit MLX affine (g64) en las 300 proyecciones | 1,7 GiB | 33,48 dB | 2,96 | 29,21 |
| flux1-schnell-vae.safetensors | VAE FLUX.1-schnell 16 canales (BF16) | 160 MiB | exacto | 0,00 | 0,00 |

Mejora atribuida a ConvRot frente a cuantizacion MLX sin rotacion:

| Configuracion | PSNR sin ConvRot | PSNR con ConvRot | Mejora | Reduccion MSE |
|---|---|---|---|---|
| Q4 (g64) | 36,96 dB | 38,24 dB | +1,28 dB | -26% |
| Q3/Q4 mixta (g64) | 30,90 dB | 34,43 dB | +3,53 dB | -56% |

No se han publicado en la informacion disponible resultados de benchmarks estandar de superresolucion (PSNR/SSIM/LPIPS sobre datasets como Set5, Set14, Urban100 o DIV2K) ni comparaciones con otros modelos de la categoria.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el transformer cuantizado ocupa entre 1,7 y 2,1 GiB, mas 160 MiB del VAE en BF16, mas activaciones y buffers intermedios. Con el modelo base BF16 original se requieren al menos 7,4 GiB solo para pesos.
- GPU recomendadas: hardware Apple Silicon con soporte Metal y MLX (chips M-series en Mac, A-series recientes en iPhone/iPad). No se mencionan GPUs NVIDIA o AMD, ya que la adaptacion es especifica de MLX.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon y en iPhone/iPad compatibles con MLX Swift, dado el tamano reducido de los checkpoints.
- Opciones de despliegue: MLX (Python) y MLX Swift para apps nativas iOS/macOS. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que la ejecucion usa el kernel Metal fusionado `quantizedMatmul` sin buffers BF16 transitorios, lo que reduce overhead de memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-MLX (esta ficha) | DiT de superresolucion cuantizado para MLX | 1,7-2,1 GiB (Q3-Q4) | x1/x2/x4, 9 niveles de creatividad | MIT | Hugging Face, MLX/MLX Swift |
| Kandinsky-ImageSR-2.0 (base) | DiT de superresolucion BF16 | 7,4 GiB | x1/x2/x4 | MIT | Hugging Face |
| FLUX.1-schnell (VAE usado aqui) | VAE de 16 canales para difusion | 160 MiB (VAE) | no aplica (codificador) | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de superresolucion (por ejemplo Real-ESRGAN, SwinIR o variantes de Stable Diffusion upscalers) en parametros, contexto o rendimiento medido, por lo que esa comparativa se indica como no disponible.

## Limitaciones y advertencias

- Modelo especializado en imagen: no procesa texto, no soporta tool calling, agentes ni razonamiento multi-paso. No debe evaluarse como un LLM.
- La superresolucion con niveles de creatividad altos puede generar detalle inventado (alucinacion visual) no presente en la imagen original; conviene usar niveles bajos cuando la fidelidad sea critica.
- Las metricas reportadas (PSNR 33-38 dB frente a BF16) se midieron sobre una unica fotografia (`promo_poster.png`) a 512x512 con x2 y Creatividad 4; no hay evidencia de generalizacion a otros dominios (retratos, texto, ilustracion, imagenes medicas).
- El checkpoint Q3 (1,7 GiB) presenta la mayor perdida (33,48 dB, MAE 2,96), por lo que para produccion se recomienda el Q4 o el mixto salvo que la memoria sea muy restrictiva.
- Dependencia de MLX y Apple Silicon: no es portable a CUDA ni a CPU generica sin reimplementacion; el ecosistema de despliegue es mas limitado que el de otros formatos.
- Licencia MIT para el transformer, pero el VAE incluido es de FLUX.1-schnell bajo Apache-2.0; hay que cumplir ambas licencias en la redistribucion.
- No se detallan sesgos del modelo base ni composicion del dataset de entrenamiento original, por lo que no es posible evaluar sesgos demograficos o culturales.
- El repositorio tiene muy pocas descargas (2) y ningun "like" en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad; conviene verificar la integridad de los pesos antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typealias/Kandinsky-ImageSR-2.0-MLX
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- VAE de origen (FLUX.1-schnell): https://huggingface.co/black-forest-labs/FLUX.1-schnell
