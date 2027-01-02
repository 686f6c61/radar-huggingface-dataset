# qoqoro/RedrawSVG-Peel6JC-EMA-l075

## Resumen

RedrawSVG-Peel6JC-EMA-l075 es un modelo multimodal de vision a texto especializado en la conversion de diagramas, graficos e ilustraciones tecnicas en raster a marcado SVG editable. Lo desarrolla el usuario qoqoro y se publica en Hugging Face con pesos ya fusionados (decoder Peel6JC EMA y proyector de vision combinados a escala 0.75), lo que permite su uso sin adaptadores externos ni repositorios adicionales.

El modelo resuelve un problema muy concreto: reconstruir estructura, rutas, marcadores y geometria de interseccion en diagramas tecnicos como SVG limpio, en lugar de limitarse a una descripcion textual de la imagen. Es relevante porque el pipeline incluye runtime de inferencia optimizado con Triton y CUDA Graphs (con fallback a PyTorch puro), pulido de SVG para restaurar el aspect ratio, fuentes Inter en WOFF2 y un script `infer.py` listo para ejecutar.

Con 3.336.106.240 parametros totales y un repositorio de 6,7 GB, es un modelo de gran tamano orientado a GPU con precision `bfloat16` (unos 7 GB para pesos y 10-12 GB en total incluyendo KV cache y la pasada de vision a 2048 px). La model card no detalla arquitectura interna, longitud de contexto, idiomas ni licencia comercial concreta mas alla de `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (multimodal vision-to-text con decoder tipo MoE segun la referencia al backend "fast MoE"; detalles internos no disponibles) |
| Parametros totales | 3.336.106.240 |
| Parametros activos | No disponible (la model card menciona backend MoE, sin cifra de parametros activos) |
| Longitud de contexto | No disponible (se recomienda `max_new_tokens=6000` para la salida SVG) |
| Tipos de cuantizacion | No disponible (solo se documenta `bfloat16`) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (`model-00001-of-000001.safetensors`), con codigo de modelado personalizado (`custom_code`) y tokenizer incluido |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo combina un decoder "Peel6JC EMA" con un proyector de vision, fusionados en un unico conjunto de pesos `bfloat16` a escala 0.75. El runtime propio (`v5_runtime/`) implementa un backend "fast MoE + CUDA Graph" con kernels Triton; la propia model card hace referencia a un backend MoE, aunque no se publica la configuracion de expertos, el numero de capas ni la dimension del modelo. El proceso de vision opera a 2048 px de resolucion de entrada y posteriormente un modulo (`svg_polish.py`) restaura el letterboxing para conservar el aspect ratio del original.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF o DPO, ni innovaciones de decodificacion mas alla del runtime optimizado. La model card menciona una evaluacion de desarrollo interna con un Mean IoU de 0.65713 sobre un conjunto de 27 diagramas empleado para seleccion de checkpoint, no un benchmark retenido. Existe un repositorio base sin fusionar, `qoqoro/RedrawSVG-Base-V5`, destinado a remezcla con LoRA o adaptadores y a entrenamiento adicional.

## Capacidades

- Generacion de marcado SVG limpio y editable a partir de imagenes raster de diagramas, graficos e ilustraciones tecnicas.
- Reconstruccion de fidelidad estructural: rutas, estaciones o nodos, marcadores y geometria de intersecciones.
- Pipeline multimodal image-to-text con prompt recomendado `<image> SVG:`.
- Runtime de inferencia optimizado con backend Triton/CUDA Graphs y fallback automatico a PyTorch de referencia.
- Postprocesado integrado opcional: pulido de SVG (`--no-polish`) y sustitucion de fuentes Inter WOFF2 (`--no-fonts`).
- Control de muestreo configurable (`temperature`, `top_p`, `seed`, `max_new_tokens`).
- Carga estandar via `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio, thinking mode ni multilingues especificas.

## Casos de uso

- Digitalizacion de diagramas de red o de infraestructura: dado un PNG de un esquema de red, generar el SVG editable con nodos, conexiones y etiquetas para incorporarlo a documentacion tecnica.
- Reconstruccion de diagramas de transporte publico: convierte mapas en raster en SVG con rutas y marcadores de estacion, escenario que la propia comparativa visual del autor evalua.
- Migracion de graficos heredados a formatos vectoriales: digitalizar figuras de papers o manuales antiguos en baja resolucion y obtener SVG escalables sin perdida.
- Edicion automatica de figuras en documentacion: sustituir texto, colores o etiquetas tras generar el SVG y reutilizarlo en pipelines de documentacion como Sphinx o Docusaurus.
- Generacion de activos vectoriales para interfaces: a partir de capturas de sketch o wireframes en raster, producir SVG de partida editables en Figma o Inkscape.
- Automatizacion de catalogado de diagramas tecnicos: insertar el modelo en un pipeline batch que procese carpetas de imagenes y emita ficheros `.svg` mediante `infer.py diagram.png -o diagram.svg`.
- Prototipado de pipelines de redibujado en investigacion: usar el repositorio base `RedrawSVG-Base-V5` para experimentar con LoRA o fine-tuning sobre dominios especificos.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Mean IoU | 0.65713 | 27 diagramas internos de desarrollo | Conjunto de seleccion de checkpoint, no un benchmark retenido |
| Comparativas visuales | Cualitativa | 4 diagramas lado a lado | Columna 3 de la imagen `assets/comparison.png` corresponde a este modelo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 7 GB para pesos en `bfloat16`; entre 10 y 12 GB en total segun la model card, considerando KV cache y pasada de vision a 2048 px.
- GPU recomendadas: no se especifica lista de GPU, pero el modelo cabe con margen en RTX 3090, RTX 4090, L40S, A6000, A100 y H100. En GPUs de 10-12 GB (3060 12 GB, 4070 Ti 12 GB) el uso es ajustado.
- Consumer GPU: si cabe en tarjetas de 12 GB o superiores; con 8 GB es improbable en `bfloat16` y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: `infer.py` (backend `fast` con Triton/CUDA Graphs o `reference` en PyTorch puro) y carga via `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisitos adicionales: Linux con PyTorch y Triton para el backend acelerado; en entornos sin Triton el script cae automaticamente al backend de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedrawSVG-Peel6JC-EMA-l075 | 3.336.106.240 | No disponible | Mean IoU 0.65713 en 27 diagramas internos | other | Hugging Face, pesos fusionados |
| RedrawSVG-Base-V5 | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face, pesos base sin fusionar para remezcla |
| Otros modelos vision-to-SVG | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de terceros en la busqueda realizada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion estructural: en diagramas densos, regiones translucidas superpuestas o etiquetas pequenas pueden desplazarse de posicion o color; se recomienda verificar el SVG generado contra la imagen original.
- El Mean IoU de 0.65713 corresponde a un conjunto de desarrollo interno de 27 diagramas usado para seleccion de checkpoint, no a un benchmark retenido; no debe extrapolarse como rendimiento general.
- Limitaciones de contexto e idioma: no documentadas; no se publica la ventana de contexto ni la lista de idiomas soportados.
- Licencia `other`: no se detallan los terminos concretos en la model card, por lo que el uso comercial requiere revisar los archivos de licencia del repositorio antes de desplegar.
- Los pesos ya incluyen el adaptador Peel6JC EMA fusionado: no aplicar de nuevo el adaptador sobre este repositorio; para remezcla o fine-tuning usar `RedrawSVG-Base-V5`.
- El backend acelerado depende de Triton/CUDA Graphs en Linux; en otros entornos el rendimiento cae al backend de referencia sin aceleracion documentada.
- El pico de VRAM debe dimensionarse contando la pasada de vision a 2048 px, superior a un LMM tipico de menor resolucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qoqoro/RedrawSVG-Peel6JC-EMA-l075
- Repositorio base para remezcla: https://huggingface.co/qoqoro/RedrawSVG-Base-V5
- Imagen de comparativa visual citada en la model card: `assets/comparison.png` dentro del repositorio del modelo.
