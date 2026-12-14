# Xylolabs/Unlimited-SVG-MLX-5bit

## Resumen

Unlimited-SVG MLX 5-bit es una cuantizacion en formato MLX del modelo baidu/Unlimited-SVG, desarrollada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text especializado en convertir imagenes en graficos vectoriales SVG: recibe una imagen como entrada y genera codigo SVG como salida. El modelo base lo publica Baidu y emplea una arquitectura de mezcla de expertos (MoE), segun indican las etiquetas del repositorio.

La relevancia de esta version concreta reside en su formato: pesos cuantizados a 5 bits para MLX, la libreria de computacion tensorial de Apple, lo que permite ejecutar el modelo en hardware Apple Silicon con un tamano de repositorio de 3,0 GB. Frente al modelo base en bfloat16, la cuantizacion reduce drasticamente el espacio en disco y la memoria necesaria, manteniendo una fidelidad alta respecto a la salida original segun las metricas de divergencia KL publicadas por el autor de la cuantizacion.

La ficha se centra en esta variante cuantizada. Los datos sobre arquitectura interna, composicion del entrenamiento y benchmarks academicos del modelo base no estan disponibles en la informacion proporcionada; solo se documentan las especificaciones de cuantizacion, el procedimiento de inferencia y las metricas de fidelidad de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas; transformer multimodal con codificador de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits afina (grupo 64) en expertos enrutados; 8 bits afina (grupo 64) en atencion, expertos compartidos, primera capa densa, embeddings y cabeza de salida; bfloat16 en codificador de vision, proyector, enrutador de expertos y normas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repositorio | 3,0 GB |
| Modelo base | baidu/Unlimited-SVG |
| Pipeline | image-text-to-text |
| Entrada de imagen | 2048 x 2048, un unico parche, relleno en gris (127, 127, 127), remuestreo bicubico, sin teselas |
| Prompt | `<image> SVG:` |
| Decodificacion | voraz (greedy), hasta 30.000 tokens |
| Temperatura sugerida | 0 a 0,3 para diagramas, graficos y CAD; 0,5 a 0,8 para fotografias |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base baidu/Unlimited-SVG es un modelo de mezcla de expertos (MoE) con capacidad multimodal de entrada de imagen y salida de texto, concretamente SVG. La variante aqui descrita no reentrena el modelo, sino que cuantiza los pesos: los expertos enrutados se almacenan a 5 bits con cuantizacion afina de grupo 64, mientras que la atencion, los expertos compartidos, la primera capa densa, los embeddings y la cabeza de salida se mantienen a 8 bits. El codificador de vision, el proyector, el enrutador de expertos y las capas de normalizacion permanecen en bfloat16 para preservar la calidad de la representacion visual y del enrutamiento.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion del modelo base. El procedimiento de inferencia documentado incluye el aplanado de transparencia sobre blanco, la aplicacion de la orientacion EXIF, el relleno de la imagen a una vista unica de 2048 x 2048 sobre gris con remuestreo bicubico y sin teselas, y la ejecucion del codificador de vision y el proyector en float32. La generacion es voraz y puede extenderse hasta 30.000 tokens, un limite elevado coherente con la longitud tipica de un SVG complejo.

## Capacidades

- Conversion de imagen a SVG: genera codigo vectorial a partir de una imagen de entrada.
- Generacion de texto multimodal: el pipeline image-text-to-text permite producir descripciones o codigo a partir de la imagen.
- Manejo de diagramas, graficos y dibujos tecnicos (CAD), con temperatura recomendada baja para favorecer la precision estructural.
- Manejo de fotografias, con temperatura recomendada mas alta.
- Salida estructurada en formato SVG, valida como XML en las pruebas publicadas.
- Soporte de conversacion segun la etiqueta conversational del repositorio.
- Capacidad de tool calling: no disponible.
- Capacidad de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision adicional o audio: no disponible (solo se documenta entrada de imagen y salida SVG/texto).

## Casos de uso

- Vectorizacion automatizada de logotipos y marcas: el modelo recibe el raster del logotipo y devuelve un SVG editable, lo que permite a los equipos de diseno reutilizar y escalar el material sin redibujar a mano.
- Conversion de diagramas tecnicos a SVG: con temperatura entre 0 y 0,3, el modelo es adecuado para reconstruir esquemas, planos y diagramas de flujo como graficos vectoriales limpios y escalables.
- Digitalizacion de graficos y tablas en documentos: a partir de capturas de graficos de barras, lineas o tartas, el modelo puede generar el SVG correspondiente para incorporarlo a informes o paginas web.
- Generacion de activos vectoriales para web: los SVG generados se integran directamente en front-ends, con la ventaja de ser escalables y ligeros frente a imagenes raster.
- Vectorizacion de bocetos y dibujos CAD: el modelo esta pensado para reconstruir geometria de planos y croquis tecnicos como trazados vectoriales, util en flujos de ingenieria y arquitectura.
- Procesamiento por lotes en pipelines de diseno: al ejecutarse sobre MLX en Apple Silicon con un peso de 3,0 GB, permite desplegar la conversion imagen-SVG en estaciones de trabajo Mac sin GPU dedicada de gran tamano.
- Prototipado rapido de iconografia: para equipos que necesitan variantes vectoriales de iconos a partir de referencias raster, el modelo acelera la iteracion de diseno.

## Benchmarks y rendimiento

El autor de la cuantizacion publica metricas de fidelidad respecto a la salida en bfloat16, calculadas sobre los SVG de ocho imagenes reservadas (9.066 tokens, con la imagen en contexto; el SVG de la fotografia se trunca en sus primeros 4.000 tokens). La columna "SVG valido" cuenta las salidas voraces que cierran y se parsean como XML.

| Variante | Tamano | KL media | Top-1 | SVG valido |
|---|---:|---:|---:|---:|
| MLX 5-bit (esta ficha) | 3,02 GB | 0,0106 | 95,2 % | 8/8 |
| MLX 8-bit | 3,932 GB | 0,005305 | 96,29 % | 8/8 |
| MLX 4-bit | 2,721 GB | 0,030217 | 92,76 % | 8/8 |
| MLX BF16 | 6,68 GB | - | - | 7/8 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,0 GB, por lo que la inferencia requiere en torno a 3 GB de memoria para los pesos, mas el overhead del runtime MLX, el codificador de vision en float32 y los estados de atencion durante la generacion de hasta 30.000 tokens.
- Hardware objetivo: Apple Silicon mediante MLX; no esta pensado para GPU NVIDIA en este formato.
- GPU recomendadas: no disponible (el formato MLX esta orientado a chips Apple M-series).
- Cabe en hardware de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (8 GB o mas recomendable).
- Opciones de despliegue: mlx-vlm 0.8.1 junto con el script unlimited_svg_mlx.py incluido en el repositorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar entre las distintas cuantizaciones de la misma familia, no con modelos de la competencia.

| Variante | Tamano | KL media | Top-1 | SVG valido | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| MLX 5-bit | 3,02 GB | 0,0106 | 95,2 % | 8/8 | MIT | MLX safetensors |
| MLX 8-bit | 3,932 GB | 0,005305 | 96,29 % | 8/8 | MIT | MLX safetensors |
| MLX 4-bit | 2,721 GB | 0,030217 | 92,76 % | 8/8 | MIT | MLX safetensors |
| MLX BF16 | 6,68 GB | - | - | 7/8 | MIT | MLX safetensors |

Comparativa con modelos alternativos de la misma categoria (conversion imagen a SVG): no disponible.

## Limitaciones y advertencias

- El modelo es una cuantizacion: introduce una divergencia respecto al bfloat16 (KL media 0,0106, top-1 95,2 %), por lo que la salida puede diferir del modelo original en detalles finos.
- El limite de 30.000 tokens de generacion acota la complejidad maxima del SVG producido; imagenes muy detalladas pueden truncarse.
- La entrada se procesa como una unica vista de 2048 x 2048 sin teselas, lo que puede penalizar imagenes de resolucion muy alta o con detalles pequenos.
- La decodificacion voraz y la temperatura baja recomendada para diagramas reducen la diversidad; para fotografias se sugiere subir la temperatura, lo que aumenta el riesgo de artefactos.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado; como modelo generativo, puede producir geometria o texto inexistente en la imagen.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia MIT, que permite uso comercial segun los terminos de la licencia del modelo base; el archivo LICENSE corresponde al modelo base y los cambios se listan en NOTICE.
- El despliegue esta ligado a mlx-vlm 0.8.1 y al script incluido; cambios de version pueden romper la compatibilidad.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-5bit
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-4bit
- Variante MLX BF16: https://huggingface.co/Xylolabs/Unlimited-SVG-MLX-bf16
- Comparativa completa: BENCHMARKS.md en el repositorio del modelo
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
