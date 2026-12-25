# Xylolabs/Unlimited-SVG-MLX-4bit

## Resumen

Unlimited-SVG-MLX-4bit es una cuantizacion en 4 bits para MLX de Unlimited-SVG, un modelo multimodal desarrollado por Baidu que convierte una imagen de entrada en un SVG estructurado y editable. El modelo se apoya en DeepSeek-OCR como base arquitectonica y combina un codificador visual (DeepEncoder) capaz de comprimir una imagen de 2048 x 2048 en 1024 tokens visuales con una arquitectura de mezcla de expertos (MoE) que activa aproximadamente 0,5B de parametros por token durante la decodificacion.

La relevancia de esta variante concreta reside en que permite ejecutar el modelo en hardware Apple Silicon mediante la libreria MLX, reduciendo el peso del repositorio a 2,7 GB. La cuantizacion aplicada es mixta: 4 bits con grupo de 64 para los expertos enrutados, 8 bits para atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida, y BF16 para el codificador visual, el proyector, el enrutador de expertos y las normalizaciones. Se distribuye bajo licencia MIT, la misma que el modelo original de Baidu.

El desarrollo de esta variante corresponde a Xylolabs, que mantiene tambien las versiones de 5, 6 y 8 bits del mismo modelo. La tarea declarada en el pipeline es image-text-to-text, con generacion de codigo SVG como salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en DeepSeek-OCR (codificador visual DeepEncoder + mezcla de expertos) |
| Parametros totales | no disponible (el tamano del recuento de parametros no esta verificado) |
| Parametros activos | aproximadamente 0,5B por token durante la decodificacion |
| Longitud de contexto | no disponible de forma explicita; el modelo genera SVGs de mas de 10.000 tokens y en la evaluacion se trunca un SVG de fotografia a 4.000 tokens |
| Tipos de cuantizacion | 4 bits con grupo de 64 (expertos enrutados), 8 bits con grupo de 64 (atencion, expertos compartidos, primera capa densa, embeddings, cabeza de salida), BF16 (codificador visual, proyector, enrutador, normalizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors para MLX |

## Arquitectura y entrenamiento

El modelo combina dos componentes principales. En la entrada, DeepEncoder comprime imagenes de 2048 x 2048 en 1024 tokens visuales, preservando detalles finos como texto pequeno, trazos delgados y coordenadas espaciales exactas. En la salida, la arquitectura MoE activa alrededor de 0,5B de parametros por token, lo que reduce el coste computacional en un regimen de contexto largo donde la generacion de un SVG completo puede superar los 10.000 tokens.

La cuantizacion realizada por Xylolabs difiere segun el modulo: los expertos enrutados se cuantizan a 4 bits (grupo de 64), mientras que los modulos mas sensibles (atencion, expertos compartidos, capa densa inicial, embeddings y cabeza de salida) se mantienen a 8 bits, y el codificador visual, proyector, enrutador y normalizaciones permanecen en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo SVG a partir de imagenes: el modelo recibe una imagen y produce un SVG estructurado y editable, con soporte para SVGs de mas de 10.000 tokens.
- Comprension de imagenes: pipeline image-text-to-text con codificacion visual de detalles finos (texto pequeno, trazos delgados, coordenadas espaciales).
- Redibujado de fotografias: Baidu sugiere temperatura 0,6 para entradas fotograficas.
- Generacion conversacional: el modelo esta marcado como conversational.
- Soporte de tool calling y function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: no disponible.

## Casos de uso

- Vectorizacion automatica de logotipos e iconos: se introduce una imagen de logotipo y el modelo genera un SVG editable que puede ajustarse manualmente en herramientas de diseno vectorial, aprovechando la preservacion de trazos delgados del codificador visual.
- Digitalizacion de diagramas y planos tecnicos: el modelo convierte esquemas con texto pequeno y lineas finas en SVG editable, util para reconstruir documentacion tecnica legacy.
- Generacion de activos vectoriales para web en local: al ejecutarse via MLX en Apple Silicon y pesar 2,7 GB, puede integrarse en un flujo de trabajo de desarrolladores que necesitan convertir imagenes en SVG sin depender de servicios externos.
- Redibujado de fotografias como ilustracion vectorial: con temperatura 0,6, las fotografias se transforman en representaciones SVG abstractas o estilizadas, adecuadas para portadas y material grafico.
- Automatizacion de conversion de iconografia en pipelines de diseno: un script basado en `unlimited_svg_mlx.py` puede procesar lotes de imagenes y producir SVGs consistentes para librerias de iconos.
- Reconstruccion de graficos y figuras de articulos o informes: el modelo puede convertir figuras rasterizadas en SVG editable para su posterior correccion o reutilizacion en publicaciones.
- Prototipado rapido de plantillas SVG: dado que el modelo genera estructuras vectoriales extensas, puede servir de base para plantillas que despues se refinan manualmente.

## Benchmarks y rendimiento

La model card incluye una evaluacion comparativa frente a BF16 en `mlx-vlm` 0.8.1, con ocho imagenes reservadas (9.066 tokens SVG con la imagen en contexto; el SVG de fotografia se trunca a sus primeros 4.000 tokens). Se miden divergencia KL media, concordancia top-1 y validez del SVG generado de forma greedy.

| Cuantizacion | Tamano | KL | Top-1 | SVG valido |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29% | 8/8 |
| Xylolabs MLX 6-bit | 3,32 GB | 0,006358 | 95,94% | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21% | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76% | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB, lo que corresponde al peso de los pesos cuantizados en disco.
- El modelo esta pensado para ejecutarse con MLX, por lo que el hardware objetivo es Apple Silicon (chips de la serie M). No se especifica el modelo de chip minimo.
- VRAM unificada estimada: no disponible de forma explicita; el peso de los pesos (2,7 GB) mas el estado de la clave-valor para contextos de mas de 4.000 tokens deberian caber en configuraciones de memoria unificada de 16 GB o superiores, aunque este dato no esta confirmado en la documentacion.
- GPU dedicadas (NVIDIA, AMD): el formato MLX no esta soportado en estas plataformas; no disponible.
- Opciones de despliegue: `mlx-vlm` 0.8.1 con el script `unlimited_svg_mlx.py` incluido en el repositorio, mediante `pip install mlx-vlm==0.8.1 pillow`.
- Latencia y throughput: no disponibles; la model card no proporciona cifras.

## Comparativa con modelos similares

| Modelo | Tamano | Canton de contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-4bit | 2,71 GB | no disponible (soporta SVGs de >10.000 tokens) | KL 0,030217; top-1 92,76%; 8/8 SVG validos | MIT | Hugging Face, MLX |
| Xylolabs/Unlimited-SVG-MLX-5bit | 3,01 GB | no disponible | KL 0,010589; top-1 95,21%; 8/8 SVG validos | MIT | Hugging Face, MLX |
| Xylolabs/Unlimited-SVG-MLX-6bit | 3,32 GB | no disponible | KL 0,006358; top-1 95,94%; 8/8 SVG validos | MIT | Hugging Face, MLX |
| Xylolabs/Unlimited-SVG-MLX-8bit | 3,92 GB | no disponible | KL 0,005305; top-1 96,29%; 8/8 SVG validos | MIT | Hugging Face, MLX |
| baidu/Unlimited-SVG (BF16) | no disponible | no disponible | referencia BF16 | MIT | Hugging Face, ModelScope |

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada notablemente la fidelidad frente a BF16: la divergencia KL sube de 0,005305 (8 bits) a 0,030217 (4 bits) y la concordancia top-1 baja del 96,29% al 92,76%.
- La evaluacion de accuracy se realizo sobre solo ocho imagenes reservadas, por lo que los numeros deben interpretarse con cautela y no garantizan el rendimiento en dominios muy distintos.
- El script de referencia trunca el SVG de fotografia a sus primeros 4.000 tokens durante la evaluacion, lo que implica que las salidas pueden truncarse en casos complejos.
- Se desconoce el soporte multilingue: los idiomas no estan declarados en los metadatos.
- Riesgo de alucinacion: no disponible de forma explicita; no obstante, el modelo genera codigo SVG estructurado que puede contener elementos incorrectos o no presentes en la imagen, requiriendo validacion en produccion.
- Sesgos conocidos: no disponible.
- La ejecucion requiere `mlx-vlm` 0.8.1 y `unlimited_svg_mlx.py`; el uso con otras versiones no esta verificado.
- Al ser una cuantizacion para MLX, no es directaente ejecutable en GPUs NVIDIA ni mediante vLLM o llama.cpp sin conversion adicional.
- Licencia MIT: permite uso comercial, pero conviene revisar el archivo `NOTICE` para conocer los cambios de conversion respecto al modelo original de Baidu.
- El aviso de la model card indica que el alcance del recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio GitHub de Baidu: https://github.com/baidu/Unlimited-SVG
- ModelScope: https://modelscope.cn/models/baidu/Unlimited-SVG
- Blog del proyecto: https://Unlimited-SVG.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/unlimited-svg-mlx-4bit/
- Libreria `mlx-vlm`: https://github.com/Neywa-Labs/mlx-vlm
- Variantes cuantizadas: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit, https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-6bit, https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Benchmarks completos (en el repo): BENCHMARKS.md y accuracy-by-size.csv
