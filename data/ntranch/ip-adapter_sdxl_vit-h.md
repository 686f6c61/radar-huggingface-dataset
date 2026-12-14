# NTRanch/ip-adapter_sdxl_vit-h

## Resumen

`ip-adapter_sdxl_vit-h` es un adaptador de imagen para Stable Diffusion XL (SDXL) desarrollado originalmente por Tencent AI Lab dentro del proyecto IP-Adapter. No es un modelo generativo completo, sino un conjunto de pesos adicionales que se acoplan a un UNet de SDXL para permitir la generacion de imagenes condicionada por una imagen de referencia (image prompting), sin necesidad de reentrenar el modelo base. El repositorio analizado es un mirror sin modificaciones del fichero original alojado en `h94/IP-Adapter`.

El adaptador utiliza un codificador visual ViT-H (CLIP ViT-H/14) para extraer embeddings de la imagen de referencia y los inyecta en el cross-attention del UNet mediante capas desacopladas. Esto permite combinar prompts de texto con imagenes de referencia, manteniendo el estilo, la identidad o la composicion visual de la imagen de entrada. Es relevante porque ofrece image prompting de alta fidelidad sobre SDXL con un coste computacional adicional minimo y una licencia permisiva (Apache 2.0).

El fichero pesa aproximadamente 0,7 GB y se distribuye en formato `safetensors`. El mirror no aporta documentacion tecnica adicional ni benchmarks propios; toda la informacion sustantiva proviene del proyecto upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IP-Adapter sobre UNet de SDXL (cross-attention desacoplada) con codificador visual CLIP ViT-H/14 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un adaptador de difusion) |
| Tipos de cuantizacion | no disponible (pesos en precision original, probablemente fp16) |
| Idiomas soportados | no disponible (el condicionamiento textual depende del text encoder de SDXL) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

IP-Adapter introduce un mecanismo de cross-attention desacoplada que separa las claves y valores correspondientes al texto de los correspondientes a la imagen. La imagen de referencia se procesa con un codificador CLIP ViT-H/14, cuyos embeddings se proyectan mediante una red de proyeccion y se inyectan en cada bloque del UNet de SDXL. De este modo, el modelo base permanece congelado y solo se entrena el adaptador, lo que reduce drasticamente el coste de entrenamiento frente a un fine-tuning completo.

La variante `vit-h` se distingue de la `vit-bigG` por usar el codificador ViT-H/14 en lugar de ViT-bigG/14, lo que reduce el tamano del adaptador (~0,7 GB frente a ~2,5 GB de la variante bigG) a costa de una representacion visual algo menos rica. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de pasos, el uso de RLHF/DPO ni innovaciones adicionales mas alla de las propias del proyecto IP-Adapter.

## Capacidades

- Image prompting: generacion de imagenes condicionadas por una imagen de referencia, combinable con prompts de texto.
- Transferencia de estilo: replicar la estetica, paleta o textura de una imagen de referencia.
- Preservacion de identidad: mantener rasgos faciales o de personaje entre generaciones (con las limitaciones propias de IP-Adapter).
- Control de composicion: guiar la estructura espacial a partir de la imagen de referencia.
- Integracion con pipelines de SDXL (Diffusers, ComfyUI, Automatic1111 mediante extensiones).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- Capacidades multilingues: dependen exclusivamente del text encoder de SDXL, no del adaptador.

## Casos de uso

- Generacion de variaciones de producto: a partir de una foto de referencia de un articulo, generar variaciones de fondo, iluminacion o angulo manteniendo la identidad visual del producto, util para catalogos de e-commerce.
- Transferencia de estilo de marca: usar una imagen corporativa de referencia para que todas las creatividades generadas mantengan una paleta y estetica coherentes, integrable en pipelines de marketing automatizado.
- Creacion de personajes consistentes: emplear una imagen de referencia de un personaje para generar ilustraciones en distintos escenarios manteniendo sus rasgos, util en narrativa visual y videojuegos.
- Prototipado de diseno grafico: combinar un mood board (imagen de referencia) con prompts textuales para explorar direcciones creativas rapidamente.
- Restauracion creativa y remix: partir de una imagen antigua o de baja calidad y generar una version estilizada preservando la composicion original.
- Generacion de assets para videojuegos: producir texturas, sprites o concept art condicionados por una referencia visual existente para mantener coherencia artistica en un proyecto.
- Investigacion en difusion condicionada: usar el adaptador como baseline reproducible para experimentos de image prompting sobre SDXL, gracias a su licencia Apache 2.0 y su tamano reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El mirror no incluye metricas propias y la model card remite al proyecto upstream, del que no se aportan cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el adaptador anade ~0,7 GB a los requisitos del pipeline SDXL. Un pipeline SDXL completo en fp16 requiere aproximadamente 10-12 GB de VRAM; con el adaptador, alrededor de 11-13 GB.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para inferencia comoda; RTX 3060 12 GB puede funcionar con optimizaciones.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090), especialmente con `enable_model_cpu_offload` o atencion eficiente.
- Opciones de despliegue: Diffusers (carga directa del adaptador), ComfyUI (nodos IP-Adapter), Automatic1111/Forge mediante extensiones, InvokeAI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Codificador visual | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ip-adapter_sdxl_vit-h (este) | ~0,7 GB | CLIP ViT-H/14 | no aplica | Apache 2.0 | Hugging Face (mirror y upstream) |
| ip-adapter_sdxl (vit-bigG) | ~2,5 GB | CLIP ViT-bigG/14 | no aplica | Apache 2.0 | Hugging Face (h94/IP-Adapter) |
| ip-adapter-plus_sdxl_vit-h | ~0,7 GB | CLIP ViT-H/14 | no aplica | Apache 2.0 | Hugging Face (h94/IP-Adapter) |
| ip-adapter-faceid_sdxl | no disponible | CLIP ViT-H/14 + face encoder | no aplica | Apache 2.0 | Hugging Face (h94/IP-Adapter) |

La variante `vit-h` es la opcion mas ligera del ecosistema IP-Adapter para SDXL; `vit-bigG` ofrece mayor fidelidad a costa de mas VRAM, mientras que `plus` mejora la fidelidad con el mismo tamano y `faceid` esta especializada en preservacion de identidad facial.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autonomo: requiere un checkpoint SDXL compatible y un pipeline de difusion para funcionar.
- La fidelidad de preservacion de identidad facial es limitada; para ese caso conviene usar las variantes FaceID.
- Puede heredar sesgos del codificador CLIP ViT-H/14 y del modelo SDXL subyacente (representaciones estereotipadas de genero, etnia o profesion).
- Riesgo de sobreajuste al estilo de la imagen de referencia, ignorando parcialmente el prompt textual si el peso del adaptador es alto.
- No dispone de documentacion tecnica propia en este repositorio; el mirror no aporta garantias adicionales mas alla de la integridad byte a byte del fichero.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base SDXL tiene su propia licencia (CreativeML Open RAIL++-M) que debe respetarse por separado.
- El contenido generado puede reproducir material protegido si la imagen de referencia lo contiene; la responsabilidad legal recae en el usuario.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria en este mirror concreto.

## Enlaces

- Mirror en Hugging Face: https://huggingface.co/NTRanch/ip-adapter_sdxl_vit-h
- Repositorio upstream: https://huggingface.co/h94/IP-Adapter
- Proyecto IP-Adapter (GitHub): https://github.com/tencent-ailab/IP-Adapter
- Paper IP-Adapter: https://arxiv.org/abs/2308.06721
- Diffusers (documentacion de IP-Adapter): https://huggingface.co/docs/diffusers/using-diffusers/ip_adapter
