# netprojects/WeMM-Ecom-35B-A3B-MLX-8bit

## Resumen

WeMM-Ecom-35B-A3B-MLX-8bit es la conversion a formato MLX, con cuantizacion de 8 bits, del modelo multimodal WeMM-Ecom-35B-A3B desarrollado por Tencent (WeChat Vision). Se trata de un modelo vision-lenguaje especializado en comercio electronico, afinado a partir de Qwen3.5, que procesa imagenes de producto, multiples imagenes simultaneas y video junto con texto, en chino e ingles. Esta build concreta la publica el usuario netprojects y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-vlm.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.107 millones de parametros totales y aproximadamente 3.000 millones activos por token (40 capas, 256 expertos, 8 activos por token). Incorpora un encoder de vision y soporta modo de razonamiento hibrido: el pensamiento esta activado por defecto y puede desactivarse por peticion mediante el parametro `enable_thinking`. Su relevancia radica en ser una alternativa local para Mac con memoria unificada amplia, orientada a tareas de e-commerce donde se necesita leer imagenes y video ademas de texto.

La build de 8 bits ocupa 37,7 GB en disco y mantiene un 98,8% de coincidencia en el siguiente token respecto a los pesos bf16 originales de Tencent, con un KL medio de 0,0026. La licencia es Apache-2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje) basado en Qwen3.5; 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 35.107.181.936 (35,1B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (afin, group size 64); existen builds de 6 y 4 bits del mismo autor |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con componente de vision, afinado por Tencent (WeChat Vision) a partir de Qwen3.5 (Qwen Team, Alibaba Cloud). La configuracion MoE consta de 40 capas, 256 expertos y 8 expertos activos por token, lo que resulta en unos 3.000 millones de parametros activos sobre un total de 35.107 millones. Incluye un encoder de vision que permite procesar imagenes individuales, lotes de varias imagenes y video, junto con entradas de texto.

El modelo soporta razonamiento hibrido: un modo de pensamiento activado por defecto (que genera primero el razonamiento y luego la respuesta) y un modo instruct que lo desactiva. Segun la model card, Tencent reporta mejoras medias de +3,92 puntos sobre Qwen3.5-35B-A3B, +3,36 sobre Qwen3.6-35B-A3B y +8,22 sobre MiniCPM-V-4.7-35B-A3B en 28 benchmarks de e-commerce distribuidos en 8 escenarios, ademas de +0,17 sobre Qwen3.5-35B-A3B en 64 benchmarks generales. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes de producto, multiples imagenes y video junto con instrucciones de texto.
- Modo de pensamiento hibrido: razonamiento explicito activado por defecto, desactivable por peticion con `enable_thinking`.
- Comprension de producto: identifica articulos, colores, precios y atributos a partir de imagenes (verificado en las pruebas de la build con una camiseta azul y una etiqueta de precio).
- Comparacion entre imagenes: describe diferencias entre dos imagenes del mismo producto (por ejemplo, variantes de color).
- Capacidades multilingues limitadas a chino e ingles.
- Generacion de contenido comercial: titulos de producto, puntos de venta y descripciones.
- Servicio mediante API compatible con OpenAI a traves de `mlx_vlm.server`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de fichas de producto: a partir de una imagen, el modelo redacta titulos y puntos de venta en chino o ingles, como demuestra el ejemplo de la model card con `mlx_vlm.generate`.
- Comparacion de listados duplicados: con dos imagenes de entrada y el modo de pensamiento activado, el modelo analiza si dos anuncios corresponden al mismo producto y explica las diferencias, util para moderacion de marketplaces.
- Catalogacion automatica de inventario: procesar lotes de imagenes de producto para extraer atributos (color, tipo, precio visible) y poblar bases de datos de catalogo.
- Analisis de video de producto: al soportar video ademas de imagenes, puede resumir o describir el contenido de videos demostrativos de articulos.
- Atencion al cliente basada en imagen: el cliente envia una foto y el modelo responde en chino o ingles identificando el producto y sus caracteristicas, desplegado mediante la API compatible con OpenAI de `mlx_vlm.server`.
- Prototipado local en Mac: investigadores y desarrolladores pueden probar flujos de vision-lenguaje de e-commerce sin infraestructura cloud, gracias a la build MLX de 8 bits para Apple Silicon.
- Traduccion y localizacion de contenido comercial entre chino e ingles, apoyandose en el modo instruct para respuestas directas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados por tarea en la informacion disponible. La model card unicamente recoge agregados reportados por Tencent:

| Comparacion | Metrica | Diferencia |
|---|---|---|
| Frente a Qwen3.5-35B-A3B | Media en 28 benchmarks de e-commerce (8 escenarios) | +3,92 |
| Frente a Qwen3.6-35B-A3B | Media en 28 benchmarks de e-commerce | +3,36 |
| Frente a MiniCPM-V-4.7-35B-A3B | Media en 28 benchmarks de e-commerce | +8,22 |
| Frente a Qwen3.5-35B-A3B | Media en 64 benchmarks generales | +0,17 |

Fidelidad de la cuantizacion respecto a los pesos bf16 originales (medida por el autor de la build con 10 prompts en ingles y chino, 346 posiciones):

| Build | Tamano | Mismo siguiente token | KL medio | Memoria pico (test de imagen) |
|---|---|---|---|---|
| 6 bits (recomendada) | 29,1 GB | 98,8% | 0,0053 | 28,1 GB |
| 8 bits | 37,7 GB | 98,8% | 0,0026 | 36,2 GB |
| 4 bits | 20,4 GB | 94,5% | 0,0265 | 20,1 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: la build de 8 bits requiere unos 36,2 GB de memoria pico en el test de imagen; el repositorio ocupa 37,7 GB en disco.
- Plataforma objetivo: Apple Silicon con memoria unificada; el autor verifico en un MacBook Pro M5 Max de 128 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable directamente, ya que el formato MLX esta pensado para Apple Silicon; para GPUs NVIDIA habria que recurrir al modelo original en bf16 o a otras cuantizaciones.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; la build de 6 bits (28,1 GB pico) es la recomendada por el autor para equilibrar tamano y fidelidad, y la de 4 bits (20,1 GB pico) para equipos con menos memoria.
- Opciones de despliegue: mlx-vlm (CLI y Python), `mlx_vlm.server` con API compatible con OpenAI, y soporte de LM Studio segun los tags del repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-35B-A3B (este, MLX 8 bits) | 35,1B | ~3B | No disponible | Apache-2.0 | Hugging Face (build MLX) |
| Qwen3.5-35B-A3B | 35B (MoE) | ~3B | No disponible | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE) | ~3B | No disponible | No disponible | Hugging Face |
| MiniCPM-V-4.7-35B-A3B | 35B (MoE) | ~3B | No disponible | No disponible | Hugging Face |

Segun los datos de Tencent, WeMM-Ecom-35B-A3B supera a Qwen3.5-35B-A3B (+3,92), Qwen3.6-35B-A3B (+3,36) y MiniCPM-V-4.7-35B-A3B (+8,22) en la media de benchmarks de e-commerce, y se situa ligeramente por encima de Qwen3.5-35B-A3B (+0,17) en benchmarks generales. No se dispone de datos de contexto ni de licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte de castellano ni de otras lenguas.
- Es un modelo especializado en e-commerce; su rendimiento en dominios generales es practicamente identico al de Qwen3.5-35B-A3B (+0,17), por lo que no aporta ventaja fuera de ese ambito.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente al leer precios o atributos poco legibles en imagenes.
- Los benchmarks reportados son cifras del autor original (Tencent) y no han sido verificados de forma independiente en la informacion disponible.
- La build esta limitada a Apple Silicon (MLX); no es directamente desplegable en GPUs NVIDIA sin conversion.
- El modo de pensamiento consume mas tokens (hasta 4096 en el ejemplo del autor); conviene desactivarlo para respuestas rapidas.
- No se especifica la longitud de contexto maxima, lo que dificulta planificar cargas con entradas largas o multiples imagenes.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el archivo LICENSE de Tencent y el NOTICE con la atribucion a Tencent y al Qwen Team.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-8bit
- Modelo base original: https://huggingface.co/tencent/WeMM-Ecom-35B-A3B
- Build de 6 bits: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-6bit
- Build de 4 bits: https://huggingface.co/netprojects/WeMM-Ecom-35B-A3B-MLX-4bit
