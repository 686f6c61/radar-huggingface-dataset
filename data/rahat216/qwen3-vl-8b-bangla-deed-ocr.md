# rahat216/Qwen3-VL-8B-Bangla-Deed-OCR

## Resumen

Qwen3-VL-8B-Bangla-Deed-OCR es un modelo de OCR especializado en escrituras de propiedad (দলিল) de Bangladesh y documentos legales similares, publicado por el usuario rahat216 en Hugging Face. Se obtiene mediante un ajuste fino con QLoRA (rango 16) sobre Qwen/Qwen3-VL-8B-Instruct, un modelo multimodal de vision-lenguaje de aproximadamente 8.770 millones de parametros (8,19 B de lenguaje mas 0,58 B de codificador visual). Su tarea concreta es transcribir con exactitud una franja horizontal de una pagina de escritura, conservando texto en bengali e ingles, digitos en ambos sistemas (০-৯ y 0-9), saltos de linea y tablas en formato `celda | celda`, y marcando como `[অপাঠ্য]` aquello que no puede leerse en lugar de inventarlo.

El problema que aborda es el de los numeros inventados: sobre paginas de muestra mecanografiadas, el modelo base escribio numeros que no estaban en la pagina en el 19,1 % de los casos, frente al 2,8 % del modelo ajustado en las mismas paginas y con los mismos ajustes. Aun asi, Tesseract encuentra ligeramente mas numeros en paginas limpias, por lo que el autor recomienda usar este modelo junto a un motor OCR clasico, no en su lugar. El modelo es el motor OCR del asistente legal bangladesi Ainsheba, donde se ejecuta siempre en paralelo a Tesseract con verificacion cruzada de numeros.

Su relevancia actual radica en el despliegue: se distribuye en GGUF (Q4_K_M para el modelo de lenguaje y f16 para el proyector visual), ocupa unos 7 GB de VRAM con el proyector, funciona en una RTX 3060 de 12 GB y es compatible con Ollama y llama.cpp. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal vision-lenguaje (Qwen3-VL), ajustado con QLoRA y fusionado antes de la cuantizacion |
| Parametros totales | 8,77 B (8,19 B de lenguaje + 0,58 B de codificador visual) |
| Parametros activos | 8,77 B por token (modelo denso, no MoE) |
| Capas / dimensiones | Modelo de lenguaje: 36 capas, hidden 4096, FFN 12288, 32 cabezas de atencion / 8 cabezas KV (GQA), vocabulario 151.936. Codificador visual: 27 capas, hidden 1152, patch 16, proyector a 4096 |
| Parametros entrenables (LoRA) | 51,3 M (0,59 % del modelo), en capas de lenguaje y vision |
| Longitud de contexto | Entrenado con maximo 2048 tokens por franja de imagen; el modelo base soporta hasta 256 K |
| Tipos de cuantizacion | Modelo de lenguaje Q4_K_M (llama.cpp); codificador visual f16 |
| Idiomas soportados | Bengali (bn) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-VL-8B-Bangla-Deed-OCR-Q4_K_M.gguf`, 5,03 GB; `mmproj-Qwen3-VL-8B-Bangla-Deed-OCR-f16.gguf`, 1,16 GB) |
| Tarea / pipeline | image-text-to-text |
| Tamano del repositorio | 6,2 GB |
| Descargas / likes | 600 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer denso multimodal con un modelo de lenguaje de 36 capas, atencion con agrupacion de consultas (GQA, 32 cabezas de atencion y 8 cabezas KV) y un codificador visual de 27 capas con patch de 16 pixeles y proyector a dimension 4096. El ajuste fino se realizo con QLoRA de rango 16 usando Unsloth, afectando a capas del modelo de lenguaje y del codificador visual (51,3 M de parametros entrenables, 0,59 % del total), y los adaptadores se fusionaron en los pesos antes de cuantizar a GGUF. El contexto de entrenamiento es de 2048 tokens por franja, muy por debajo del maximo de 256 K que soporta el modelo base.

Los datos de entrenamiento proceden de un generador sintetico de franjas horizontales de escrituras; el autor indica que las paginas de prueba (escrituras de muestra tipografiadas, renderizadas desde PDF a 200 dpi) nunca se usaron en entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion practica es el formato de salida controlado (saltos de linea preservados, tablas como `celda | celda`, marcador `[অপাঠ্য]` para texto ilegible) y el ajuste del parametro `repeat_penalty` a 1.0, ya que las escrituras repiten palabras y digitos y una penalizacion por repeticion empuja al modelo a apartarse de los valores correctos.

## Capacidades

- Transcripcion OCR de franjas horizontales de escrituras de propiedad en bengali e ingles, con exactitud orientada a preservar el texto tal como esta escrito.
- Manejo de digitos en bengali (০-৯) y en ingles (0-9) sin normalizarlos.
- Conservacion de saltos de linea y de tablas en formato `celda | celda`.
- Marcado de texto ilegible como `[অপাঠ্য]` en lugar de adivinar, orientado a reducir alucinaciones de numeros.
- Extraccion de numeros de registro catastral (lote, khatian), superficies, importes y fechas.
- Entrada de imagen y texto con salida conversacional (pipeline image-text-to-text, modelo de chat).
- Compatibilidad con endpoints, Ollama y llama.cpp mediante archivos GGUF y archivo `Modelfile`.
- Soporte de tool calling / function calling y agentes: no disponible en la informacion proporcionada.
- Modo de razonamiento (etiquetas think) o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de escrituras de propiedad de Bangladesh: dividir cada pagina en 3 franjas con solape, transcribirlas con el modelo y unir el resultado. Es el flujo que el autor valida en sus pruebas (54 paginas limpias y 18 fotos simuladas de movil).
- Verificacion de numeros con doble motor: ejecutar el modelo junto a Tesseract (`ben+eng`) y comparar los numeros extraidos de ambas salidas. La union de los dos alcanza un 99,6 % de recuerdo en paginas limpias y un 98,2 % en fotos simuladas, por encima de cada motor por separado.
- Revision de superficies e importes en escrituras: el modelo obtiene 162/167 superficies y 25/28 importes en las paginas limpias analizadas, frente a 15/28 importes de Tesseract, lo que lo hace adecuado para tareas donde los importes en letra y cifra son criticos.
- Asistente legal en produccion (caso real del autor, Ainsheba): el modelo actua como motor OCR de un asistente de informacion legal bangladesi, siempre acompanado de Tesseract y con verificacion cruzada. Su formato GGUF Q4_K_M permite ejecutarlo en un servidor modesto.
- Despliegue local en entornos con poca maquina: con aproximadamente 7 GB de VRAM cabe en una RTX 3060 de 12 GB y se puede servir con Ollama o llama.cpp, lo que permite procesar documentos legales sin enviar imagenes a servicios externos.
- Fotos tomadas con movil de documentos legales: en las 18 paginas simuladas como fotos de telefono, el modelo logra un 95,9 % de recuerdo y un 2,3 % de numeros inventados, frente al 80,6 % / 7,3 % de Tesseract, lo que lo hace preferible para imagenes no escaneadas.
- Procesamiento por lotes de expedientes: al ser compatible con endpoints y con llama.cpp, puede encadenarse en un pipeline que recorta paginas, ejecuta la inferencia y consolida las transcripciones con validacion posterior.

## Benchmarks y rendimiento

### Perplejidad en franjas sinteticas retenidas (200 franjas no usadas en entrenamiento; solo se puntuan los tokens de transcripcion, 68.178 tokens de respuesta)

| Modelo | Perplejidad | NLL medio por token |
|---|---|---|
| Qwen3-VL-8B-Instruct (base) | 1,0663 | 0,0642 |
| Este modelo | 1,0002 | 0,00015 |

Estos valores proceden del stack de entrenamiento en cuantizacion de 4 bits (bitsandbytes) con Hugging Face transformers, no de los archivos GGUF. Al venir las franjas del mismo generador sintetico que los datos de entrenamiento, no miden el rendimiento sobre escrituras reales.

### Paginas de muestra (GGUF Q4_K_M servido con Ollama, `repeat_penalty 1.0`)

| Conjunto de prueba | Motor | Recuerdo de numeros | Numeros inventados |
|---|---|---|---|
| Escrituras tipografiadas, paginas limpias (54 paginas, 553 numeros) | Modelo base | 77,0 % | 19,1 % |
| | Este modelo | 96,2 % | 2,8 % |
| | Tesseract (`ben+eng`) | 97,5 % | 5,5 % |
| | Este modelo + Tesseract (union) | 99,6 % | 4,2 % |
| Mismas escrituras, fotos simuladas de movil (18 paginas, 170 numeros) | Modelo base | 80,6 % | 17,1 % |
| | Este modelo | 95,9 % | 2,3 % |
| | Tesseract (`ben+eng`) | 80,6 % | 7,3 % |
| | Este modelo + Tesseract (union) | 98,2 % | 4,7 % |

### Desglose por tipo de numero en las 54 paginas limpias

| Tipo | Modelo base | Este modelo | Tesseract |
|---|---|---|---|
| Lote, khatian y otros numeros | 214/303 | 292/303 | 302/303 |
| Superficies | 138/167 | 162/167 | 167/167 |
| Importes de dinero | 22/28 | 25/28 | 15/28 |
| Fechas | 52/55 | 53/55 | 55/55 |

### Efecto de `repeat_penalty`

| Este modelo solo | `repeat_penalty 1.2` | `repeat_penalty 1.0` |
|---|---|---|
| 54 paginas limpias: recuerdo / inventados | 88,2 % / 11,6 % | 96,2 % / 2,8 % |
| 18 fotos simuladas de movil: recuerdo / inventados | 80,6 % / 11,2 % | 95,9 % / 2,3 % |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB con el proyector visual, segun el autor; el archivo GGUF del modelo de lenguaje ocupa 5,03 GB y el proyector f16 1,16 GB (repositorio de 6,2 GB).
- GPU evaluada por el autor: RTX 3060 de 12 GB, donde el modelo funciona.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (la propia prueba con 7 GB de uso lo indica); no se especifican otras tarjetas probadas.
- GPU de centro de datos (A100, H100) y otras consumer (RTX 4090): no disponible en la informacion proporcionada.
- Opciones de despliegue: Ollama y llama.cpp, ambos mencionados en la model card; tambien se indica compatibilidad con endpoints. vLLM, TGI u otros servidores: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Configuracion recomendada: `repeat_penalty 1.0`; con 1.2 el rendimiento empeora claramente (de 96,2 % a 88,2 % de recuerdo en paginas limpias).
- Procesamiento previo: cada pagina se corta en 3 franjas con solape, con lo que cada pagina completa implica 3 inferencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Bangla-Deed-OCR | 8,77 B | 2048 tokens por franja en entrenamiento; base 256 K | OCR bengali/ingles especializado en escrituras; GGUF Q4_K_M + proyector f16 | Apache-2.0 | Hugging Face, GGUF, Ollama, llama.cpp |
| Qwen3-VL-8B-Instruct (base) | 8,19 B de lenguaje | Hasta 256 K | Vision-lenguaje general | Apache-2.0 (segun la model card del modelo ajustado) | Hugging Face, Ollama (`qwen3-vl:8b-instruct`) |
| Tesseract (`ben+eng`) | No disponible (motor OCR clasico, no neuronal de gran escala) | No aplica (procesamiento por pagina) | OCR clasico bengali e ingles | No disponible en la informacion proporcionada | Disponible como software libre; usado por el autor como comparacion |

En las pruebas del autor, sobre paginas limpias Tesseract logra mayor recuerdo de numeros (97,5 % frente a 96,2 %) pero inventa mas (5,5 % frente a 2,8 %); sobre fotos simuladas de movil y en importes de dinero, el modelo ajustado supera claramente a Tesseract. El modelo base de Qwen3-VL-8B-Instruct queda por detras en ambas metricas (77,0 % / 19,1 % en paginas limpias). No se dispone de otros modelos comparables de OCR bengali en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de prueba son documentos tipografiados renderizados desde PDF a 200 dpi, no escaneos de escrituras en papel; las fotos de movil son simuladas a partir de las mismas paginas. El autor advierte de que los resultados pueden ser inferiores en otros documentos.
- La perplejidad de 1,0002 se obtuvo sobre franjas del mismo generador sintetico que los datos de entrenamiento y no demuestra rendimiento sobre escrituras reales.
- Solo se evaluaron numeros; no se midio la exactitud en nombres ni en texto corrido.
- En paginas limpias, Tesseract encuentra mas numeros que este modelo, por lo que usarlo en solitario reduce el recuerdo. El autor recomienda usarlo junto a Tesseract con verificacion cruzada.
- Riesgo de alucinacion: aunque el porcentaje de numeros inventados baja del 19,1 % al 2,8 %, sigue siendo distinto de cero. El marcador `[অপাঠ্য]` reduce las invenciones pero no las elimina.
- Configuracion sensible: usar `repeat_penalty 1.2` degrada el modelo (recuerdo del 88,2 % y 11,6 % de numeros inventados en paginas limpias); el valor recomendado es 1.0, lo que tambien implica revisar cualquier `Modelfile` descargado antes de la correccion del 30 de diciembre de 2026.
- Contexto de entrenamiento limitado a 2048 tokens por franja: las paginas se procesan cortadas en 3 franjas con solape; documentos con estructuras fuera de ese formato pueden degradar la salida.
- Idiomas: solo bengali e ingles; no hay soporte declarado para otras lenguas.
- Sesgos: no disponible en la informacion proporcionada. Las paginas de prueba pueden contener nombres reales y no se publican; el modelo puede exponer o reproducir datos personales presentes en los documentos que procese.
- Licencia Apache-2.0: permite uso comercial con las obligaciones de la licencia (incluida la conservacion de avisos). No se indican restricciones adicionales en la informacion disponible.
- Cuantizacion Q4_K_M: puede introducir perdidas frente al modelo sin cuantizar; no se han publicado comparativas entre cuantizaciones.
- El recuento de parametros de la plataforma figura como no verificado; las cifras de 8,77 B empleadas aqui proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/rahat216/Qwen3-VL-8B-Bangla-Deed-OCR
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio o demo de Ainsheba, papers o blogs adicionales: no disponible en la informacion proporcionada.
