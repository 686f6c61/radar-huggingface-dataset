# SpaceWhaleZion/qwen2.5-0.5b-hindi-ner-naamapadam

## Resumen

`SpaceWhaleZion/qwen2.5-0.5b-hindi-ner-naamapadam` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen2.5-0.5B-Instruct`, orientado a reconocimiento de entidades nombradas (NER) en hindi. El adaptador fue entrenado por el usuario SpaceWhaleZion sobre un subconjunto procesado de 12.000 filas del dataset Naamapadam en hindi, y produce como salida un objeto JSON con entidades de tipo PER (persona), ORG (organizacion) y LOC (ubicacion).

El modelo resuelve el problema de extraer entidades estructuradas de texto en hindi con un modelo pequeno (0,5B parametros) y desplegable en hardware modesto, usando el formato instructivo de Qwen2.5 como interfaz. Es relevante porque demuestra el ajuste fino ligero de un modelo multilingue pequeno para una tarea de extraccion de informacion en un idioma de bajos recursos, con evaluacion publicada y un informe reproducible.

El adaptador no es un modelo fusionado: debe cargarse junto al modelo base mediante la libreria PEFT. La evaluacion reportada sobre el split de test de Naamapadam Hindi (867 filas) arroja un F1 exacto de cadena de entidades de 0,379 (intervalo bootstrap del 95 %: 0,355-0,405), frente al 0,062 del modelo base con prompting.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5B en el modelo base; adaptador LoRA de rango 8 (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso secuencias de 256 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en FP16; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parametros. El ajuste fino se realizo con LoRA en FP16, rango 8, alpha 16, dropout 0,05, sobre las proyecciones de atencion q/k/v/o, con longitud de secuencia de 256 tokens, una epoca y semilla 42. El mejor checkpoint se selecciono por perdida de validacion, sin usar etiquetas de test en el entrenamiento ni en la seleccion.

Los datos de entrenamiento provienen de un subconjunto procesado de 12.000 filas del dataset Naamapadam Hindi (licencia CC0). Las etiquetas de entrenamiento son proyecciones automaticas y no se aplico correccion heuristica del ruido de etiquetas. Se realizo un ablation de tamano de datos con 3.000 filas, que obtuvo un F1 de 0,253 frente al 0,379 del ajuste con 12.000 filas. Cada configuracion de entrenamiento uso una sola semilla.

## Capacidades

- Generacion de texto en hindi con el formato instructivo de Qwen2.5.
- Extraccion de entidades nombradas en hindi en formato JSON con las categorias PER, ORG y LOC.
- Tarea de text-generation conversacional heredada del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en este adaptador.
- Capacidad multilingue limitada al hindi en la tarea objetivo (el modelo base es multilingue, pero el adaptador solo se entreno en hindi).

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el modelo recibe un parrafo y devuelve JSON con personas, organizaciones y lugares, util para indexar y enriquecer corpus periodisticos.
- Enriquecimiento de bases de datos documentales: procesar lotes de documentos en hindi para poblar campos estructurados de persona, organizacion y ubicacion antes de la revision humana.
- Prototipado de pipelines de informacion en hindi: servir como componente de extraccion en un sistema mayor de analisis de texto, con un modelo de 0,5B desplegable en GPU de consumo.
- Investigacion academica sobre NER en idiomas de bajos recursos: el adaptador y su informe permiten reproducir el ajuste LoRA y comparar con el modelo base con prompting (F1 0,379 frente a 0,062).
- Filtrado y clasificacion previa de menciones: detectar rapidamente si un texto en hindi contiene nombres de personas u organizaciones antes de enviarlo a un modelo mayor.
- Evaluacion de calidad de datos: usar el adaptador como linea base para medir el ruido de etiquetas en conjuntos anotados en hindi, dado que el propio modelo se entreno con etiquetas proyectadas automaticamente.
- Demostracion educativa de PEFT: ejemplo de adaptador LoRA pequeno con evaluacion publicada y codigo en GitHub para ensenar ajuste fino ligero.

## Benchmarks y rendimiento

Evaluacion sobre el split de test de Naamapadam Hindi (867 filas), F1 exacto de cadena de entidades tras normalizacion de espacios:

| Modelo / configuracion | F1 global | PER | ORG | LOC | JSON invalido |
|---|---|---|---|---|---|
| Adaptador LoRA con 12.000 filas | 0,379 (IC 95 %: 0,355-0,405) | 0,401 | 0,288 | 0,442 | 5,54 % |
| Adaptador LoRA con 3.000 filas (ablation) | 0,253 | No disponible | No disponible | No disponible | No disponible |
| Modelo base con prompting | 0,062 | No disponible | No disponible | No disponible | No disponible |

Cada configuracion de entrenamiento uso una sola semilla. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 0,5B parametros; en FP16 ocupa aproximadamente 1 GB de pesos, y en cuantizacion de 4 bits alrededor de 0,3-0,4 GB, mas el adaptador LoRA (de pocos MB).
- Cabe con holgura en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, y tambien en CPU con llama.cpp u Ollama si se fusiona el adaptador con el modelo base.
- GPU de datacenter (A100, H100) no son necesarias para este tamano; se usarian solo para procesar lotes grandes en paralelo.
- Opciones de despliegue: PEFT con Transformers para cargar el adaptador; fusion del adaptador con el modelo base para servir con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpaceWhaleZion/qwen2.5-0.5b-hindi-ner-naamapadam | 0,5B (base) + LoRA | No disponible (entrenado a 256) | NER en hindi (JSON PER/ORG/LOC) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | No disponible en la informacion | Generacion de texto instructiva multilingue | Apache-2.0 | Hugging Face |
| Modelos NER hindi basados en BERT (p. ej. variantes de MuRIL o IndicBERT) | No disponible | No disponible | NER en hindi | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con otros modelos NER en hindi en la informacion proporcionada.

## Limitaciones y advertencias

- El F1 global de 0,379 es bajo; ORG es la categoria mas debil (0,288). El modelo produce entidades omitidas, espurias, mal tipadas y con spans parciales.
- Un 5,54 % de las salidas no son JSON valido, por lo que el pipeline debe incluir validacion y reintentos o fallback.
- Las etiquetas de entrenamiento son proyecciones automaticas sin correccion de ruido, lo que limita la calidad del ajuste.
- Entrenado con una sola semilla y sin busqueda de hiperparametros extensa; la varianza entre semillas no esta caracterizada.
- Uso previsto por el autor: investigacion en NER en hindi. No se recomienda su uso en produccion sin revision humana.
- El adaptador no es un modelo fusionado: requiere cargar el modelo base Qwen2.5-0.5B-Instruct con PEFT.
- Licencia Apache-2.0 heredada del modelo base; los datos derivan de Naamapadam (CC0). Se debe citar el modelo base, el dataset original y el paper de Naamapadam.
- El informe del autor registra el uso de asistente de programacion con IA y revision de errores asistida.

## Enlaces

- Hugging Face: https://huggingface.co/SpaceWhaleZion/qwen2.5-0.5b-hindi-ner-naamapadam
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset procesado: https://huggingface.co/datasets/SpaceWhaleZion/naamapadam-hi-ner-12k-processed
- Repositorio de codigo e informe: https://github.com/spacewhale-zion/hindi-ner-naamapadam
