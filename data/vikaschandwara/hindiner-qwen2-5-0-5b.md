# vikaschandwara/HindiNER-Qwen2.5-0.5B

## Resumen

HindiNER-Qwen2.5-0.5B es un adaptador LoRA de parametros eficientes entrenado sobre Qwen/Qwen2.5-0.5B-Instruct para la extraccion de entidades nombradas (NER) en hindi, devolviendo la salida en JSON. Lo desarrolla Vikas Chandwara (MNIT Jaipur) como modelo de investigacion, y esta disenado para reconocer tres tipos de entidad: PER (persona), ORG (organizacion) y LOC (ubicacion).

El adaptador anade 8.798.208 parametros entrenables (un 1,7497% del total) sobre un modelo base de 494.032.768 parametros, y se entrena con LoRA (rank 16, alpha 32) sobre el dataset vikaschandwara/naamapadam-hi-processed. Su relevancia radica en que demuestra que un ajuste fino ligero sobre un modelo de 0,5B puede mejorar drasticamente el rendimiento en NER hindi: el F1 global pasa de 9,76% en el modelo base a 56,06% con el adaptador principal, y la tasa de JSON invalido baja del 12,57% al 0%.

Es un modelo experimental orientado a investigacion, no un sistema NER de grado produccion, y su ventana de contexto, cuantizaciones e idiomas adicionales no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 494.032.768 (modelo base) + 8.798.208 (adaptador entrenable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct (revision 7ae557604adf67be50417f59c2c2f167def9a775) y aplica un adaptador LoRA con rank 16, alpha 32 y dropout 0,05. El entrenamiento se realizo en una NVIDIA Tesla T4 con precision FP16 para el modelo base y FP32 para los adaptadores, con una tasa de aprendizaje de 0,0002, 2 epocas, tamano de batch efectivo de 16 y semilla 42.

Se usaron 5000 ejemplos de entrenamiento para el adaptador principal, 2500 para la ablacion y 500 de validacion. La seleccion de checkpoint se baso exclusivamente en la perdida de validacion libre de fuga de datos: el modelo principal selecciono la epoca 2 y el de ablacion la epoca 1. El entrenamiento principal duro 15,15 minutos y el pico de memoria GPU fue de 8,98 GB. El modelo se publica como adaptador PEFT en la raiz del repositorio, con el adaptador de ablacion en la carpeta ablation_2500/.

## Capacidades

- Extraccion de entidades nombradas en hindi con salida en JSON estructurado.
- Tipos de entidad soportados: PER (persona), ORG (organizacion) y LOC (ubicacion).
- Generacion de texto conversacional (heredada del modelo base Qwen2.5-0.5B-Instruct).
- Instruccion de sistema especifica: devolver solo un objeto JSON valido con un array `entities`, copiando exactamente el texto de la entidad de la frase de entrada.
- Manejo de frases sin entidades: devuelve `{"entities":[]}`.
- Soporte multilingue limitado al hindi segun la informacion disponible.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el modelo procesa frases y devuelve en JSON las personas, organizaciones y ubicaciones mencionadas, lo que facilita la indexacion y el analisis de contenido noticioso.
- Construccion de bases de conocimiento: a partir de texto hindi no estructurado, el modelo genera entidades etiquetadas que pueden alimentar grafos de conocimiento o bases de datos relacionales.
- Anonimizacion y enmascaramiento de datos: el modelo permite localizar nombres de personas y organizaciones en documentos hindi para su posterior redaccion o pseudonimizacion.
- Analisis de redes sociales en hindi: extraccion de entidades de publicaciones para estudios de opinion, seguimiento de marcas o deteccion de menciones geograficas.
- Investigacion academica en PLN para idiomas de bajos recursos: el modelo sirve como linea base reproducible (adaptador de 1,75% de parametros entrenables) para comparar metodos de NER en hindi.
- Etiquetado asistido de corpus: el modelo puede preetiquetar datos hindi para revision humana en proyectos de anotacion, reduciendo el esfuerzo manual.
- Integracion en pipelines de datos: al devolver JSON valido (0% de JSON invalido en test), la salida puede consumirse directamente por sistemas posteriores sin validacion adicional.

## Benchmarks y rendimiento

Evaluacion sobre las 867 filas originales del test de Naamapadam hindi. Todos los valores son porcentajes.

| Entidad | F1 baseline | F1 ablacion | Precision principal | Recall principal | F1 principal | IC 95% F1 principal |
|---|---:|---:|---:|---:|---:|---:|
| PER | 9,65 | 50,47 | 64,71 | 58,73 | 61,58 | 56,94 - 66,00 |
| ORG | 11,69 | 34,57 | 46,41 | 41,90 | 44,04 | 39,50 - 48,42 |
| LOC | 7,25 | 48,06 | 68,66 | 52,44 | 59,46 | 54,44 - 64,11 |
| overall | 9,76 | 45,18 | 60,60 | 52,15 | 56,06 | 53,19 - 58,90 |

Hallazgos clave: el F1 global mejora de 9,76% a 56,06% (mejora absoluta de 46,30 puntos porcentuales; IC 95% emparejado de 43,26 a 49,30 puntos). La tasa de JSON invalido baja del 12,57% al 0%. Los intervalos de confianza se calcularon con 5000 remuestreos bootstrap emparejados con semilla 42. El tiempo de inferencia en test fue de 385,62 segundos.

Metodologia de evaluacion: el emparejamiento de entidades exige coincidencia de texto y tipo tras normalizacion Unicode NFC y de espacios; las entidades duplicadas se cuentan por emparejamiento de multiconjuntos; las salidas JSON invalidas se tratan como predicciones vacias. Siete filas de test requirieron interpretacion de limites BIO y se retuvieron tres frases vacias. El orden original de test se preservo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico durante el entrenamiento fue de 8,98 GB en una Tesla T4, por lo que la inferencia en FP16 deberia requerir bastante menos.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA Tesla T4; el modelo base de 0,5B cabe en GPU consumer.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o menos en FP16, aunque no se documentan requisitos exactos.
- Opciones de despliegue: PEFT (biblioteca declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el test de 867 filas tardo 385,62 segundos en la T4 de entrenamiento; no se documenta throughput por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HindiNER-Qwen2.5-0.5B | 494M base + 8,8M adaptador | no disponible | 56,06 (overall) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 494M | no disponible | 9,76 (overall, baseline) | Apache-2.0 | Hugging Face |
| HindiNER-Qwen2.5-0.5B (ablacion 2500) | 494M base + adaptador | no disponible | 45,18 (overall) | Apache-2.0 | Hugging Face (ablation_2500/) |

No se dispone de datos de otros modelos NER hindi comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion, no un sistema NER de grado produccion.
- Puede omitir entidades nombradas, producir falsos positivos, clasificar mal organizaciones o extraer spans incorrectos.
- El dataset contiene etiquetas generadas por maquina y posible ambiguedad de anotacion.
- Los intervalos bootstrap miden la incertidumbre de muestreo del test, no la variabilidad entre semillas de entrenamiento.
- Analisis de errores sobre 30 frases erroneas: 9 con errores multiples, 7 falsos positivos, 6 entidades omitidas, 5 errores de limite y 3 confusiones de tipo.
- El rendimiento en ORG es notablemente inferior (F1 44,04) que en PER (61,58) y LOC (59,46).
- Soporte linguistico limitado al hindi; no se documentan otros idiomas.
- Aunque la licencia es Apache-2.0, el modelo base y el adaptador comparten esa licencia; verificar condiciones para uso comercial en produccion.
- Requiere aplicar el adaptador PEFT sobre el modelo base Qwen2.5-0.5B-Instruct en la revision indicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikaschandwara/HindiNER-Qwen2.5-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/vikaschandwara/naamapadam-hi-processed
- Documentacion PEFT: https://huggingface.co/docs/peft/
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper Naamapadam: https://arxiv.org/abs/2212.10168
