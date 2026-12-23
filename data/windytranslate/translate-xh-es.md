# WindyTranslate/translate-xh-es

## Resumen

`translate-xh-es` es un modelo de traduccion automatica neuronal para el par xhosa (xh) a espanol (es), publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un fine-tune del modelo Marian de Helsinki-NLP `Helsinki-NLP/opus-mt-xh-es`, al que se le aplico un ajuste LoRA entrenado sobre datos de corpus paralelo y posteriormente fusionado en los pesos base.

El modelo cuenta con 75.791.622 parametros y un tamano de repositorio de 0,3 GB, lo que lo situa en la categoria de modelos seq2seq ligeros, aptos para despliegue en CPU o GPU de gama baja. Su relevancia radica en cubrir un par linguistico de bajos recursos (xhosa-espanol) con una licencia permisiva Apache 2.0 y un formato directamente cargable con `transformers`.

La evaluacion publicada por el autor es una puntuacion de cribado (screening) sobre 48 frases de FLORES-200 dev, con chrF++ de 31,71 y BLEU de 9,43, lo que se clasifica como "Usable" segun la propia escala del autor. No se trata de un resultado de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 75.791.622 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo incluye safetensors; el autor indica que otras builds como CTranslate2 INT8 no estan incluidas) |
| Idiomas soportados | xhosa (xh) como origen, espanol (es) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Marian seq2seq de tipo transformer encoder-decoder, heredado de `Helsinki-NLP/opus-mt-xh-es`. El autor no documenta cambios en la arquitectura base, solo en los pesos: se aplico un fine-tune LoRA con el metodo denominado `windy-hallmark` sobre datos de corpus paralelo, fusionando despues la adaptacion en los pesos originales.

Segun la model card, se modificaron 36 de los 254 tensores, con un delta absoluto maximo de peso de 7,219e-05, verificado tensor a tensor contra el original el 2026-07-26. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica de texto de xhosa a espanol, unica direccion soportada.
- Generacion de texto condicionada a la tarea de traduccion (`text2text-generation`).
- Integracion directa con la libreria `transformers` mediante `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatible con endpoints de inferencia (`endpoints_compatible` segun los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (vision o audio).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de documentos administrativos o legales en xhosa a espanol: el modelo puede procesar texto plano por lotes mediante `generate()` con padding, adecuado para normalizar contenidos antes de su revision humana.
- Localizacion de contenidos web: integrable en un pipeline de preprocesado que traduzca cadenas de interfaz o articulos en xhosa a espanol antes de pasar por un editor humano, dado su tamano reducido (0,3 GB) y su licencia permisiva.
- Subtitulado y transcripcion asistida: traduccion de transcripciones en xhosa a espanol como paso intermedio en flujos de postproduccion, con revision posterior por la calidad limitada del cribado.
- Atencion al cliente multilingue en entornos con comunidades xhosahablantes: el modelo puede actuar como capa de traduccion en un sistema de ticketing, traduciendo mensajes entrantes en xhosa a espanol para agentes que no dominan el idioma.
- Investigacion en traduccion de bajos recursos: util como linea base reproducible para comparar tecnicas de fine-tune (LoRA, full fine-tune) en pares linguisticos con pocos datos, gracias a la trazabilidad documentada de los tensores modificados.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~76M de parametros en safetensors, puede ejecutarse en CPU o en GPU consumer para tareas de traduccion por lotes sin requisitos de memoria elevados.
- Generacion de datos sinteticos paralelos: uso del modelo para producir corpus xhosa-espanol preliminares que alimenten entrenamientos posteriores, siempre con filtrado de calidad.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (Xhosa → Espanol) | 31,71 | 9,43 | Usable |

El autor indica que la medicion se realizo el 2026-08-04 y que se trata de una puntuacion de cribado, no de un resultado de publicacion. La escala de bandas del autor es: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~76M de parametros, la inferencia en precision completa requiere aproximadamente 0,3-0,6 GB de memoria, dependiendo del tamano de lote y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es sobrada para este modelo; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: `transformers` (soporte nativo segun la model card); el autor menciona que otras builds como CTranslate2 INT8 no estan incluidas en el repositorio. No se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-xh-es | 75,79M | no disponible | chrF++ 31,71 / BLEU 9,43 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-xh-es | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada | apache-2.0 (segun atribucion del autor) | Hugging Face |
| Otros modelos de traduccion xh-es | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion disponible es el modelo base `Helsinki-NLP/opus-mt-xh-es`, del que deriva este fine-tune. No se dispone de datos de rendimiento del modelo base en la informacion proporcionada, por lo que no es posible cuantificar la mejora del fine-tune.

## Limitaciones y advertencias

- Direccion unica: solo traduce de xhosa a espanol; no soporta la direccion inversa.
- Evaluacion limitada: la puntuacion publicada corresponde a 48 frases de FLORES-200 dev, un cribado y no un resultado de publicacion; la fiabilidad estadistica es baja.
- La verificacion de cambios en los pesos es una afirmacion sobre procedencia, no sobre calidad.
- El autor advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicado.
- No se documentan sesgos conocidos, pero al ser un modelo de traduccion de bajos recursos, es esperable una cobertura limitada de dominios especializados y variantes dialectales del xhosa (no confirmado en la informacion disponible).
- Riesgo de alucinacion en traduccion: no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion; el autor incluye un aviso de atribucion a Helsinki-NLP/opus-mt-xh-es.
- Para produccion, se recomienda revision humana y evaluacion adicional en el dominio concreto de uso, dado el caracter de cribado de las metricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-xh-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-xh-es
- Catalogo del autor: https://windytranslate.com/models/translate-xh-es
- Aplicacion web del autor: https://windytraveler.com
