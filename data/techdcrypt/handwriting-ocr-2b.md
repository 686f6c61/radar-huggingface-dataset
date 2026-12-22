# TechDCrypt/handwriting-ocr-2b

## Resumen

Handwriting OCR 2B es un modelo vision-language compacto desarrollado por TechDCrypt, obtenido mediante fine-tuning de Qwen/Qwen3-VL-2B-Instruct. Su proposito es transcribir texto manuscrito en ingles a partir de fotografias y escaneos de paginas completas, sin necesidad de recortar lineas ni de segmentacion previa. El modelo esta disenado para preservar la ortografia, los numeros y los simbolos originales del autor en lugar de corregirlos o completarlos.

La relevancia practica del modelo reside en su reducido tamano y en su capacidad de ejecucion en CPU: la build cuantizada a 4 bits ocupa 1,4 GB en total (1,0 GB del modelo GGUF mas 0,4 GB del proyector multimodal) y requiere aproximadamente 4 GB de RAM, lo que permite procesar documentos localmente sin GPU ni llamadas a API. La version en safetensors ocupa 4 GB y esta pensada para GPU o para fine-tuning adicional con Transformers.

El modelo ofrece dos modos de lectura controlados mediante prompt: transcripcion solo de manuscrito o transcripcion de todo el contenido de la pagina (impreso y manuscrito). Su licencia Apache 2.0 y su compatibilidad con llama.cpp facilitan su integracion en pipelines de digitalizacion documental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language basada en Qwen3-VL-2B-Instruct (transformer multimodal) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el nombre del modelo indica 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192` y `--image-max-tokens 800`) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4 bits); safetensors en precision completa |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 GB) y GGUF (1,0 GB modelo + 0,4 GB mmproj) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un modelo vision-language de la familia Qwen3-VL que procesa imagenes y texto conjuntamente mediante un encoder visual y un modelo de lenguaje. TechDCrypt realizo un fine-tuning sobre esta base utilizando una mezcla de datos privados de escritura manuscrita (no publicados), datos publicos de GNHK (dataset de escritura manuscrita inglesa en condiciones reales, CC BY 4.0) y paginas sinteticas generadas. El dataset IAM se utilizo unicamente para evaluacion.

El entrenamiento esta orientado a la transcripcion literal: el modelo se ajusta para copiar lo escrito tal cual, sin corregir erratas ni completar palabras, y para procesar paginas completas sin recorte previo de lineas. Se distribuyen dos builds: una en safetensors para Transformers (probada con transformers 5.23) y otra en GGUF para llama.cpp con `llama-mtmd-cli`, que requiere cargar conjuntamente el modelo y el archivo `mmproj` del proyector multimodal.

## Capacidades

- Transcripcion de texto manuscrito en ingles a partir de imagenes de paginas completas, sin necesidad de recortar lineas.
- Dos modos de lectura seleccionables por prompt: solo manuscrito o todo el contenido de la pagina (impreso y manuscrito).
- Preservacion literal de ortografia, numeros y simbolos del autor, sin correccion ni autocompletado.
- Procesamiento de paginas completas con un unico prompt, incluyendo formularios cumplimentados.
- Ejecucion en CPU mediante llama.cpp con cuantizacion Q4_K_M, sin GPU ni API externa.
- Compatibilidad con el pipeline `image-text-to-text` de Transformers y con espacios de Hugging Face (demo disponible en navegador).
- No dispone de tool calling, modo thinking, vision general fuera de OCR ni capacidades de audio segun la informacion disponible.

## Casos de uso

- Digitalizacion de apuntes y ensayos manuscritos: el modelo transcribe paginas completas de cuadernos o examenes en una sola pasada, preservando la ortografia original, lo que resulta adecuado para archivar material academico sin edicion manual previa.
- Archivado y busqueda de fondos manuscritos: al convertir imagenes de archivos historicos o administrativos en texto plano, se habilita la indexacion y busqueda full-text sobre documentos que antes solo existian en papel.
- Primera pasada de formularios cumplimentados: el modelo lee campos manuscritos e impresos de formularios con un prompt de "todo en la pagina"; los resultados requieren revision humana, pero reducen el trabajo de transcripcion manual.
- Procesamiento local con requisitos de privacidad: la build GGUF de 1,4 GB se ejecuta en CPU con unos 4 GB de RAM, lo que permite transcribir documentos sensibles en la propia maquina sin enviar imagenes a servicios en la nube.
- Integracion en pipelines documentales con llama.cpp: mediante `llama-mtmd-cli` o llama.cpp embebido, el modelo puede incorporarse a flujos batch de digitalizacion con parametros deterministas (`--temp 0`, `--repeat-penalty 1.05`) para obtener salidas reproducibles.
- Evaluacion y anotacion de datasets de handwriting: el modelo puede generar transcripciones iniciales sobre corpus de escritura manuscrita para acelerar la creacion de ground truth, con revision posterior por anotadores.
- Demo interactiva para pruebas rapidas: el Space de Hugging Face permite evaluar la calidad de transcripcion sobre imagenes propias antes de desplegar el modelo en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor con la build de 4 bits en CPU (no son puntuaciones oficiales de leaderboard). WER: menor es mejor; se ignoran mayusculas y puntuacion.

| Benchmark | Este modelo | Qwen3-VL-2B base |
|---|---|---|
| IAM, lineas manuscritas (100 lineas aleatorias de test), WER | 7,8 % | 8,6 % |
| GNHK, paginas reales (50 paginas aleatorias de test), WER | 30 % | 39 % |
| Formularios manuscritos sinteticos (30), campos leidos exactamente | 74 % | 75 % |

Notas del autor: en GNHK se recortaron los bucles de repeticion antes de puntuar ambos modelos; sin ese recorte, el modelo base obtiene 88 % y este modelo no cambia. En formularios, este modelo uso el prompt de "todo en la pagina" y el base un prompt de transcripcion simple. Velocidad: aproximadamente 8 segundos por pagina GNHK en CPU Apple M5 Pro con 6 hilos; paginas densas y CPUs mas antiguas tardan mas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la build GGUF Q4_K_M (1,0 GB + 0,4 GB de mmproj) funciona en CPU con unos 4 GB de RAM. La build safetensors ocupa 4 GB en disco.
- GPU recomendadas: no se especifican; el autor indica que la build de 4 bits esta pensada para CPU y la de safetensors para GPU o fine-tuning.
- Cabe en GPU consumer: previsiblemente si con la build GGUF o cuantizada, aunque no se publican requisitos de VRAM concretos.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, con `-c 8192 --temp 0 -n 1500 --repeat-penalty 1.05 --image-max-tokens 800`), Transformers 5.23 (`AutoModelForImageTextToText` con `max_pixels=768*1088`), y demo en Hugging Face Spaces.
- Latencia y throughput estimados: unos 8 segundos por pagina GNHK en Apple M5 Pro con 6 hilos en CPU; sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Handwriting OCR 2B (TechDCrypt) | no disponible (nombre indica 2B) | no disponible | OCR de manuscrito ingles, paginas completas | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-VL-2B-Instruct (base) | 2B (segun nombre) | no disponible | Vision-language general | Apache 2.0 | Hugging Face |
| Otros OCR especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable con datos en la informacion disponible es el modelo base Qwen3-VL-2B-Instruct: este fine-tuning mejora el WER en IAM (7,8 % frente a 8,6 %) y en GNHK (30 % frente a 39 %), mientras que en formularios sinteticos el base obtiene una ligera ventaja (75 % frente a 74 %). No se dispone de datos de otros modelos OCR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse para recetas medicas ni historiales clinicos: en las pruebas del autor sustituyo nombres de farmacos por otros incorrectos y leyo mal constantes vitales.
- Puede adivinar una palabra familiar cuando la escritura es poco clara y no proporciona puntuacion de confianza; nombres, numeros e identificadores deben ser verificados por una persona.
- Solo soporta ingles; su rendimiento es debil en diagramas y nombres propios poco frecuentes.
- Riesgo de bucles de repeticion: el autor recomienda cortar la salida en la primera repeticion si una linea se repite muchas veces.
- Requiere imagenes nitidas, en vertical y con iluminacion uniforme, recortadas a la pagina; se recomienda enviar una pagina por vez para maximizar la fiabilidad.
- Los prompts recomendados deben usarse tal cual; otra redaccion puede funcionar peor.
- Los resultados de benchmarks son ejecuciones propias del autor con la build de 4 bits en CPU, no puntuaciones oficiales de leaderboard.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones (GNHK es CC BY 4.0; los datos privados de entrenamiento no se han publicado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TechDCrypt/handwriting-ocr-2b
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/TechDCrypt/handwriting-ocr-2b-demo
- Modelo base Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Dataset GNHK (repositorio original): https://github.com/GoodNotes/GNHK-dataset
- Dataset GNHK a nivel de pagina: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
