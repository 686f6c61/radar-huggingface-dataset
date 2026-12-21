# shukla14/qwen3.5-0.8b-hindi-ner-lora

## Resumen

`shukla14/qwen3.5-0.8b-hindi-ner-lora` es un adaptador LoRA de tipo PEFT sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a la extraccion de entidades nombradas (NER) en hindi. Concretamente, el adaptador toma una frase en hindi y devuelve un objeto JSON con las entidades de tipo PER (persona), ORG (organizacion) y LOC (localizacion) detectadas, bajo el formato `{"entities":[{"text":"...","type":"PER"}]}`. Lo publica el usuario shukla14 en Hugging Face, con codigo, analisis de datos e informe completo en el repositorio de GitHub del autor.

El modelo base Qwen3.5-0.8B tiene 763.215.680 parametros en el modelo de texto, una arquitectura hibrida que combina atencion lineal Gated DeltaNet con atencion completa en 24 capas, dimension oculta de 1024 y un vocabulario de 248.320 tokens con embeddings atados. El adaptador anade 10.822.656 parametros entrenables con rango r=16 y alpha=32 sobre todas las capas lineales. Se entrena sobre `train_20k` del dataset `shukla14/naamapadam-hi-ner-json-cleaned`, derivado de ai4bharat/naamapadam, y se evalua sobre el conjunto de test de naamapadam hi con 867 frases anotadas manualmente.

Su relevancia radica en que demuestra que un adaptador LoRA pequeno sobre un modelo generativo de menos de mil millones de parametros puede superar ampliamente al modelo base en una tarea estructurada de extraccion de informacion en un idioma de bajos recursos como el hindi: pasa de un F1 micro de 37,01 con 3-shot en el modelo base a 76,13 con el adaptador ajustado, manteniendo ademas una tasa de JSON invalido del 0,58 % frente al 5,31 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido Gated DeltaNet linear attention + full attention |
| Parametros totales | 763.215.680 (modelo base de texto) + 10.822.656 entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (max length de entrenamiento: 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-0.8B, un modelo de 763.215.680 parametros con arquitectura hibrida que alterna capas de atencion lineal Gated DeltaNet con capas de atencion completa, 24 capas, dimension oculta 1024, vocabulario de 248.320 tokens y embeddings atados. El adaptador LoRA usa rango r=16, alpha=32, dropout 0,05 y se aplica sobre todos los modulos lineales (`all-linear`), con 10.822.656 parametros entrenables. La perdida se calcula unicamente sobre los tokens de respuesta, lo que permite que el modelo aprenda el formato JSON de salida sin degradar la representacion del prompt en hindi.

El entrenamiento emplea `train_20k` del dataset `shukla14/naamapadam-hi-ner-json-cleaned`, derivado de ai4bharat/naamapadam. Los hiperparametros son: learning rate 0,0002, schedule coseno, warmup 0,03, weight decay 0,01, 1 epoca, tamano de batch efectivo 32, longitud maxima 512, semilla 42 y precision mixta bf16. Se ejecuta en una Tesla T4 durante 12.437,4 segundos. El checkpoint seleccionado (checkpoint-625) se elige por micro-F1 de validacion (70,24), sin usar el test para la seleccion. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Extraccion de entidades nombradas en hindi limitada a tres tipos: PER (persona), ORG (organizacion) y LOC (localizacion).
- Salida en JSON estricto con el esquema `{"entities":[{"text":"...","type":"PER"}]}`.
- Generacion de texto condicionada por prompt de sistema y mensaje de usuario (chat template de Qwen con `enable_thinking=False`).
- Decodificacion greedy recomendada por el autor.
- Capacidad de seguir instrucciones en hindi para tareas de extraccion estructurada.
- No se reportan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- El adaptador esta especializado en NER; no se documentan capacidades generales de generacion mas alla del formato JSON de entidades.

## Casos de uso

- Extraccion de entidades en noticias en hindi: el adaptador convierte frases de prensa en listas estructuradas de personas, organizaciones y localizaciones, lo que permite indexar y enriquecer corpus periodicos en hindi con metadatos consultables.
- Construccion de grafos de conocimiento en hindi: al devolver JSON con texto y tipo de entidad, la salida se puede cargar directamente en una base de datos de grafos para enlazar personas con organizaciones y localizaciones mencionadas en cada documento.
- Anonimizacion y enmascarado de datos: en pipelines de proteccion de datos, el modelo identifica nombres de personas y organizaciones en hindi para sustituirlos por marcadores antes de almacenar o compartir textos.
- Enriquecimiento de motores de busqueda en hindi: los indices pueden anotarse con entidades detectadas por el modelo para habilitar filtros por organizacion o localizacion en consultas.
- Analisis de opinion y seguimiento de medios: al extraer PER/ORG/LOC de forma consistente sobre grandes volumenes de texto, se pueden agregar menciones por entidad y detectar tendencias en cobertura mediatica en hindi.
- Investigacion academica en PLN para idiomas de bajos recursos: el adaptador y su informe sirven como referencia reproducible para evaluar LoRA sobre modelos generativos pequenos en tareas de NER en hindi, con particiones de validacion y test documentadas.
- Prototipado de asistentes documentales en hindi: integrado en un pipeline de extraccion, el modelo puede alimentar resumenes estructurados de documentos administrativos o legales en hindi, siempre que la salida se valide con el parser JSON del repositorio.

## Benchmarks y rendimiento

Evaluacion sobre naamapadam hi test (867 frases anotadas manualmente). Coincidencia exacta de texto y tipo, con politica de JSON estricto (una salida invalida cuenta como cero predicciones).

| Sistema | P | R | F1 | PER F1 | ORG F1 | LOC F1 | JSON invalido % |
|---|---|---|---|---|---|---|---|
| Adaptador ajustado (este modelo) | 74,61 | 77,71 | 76,13 | 79,03 | 68,94 | 78,88 | 0,58 |
| Modelo base, 3-shot | 29,64 | 49,25 | 37,01 | 41,50 | 33,78 | 35,05 | 5,31 |

Intervalo de confianza bootstrap al 95 % para el micro-F1 (1.000 remuestreos de frases): 73,57 - 78,52. El checkpoint seleccionado en validacion obtuvo un micro-F1 de 70,24.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene 763 millones de parametros, por lo que en bf16 el peso ronda los 1,5 GB y en cuantizacion de 4 bits puede situarse por debajo de 1 GB, pero no se han publicado cifras medidas para este adaptador.
- GPU recomendadas: el autor entrena en una Tesla T4, lo que indica que el modelo cabe en GPU de gama media con al menos 16 GB de VRAM en bf16. No se especifican GPUs recomendadas para produccion.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8-16 GB de VRAM segun cuantizacion, aunque no hay mediciones publicadas.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`), aplicando el chat template de Qwen con `enable_thinking=False` y decodificacion greedy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shukla14/qwen3.5-0.8b-hindi-ner-lora | 763 M base + 10,8 M adaptador | no disponible (entrenamiento a 512) | NER hindi (PER/ORG/LOC) en JSON | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base, 3-shot) | 763 M | no disponible | Generacion general; NER hindi zero/3-shot | apache-2.0 | Hugging Face |
| ai4bharat/naamapadam (referencia de etiquetado) | no disponible | no disponible | NER hindi anotado manualmente | no disponible | Hugging Face |

En la evaluacion del autor, el adaptador supera al modelo base en 3-shot en 39,12 puntos de F1 micro (76,13 frente a 37,01) y reduce la tasa de JSON invalido del 5,31 % al 0,58 %. No se dispone de comparativas con otros adaptadores NER en hindi en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre etiquetas proyectadas por maquina, por lo que hereda sus convenciones y errores: tratamiento inconsistente de titulos, organismos gubernamentales y nacionalidades adjetivales.
- Solo cubre tres tipos de entidad (PER, ORG, LOC); no detecta otras categorias como MISC, fechas, cantidades o direcciones.
- No evaluado fuera de hindi de estilo periodistico; el rendimiento en otros registros o dominios no esta medido.
- Las salidas deben validarse con el parser JSON del repositorio; aunque la tasa de JSON invalido es baja (0,58 %), no es cero.
- Riesgo de alucinacion en la extraccion: el modelo puede generar entidades que no aparecen literalmente en la frase o duplicar menciones; la evaluacion exige coincidencia exacta de texto y tipo.
- La licencia del adaptador es apache-2.0, pero el uso comercial debe verificar tambien las condiciones del modelo base Qwen/Qwen3.5-0.8B y del dataset de entrenamiento.
- No se documentan sesgos especificos, pero al tratarse de un modelo entrenado en un unico idioma y dominio, su comportamiento fuera de ese contexto es incierto.
- La longitud de contexto efectiva del adaptador no se ha publicado; el entrenamiento se limita a 512 tokens, por lo que frases largas pueden degradar la calidad de la extraccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shukla14/qwen3.5-0.8b-hindi-ner-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/shukla14/naamapadam-hi-ner-json-cleaned
- Dataset original: https://huggingface.co/datasets/ai4bharat/naamapadam
- Repositorio con codigo, analisis de datos e informe: https://github.com/utkarsh2338/hindi-ner-research
