# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG-MLX-5bit es una cuantizacion en 5 bits para MLX del modelo baidu/Unlimited-SVG, un modelo multimodal de Baidu que convierte una imagen de entrada en un SVG estructurado y editable. El modelo original esta construido sobre DeepSeek-OCR con arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5 B de parametros por token y procesa imagenes de hasta 2048 x 2048 mediante DeepEncoder, que las comprime en 1024 tokens visuales conservando trazos finos, texto pequeno y coordenadas espaciales.

La relevancia de esta version cuantizada radica en que la generacion de SVG completos para imagenes complejas supera con frecuencia los 10 000 tokens, un regimen de contexto largo donde los modelos grandes resultan lentos y costosos. Esta variante de Xylolabs reduce el repositorio a 3,0 GB aplicando cuantizacion afin de 5 bits (grupo 64) solo a los expertos enrutados, manteniendo 8 bits en atencion, expertos compartidos, capa densa inicial, embeddings y cabeza de salida, y BF16 en el codificador visual, el proyector, el router y las normas.

El modelo se distribuye en formato safetensors para la libreria MLX, con licencia MIT y pipeline image-text-to-text. Segun la model card, sobre ocho imagenes de validacion mantiene un 95,21 % de coincidencia top-1 con BF16 y genera SVG validos en 8 de 8 casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en DeepSeek-OCR (codificador visual DeepEncoder + proyector + LLM MoE) |
| Parametros totales | no disponible |
| Parametros activos | aproximadamente 0,5 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 5 bits afin (grupo 64) en expertos enrutados; 8 bits afin (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; BF16 en codificador visual, proyector, router y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG parte de DeepSeek-OCR y se organiza en tres bloques: DeepEncoder, que comprime una imagen de 2048 x 2048 en 1024 tokens visuales preservando detalles finos como texto pequeno, trazos delgados y coordenadas exactas; un proyector; y un LLM de arquitectura MoE que activa alrededor de 0,5 B de parametros por token, lo que reduce el coste de decodificacion en secuencias largas de hasta mas de 10 000 tokens. En esta conversion de Xylolabs, el codificador visual y el proyector se ejecutan en float32 durante la inferencia y el resto de componentes sigue el esquema de cuantizacion mixta descrito en la tabla.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card indica que Baidu recomienda temperatura 0,6 para fotografias y que el script de ejemplo preprocesa la imagen aplanando la transparencia sobre blanco, aplicando la orientacion EXIF y rellenando a un unico lienzo de 2048 x 2048 sobre gris (127, 127, 127) con remuestreo bicubico antes de usar el prompt "<image> SVG:".

## Capacidades

- Generacion de SVG estructurado y editable a partir de una imagen, el caso de uso central del modelo.
- Conversion de fotografias e imagenes de mapa de bits a codigo SVG vectorial.
- Comprension de imagen con detalle fino: texto pequeno, trazos delgados y coordenadas espaciales exactas en imagenes de hasta 2048 x 2048.
- Generacion en regimen de contexto largo, con salidas que superan los 10 000 tokens en imagenes complejas.
- Ejecucion local en Apple Silicon mediante MLX y la libreria mlx-vlm (version 0.8.1).
- Capacidad conversacional declarada en los tags del modelo (conversational).
- No se documentan tool calling, agentes, modo de razonamiento ni capacidades de audio en la informacion disponible.

## Casos de uso

- Vectorizacion de logotipos e iconos: convertir PNG o capturas de baja resolucion en SVG editable para integrarlo en guias de estilo o en un repositorio de diseno, aprovechando que DeepEncoder conserva trazos finos y coordenadas exactas.
- Reproduccion de diagramas tecnicos y esquemas: fotografiar o capturar un diagrama de arquitectura y obtener un SVG que se pueda editar y anotar en documentacion tecnica.
- Digitalizacion de croquis e ilustraciones: pasar una foto de un boceto a SVG para su posterior edicion en Inkscape o Figma, con el modelo ejecutandose localmente en un Mac.
- Generacion de graficos web a partir de capturas: transformar una captura de un grafico o infografia en SVG ligero y escalable para incrustarlo en una pagina sin depender de imagenes de mapa de bits.
- Conversiones por lotes en escritorio: procesar una carpeta de imagenes con el script incluido en el repositorio y obtener un SVG por archivo sin enviar datos a servicios en la nube, gracias a la ventana de 1024 tokens visuales que acelera el preprocesado.
- Prototipado de recursos para interfaces: generar iconografia SVG consistente a partir de referencias visuales en un flujo de trabajo de diseno asistido.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 en mlx-vlm 0.8.1 sobre ocho imagenes de validacion (9 066 tokens SVG con la imagen en contexto; el SVG de la fotografia se trunca en sus primeros 4 000 tokens). Se comparan las cuatro cuantizaciones de Xylolabs:

| Cuantizacion | Tamano | KL divergencia media | Top-1 | SVG validos |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76 % | 8/8 |

La model card menciona metricas adicionales de SSIM y PSNR tras renderizado en los archivos BENCHMARKS.md y accuracy-by-size.csv del repositorio, pero sus valores no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 3,0 GB cuantizado a 5 bits, lo que da una referencia del espacio en disco y en memoria necesario para los pesos.
- Requiere MLX y mlx-vlm 0.8.1, por lo que el despliegue esta orientado a equipos con Apple Silicon (Mac con chip M1 o posterior); no se documentan requisitos de VRAM especificos para GPU NVIDIA.
- No se proporciona una estimacion de VRAM en la informacion disponible; con 3,0 GB de pesos, la memoria de trabajo dependera del grafo de atencion, el cache KV para salidas de mas de 10 000 tokens y la ejecucion del codificador visual y el proyector en float32.
- Opciones de despliegue documentadas: mlx-vlm 0.8.1 con el script unlimited_svg_mlx.py incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Se compara la propia familia de cuantizaciones del mismo modelo, que es la unica alternativa con datos publicados en la informacion disponible:

| Modelo | Tamano | KL | Top-1 | Contexto visual | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29 % | 1024 tokens visuales | MIT | Hugging Face |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94 % | 1024 tokens visuales | MIT | Hugging Face |
| Xylolabs MLX 5-bit (este) | 3,01 GB | 0,010589 | 95,21 % | 1024 tokens visuales | MIT | Hugging Face |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76 % | 1024 tokens visuales | MIT | Hugging Face |

No se dispone de datos de modelos comparables de terceros (por ejemplo, otros vectorizadores de imagen a SVG) en la informacion proporcionada; el modelo base baidu/Unlimited-SVG esta disponible en Hugging Face y ModelScope.

## Limitaciones y advertencias

- El modelo es solo para Apple Silicon: depende de MLX y mlx-vlm 0.8.1, y no hay pesos en otros formatos (GGUF, PyTorch) en este repositorio.
- Las salidas de SVG pueden superar los 10 000 tokens; conviene vigilar el coste de memoria del cache KV en imagenes complejas y truncar si es necesario.
- El preprocesado del script de referencia rellena a una unica vista de 2048 x 2048 sobre fondo gris (127, 127, 127) y aplana la transparencia sobre blanco, lo que puede alterar imagenes con ratios extremos o fondos transparentes.
- La cuantizacion de 5 bits introduce una divergencia KL media de 0,010589 frente a BF16; aunque el 95,21 % de top-1 y los 8/8 SVG validos son buenos en validacion, la fidelidad en imagenes fuera de dominio no esta documentada.
- Los idiomas soportados no estan disponibles, por lo que no puede garantizarse un comportamiento correcto del texto renderizado en idiomas concretos.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- La licencia MIT permite uso comercial, pero debe consultarse el archivo NOTICE del repositorio, que recoge los cambios introducidos en la conversion.
- La evaluacion publicada se limita a ocho imagenes; no hay resultados de benchmarks estandar ni pruebas de produccion a mayor escala.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base baidu/Unlimited-SVG: https://huggingface.co/baidu/Unlimited-SVG
- Cuantizaciones hermanas: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit , https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit , https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-5bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Tensix BFP GPTQ de Xylolabs (logotipos/assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- GitHub de baidu/Unlimited-SVG: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
