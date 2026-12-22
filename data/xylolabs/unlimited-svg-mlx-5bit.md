# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG-MLX-5bit es una cuantizacion en 5 bits para la libreria MLX de `baidu/Unlimited-SVG`, un modelo multimodal imagen-a-texto entrenado para redibujar cualquier imagen como un SVG estructurado y editable. La cuantizacion la firma Xylolabs y esta pensada para ejecutarse en Apple Silicon mediante `mlx-vlm` 0.8.1, con el objetivo de hacer viable el despliegue local de un generador de SVG de largo alcance.

El modelo base parte de DeepSeek-OCR y aplica dos ideas para atacar el cuello de botella de los SVG largos (que superan con facilidad los 10.000 tokens): por un lado, el codificador visual DeepEncoder comprime una imagen completa de 2048 x 2048 en solo 1024 tokens de vision, conservando texto pequeno, trazos finos y coordenadas exactas; por otro, la arquitectura es un MoE que activa aproximadamente 0,5B parametros por token, lo que permite sostener generacion en tiempo real mas alla de los 10.000 tokens.

Esta variante concreta aplica cuantizacion afin de 5 bits (grupo 64) a los expertos enrutados y de 8 bits (grupo 64) a atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida, manteniendo el codificador visual, el proyector, el router de expertos y las normalizaciones en BF16. El repositorio ocupa 3,0 GB y la licencia es MIT, igual que el modelo original de Baidu.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en DeepSeek-OCR (codificador visual DeepEncoder + transformer MoE) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | aproximadamente 0,5B por token (segun la model card del modelo base) |
| Longitud de contexto | no disponible (el modelo genera SVG de mas de 10.000 tokens) |
| Tipos de cuantizacion | 5-bit affine grupo 64 en expertos enrutados; 8-bit affine grupo 64 en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en codificador visual, proyector, router y normalizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `baidu/Unlimited-SVG`, construida sobre DeepSeek-OCR. El componente visual, DeepEncoder, comprime una imagen de 2048 x 2048 en 1024 tokens de vision, reduciendo drasticamente el prefijo visual antes de que empiece la decodificacion. El decodificador es un transformer de mezcla de expertos que activa solo unos 0,5B parametros por token, de modo que un prefijo visual minimo se combina con un computo activo disperso.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la informacion proporcionada no los incluye. La innovacion destacable documentada es la combinacion de compresion visual agresiva y computo MoE disperso para sostener generacion de secuencias muy largas (mas de 10.000 tokens) en un modelo compacto y desplegable localmente.

La cuantizacion de Xylolabs es una conversion post-entrenamiento: los expertos enrutados pasan a 5 bits y el resto de modulos densos a 8 bits, mientras que el codificador visual, el proyector, el router y las normalizaciones se conservan en BF16 para limitar la perdida de precision en las partes mas sensibles.

## Capacidades

- Generacion de SVG a partir de una imagen: la entrada es una imagen y la salida es un documento SVG estructurado y editable.
- Comprension de imagen-texto (pipeline `image-text-to-text`), con preservacion de texto pequeno, trazos finos y coordenadas espaciales exactas.
- Generacion de secuencias largas: el modelo base sostiene generacion en tiempo real mas alla de los 10.000 tokens.
- Conversacion multimodal (etiqueta `conversational` en el Hub).
- Ejecucion local en Apple Silicon mediante MLX y `mlx-vlm`.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Vectorizacion automatica de logotipos y marcas: se introduce un PNG o JPG del logotipo y el modelo devuelve un SVG editable que puede retocarse en Illustrator o Inkscape sin redibujar a mano.
- Conversion de diagramas tecnicos y esquemas a SVG: gracias a la compresion a 1024 tokens de vision que conserva texto pequeno y trazos finos, el modelo puede reconstruir diagramas de bloques o esquemas de circuitos como SVG con etiquetas legibles.
- Digitalizacion de iconografia para interfaces: un pipeline por lotes puede convertir capturas de iconos en SVG limpios para un sistema de diseno, reduciendo el trabajo manual de redibujado.
- Recreacion de ilustraciones y fotografias como SVG artistico: la model card de Baidu sugiere `--temperature 0.6` para fotografias, lo que indica uso en conversion estilizada de imagenes complejas.
- Prototipado rapido de graficos en entornos de diseno: al ejecutarse localmente en Apple Silicon con MLX, permite iterar sobre un SVG generado sin depender de APIs externas ni enviar imagenes a la nube.
- Extraccion de graficos de documentos escaneados: el modelo puede tomar una figura de un PDF renderizada a imagen y devolverla como SVG vectorial para publicaciones o informes.
- Automatizacion de activos vectoriales en CI: al ser un modelo compacto con licencia MIT, puede integrarse en scripts de build que regeneren recursos SVG a partir de imagenes fuente.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a BF16 en `mlx-vlm` 0.8.1 sobre ocho imagenes de evaluacion (9.066 tokens SVG con la imagen en contexto; la fotografia SVG se trunca a sus primeros 4.000 tokens). La columna "Valid SVG" cuenta salidas greedy que cierran la etiqueta SVG y parsean como XML.

| Cuantizacion | Tamano | KL media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para metricas completas y valores de SSIM/PSNR tras renderizar los SVG.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio de pesos ocupa 3,0 GB, por lo que la inferencia en 5 bits requiere del orden de 3-4 GB de memoria unificada, mas el espacio de trabajo para el codificador visual en float32 y la cache KV durante secuencias largas.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (series M1, M2, M3 y M4). No es un formato pensado para GPU NVIDIA.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con al menos 8 GB de memoria unificada; 16 GB o mas da margen para secuencias largas.
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en formato MLX.
- Latencia y throughput: no disponibles de forma numerica; la model card del modelo base afirma generacion en tiempo real mas alla de 10.000 tokens gracias a los aproximadamente 0,5B parametros activos.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MLX-5bit | ~0,5B | no disponible | MIT | MLX safetensors | Hugging Face |
| Unlimited-SVG-MLX-8bit | ~0,5B | no disponible | MIT | MLX safetensors | Hugging Face |
| Unlimited-SVG-MLX-4bit | ~0,5B | no disponible | MIT | MLX safetensors | Hugging Face |
| baidu/Unlimited-SVG (BF16) | ~0,5B | no disponible | MIT | safetensors | Hugging Face, ModelScope |

Las alternativas directas son las otras cuantizaciones de la misma familia y el modelo base de Baidu. La 5-bit ocupa un punto intermedio: 3,01 GB frente a 2,71 GB (4-bit) y 3,92 GB (8-bit), con una KL de 0,010589 que la situa mas cerca de la 6-bit que de la 4-bit. No se conocen en la informacion disponible otros modelos comparables de vectorizacion imagen-a-SVG.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: como modelo generativo de SVG, puede producir elementos, textos o coordenadas que no corresponden exactamente a la imagen de entrada; la evaluacion publicada mide fidelidad frente a BF16, no correccion semantica del SVG.
- Limitaciones de contexto: la longitud de contexto no esta documentada; en la evaluacion, la fotografia SVG se trunca a sus primeros 4.000 tokens, lo que sugiere que las imagenes muy complejas pueden exceder la ventana disponible.
- Limitaciones de idioma: no se documentan idiomas soportados; el texto pequeno dentro de las imagenes puede degradarse en idiomas no latinos.
- Restricciones de licencia: MIT, permisiva para uso comercial, tanto en esta cuantizacion como en el modelo base de Baidu.
- Caveats para produccion: los pesos son exclusivamente MLX, por lo que no se ejecutan en GPU NVIDIA sin conversion; requiere `mlx-vlm` 0.8.1 y el script `unlimited_svg_mlx.py`; el codificador visual y el proyector deben ejecutarse en float32; el recuento de parametros del Hub no esta verificado; el modelo tiene 352 descargas y 0 likes, por lo que su validacion en produccion es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Modelo base en ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Repositorio de codigo de Baidu: https://github.com/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-5bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
