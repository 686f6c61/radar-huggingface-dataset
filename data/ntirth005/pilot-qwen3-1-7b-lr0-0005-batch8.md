# ntirth005/pilot-qwen3-1.7b-lr0.0005-batch8

## Resumen

`pilot-qwen3-1.7b-lr0.0005-batch8` es un adaptador LoRA publicado por el usuario `ntirth005` sobre el modelo base `Qwen/Qwen3-1.7B`, orientado a reconocimiento de entidades nombradas (NER) en hindi con salida en formato JSON. El adaptador se entrenó sobre 4.998 filas del conjunto `naamapadam-hi` procesado y cubre tres tipos de entidad: persona (PER), organizacion (ORG) y localizacion (LOC).

El proyecto tiene caracter de piloto: el propio nombre del repositorio indica una ejecucion de prueba con hiperparametros concretos (learning rate 0,0005, batch efectivo 8, 625 pasos, semilla 0). El adaptador se selecciono por perdida de validacion (0,0618) y no se uso el conjunto de test durante el ajuste. Su interes practico es servir como referencia reproducible de ajuste fino ligero (LoRA r=16, alpha=32) sobre un modelo de 1,7 mil millones de parametros para una tarea estructurada y de dominio linguistico especifico.

Al estar distribuido como adaptador PEFT y no como modelo completo, requiere cargar el modelo base Qwen3-1.7B y aplicar los pesos LoRA encima. El repo ocupa 2,7 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-1.7B) con adaptador LoRA PEFT |
| Parametros totales | Modelo base de 1.700 millones de parametros; adaptador LoRA r=16 sobre todas las capas lineales (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible; los pesos LoRA se entrenaron en fp32 con precision mixta fp16 |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-1.7B`, un transformer decoder-only de 1,7 mil millones de parametros. La configuracion LoRA emplea rango 16, alpha 32, dropout 0,05 y se aplica a todas las capas lineales del modelo base. No se modifican los pesos originales: solo se entrenan las matrices de bajo rango.

El entrenamiento se realizo sobre 4.998 filas de un fichero JSONL derivado del dataset `naamapadam-hi` procesado. Hiperparametros: learning rate 0,0005, planificador coseno, batch efectivo 8, 625 pasos, semilla 0, precision mixta fp16 con pesos LoRA en fp32. Se ejecuto en una GPU Tesla T4 con un tiempo de entrenamiento de 44,5 minutos (49,2 minutos de GPU total). El checkpoint se eligio por perdida de validacion (mejor valor 0,0618) y el conjunto de test no se uso en ninguna fase del ajuste.

La tarea se formula como generacion de una cadena JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`. El prompt exacto se documenta en la funcion `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Extraccion de entidades nombradas en hindi con etiquetas PER, ORG y LOC.
- Generacion de salida estructurada en JSON con la lista de entidades detectadas.
- Ajuste ligero sobre modelo base mediante LoRA, reutilizable con PEFT.
- No se documentan capacidades de generacion abierta, razonamiento, codigo, matematicas, vision, tool calling ni uso como agente; el adaptador esta especializado en la tarea NER.
- Multilingue: solo hindi segun la model card.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el adaptador devuelve un JSON con personas, organizaciones y localizaciones, util para poblar bases de datos de seguimiento informativo.
- Anonimizacion previa a la publicacion de textos: detectar nombres de persona (PER) y organizaciones (ORG) para enmascararlos antes de exponer documentos.
- Indexacion y busqueda semantica: alimentar un indice con entidades etiquetadas para permitir consultas por entidad sobre un corpus en hindi.
- Analisis de documentos legales o administrativos en hindi: extraer partes y jurisdicciones (LOC, ORG) para clasificacion y trazabilidad.
- Construccion de grafos de conocimiento: las tripletas texto-tipo generadas por el modelo sirven como nodos iniciales para enlazar entidades entre documentos.
- Evaluacion comparativa de adaptadores LoRA: al ser un piloto con hiperparametros documentados, sirve como linea base reproducible para medir mejoras de otros ajustes sobre Qwen3-1.7B en NER hindi.
- Prototipado de pipelines de NLP en hindi: integrar el adaptador como paso de preprocesado en flujos que luego invocan otros modelos o reglas.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (300 frases etiquetadas por maquina, coincidencia exacta estricta, 1,0 % de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,734 | 0,772 | 0,752 |
| ORG | 0,609 | 0,575 | 0,592 |
| LOC | 0,722 | 0,720 | 0,721 |
| Global | 0,688 | 0,683 | 0,685 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeno en comparacion con el modelo base; el peso real lo marca Qwen3-1.7B.
- VRAM estimada para inferencia en fp16: alrededor de 3,4 GB solo para pesos del modelo base, mas overhead de contexto y KV cache (estimacion orientativa; no se proporciona dato oficial).
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4, lo que indica que el ajuste cabe en GPUs de gama media con 16 GB. Para inferencia son suficientes GPUs consumer como RTX 3060 12 GB, RTX 4070 o superiores; en cuantizacion de 4 bits el modelo base cabe en GPUs de 8 GB.
- Opciones de despliegue: carga con la libreria `peft` sobre `transformers`; el modelo base puede servirse con vLLM o TGI una vez fusionado el adaptador, y en formato GGUF con llama.cpp u Ollama si se convierte y cuantiza.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el adaptador comparte modelo base con cualquier otro ajuste LoRA sobre Qwen3-1.7B, por lo que la comparativa relevante seria frente a otros adaptadores NER para hindi, de los que no se han aportado metricas.

| Modelo | Parametros | Contexto | F1 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-qwen3-1.7b-lr0.0005-batch8 | 1,7 B (base) + LoRA | no disponible | 0,685 | Apache 2.0 | Hugging Face |
| Alternativas NER hindi | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado exclusivamente en hindi; su uso en otros idiomas no esta respaldado por datos.
- Las metricas de validacion son sobre etiquetado automatico por maquina (300 frases), no sobre anotacion humana, por lo que pueden sobreestimar o sesgar el rendimiento real.
- El F1 de ORG (0,592) es notablemente inferior al de PER y LOC, lo que indica debilidad en la deteccion de organizaciones.
- Se registra un 1,0 % de salidas con JSON invalido en validacion; en produccion conviene validar y reparar la salida antes de consumirla.
- Es un piloto con un unico conjunto de hiperparametros y semilla 0; no hay evidencia de robustez frente a dominios distintos al corpus de entrenamiento.
- Al ser un adaptador PEFT, requiere el modelo base Qwen3-1.7B y su licencia; la licencia Apache 2.0 del adaptador no exime de cumplir la del modelo base.
- Riesgo de alucinacion en la extraccion: el modelo puede inventar entidades o fragmentos de texto que no aparecen en la entrada; se recomienda verificar que cada `text` devuelto exista en el documento original.
- No se documentan sesgos especificos del adaptador; hereda los del modelo base y los del corpus `naamapadam-hi`.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-qwen3-1.7b-lr0.0005-batch8
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de referencia: `naamapadam-hi` (no se proporciona URL en la informacion disponible)
- Repositorio del proyecto con `hindi_ner.build_messages`: no disponible en la informacion proporcionada
