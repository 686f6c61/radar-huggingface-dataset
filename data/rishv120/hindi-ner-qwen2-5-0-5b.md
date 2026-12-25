# Rishv120/hindi-ner-qwen2.5-0.5b

## Resumen

`Rishv120/hindi-ner-qwen2.5-0.5b` es un adaptador LoRA publicado por el usuario Rishv120 que especializa el modelo base Qwen2.5-0.5B-Instruct en reconocimiento de entidades nombradas (NER) en hindi. No se distribuye como modelo completo, sino como adaptador PEFT que debe cargarse sobre el checkpoint original de Qwen. El objetivo es extraer entidades de tres categorías (PER, ORG y LOC) generando directamente JSON estructurado en lugar de emplear una cabeza de clasificación de tokens clásica.

El entrenamiento se realizó sobre el corpus hindi de AI4Bharat Naamapadam, convertido a formato instrucción-completación, con 19.423 ejemplos de entrenamiento, 12.631 de validación y 867 de test. El adaptador entrena 4.399.104 parámetros con rango LoRA 8 y precisión FP16, en una única época sobre una NVIDIA Tesla T4 (unos 41 minutos de entrenamiento).

Su relevancia es metodológica: demuestra que un modelo causal de 0,5B parámetros puede abordar NER en un idioma de bajos recursos mediante generación estructurada y ajuste eficiente en parámetros, pasando de un F1 de 0,0770 en el modelo base a 0,4812 tras el ajuste. Es un modelo de investigación y experimentación, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje causal (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | No disponible (el adaptador entrena 4.399.104 parámetros; el tamaño total del modelo base no se indica en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en FP16; no se documentan cuantizaciones del adaptador) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Other (heredada del modelo base; consultar términos de Qwen2.5-0.5B-Instruct) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Metodo de ajuste | LoRA (r=8, alpha=16, dropout=0.05) |
| Framework | Transformers y PEFT |
| Tarea | Reconocimiento de entidades nombradas en hindi (generativa, salida JSON) |
| Categorias de entidad | PER (persona), ORG (organización), LOC (localización) |
| Dataset | ai4bharat/naamapadam (hindi) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer causal de 0,5B parámetros, y le aplica un adaptador LoRA de rango 8 y alpha 16 con dropout 0,05, manteniendo congelados los pesos del modelo base. El ajuste se realizó con tasa de aprendizaje 2e-4, tamaño de lote 4, acumulación de gradientes 4 (lote efectivo 16), una época y precisión FP16. El mejor checkpoint se seleccionó por pérdida de validación (0,097339) en el paso 1200.

El pipeline de datos convirtió las etiquetas BIO de Naamapadam en entidades JSON estructuradas, generó pares de instrucción y completación y validó la integridad del formato (cero valores nulos, cero desajustes JSON y cero entidades inválidas). La tarea se plantea como extracción generativa: el modelo produce JSON con las entidades detectadas en lugar de predecir etiquetas token a token. No se documenta el uso de RLHF, DPO ni datos adicionales fuera de Naamapadam.

## Capacidades

- Extracción de entidades nombradas en hindi para las categorías PER, ORG y LOC.
- Generación de salida estructurada en formato JSON a partir de texto en hindi.
- Formato instrucción-completación: responde a prompts que solicitan la extracción de entidades.
- Capacidad de generación de texto heredada del modelo base Qwen2.5-0.5B-Instruct, aunque el ajuste está orientado a la tarea NER.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso específico para este adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al hindi según la ficha del modelo.

## Casos de uso

- Extracción de entidades en artículos de prensa en hindi: el modelo recibe el texto y devuelve un JSON con personas, organizaciones y localizaciones, útil para indexar y enriquecer contenidos periodísticos.
- Enriquecimiento de bases de conocimiento: procesar documentos hindi para poblar grafos de conocimiento con entidades y relaciones básicas de tipo PER/ORG/LOC.
- Análisis de documentos legales o administrativos en hindi: identificar partes, organismos y jurisdicciones mencionadas en contratos o resoluciones.
- Investigación en NLP para idiomas de bajos recursos: servir como referencia reproducible de ajuste LoRA para NER generativo con un modelo de 0,5B.
- Prototipado de pipelines de extracción de información: validar el enfoque de salida JSON estructurada antes de escalar a modelos mayores o datos propios.
- Filtrado y clasificación de menciones en redes sociales o foros en hindi: detectar organizaciones y localizaciones para análisis de tendencias o alertas.
- Evaluación comparativa de métodos de NER: usar el adaptador como línea base frente a enfoques de token-classification o modelos multilingües más grandes.

## Benchmarks y rendimiento

Evaluación sobre el split de test preservado de 867 ejemplos:

| Modelo | F1 |
|---|---:|
| Modelo base (línea base) | 0,0770 |
| Modelo ajustado | 0,4812 |

Mejora absoluta de F1: +0,4042. Análisis bootstrap pareado con 2.000 remuestreos: mejora media +0,4042, intervalo de confianza del 95 % [0,3751; 0,4303].

Resultados por clase (modelo ajustado):

| Entidad | F1 |
|---|---:|
| PER | 0,4717 |
| ORG | 0,3931 |
| LOC | 0,5747 |

Validez de la salida JSON:

| Modelo | Salidas JSON inválidas |
|---|---:|
| Modelo base | 271 / 867 (31,26 %) |
| Modelo ajustado | 7 / 867 (0,81 %) |

Experimento de ablación con 10.000 ejemplos de entrenamiento:

| Métrica | Modelo principal | Ablación 10K |
|---|---:|---:|
| Pérdida de validación | 0,097339 | 0,103707 |
| F1 en test | 0,4812 | 0,4842 |
| Duración del entrenamiento | 41,16 min | 21,365 min |

La diferencia de F1 entre ambos (0,0030) es pequeña y cada configuración usó una sola semilla; el modelo principal se retuvo por su menor pérdida de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento del adaptador se realizó en una NVIDIA Tesla T4 con aproximadamente 14,56 GB de memoria.
- GPU recomendadas: el entrenamiento documentado usó una Tesla T4; para inferencia, el modelo base de 0,5B más el adaptador es ligero y cabe en GPU de consumo, aunque no se publican mediciones concretas.
- Cabe en GPU de consumo: sí, por el tamaño del modelo base (0,5B) y el reducido tamaño del adaptador, si bien no se documentan pruebas específicas.
- Opciones de despliegue: Transformers y PEFT (según la ficha); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER hindi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rishv120/hindi-ner-qwen2.5-0.5b | Adaptador LoRA sobre 0,5B (4.399.104 entrenables) | No disponible | F1 0,4812 en Naamapadam (test de 867) | Other | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | No disponible en esta ficha | F1 0,0770 en el mismo test | Qwen (consultar términos) | Hugging Face |
| Alternativas de NER hindi (token-classification) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos con otros adaptadores o modelos de NER en hindi en la información proporcionada.

## Limitaciones y advertencias

- Evaluación sobre un split de test pequeño (867 ejemplos), con intervalos de confianza amplios en la mejora estimada.
- Solo cubre tres categorías de entidad (PER, ORG, LOC); no detecta otras clases como fechas, cantidades o miscelánea.
- El rendimiento en hindi puede variar según dominio, estilo de escritura y calidad del texto; no se ha evaluado fuera de dominio.
- La generación puede producir JSON malformado o truncado (0,81 % de salidas inválidas en test).
- El análisis de errores en 30 ejemplos detecta falsos positivos, errores de límites de entidad, clasificación incorrecta y entidades omitidas.
- El experimento de ablación usa una sola semilla por configuración, por lo que las diferencias pequeñas no son concluyentes.
- No está establecido como apto para despliegue en producción; es un modelo de investigación y experimentación.
- La licencia es "other" y hereda las condiciones del modelo base Qwen2.5-0.5B-Instruct; es necesario revisar los términos de uso comercial antes de cualquier aplicación.
- No se ha evaluado en otros idiomas distintos del hindi.
- El repositorio contiene solo el adaptador LoRA, no un modelo autónomo; requiere cargar el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rishv120/hindi-ner-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Naamapadam: https://huggingface.co/datasets/ai4bharat/naamapadam
