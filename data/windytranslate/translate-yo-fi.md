# WindyTranslate/translate-yo-fi

## Resumen

`WindyTranslate/translate-yo-fi` es un modelo de traduccion automatica neuronal para la direccion yoruba → fines, publicado por Windstorm Labs dentro de su catalogo abierto de modelos. Se trata de un fine-tune del modelo Marian de Helsinki-NLP (`Helsinki-NLP/opus-mt-yo-fi`), en el que se ha aplicado un LoRA entrenado con datos de corpus paralelos y posteriormente fusionado en los pesos base. El resultado es un modelo seq2seq de 75,5 millones de parametros, con licencia Apache 2.0 y distribuido en formato safetensors.

Su relevancia practica es limitada: la propia evaluacion del autor sobre FLORES-200 dev (48 frases) arroja un chrF++ de 14,56 y un BLEU de 0,42, lo que el autor clasifica como "no recomendado" dentro de su propia escala de bandas. Se trata, por tanto, de un modelo de nicho para experimentacion con traduccion de muy bajos recursos (yoruba y fines) mas que de una alternativa de produccion. El aviso de atribucion y la verificacion tensor a tensor de los pesos son los elementos mas cuidados del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), seq2seq |
| Parametros totales | 75.487.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el repositorio; el autor menciona builds externos con CTranslate2 INT8 no incluidos |
| Idiomas soportados | Yoruba (origen) → fines (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 0,3 GB |
| Modelo base | Helsinki-NLP/opus-mt-yo-fi |
| Libreria | transformers (`AutoModelForSeq2SeqLM`) |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Marian de Helsinki-NLP: un transformer encoder-decoder disenado originalmente para traduccion automatica de bajo consumo. Sobre ese base se aplico un fine-tune con LoRA (`windy-hallmark`) entrenado con datos de corpus paralelos y fusionado en los pesos. Segun la model card, se modificaron 36 de 254 tensores, con una delta absoluta maxima de peso de 7,254e-05, verificada tensor a tensor contra el original el 2026-07-26.

No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del corpus paralelo ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). La verificacion de pesos es el unico mecanismo de trazabilidad destacado: el autor subraya que la comparacion es a nivel de tensor y no de fichero, porque safetensors y `.bin` generan hashes distintos aunque los tensores sean identicos.

## Capacidades

- Traduccion automatica unidireccional de yoruba a fines.
- Generacion de texto condicionada a secuencia de entrada (text2text-generation).
- Carga directa con `AutoTokenizer` y `AutoModelForSeq2SeqLM` de transformers.
- Inferencia por lotes con padding (`tok([...], return_tensors="pt", padding=True)`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No soporta tool calling ni function calling.
- No soporta modo agente ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Cobertura multilingue limitada estrictamente al par yo-fi.

## Casos de uso

- Traduccion de documentos y textos breves yoruba → fines en entornos de investigacion linguistica: el modelo puede procesar frases sueltas o parrafos cortos mediante la API de transformers, aunque la calidad medida (chrF++ 14,56) lo hace adecuado solo como linea base o para comparar con otros sistemas.
- Generacion de corpus paralelos sinteticos para experimentos de NLP de bajos recursos: se puede usar para producir traducciones preliminares de textos yoruba que luego se revisan manualmente, aprovechando su tamano reducido (75,5 M de parametros) para procesar volumenes grandes en CPU.
- Prototipado de pipelines de traduccion en aplicaciones web: el modelo cabe en el repositorio de 0,3 GB y se carga con dos lineas de transformers, lo que permite integrarlo en demos o pruebas de concepto de traduccion yo-fi sin infraestructura GPU.
- Evaluacion comparativa de fine-tunes sobre Marian: al estar verificada la delta de pesos respecto al original, sirve como caso de estudio reproducible para medir el efecto de un LoRA fusionado sobre un modelo base de traduccion.
- Servicio de traduccion de bajo coste en entornos con restricciones de memoria: al ser un seq2seq de 75,5 M de parametros, puede desplegarse en CPU o en GPU consumer para tareas de traduccion de frases cortas en tiempo casi real.
- Integracion en herramientas de accesibilidad o viaje (el autor enlaza Windy Traveler): traduccion puntual de frases yoruba a fines en interfaces conversacionales, siempre con expectativas moderadas de calidad dado el resultado de la evaluacion.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (yoruba → fines) | 14,56 | 0,42 | No recomendado |

La evaluacion se midio el 2026-08-04 y el autor la califica explicitamente como puntuacion de cribado (screening), no como resultado publicable. La escala de bandas del autor es: Excelente ≥60, Bueno 45-60, Usable 30-45, Limitado 15-30, No recomendado <15 (chrF++). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 300 MB para los pesos (75,5 M de parametros), mas el overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU consumer.
- En cuantizacion INT8 (CTranslate2, mencionada pero no incluida en el repositorio) el consumo se reduciria a la mitad, aunque no se aportan cifras concretas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo consumer (GTX 1660, RTX 3060, RTX 4090) es mas que suficiente.
- Cabe en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), endpoints de Hugging Face; el autor menciona builds alternativos con CTranslate2 INT8 fuera del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad yo-fi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-yo-fi | 75,5 M | No disponible | chrF++ 14,56 / BLEU 0,42 (FLORES-200 dev, 48 frases) | Apache 2.0 | Hugging Face, 23 descargas |
| Helsinki-NLP/opus-mt-yo-fi | No disponible en la informacion | No disponible | No disponible | Apache 2.0 (segun la model card del fine-tune) | Hugging Face |
| Otros modelos de traduccion yo-fi | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa posible es con el modelo base `Helsinki-NLP/opus-mt-yo-fi`, del que este fine-tune deriva. La model card no publica la puntuacion del base en el mismo benchmark, por lo que no se puede cuantificar la mejora o el deterioro introducido por el LoRA. No se dispone de datos de otros modelos comparables en la misma direccion linguistica.

## Limitaciones y advertencias

- Calidad muy baja segun la propia evaluacion del autor: chrF++ 14,56 y BLEU 0,42 en FLORES-200 dev, banda "no recomendado". No es apto para produccion sin revision humana.
- Direccion unica: solo traduce yoruba → fines; no soporta la direccion inversa ni otros pares.
- La evaluacion es una puntuacion de cribado sobre 48 frases, no un resultado publicable; la muestra es pequena y puede no representar el rendimiento en dominios reales.
- El autor advierte de que la calidad no es monotona con el tamano del modelo ni con la cantidad de fine-tuning aplicada.
- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque los modelos entrenados con corpus paralelos de bajos recursos suelen reflejar los sesgos de dichos corpus.
- Riesgo de alucinacion en traduccion: no documentado explicitamente, pero inherente a modelos seq2seq de baja calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el autor incluye un aviso de atribucion a Helsinki-NLP por ser el modelo original.
- Los pesos han sido modificados respecto al original; la verificacion tensor a tensor es una declaracion de procedencia, no una garantia de calidad.
- No se incluyen builds en CTranslate2 INT8 en el repositorio, por lo que el despliegue optimizado requiere conversion propia.
- El repositorio tiene un numero muy bajo de descargas (23) y ningun like, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-yo-fi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-yo-fi
- Catalogo del autor: https://windytranslate.com/models/translate-yo-fi
- Aplicacion del autor: https://windytraveler.com
