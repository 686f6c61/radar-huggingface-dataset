# XiajieGuo/vyutpatti-tangut-vlm-ocr-3b

## Resumen

Vyutpatti-Tangut-VLM-OCR-3B (v2) es un modelo de vision-lenguaje (VLM) de codigo abierto especializado en OCR de escritura tangut (xixia) sobre manuscritos y xilografias historicas de Khara-Khoto (Heishuicheng). Lo desarrolla Xiajie Guo (Universitat Hamburg) como parte del ecosistema Vyutpatti-Tangut, y se obtiene mediante ajuste fino continuado de Qwen/Qwen2.5-VL-3B-Instruct en dos fases: una pre-adaptacion sintetica (v1) y una adaptacion posterior a manuscritos reales (v2).

El modelo resuelve dos tareas concretas para filologia digital: transcripcion directa de columnas verticales (lectura de derecha a izquierda) a Unicode estandar del bloque tangut (U+17000-U+187FF), y correccion multimodal de hipotesis OCR ruidosas comparando glifo a glifo contra la evidencia visual, marcando lagunas fisicamente ilegibles con el simbolo de recuadro vacio. Su relevancia actual radica en que reduce el CER en manuscritos reales de Khara-Khoto de 1,7534 a 0,4425 respecto a la version sintetica, con licencia Apache-2.0 y pesos de 3.754.622.976 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje Qwen2.5-VL (base: Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3.754.622.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 en entrenamiento; conversion a 4 bits documentada con MLX-VLM (--q-bits 4) |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 15,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal con codificador visual y decodificador de lenguaje, y se adapta con LoRA de rango 32. La fase v1 se entreno sobre 2.760 imagenes sinteticas degradadas que cubren los 6.176 glifos tangut atestiguados en Unicode, usando las fuentes Tangut N4694 y Noto Serif Tangut en renders de xilografia y manuscrito, con 3 epocas sobre una A100 de 80 GB.

La fase v2 realiza ajuste fino continuado sobre 2.276 muestras que combinan pares linea-imagen de manuscritos reales de Khara-Khoto (Tang. 2892, Tang. 2546 y Tang. 5116) con replay sintetico, durante 2 epocas, lr=6e-5 y una unica NVIDIA L4 de 24 GB en BF16 (pérdida final de entrenamiento 0,3139 en 101,7 minutos). No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (pipeline image-text-to-text).
- Transcripcion directa de manuscritos tangut reales en columnas verticales (lectura de derecha a izquierda) y tiras horizontales a Unicode estandar (U+17000-U+187FF).
- Correccion multimodal de OCR (ocr_proofread): comparacion glifo a glifo contra la imagen, correccion de confusiones de radicales y trazos, restauracion de glifos omitidos y marcado de lagunas ilegibles con el recuadro vacio.
- Formato conversacional compatible con plantilla de chat de Qwen2.5-VL en Transformers.
- Capacidades multilingues orientadas a tangut, chino e ingles (prompts de ejemplo en chino tradicional).
- Conversor documentado a MLX-VLM en 4 bits para Apple Silicon.
- No se documentan tool calling, function calling, modo de razonamiento ni capacidades de audio en la informacion disponible.

## Casos de uso

- Digitalizacion de fondos de Khara-Khoto: transcripcion de columnas de manuscritos reales con CER medido de 0,4425 en 37 lineas, util para generar borradores editables antes de la revision filologica.
- Post-procesado de pipelines OCR existentes: el modo ocr_proofread recibe una hipotesis ruidosa (por ejemplo, FlagRain) y devuelve un texto corregido con lista explicita de ediciones, alcanzando 81,62% de exactitud por caracter en las 30 lineas reales evaluadas.
- Revision academica asistida: comparacion glifo a glifo contra la imagen permite detectar errores de radical y trazos tipicos de xilografias danadas, reduciendo el tiempo de cotejo contra testigos primarios.
- Markup de lagunas en ediciones criticas: marcado automatico de zonas fisicamente ilegibles con el recuadro vacio, coherente con convenciones filologicas.
- Catalogacion de fragmentos en proyectos de humanidades digitales: integracion en flujos de trabajo que asocien imagenes de inventario (por ejemplo, series Tang.) con transcripciones Unicode.
- Prototipado local en estaciones de trabajo: al ser un modelo de 3,75B parametros con cuantizacion 4 bits via MLX-VLM, puede ejecutarse en equipos Apple Silicon sin GPU de datacenter.
- Corpus paralelos tangut-chino: el soporte de txg y zh en el mismo modelo facilita tareas de alineamiento y anotacion bilinguie en proyectos lexicograficos como Vyutpatti.

## Benchmarks y rendimiento

Resultados del autor sobre 80 muestras reservadas (67 manuscritos reales y 13 sinteticas), comparando v1 (solo sintetico) con v2 (adaptado a manuscritos reales):

| Split de evaluacion (n=80) | v1 CER / exactitud | v2 CER / exactitud | Mejora |
|---|---:|---:|---:|
| OCR directo en Khara-Khoto real (37 lineas) | 1,7534 / 0,00% | 0,4425 / 55,75% | -131,09 pts CER |
| Correccion OCR en Khara-Khoto real (30 lineas) | 0,2391 / 76,09% | 0,1838 / 81,62% | -5,53 pts CER; Exact Match 6,67% a 13,33% |
| Correccion OCR sintetica (6 imagenes) | 0,1346 / 86,54% | 0,1250 / 87,50% | -0,96 pts CER |
| Todos los ocr_proofread (36 muestras) | 0,2213 / 77,87% | 0,1738 / 82,62% | -4,75 pts CER; Exact Match 11,11% a 16,67% |
| Todos los manuscript_ocr (44 muestras) | 1,5878 / 0,00% | 0,5118 / 48,82% | -107,60 pts CER |
| Global (80 muestras) | 0,9979 / 0,21% | 0,3659 / 63,41% | -63,20 pts CER |

Resultados de v1 frente a Qwen2.5-VL-3B en cero disparos sobre 80 imagenes sinteticas degradadas:

| Tarea (80 imagenes sinteticas) | Qwen2.5-VL-3B sin ajuste | v1 sintetico | Mejora |
|---|---:|---:|---:|
| Correccion OCR (40 imagenes) | CER 1,2157 / 0,00% | CER 0,1097 / 89,03% | -110,60 pts CER; Exact Match 7,5% a 25,0% |
| OCR directo de manuscrito (40 imagenes) | CER 2,9584 / 0,00% | CER 0,6776 / 32,24% | -228,08 pts CER |
| Global (80 imagenes) | CER 2,1103 / 0,00% | CER 0,4012 / 59,88% | -170,91 pts CER |

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,75B parametros, aproximadamente 8 GB en BF16 para pesos (mas activaciones y tokens de vision); en 4 bits, del orden de 2-3 GB de pesos.
- GPU de entrenamiento documentadas: A100-80GB para v1 y una unica NVIDIA L4 de 24 GB en BF16 para v2 (LoRA r=32).
- Encaje en GPU de consumo: no se indica explicitamente, pero un modelo de 3,75B en BF16 o 4 bits es compatible con GPUs de consumo de 8-24 GB (por ejemplo, RTX 4090) siempre que el backend lo soporte; no hay mediciones del autor.
- Opciones de despliegue: Transformers (AutoProcessor y Qwen2_5_VLForConditionalGeneration) y MLX-VLM con conversion a 4 bits para Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento de v2 completo duro 101,7 minutos para 2.276 muestras en una L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Estado en la informacion |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-VLM-OCR-3B v2 | 3,75B | no disponible | OCR y correccion multimodal de tangut | Apache-2.0 | Disponible en Hugging Face |
| Vyutpatti-Tangut-VLM-OCR-3B v1 | 3,75B | no disponible | OCR de tangut sobre datos sinteticos | Apache-2.0 | Version previa del mismo modelo |
| Qwen2.5-VL-3B-Instruct | 3,75B (base) | no disponible | Vision-lenguaje generalista | Apache-2.0 | Modelo base; CER 2,1103 en tangut sintetico sin ajuste |
| FlagRain | no disponible | no disponible | OCR de referencia citado como hipotesis ruidosa | no disponible | Citado en la model card sin enlace |

No se dispone de otros modelos comparables de OCR tangut en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: mezcla renders sinteticos degradados (Tangut N4694, Noto Serif Tangut, 6.176 glifos) con pares de lineas de tres manuscritos reales de Khara-Khoto (Tang. 2892, Tang. 2546, Tang. 5116); la generalizacion a otras colecciones o estilos no esta medida.
- Las salidas son borradores academicos y requieren verificacion filologica contra testigos primarios.
- La exactitud en OCR directo real es de 55,75% por caracter (CER 0,4425): no es apta para transcripcion final sin revision humana.
- Riesgo de alucinacion en glifos y restauraciones durante la correccion OCR; el Exact Match en correccion real es solo 13,33%.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas limitados a txg, zh y en; el comportamiento fuera del bloque Unicode tangut y de esos idiomas no esta evaluado.
- Licencia Apache-2.0: permite uso comercial, pero la model card no ofrece garantias de aptitud para produccion.
- El repo ocupa 15,0 GB, por encima de los pesos en BF16, lo que implica checkpoints o artefactos adicionales; conviene revisar el contenido antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-vlm-ocr-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Repositorio Vyutpatti-Tangut: https://github.com/LeonieGUO/vyutpatti-tangut
- Repositorio Vyutpatti: https://github.com/LeonieGUO/vyutpatti
