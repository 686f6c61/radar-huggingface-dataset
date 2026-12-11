# themes12/Pappim-Qwen3.8-27B

## Resumen

Pappim-Qwen3.8-27B es un modelo de vision-lenguaje especializado en OCR de documentos historicos impresos en escritura tai tham (lanna), el alfabeto tradicional del norte de Tailandia y Laos, con rango Unicode U+1A20-U+1AAF. Lo desarrolla el usuario themes12 y parte del modelo base Qwen/Qwen3.8-27B, sobre el que se aplica un fine-tuning con LoRA de pila completa (vision ViT, patch merger y decoder de lenguaje) fusionado en pesos bfloat16 independientes. El modelo resuelve un problema muy concreto: la transcripcion fiable de libros impresos con tipos moviles de plomo producidos en Chiang Mai entre 1896 y 1964, un corpus poco representado en los modelos multimodales generalistas.

La innovacion principal es su salida de doble cabeza en una sola pasada: el modelo lee una imagen de linea y emite simultaneamente una transcripcion diplomatica (1:1 con los glifos historicos, que actua como cadena de pensamiento visual) y una transcripcion normalizada en Unicode tai tham canonico con orden C-M-V-T-F y normalizacion NFC. Esta segunda salida alcanza, segun el autor, un 100 % de tasa de gramatica valida en el benchmark interno.

Con 27.356 millones de parametros y aproximadamente 54 GB de VRAM en bfloat16, es el checkpoint insignia de la familia Pappim, que tambien incluye variantes de 4B, 3B y 2B. Es relevante ahora porque digitalizar y preservar patrimonio documental en escrituras minoritarias requiere modelos especializados; los OCR genericos rinden peor en tai tham impreso y los modelos pequenos de la propia familia quedan por detras en precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en transformer (Qwen3.8-27B): ViT de vision, patch merger y decoder de lenguaje; fine-tuning LoRA all-linear fusionado |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; se incluye adaptador LoRA en `lora_adapter/`) |
| Idiomas soportados | nod (tai del norte / kam mueang), th (tailandes), pi (pali), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); adaptador PEFT LoRA incluido aparte |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B, un modelo multimodal de tipo image-text-to-text con un codificador de vision (ViT), un modulo de fusion de parches (patch merger) y un decoder de lenguaje autorregresivo. El autor aplica un fine-tuning con LoRA de rango completo sobre las tres partes (vision, fusion y decoder) y posteriormente fusiona los adaptadores en pesos bfloat16 autonomos, con una resolucion visual precalibrada en `preprocessor_config.json`. Ademas, el repositorio incluye el checkpoint LoRA original en `lora_adapter/` para inspeccion o adaptacion de dominio continuada.

El entrenamiento se orienta a OCR de lineas de texto en libros lanna impresos con tipos de plomo, empleando el dataset themes12/Pappim-Lanna. La salida dual (diplomatica y normalizada) se genera en una unica pasada: la transcripcion diplomatica sirve como razonamiento visual intermedio y la normalizada aplica la gramatica canonica tai tham C-M-V-T-F con NFC. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- OCR de lineas de texto en escritura tai tham (lanna) impresa con tipos moviles de plomo, en condiciones de escaneo nitidas, densas y de microfilm.
- Salida dual en una sola pasada: transcripcion diplomatica 1:1 con los glifos historicos y transcripcion normalizada en Unicode tai tham canonico (orden C-M-V-T-F, NFC).
- Generacion de texto conversacional multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes de linea recortadas como entrada visual junto con instrucciones de texto.
- Cobertura multilingue limitada a tai del norte (nod), tailandes (th), pali (pi) e ingles (en).
- No se documenta en la informacion disponible soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni vision generalista mas alla del OCR de documentos.

## Casos de uso

- Digitalizacion de fondos bibliograficos historicos: procesar imagenes de lineas de libros lanna impresos entre 1896 y 1964 y obtener tanto la transcripcion diplomatica como la normalizada para catalogos y repositorios digitales.
- Preservacion del patrimonio linguistico: convertir corpus impresos en tai tham a Unicode canonico para facilitar busqueda, indexacion y estudio linguistico del kam mueang y el pali.
- Investigacion filologica y comparada: la salida diplomatica permite estudiar variantes tipograficas y ortograficas de las imprentas de Chiang Mai sin perder la forma original del glifo.
- Procesamiento de microfilm de prensa historica: el modelo muestra su mejor CER (3,06 %) en el subconjunto de periodico en microfilm, lo que lo hace adecuado para recuperar publicaciones escaneadas de baja calidad.
- Alimentacion de pipelines de OCR en produccion: al devolver una cadena normalizada valida al 100 % en gramatica C-M-V-T-F, reduce la necesidad de postproceso de correccion manual antes de ingestar en bases de datos.
- Analisis de documentos legales y religiosos historicos: el rendimiento es consistente en subconjuntos como el codigo legal lanna (CER 3,45 %) y la prosa dharma (CER 3,85 %), util para proyectos de historia del derecho y estudios budistas.
- Adaptacion de dominio continuada: el adaptador LoRA incluido permite reentrenar sobre nuevas colecciones o familias tipograficas sin partir de cero.

## Benchmarks y rendimiento

Evaluacion con cero solapamiento de paginas sobre themes12/Pappim-Lanna (config `benchmark`, 373 lineas verificadas por humanos, 16.874 caracteres diplomaticos, 8 libros, 2 familias tipograficas de 1906 y 1954, y condiciones de escaneo nitidas, densas y de microfilm).

| Categoria | Subconjunto | Metrica | Pappim ROVER | Pappim-Qwen3.8-27B | Pappim-Qwen3.5-4B | Pappim-Typhoon2-2B | Pappim-Ministral3-3B |
|---|---|---|---|---|---|---|---|
| Global (373 lineas) | Pappim-Bench Extended | Precision de caracter diplomatico (%) | 96,32 | 94,94 | 94,84 | 94,59 | 94,26 |
| Global (373 lineas) | Pappim-Bench Extended | CER diplomatico estricto (%) | 3,68 | 5,06 | 5,16 | 5,41 | 5,74 |
| Global (373 lineas) | Pappim-Bench Extended | CER normalizado equivalente (%) | 4,10 | 5,36 | 5,60 | 5,92 | 6,19 |
| Global (373 lineas) | Pappim-Bench Extended | Coincidencia exacta de linea (%) | 38,87 | 30,83 | 31,37 | 29,22 | 26,54 |
| Global (373 lineas) | Pappim-Bench Extended | Gramatica C-M-V-T-F valida (%) | 100,0 | 100,0 | 100,0 | 100,0 | 100,0 |
| Conjunto dificil (74 lineas) | Pappim-Bench Core-74 | Precision de caracter diplomatico (%) | 94,60 | 94,12 | 93,72 | 93,69 | 93,75 |
| Conjunto dificil (74 lineas) | Pappim-Bench Core-74 | CER diplomatico estricto (%) | 5,40 | 5,88 | 6,28 | 6,31 | 6,25 |
| Conjunto dificil (74 lineas) | Pappim-Bench Core-74 | CER normalizado equivalente (%) | 5,47 | 5,93 | 6,57 | 6,54 | 6,54 |
| Desglose por libro | E-60--01 Prosa dharma (1932) | CER diplomatico estricto (%) | 3,85 | 4,20 | 5,50 | 4,46 | 5,50 |
| Desglose por libro | E-60--02 Leccion de derecho civil (c. 1897) | CER diplomatico estricto (%) | 3,48 | 4,34 | 4,38 | 4,81 | 4,65 |
| Desglose por libro | E-60--03 Segundo lector lao (1913) | CER diplomatico estricto (%) | 4,76 | 5,01 | 6,29 | 6,24 | 6,96 |
| Desglose por libro | E-60--46 Diccionario ingles-lao (1906) | CER diplomatico estricto (%) | 3,56 | 5,93 | 5,34 | 5,64 | 5,04 |
| Desglose por libro | E-60--46 Diccionario ingles-lao (1906) | Coincidencia exacta de entrada (%) | 80,0 | 72,0 | 80,0 | 66,0 | 66,0 |
| Desglose por libro | E-60--48 Cartilla tai del norte (1952-1954) | CER diplomatico estricto (%) | 3,50 | 6,80 | 5,02 | 8,04 | 9,28 |
| Desglose por libro | E-60--49 Codigo legal lanna (1950) | CER diplomatico estricto (%) | 3,45 | 5,21 | 5,06 | 5,39 | 5,10 |
| Desglose por libro | E-60--55 Geografia a dos columnas (1896) | CER diplomatico estricto (%) | 3,99 | 6,36 | 5,40 | 6,19 | 6,03 |
| Desglose por libro | E-60--59 Periodico en microfilm (1906-1926) | CER diplomatico estricto (%) | 3,06 | 4,11 | 4,72 | 4,07 | 4,79 |

Resumen del checkpoint: 5,06 % CER diplomatico estricto, 5,36 % CER normalizado equivalente y 30,83 % de coincidencia exacta de linea. El autor lo presenta como el de mayor precision de la familia, aunque el modelo ROVER (posiblemente un sistema de combinacion de salidas) obtiene mejores cifras globales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 54 GB en bfloat16, segun la model card.
- GPU recomendadas: A100 (80 GB), H100 (80 GB) o configuraciones multi-GPU para bfloat16; el autor sugiere `device_map="auto"` para reparto automatico.
- En GPU de consumo: no cabe en una sola RTX 4090 (24 GB) en bfloat16; requeriria cuantizacion a 8 o 4 bits o reparto entre varias GPU, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER diplomatico estricto (%) | Coincidencia exacta de linea (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pappim-Qwen3.8-27B | 27,36 B | no disponible | 5,06 | 30,83 | Apache 2.0 | Hugging Face |
| Pappim-Qwen3.5-4B | 4 B (aprox.) | no disponible | 5,16 | 31,37 | no disponible | Hugging Face |
| Pappim-Typhoon2-2B | 2 B (aprox.) | no disponible | 5,41 | 29,22 | no disponible | Hugging Face |
| Pappim-Ministral3-3B | 3 B (aprox.) | no disponible | 5,74 | 26,54 | no disponible | Hugging Face |

Dentro de la familia Pappim, el modelo de 27B lidera en CER estricto, pero el de 4B obtiene una coincidencia exacta de linea ligeramente superior (31,37 % frente a 30,83 %) y un CER muy cercano, lo que lo hace mas eficiente en coste para muchos usos. No se dispone de datos de benchmarks frente a OCR genericos o modelos multimodales de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta especializado en OCR de lineas de tai tham impreso; su rendimiento fuera de ese dominio no esta documentado y probablemente sea limitado.
- Riesgo de alucinacion en glifos y caracteres poco frecuentes, especialmente en escaneos degradados; el CER estricto del 5,06 % implica errores residuales que requieren revision humana.
- En algunos subconjuntos concretos rinde peor que modelos mas pequenos de la familia: por ejemplo, en la cartilla tai del norte (6,80 % CER frente a 5,02 % del 4B) y en el diccionario ingles-lao (5,93 % frente a 5,34 %).
- La salida normalizada depende de la gramatica C-M-V-T-F; aunque el autor reporta un 100 % de validez, no se detalla como se valida ni que ocurre con caracteres fuera de rango.
- Cobertura linguistica limitada a nod, th, pi y en; no se documenta soporte de otras escrituras ni de tai tham manuscrito (solo impreso).
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda posibles sesgos y limitaciones del corpus historico de entrenamiento; conviene auditar el dataset themes12/Pappim-Lanna.
- El tamano (27B, ~54 GB en bfloat16) exige hardware de gama alta y no cabe en GPU de consumo sin cuantizacion, que no se distribuye oficialmente.
- No se especifican longitud de contexto, regimen de entrenamiento (RLHF/DPO) ni detalles del dataset, lo que dificulta evaluar la robustez fuera de la distribucion de prueba.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themes12/Pappim-Qwen3.8-27B
- Dataset: https://huggingface.co/datasets/themes12/Pappim-Lanna
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4B: https://huggingface.co/themes12/Pappim-Qwen3.5-4B
- Variante 2B: https://huggingface.co/themes12/Pappim-Typhoon2-2B
- Variante 3B: https://huggingface.co/themes12/Pappim-Ministral3-3B
- Adaptador LoRA: https://huggingface.co/themes12/Pappim-Qwen3.8-27B/tree/main/lora_adapter
