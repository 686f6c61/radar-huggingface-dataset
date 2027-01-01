# pritom-banik/banglish-to-bangla-finetuned

## Resumen
`pritom-banik/banglish-to-bangla-finetuned` es un modelo de transliteracion conversiva de bengali romanizado (banglish) a escritura bengali, desarrollado por Pritom Banik y publicado en Hugging Face el 28 de diciembre de 2026. Resuelve un problema practico muy frecuente en el procesamiento del bengali: los usuarios escriben con alfabeto latino ("ami banglay kotha bolte pochondo kori") y las aplicaciones necesitan el texto en escritura nativa ("আমি বাংলায় কথা বলতে পছন্দ করি") para busqueda, normalizacion o indexacion.

Tecnicamente es un seq2seq MarianMT de unos 60,5 millones de parametros, afinado desde `sk-community/romanized-bengali-transliterator-60M` sobre un subconjunto de 15.000 muestras del dataset `Bengali_Banglish_80K_Dataset`. Su relevancia es de nicho: no compite como LLM generalista, sino como componente ligero y desplegable en CPU para pipelines de normalizacion de texto bengali.

El repositorio ocupa 0,5 GB, tiene 145 descargas y 1 like en el momento de la consulta, con licencia no declarada en los metadatos del Hub y herencia de CC-BY-NC 4.0 segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq MarianMT (encoder-decoder) |
| Parametros totales | 60.554.496 (~60M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible oficialmente; el ejemplo de la model card trunca a `max_length=256` tokens |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16; cuantizacion no documentada) |
| Idiomas soportados | Bengali (bn) y bengali romanizado (banglish) |
| Licencia | No declarada en metadatos; segun la model card se hereda de la base (CC-BY-NC 4.0) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura MarianMT, un transformer encoder-decoder estandar para traduccion automatica y tareas seq2seq, con tokenizador basado en SentencePiece (la model card pide instalar `sentencepiece` y `sacremoses`). El pipeline declarado en los metadatos del Hub es `text-generation`, aunque la model card y los tags indican `text2text-generation`; para uso real debe cargarse con `MarianMTModel` y `MarianTokenizer`.

El entrenamiento consistio en un afinado supervisado sobre un subconjunto de 15.000 muestras del dataset `Bengali_Banglish_80K_Dataset` (Mendeley Data), partiendo de `sk-community/romanized-bengali-transliterator-60M`. No se documentan hiperparametros, numero de pasos, composicion exacta del dataset, ni uso de RLHF/DPO. Se trata, por tanto, de una transliteracion puramente secuencial sin etapa de alineamiento preferencial.

## Capacidades
- Transliteracion de banglish a escritura bengali a nivel de frase.
- Normalizacion de texto bengali romanizado (unificacion de grafias latinas a caracteres nativos).
- Generacion con decodificacion por haz (`num_beams=4` en el ejemplo oficial).
- Procesamiento de lotes cortos: el ejemplo trunca a 256 tokens.
- Ejecucion en CPU o GPU indistintamente (`torch.device` con fallback a CPU).
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- No es un modelo de traduccion semantica entre idiomas: solo convierte la representacion romanizada a la escritura nativa.

## Casos de uso
- Normalizacion de consultas en buscadores bengali: el modelo convierte consultas escritas en banglish a escritura nativa antes de indexarlas o compararlas con un corpus bengali ya normalizado, mejorando la recuperacion sin exigir al usuario cambiar de teclado.
- Moderacion de contenido en redes sociales: los mensajes escritos en alfabeto latino se transliteran a bengali para aplicar filtros lexicos y listas de palabras clave que solo existen en escritura nativa.
- Preprocesamiento para pipelines de NLP bengali: como paso previo a tokenizadores, clasificadores o modelos mayores entrenados solo en bengali nativo, el modelo aporta texto consistente a partir de entradas mixtas.
- Atencion al cliente en chat: transliterar los mensajes del usuario para almacenarlos, buscarlos o derivarlos a sistemas de ticketing que trabajan con escritura bengali, con una huella de 60M de parametros apta para servidores modestos.
- Investigacion linguistica y construccion de corpus: generacion de pares banglish-bengali para analisis de variacion ortografica o para ampliar datasets de transliteracion.
- Prototipado en CPU: al ser un modelo de 60M y ~0,5 GB de repo, permite desplegar una API local de transliteracion sin GPU, util para demos y validaciones rapidas.
- Estandarizacion de formularios y datos de usuario: convertir nombres y direcciones introducidos en banglish a escritura bengali para informes oficiales, con revision humana recomendada por la propia model card.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas como BLEU, chrF, exact match ni comparaciones cuantitativas con modelos alternativos; solo muestra un ejemplo cualitativo de entrada y salida esperada.

## Requisitos de hardware
- VRAM estimada: ~0,25 GB en fp16 para los ~60,5M de parametros, mas overhead de activaciones; en torno a 0,5-1 GB en fp32. El tamano del repositorio es de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100). No requiere GPU de datacenter.
- Cabe sobradamente en GPUs de consumo e incluso en CPU; el ejemplo oficial contempla ejecucion en CPU.
- Opciones de despliegue: `transformers` con `MarianMTModel` y `MarianTokenizer` (metodo documentado). El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo; el formato safetensors y la arquitectura MarianMT no son compatibles de forma nativa con GGUF/Ollama.
- Latencia y throughput: no disponibles. Por el tamano del modelo y la decodificacion con `num_beams=4`, se espera baja latencia en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pritom-banik/banglish-to-bangla-finetuned` | ~60M | No disponible (256 en el ejemplo) | Banglish a bengali | No declarada; heredada CC-BY-NC 4.0 segun card | Hugging Face, 145 descargas |
| `sk-community/romanized-bengali-transliterator-60M` (modelo base) | ~60M | No disponible | Transliteracion romanizado-bengali | CC-BY-NC 4.0 segun la model card del afinado | Hugging Face |
| Otros modelos de transliteracion banglish-bengali | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado es el modelo base del que deriva; no hay datos en la informacion proporcionada sobre alternativas de terceros ni comparativas de rendimiento entre ambos.

## Limitaciones y advertencias
- El banglish carece de ortografia estandar: distintas grafias latinas de la misma palabra bengali pueden degradar la precision.
- Dialectos regionales y expresiones informales reducen el rendimiento esperado.
- Las frases con mezcla de codigo bengali-ingles pueden no manejarse correctamente; en particular, las palabras inglesas que deberian permanecer en ingles o traducirse se transliteran en lugar de conservarse.
- El modelo puede generar palabras bengali incorrectas o incompletas; la propia model card recomienda verificacion humana en aplicaciones que exijan alta precision.
- No es un modelo de traduccion: no traduce significado entre idiomas, solo cambia la representacion.
- Riesgo de alucinacion presente en el sentido de producir transliteraciones plausibles pero incorrectas, sin marca de confianza.
- Restriccion de licencia: la licencia no esta declarada en los metadatos del Hub y la model card indica herencia de CC-BY-NC 4.0 del modelo base, lo que impediria el uso comercial sin autorizacion; ademas deben verificarse las licencias del dataset `Bengali_Banglish_80K_Dataset`.
- El pipeline declarado (`text-generation`) no coincide con la arquitectura real (seq2seq); usar `text2text-generation` y la clase `MarianMTModel`.
- No apto para aplicaciones criticas o de alto riesgo sin revision humana.
- Entrenado sobre solo 15.000 muestras, lo que limita la cobertura de vocabulario y dominios.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pritom-banik/banglish-to-bangla-finetuned
- Modelo base: https://huggingface.co/sk-community/romanized-bengali-transliterator-60M
- Dataset: https://data.mendeley.com/datasets/4dnrwbxt8n/1
- Paper: no disponible
- Demo: no disponible
