# themes12/Pappim-Ministral3-3B

## Resumen

Pappim-Ministral3-3B (ᨻᩢ᩠ᨷᨻᩥᨾᩛ᩺ / พับพิมพ์) es un modelo vision-lenguaje de 3B parametros especializado en OCR de linea sobre libros impresos historicos en escritura Tai Tham (Lanna, rango Unicode U+1A20-U+1AAF), publicados entre 1896 y 1964 en el norte de Tailandia. Lo desarrolla el autor independiente themes12 y parte del modelo base mistralai/Ministral-3-3B-Instruct-2512-BF16, sobre el que se aplica un fine-tuning LoRA de pila completa (vision ViT, patch merger y decoder de lenguaje) fusionado en pesos bfloat16 autonomos.

El modelo resuelve un problema muy concreto: la transcripcion fiel de tipografia movil historica en escritura Lanna, un dominio con escasisima cobertura en los modelos multimodales generalistas. Su salida es de doble cabeza en una sola pasada: una transcripcion diplomatica 1:1 de los glifos impresos (que actua como cadena de pensamiento visual) y una normalizacion canonica a Unicode Tai Tham moderno con la gramatica C-M-V-T-F y NFC, que alcanza un 100 % de validez gramatical segun la model card.

Es relevante ahora porque forma parte de la familia Pappim (junto a variantes de 2B, 4B y 27B) y porque demuestra que un modelo de 3B, con el fine-tuning adecuado, compite en un nicho especializado con modelos mucho mayores. En el benchmark Pappim-Bench Extended obtiene un 94,26 % de exactitud diplomatica por caracter y un 5,74 % de CER estricto, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer puro vision-lenguaje: ViT Pixtral + decoder Ministral-3 |
| Parametros totales | 3B (heredados del modelo base Ministral-3-3B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | nod (tai septentrional), th (tailandes), pi (pali), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) + adaptador PEFT LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo es un transformer puro de arquitectura vision-lenguaje. La torre visual es un ViT estilo Pixtral y el decoder de lenguaje procede de Ministral-3-3B-Instruct-2512-BF16. El fine-tuning se realizo con LoRA `all-linear` de pila completa sobre las tres partes (ViT, patch merger y decoder), y posteriormente se fusiono en pesos bfloat16 autonomos. El repo incluye ademas el adaptador LoRA sin fusionar en `lora_adapter/`, lo que permite inspeccionarlo o continuar el ajuste de dominio.

El entrenamiento se apoya en el dataset themes12/Pappim-Lanna, un corpus de 34 volumenes historicos digitalizados con anotaciones a nivel de linea. La evaluacion se hizo con separacion estricta de paginas (cero solapamiento) sobre la configuracion `benchmark`: 373 lineas verificadas manualmente, 16.874 caracteres diplomaticos, 8 libros, 2 familias tipograficas (1906 y 1954) y condiciones de escaneo nitidas, pesadas y de microfilm. La innovacion principal es la salida de doble cabeza en una sola pasada, donde la transcripcion diplomatica sirve de cadena de pensamiento visual para producir la normalizacion canonica C-M-V-T-F. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- OCR de linea de libros impresos historicos en escritura Tai Tham (Lanna), incluyendo tipografia movil de plomo de 1906 y 1954.
- Salida dual en una sola pasada: transcripcion diplomatica 1:1 y normalizacion canonica a Unicode Tai Tham moderno (C-M-V-T-F + NFC).
- Validez gramatical del 100 % en la salida normalizada C-M-V-T-F segun la model card.
- Procesamiento de imagenes de linea con resolucion visual precalibrada en `preprocessor_config.json`.
- Manejo de condiciones de escaneo diversas: nitidas, pesadas y microfilm.
- Capacidades conversacionales y de instruccion heredadas del modelo base Ministral-3-3B-Instruct.
- Soporte multilingue para tai septentrional (nod), tailandes (th), pali (pi) e ingles (en).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Digitalizacion masiva de fondos bibliograficos Lanna: el modelo procesa linea a linea imagenes de libros impresos entre 1896 y 1964 y devuelve tanto la transcripcion diplomatica como la normalizada, lo que permite generar corpus buscables sin intervencion manual en la mayoria de lineas.
- Preservacion cultural y archivistica: bibliotecas y centros de documentacion del norte de Tailandia pueden convertir volumenes en peligro de deterioro a texto Unicode Tai Tham valido, con la salida diplomatica como registro fiel del original.
- Investigacion linguistica y filologica: la doble salida permite estudiar variantes tipograficas historicas (forma diplomatica) frente a la forma canonica moderna, util para analisis de evolucion ortografica.
- Construccion de corpus paralelos para entrenar otros modelos: las 373 lineas verificadas y el esquema C-M-V-T-F sirven como referencia de anotacion para ampliar datasets de escritura Lanna.
- Lectura asistida en visores web: integrable en el visor interactivo de la familia Pappim (pappim-lanna.t3m.dev) para resaltar bounding boxes y ofrecer transcripcion alineada con cada linea de la pagina escaneada.
- Procesamiento de prensa historica en microfilm: el modelo mantiene un CER estricto del 4,79 % en el libro de periodico microfilmado (1906-1926), lo que lo hace util para recuperar contenido de soportes de baja calidad.
- Despliegue ligero en entornos con recursos limitados: con 3B parametros y aproximadamente 8,2 GB de VRAM en bfloat16, cabe en una unica GPU de consumo alta y permite OCR por lotes sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Resultados de Pappim-Bench Extended (373 lineas, cero solapamiento de paginas), comparando la familia Pappim:

| Metrica | Pappim ROVER | Qwen3.8-27B | Qwen3.5-4B | Typhoon2-2B | Ministral3-3B |
|---|---|---|---|---|---|
| Exactitud diplomatica por caracter (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| CER diplomatico estricto (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| CER normalizado equivalente (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Coincidencia exacta de linea (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| C-M-V-T-F valido (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |

En el conjunto Core-74 (74 lineas dificiles), este checkpoint obtiene 93,75 % de exactitud diplomatica y 6,25 % de CER estricto. Por libro, los CER estrictos van de 3,48 % (codigo civil, c. 1897) a 9,28 % (cartilla de tai septentrional, 1952-1954); en el diccionario ingles-lao de 1906 logra un 66,0 % de coincidencia exacta de entrada. En conjunto, el modelo de 3B queda por detras de las variantes de 4B y 27B de la misma familia en casi todas las metricas, pero mantiene la validez gramatical del 100 %.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8,2 GB en bfloat16 segun la model card; con cuantizacion a 8 bits o 4 bits el requisito baja, aunque no se publican cifras oficiales de cuantizacion.
- GPU recomendadas: A100, H100 o L40S para procesamiento por lotes de alto rendimiento; RTX 4090 o RTX 3090 para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM en bfloat16 (RTX 3090, RTX 4090, RTX 4080), y presumiblemente en tarjetas de 8 GB con cuantizacion, aunque este extremo no esta confirmado en la informacion disponible.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (via oficial); vLLM, TGI, llama.cpp u Ollama no estan confirmados para esta arquitectura vision-lenguaje en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER estricto (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pappim-Ministral3-3B | 3B | no disponible | 5,74 | Apache 2.0 | Hugging Face |
| Pappim-Qwen3.5-4B | 4B | no disponible | 5,16 | no disponible | Hugging Face |
| Pappim-Typhoon2-2B | 2B | no disponible | 5,41 | no disponible | Hugging Face |
| Pappim-Qwen3.8-27B | 27B | no disponible | 5,06 | no disponible | Hugging Face |

Dentro de la familia, el modelo de 3B es la opcion de transformer puro, mientras que el de 4B se presenta como predeterminado recomendado y el de 27B como referencia de maxima exactitud. Frente a modelos OCR generalistas multimodales (Qwen-VL, InternVL, etc.), no se han publicado resultados comparativos en la informacion disponible.

## Limitaciones y advertencias

- Dominio muy restringido: esta especializado en OCR de linea de libros impresos Lanna; no es un modelo generalista y su rendimiento fuera de ese dominio no esta evaluado.
- Rendimiento por debajo de las variantes mayores de la misma familia: el CER estricto del 5,74 % supera al de los modelos de 4B y 27B, y la coincidencia exacta de linea (26,54 %) es la mas baja de la tabla.
- Peor resultado en la cartilla de tai septentrional (1952-1954), con un CER estricto del 9,28 %, lo que sugiere dificultades con ciertas familias tipograficas o contenidos didacticos.
- Riesgo de alucinacion en glifos poco frecuentes o imagenes degradadas; la salida diplomatica puede contener errores que se propaguen a la normalizacion.
- La evaluacion se limita a 373 lineas de 8 libros; la generalizacion a otros volumenes del corpus de 34 y a fondos externos no esta cuantificada.
- Idiomas cubiertos muy especificos (nod, th, pi, en); no hay soporte documentado para otras escrituras o lenguas.
- Contexto maximo no documentado, lo que dificulta planificar el procesamiento de lineas largas o multi-linea.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los derechos sobre las imagenes de los libros historicos utilizados en produccion.
- El recuento de parametros (3B) no esta verificado de forma independiente y no debe usarse para inferir tamano de pesos ni VRAM reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Visor web interactivo: https://pappim-lanna.t3m.dev/
- Catalogo de 34 volumenes: https://pappim-lanna.t3m.dev/catalog
- Sobre el proyecto y datasets: https://pappim-lanna.t3m.dev/about
- Variante 4B: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Variante 2B: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Variante 27B: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Adaptador LoRA: https://huggingface.co/themes12/Pappim-Ministral3-3B/tree/main/lora_adapter
