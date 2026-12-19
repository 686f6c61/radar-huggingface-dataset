# Xylolabs/Unlimited-SVG-MLX-bf16

## Resumen

Unlimited-SVG MLX BF16 es una conversion a formato MLX en precision bfloat16 del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo image-text-to-text especializado en convertir imagenes en codigo SVG. Lo publica Xylolabs, que redistribuye los pesos originales de Baidu adaptados para ejecutarse en Apple Silicon mediante la libreria MLX y el paquete mlx-vlm. El modelo recibe una imagen como entrada y genera un SVG como salida, resolviendo la tarea de vectorizacion automatica de imagenes (diagramas, graficos, CAD y fotografias) sin necesidad de pipelines de vision por computador especificos.

Arquitectonicamente es un modelo Mixture-of-Experts (MoE) con un codificador de vision y un proyector multimodal, con 3.336.106.240 parametros totales segun los metadatos del Hub. Esta version BF16 ocupa 6,7 GB en el repositorio y mantiene la precision original del modelo base, sirviendo como referencia de calidad frente a las variantes cuantizadas del mismo autor (8-bit, 5-bit y 4-bit). Su relevancia actual radica en que permite ejecutar localmente en Mac un modelo de generacion de SVG de hasta 30.000 tokens de salida, con licencia MIT y sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (codificador de vision + proyector + modelo de lenguaje MoE); etiqueta `deepseekocr` en el Hub |
| Parametros totales | 3.336.106.240 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (esta version); el autor publica tambien variantes 8-bit, 5-bit y 4-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base baidu/Unlimited-SVG emplea una arquitectura Mixture-of-Experts con un componente de vision que procesa la imagen de entrada y un proyector que la integra en el espacio del modelo de lenguaje. En esta conversion MLX, el codificador de vision y el proyector se ejecutan en float32 mientras que el resto de los pesos permanece en bfloat16, tal como los almacena el modelo base. El pipeline declarado es image-text-to-text y la etiqueta `deepseekocr` sugiere una arquitectura inspirada en los modelos OCR multimodales de DeepSeek, aunque no se dispone de detalles adicionales sobre la composicion exacta del backbone.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del autor de la conversion indica que el modelo genera hasta 30.000 tokens en decodificacion greedy, lo que implica una ventana de contexto de salida considerable para producir SVG complejos. El script de inferencia preprocesa la imagen aplanando la transparencia sobre blanco, aplicando la orientacion EXIF y redimensionando con reescalado bicubico a una vista unica de 2048 x 2048 sobre fondo gris (127, 127, 127), sin teselado, con el prompt `<image> SVG:`.

## Capacidades

- Generacion de codigo SVG a partir de imagenes: el modelo recibe una imagen y produce un documento SVG como texto.
- Procesamiento multimodal image-text-to-text con codificador de vision integrado.
- Generacion de secuencias largas: hasta 30.000 tokens en decodificacion greedy, adecuada para SVG detallados.
- Control de temperatura recomendado por Baidu: 0 a 0,3 para diagramas, graficos y CAD; 0,5 a 0,8 para fotografias.
- Ejecucion local en Apple Silicon mediante MLX y mlx-vlm 0.8.1.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo thinking, audio u otras capacidades multilingues.

## Casos de uso

- Vectorizacion de diagramas tecnicos: el modelo convierte capturas de diagramas de flujo o esquemas en SVG editable, usando temperatura baja (0-0,3) para mantener fidelidad estructural.
- Conversion de graficos y charts a SVG: a partir de una imagen de un grafico de barras o lineas, el modelo genera el SVG correspondiente, util para reconstruir visualizaciones en documentacion o informes.
- Digitalizacion de planos CAD: con temperatura baja, el modelo puede transformar imagenes de planos o esquemas de ingenieria en SVG vectorial, aprovechando su capacidad de generar hasta 30.000 tokens para capturar detalles finos.
- Trazado de logotipos e iconos: para fotografias o imagenes con temperatura media (0,5-0,8), el modelo produce SVG que pueden editarse posteriormente en herramientas de diseno vectorial.
- Automatizacion de pipelines de documentacion: integrado via mlx-vlm en un script local, permite procesar lotes de imagenes y generar archivos SVG sin depender de APIs externas.
- Prototipado en Mac sin GPU dedicada: al ejecutarse en MLX sobre Apple Silicon con 6,7 GB de pesos BF16, es viable en equipos con memoria unificada suficiente para desarrollo y pruebas locales.
- Reconstruccion de ilustraciones para publicacion web: la salida SVG es escalable y ligera, adecuada para sustituir imagenes raster en sitios web.

## Benchmarks y rendimiento

La model card del autor de la conversion publica una comparativa de precision entre las variantes cuantizadas de Xylolabs, medida como divergencia KL media respecto a MLX BF16 y acuerdo top-1 sobre los SVG de ocho imagenes de validacion (9.066 tokens, con la imagen en contexto; el SVG de la fotografia se corta en sus primeros 4.000 tokens). La columna "Valid SVG" cuenta las salidas greedy que cierran y parsean como XML valido.

| Cuantizacion | Tamano | KL | Top-1 | Valid SVG |
|---|---:|---:|---:|---:|
| Xylolabs MLX BF16 | 6,67 GB | referencia | referencia | 7/8 |
| Xylolabs MLX 8-bit | 3,92 GB | 0,005305 | 96,29 % | 8/8 |
| Xylolabs MLX 5-bit | 3,01 GB | 0,010589 | 95,21 % | 8/8 |
| Xylolabs MLX 4-bit | 2,71 GB | 0,030217 | 92,76 % | 8/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 6,7 GB solo para los pesos BF16, mas el codificador de vision y el proyector en float32 y la memoria de activaciones; en la practica se recomienda al menos 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo esta empaquetado para MLX, por lo que su entorno nativo son los chips de Apple (series M1, M2, M3 y M4). No se ha validado en GPUs NVIDIA segun la informacion disponible.
- Cabe en equipos consumer Apple Silicon con 16 GB o mas de memoria unificada; las variantes 8-bit (3,92 GB) y 4-bit (2,71 GB) reducen el requisito y pueden ejecutarse en configuraciones de 8-12 GB.
- Opciones de despliegue: mlx-vlm 0.8.1 con el script unlimited_svg_mlx.py incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-MLX-bf16 | 3.336.106.240 (MoE) | no disponible | 7/8 SVG validos en el conjunto de validacion del autor | MIT | Hugging Face, formato MLX |
| Xylolabs/Unlimited-SVG-MLX-8bit | 3.336.106.240 (MoE) | no disponible | KL 0,005305; top-1 96,29 %; 8/8 SVG validos | MIT | Hugging Face, formato MLX |
| Xylolabs/Unlimited-SVG-MLX-4bit | 3.336.106.240 (MoE) | no disponible | KL 0,030217; top-1 92,76 %; 8/8 SVG validos | MIT | Hugging Face, formato MLX |
| baidu/Unlimited-SVG | no disponible | no disponible | modelo base de referencia | MIT | Hugging Face, formato original |

No se dispone de informacion sobre modelos comparables de otros autores para la tarea especifica de generacion de SVG a partir de imagenes.

## Limitaciones y advertencias

- La conversion BF16 obtiene 7/8 SVG validos en el conjunto de validacion del autor, frente a 8/8 de las variantes cuantizadas; conviene validar la salida XML en produccion.
- El modelo esta empaquetado exclusivamente para MLX, por lo que no es directamente ejecutable en GPUs NVIDIA ni en entornos CUDA sin conversion adicional.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni comportamiento multilingue.
- Riesgo de alucinacion en la reconstruccion de detalles visuales: la generacion de hasta 30.000 tokens puede producir elementos SVG que no correspondan exactamente a la imagen de entrada.
- El preprocesado impone una vista unica de 2048 x 2048 sin teselado, lo que puede perder detalle en imagenes de alta resolucion o con relaciones de aspecto extremas.
- La licencia MIT permite uso comercial, pero el archivo LICENSE corresponde al modelo base de Baidu y los cambios de la conversion se documentan en NOTICE; conviene revisar ambos antes de redistribuir.
- No hay datos publicados sobre latencia, throughput ni requisitos de memoria medidos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante 5-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Comparativa completa: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16/blob/main/BENCHMARKS.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
