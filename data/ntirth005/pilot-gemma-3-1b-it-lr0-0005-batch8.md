# ntirth005/pilot-gemma-3-1b-it-lr0.0005-batch8

## Resumen

`pilot-gemma-3-1b-it-lr0.0005-batch8` es un adaptador LoRA publicado por el usuario ntirth005 que especializa el modelo base `google/gemma-3-1b-it` en la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. No es un modelo completo: se distribuye como pesos PEFT (safetensors) que deben cargarse sobre el modelo base de Google, y su función concreta es extraer entidades de tipo persona (PER), organización (ORG) y localización (LOC) a partir de texto en hindi.

El adaptador se entrenó sobre 5.000 filas del conjunto `naamapadam-hi` procesado, con rango LoRA 16, alpha 32, dropout 0,05 aplicado a todas las capas lineales, durante 625 pasos (batch efectivo 8, learning rate 0,0005 con scheduler coseno) en una GPU Tesla T4, en aproximadamente 51 minutos de entrenamiento. El checkpoint se seleccionó por pérdida de validación (0,1341), sin usar datos de test.

Su relevancia es acotada pero clara: demuestra un flujo de ajuste fino ligero y reproducible para una tarea de extracción de información en un idioma con recursos limitados como el hindi, con un formato de salida JSON directamente consumible por pipelines de extracción. El tamaño del repositorio (2,1 GB) incluye los artefactos del adaptador y del modelo base asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3 1B, modelo base) con adaptador LoRA (r=16, alpha=32, dropout=0,05, todas las capas lineales) |
| Parametros totales | No disponible (modelo base Gemma 3 1B; adaptador LoRA con r=16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-1b-it`, un transformer decoder-only de aproximadamente 1.000 millones de parámetros. La adaptación se realiza mediante LoRA con rango 16, alpha 32 y dropout 0,05 en todas las capas lineales, lo que permite entrenar un número reducido de parámetros adicionales manteniendo congelados los pesos del modelo base.

El entrenamiento utilizó 5.000 filas del archivo `train_pilot_5k.jsonl`, derivado del dataset `naamapadam-hi`, con learning rate 0,0005, scheduler coseno, batch efectivo de 8, 625 pasos, semilla 0 y precisión fp32 sobre una Tesla T4. El tiempo total de entrenamiento fue de 50,7 minutos (53,7 minutos de GPU en total). El checkpoint final se eligió por pérdida de validación (0,1341) y los datos de test no se emplearon durante el proceso. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas adicionales de alineamiento.

## Capacidades

- Reconocimiento de entidades nombradas en hindi para las categorías PER (persona), ORG (organización) y LOC (localización).
- Generación de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.
- Extracción de entidades a partir de prompts construidos según la función `hindi_ner.build_messages` del repositorio del proyecto.
- Capacidades heredadas del modelo base Gemma 3 1B-it (generación de texto, instrucciones), aunque no están validadas ni documentadas para este adaptador.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Extracción de entidades en documentos administrativos en hindi: el adaptador devuelve un JSON con personas, organizaciones y localizaciones, lo que permite indexar o anonimizar documentos de forma automatizada.
- Procesamiento de noticias en hindi: identificar actores (PER, ORG) y lugares (LOC) en titulares y cuerpos de noticia para alimentar sistemas de seguimiento temático o grafos de conocimiento.
- Anonimización previa a publicación: detectar nombres de personas y organizaciones en textos hindi antes de compartirlos con terceros o de enviarlos a otros modelos.
- Enriquecimiento de bases de datos de clientes o proveedores: extraer automáticamente nombres de empresas y localizaciones de formularios o correos en hindi para normalizar registros.
- Pipeline de búsqueda y recuperación: usar las entidades extraídas como metadatos filtrables en un sistema RAG o en un motor de búsqueda documental en hindi.
- Evaluación comparativa de adaptadores LoRA: el repositorio sirve como referencia reproducible (hiperparámetros, datos, métricas) para experimentos de ajuste fino ligero en NER multilingüe.
- Prototipado en entornos con recursos limitados: al partir de un modelo de 1B y un adaptador LoRA, puede ejecutarse en GPU de gama media para validar ideas antes de escalar.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (300 frases etiquetadas automáticamente, coincidencia exacta estricta, 0,3 % de JSON inválido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,683 | 0,721 | 0,701 |
| ORG | 0,511 | 0,575 | 0,541 |
| LOC | 0,681 | 0,756 | 0,717 |
| Global | 0,619 | 0,681 | 0,649 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un modelo base de 1B con adaptador LoRA, la inferencia en fp16 requiere aproximadamente 2-3 GB de VRAM, y en cuantización de 4 bits podría situarse por debajo de 1,5 GB (estimación orientativa, no confirmada en la documentación).
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4; para inferencia son suficientes GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse con la librería `peft` sobre `google/gemma-3-1b-it`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-gemma-3-1b-it-lr0.0005-batch8 | Base 1B + LoRA r=16 | No disponible | NER hindi (JSON) | Apache 2.0 | Hugging Face (PEFT) |
| google/gemma-3-1b-it | 1B | No disponible | Generacion de texto e instrucciones | Gemma Terms | Hugging Face |
| Adaptadores NER hindi sobre modelos multilingues (p. ej. XLM-R) | No disponible | No disponible | NER hindi | Variable | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas específicas de NER en hindi.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para hindi; su rendimiento en otros idiomas no está validado.
- La validación se realizó sobre 300 frases etiquetadas automáticamente, no por anotadores humanos, lo que introduce incertidumbre en las métricas reportadas.
- El F1 global es 0,649, con especial debilidad en la categoría ORG (F1 0,541); no es adecuado para aplicaciones que exijan alta precisión en organizaciones.
- Existe un 0,3 % de salidas con JSON inválido, por lo que el pipeline consumidor debe validar y manejar errores de parseo.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera de dominio.
- El modelo base Gemma 3 1B-it tiene sus propios términos de uso; aunque el adaptador declara Apache 2.0, conviene revisar la compatibilidad con la licencia del modelo base para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y no se documenta pipeline de inferencia estándar; se requiere construir el prompt con `hindi_ner.build_messages`.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.0005-batch8
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de referencia: naamapadam-hi (no se proporciona URL en la información disponible)
