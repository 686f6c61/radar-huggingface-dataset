# Wolf3119/teset-flux-3-image-klein-FP8

## Resumen

FLUX 3 Image Klein es un modelo de difusion de pesos abiertos de 5,6 mil millones de parametros (solo el transformer de imagen) desarrollado por Black Forest Labs, disenado para generacion texto-a-imagen y edicion de imagenes en un unico modelo. Acepta un prompt y hasta 10 imagenes de referencia, y devuelve una imagen, cubriendo generacion pura, edicion con una referencia y composiciones multi-referencia con el mismo checkpoint. Utiliza Qwen3-VL-4B-Instruct como codificador de texto, que es un componente separado del transformer de imagen.

La ficha que nos ocupa, `Wolf3119/teset-flux-3-image-klein-FP8`, es una cuantizacion no oficial del checkpoint destilado de 16 pasos de FLUX 3 Image Klein, publicada por el usuario Wolf3119 y orientada a inferencia con huella de memoria reducida mediante Unsloth Desktop. El transformer cuantizado ocupa 6,44 GB frente a los 11,1 GB del modelo en bf16, con una degradacion medida de LPIPS 0,035-0,036 frente al original. El codificador de texto y el VAE no se modifican en la version principal y deben tomarse del repositorio oficial de Black Forest Labs, aunque este repo tambien incluye variantes cuantizadas del codificador.

Es relevante ahora porque permite ejecutar un modelo de generacion y edicion de imagenes de ultima generacion en GPUs de consumo con VRAM limitada, manteniendo una fidelidad visual cercana al modelo original, y porque la licencia FLUX Kommunity permite uso no comercial con una excepcion de salida comercial para usuarios cualificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (modelo de imagen) + codificador de texto Qwen3-VL-4B-Instruct + VAE de imagen |
| Parametros totales | 5.548.681.984 (transformer de imagen; el codificador de texto es adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no usa ventana de contexto de texto) |
| Tipos de cuantizacion | FP8 e4m3 (escala de peso por fila, activacion dinamica por token), INT8 (peso por fila, activacion dinamica por token), INT8 weight-only con rotacion ConvRot para el codificador de texto |
| Idiomas soportados | Ingles (en) |
| Licencia | FLUX Kommunity License (no comercial con excepcion de salida comercial para usuarios cualificados) |
| Formato de pesos | safetensors (single-file de diffusers) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion de 5,6 mil millones de parametros para generacion y edicion de imagenes, con un codificador de texto Qwen3-VL-4B-Instruct y un autoencoder de imagen (VAE) en bf16. El checkpoint destilado (Klein) esta entrenado para 16 pasos de inferencia sin guia (guidance), mientras que la variante Base, no destilada, usa 50 pasos con guidance 3,5 y esta pensada para fine-tuning, LoRA y research. El modelo base soporta generacion texto-a-imagen, edicion con una referencia y composicion multi-referencia (hasta 10 imagenes) en el mismo modelo, ademas de cajas delimitadoras en el prompt sobre una rejilla de 0 a 1000 para colocar, recolorear, mover, reemplazar o eliminar elementos.

Esta version concreta es una cuantizacion post-entrenamiento realizada por Wolf3119 con herramientas de Unsloth. El transformer se cuantiza a FP8 e4m3 o INT8 con escalas de peso por fila y activaciones dinamicas por token; el codificador de texto tiene variantes INT8 weight-only con rotacion ConvRot (embedding y vision tower en bf16) y FP8 e4m3 con cast por capas. La evaluacion de fidelidad frente a bf16 reporta LPIPS (alex) medio de 0,036 para FP8 y 0,035 para INT8 en el transformer, y SSIM de 0,948 y 0,946 respectivamente; para el codificador de texto, LPIPS 0,017 (INT8 ConvRot) y 0,038 (FP8). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de un prompt en ingles.
- Edicion de imagenes con una imagen de referencia (image-to-image).
- Composicion multi-referencia con hasta 10 imagenes de entrada.
- Colocacion de elementos mediante cajas delimitadoras en el prompt (rejilla 0-1000), con recoloreado, movimiento, reemplazo o eliminacion.
- Renderizado de texto dentro de las imagenes generadas.
- Inferencia destilada en 16 pasos sin guia, adecuada para despliegue de baja latencia.
- Cuantizacion FP8 e INT8 para reducir la huella de memoria del transformer de 11,1 GB a 6,44 GB.
- Integracion con Unsloth Desktop para carga pre-cuantizada sin descargar bf16 ni cuantizar al vuelo.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Generacion de imagenes de producto para comercio electronico: el modelo produce fotografias de estudio a partir de un prompt descriptivo, como el ejemplo de la model card de una lata de te cilindrica sobre fondo gris, con control de composicion mediante cajas delimitadoras.
- Edicion de imagenes de marketing con referencias: se parte de una imagen de referencia y se aplican cambios de color, posicion o sustitucion de elementos mediante el prompt, sin reentrenar el modelo.
- Composicion multi-referencia para diseno grafico: combinar hasta 10 imagenes de entrada (productos, fondos, personajes) en una sola escena coherente, util para mockups y creatividades publicitarias.
- Renderizado de texto en imagenes: generacion de carteles, etiquetas o banners con texto legible dentro de la imagen, aprovechando la capacidad de text rendering del modelo.
- Prototipado rapido en GPUs de consumo: la version cuantizada de 6,44 GB permite ejecutar el modelo en tarjetas con 8-12 GB de VRAM para iterar prompts y composiciones sin acceso a infraestructura de datacenter.
- Investigacion en cuantizacion de modelos de difusion: el repo publica metricas LPIPS y SSIM frente a bf16 para FP8 e INT8, lo que sirve como referencia reproducible para evaluar esquemas de cuantizacion.
- Edicion interactiva de imagenes en aplicaciones de escritorio: la carga pre-cuantizada en Unsloth Desktop evita la descarga del checkpoint bf16 y la cuantizacion en tiempo de ejecucion, reduciendo el tiempo de arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de difusion de imagenes. La model card proporciona metricas de fidelidad de la cuantizacion frente al modelo bf16:

| Componente | Esquema | LPIPS (alex) medio / max vs bf16 | SSIM vs bf16 |
|---|---|---|---|
| Transformer | FP8 e4m3 | 0,036 / 0,220 | 0,948 |
| Transformer | INT8 | 0,035 / 0,248 | 0,946 |
| Codificador de texto (Qwen3-VL-4B-Instruct) | INT8 ConvRot | 0,017 / 0,098 | 0,974 |
| Codificador de texto (Qwen3-VL-4B-Instruct) | FP8 e4m3 | 0,038 / 0,220 | 0,945 |

Las metricas del codificador de texto se evaluan contra el codificador bf16 con el transformer bf16, por lo que miden solo el codificador. El VAE permanece en bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: el transformer cuantizado ocupa 6,44 GB en disco; sumando el codificador de texto (5,25 GB en INT8 ConvRot o 5,61 GB en FP8) y el VAE en bf16, el total en memoria ronda los 12-13 GB, aunque la carga puede ser secuencial y el pico depende del pipeline de diffusers.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, encaja en GPUs de consumo de gama alta (RTX 4090 de 24 GB) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas de 16-24 GB; en tarjetas de 8-12 GB requeriria descargar componentes o usar offloading, dato no confirmado en la documentacion.
- Opciones de despliegue: diffusers (libreria declarada), Unsloth Desktop (carga pre-cuantizada documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de este tipo.
- Latencia y throughput estimados: no disponibles. El checkpoint destilado usa 16 pasos de inferencia sin guia, lo que reduce el coste frente a los 50 pasos de la variante Base.

## Comparativa con modelos similares

| Modelo | Parametros (transformer) | Contexto / pasos | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX 3 Image Klein (bf16, oficial) | 5,6B | 16 pasos, sin guia | Referencia bf16 | FLUX Kommunity License | Hugging Face, BFL API |
| FLUX 3 Image Klein Base | 5,6B | 50 pasos, guidance 3,5 | No disponible | FLUX Kommunity License | Hugging Face |
| Esta version FP8/INT8 (Wolf3119) | 5,6B | 16 pasos, sin guia | LPIPS 0,035-0,036 vs bf16; SSIM 0,946-0,948 | FLUX Kommunity License | Hugging Face (repo comunitario) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generacion de imagenes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo de difusion entrenado con datos web, es esperable sesgo en la representacion de personas y culturas, pero no hay datos concretos.
- Riesgo de alucinacion visual: el modelo puede generar elementos inexistentes o deformaciones, especialmente en texto renderizado y composiciones multi-referencia complejas; no se aportan tasas de fallo.
- Limitaciones de idioma: solo ingles (en); los prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: FLUX Kommunity License permite uso no comercial y ofrece una excepcion de salida comercial para usuarios cualificados sujeta a sus terminos; es necesario revisar `LICENSE.md` antes de uso comercial.
- Cuantizacion: la version FP8/INT8 introduce diferencias frente a bf16 (LPIPS medio 0,035-0,036, maximo hasta 0,248 en INT8), por lo que no es identica al modelo oficial.
- Repositorio comunitario: publicado por Wolf3119 con 0 descargas y 0 likes en el momento de la consulta; no es un release oficial de Black Forest Labs.
- Dependencia de componentes externos: el codificador de texto y el VAE deben tomarse del repo oficial `black-forest-labs/flux-3-image-klein` si no se usan las variantes cuantizadas incluidas.
- Cajas delimitadoras: guian colocacion y escala, pero no restringen los pixeles a una mascara dura, por lo que el resultado no es determinista en la posicion exacta.
- No apta para fine-tuning: el checkpoint destilado esta pensado para generacion y edicion; para fine-tuning o LoRA se indica la variante Base.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Wolf3119/teset-flux-3-image-klein-FP8
- Modelo base oficial: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Variante Base para fine-tuning: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Codigo de inferencia en GitHub: https://github.com/black-forest-labs/flux-3-image-klein
- Variantes FP8 oficiales: https://huggingface.co/black-forest-labs/flux-3-image-klein/tree/main/variants/fp8r
- Variantes NVFP4 oficiales: https://huggingface.co/black-forest-labs/flux-3-image-klein/tree/main/variants/nvfp4
- Unsloth (GitHub): https://github.com/unslothai/unsloth/
- Unsloth (documentacion): https://docs.unsloth.ai/
- Unsloth (Discord): https://discord.gg/unsloth
