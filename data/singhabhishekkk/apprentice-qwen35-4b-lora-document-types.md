# singhabhishekkk/apprentice-qwen35-4b-lora-document-types

## Resumen

`singhabhishekkk/apprentice-qwen35-4b-lora-document-types` es un adaptador LoRA de PEFT entrenado sobre el modelo base Qwen/Qwen3.5-4B para una tarea muy concreta: clasificar un documento en una de diez categorias (ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume, Scientific) a partir de su texto OCR. Lo publica el usuario singhabhishekkk dentro de un proyecto llamado "apprentice" orientado a evaluar adaptadores pequenos frente a prompts optimizados de modelos comerciales.

El adaptador se ha entrenado con 140 ejemplos "golden" derivados del dataset `anirudh1112/corrected-tobacco-dataset-with-ocr` (una version corregida de Tobacco3482 con OCR), usando exactamente el prompt de clasificacion que envia la herramienta icereed/paperless-gpt, con el texto OCR truncado a unos 4.000 caracteres. El resultado reportado por el autor es de 80,00% de exact match sobre 60 filas retenidas, comparable al prompt optimizado con GEPA sobre claude-haiku-5-5 (80,56% de media en 3 semillas) y por encima del Qwen3.5-4B sin ajustar (71,67%).

Su relevancia es acotada pero clara: demuestra que un LoRA de rango bajo sobre un modelo de 4B puede igualar en una tarea de clasificacion documental a un prompt cuidadosamente optimizado de un modelo frontera, con un coste de entrenamiento minimo (una ejecucion en GPU de Colab con Unsloth en 4 bits). El tamano del repositorio es de 0,2 GB, coherente con un adaptador y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA r=16 sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el prompt trunca el OCR a ~4.000 caracteres) |
| Tipos de cuantizacion | Entrenado con Unsloth en 4 bits; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponibles (el prompt de la tarea esta en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria peft |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 16 aplicado sobre Qwen/Qwen3.5-4B. El entrenamiento se realizo con Unsloth en cuantizacion de 4 bits sobre una GPU de Colab, durante 3 epocas, con learning rate 2e-4, batch size 2 y acumulacion de gradiente 4. La particion train/eval se fijo con semilla 42 sobre 200 filas muestreadas, resultando en 140 ejemplos de entrenamiento y 60 de evaluacion; el autor indica que la misma particion se ha usado para todos los modelos comparados en la tarea.

La innovacion tecnica no esta en la arquitectura sino en el diseno experimental: el adaptador se entrena y evalua con el prompt literal que envia paperless-gpt (idioma ingles, lista de tipos permitidos, titulo vacio y texto OCR limitado a unos 4.000 caracteres), de modo que la comparacion con modelos comerciales mide el mismo contrato de entrada. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Clasificacion de documentos en diez categorias fijas: ADVE, Email, Form, Letter, Memo, News, Note, Report, Resume y Scientific.
- Procesamiento de texto OCR como entrada, con truncado a aproximadamente 4.000 caracteres.
- Generacion de la etiqueta de tipo documental como salida de texto, siguiendo el formato del prompt de paperless-gpt.
- Capacidad de generacion de texto heredada del modelo base Qwen3.5-4B, aunque el adaptador esta especializado en la tarea de clasificacion.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales especificas del adaptador.
- Capacidades multilingues: no disponibles; la tarea y el prompt estan definidos en ingles.

## Casos de uso

- Clasificacion automatica de documentos en paperless-ngx: el adaptador puede sustituir la llamada a un modelo comercial en el flujo de paperless-gpt para asignar el tipo documental a partir del OCR, reduciendo coste y dependencia de API externas.
- Etiquetado masivo de archivos historicos: sobre un fondo documental ya digitalizado con OCR, el adaptador permite procesar lotes en local con un modelo de 4B y asignar tipos documentales sin enviar datos a terceros.
- Clasificacion previa a la extraccion de metadatos: como primer paso de un pipeline, el tipo documental predicho puede condicionar que extractor de campos se aplica despues (por ejemplo, un parser distinto para Form que para Letter).
- Enrutamiento de correspondencia: en un buzon de entrada documental, distinguir Email, Letter, Memo y News permite dirigir cada documento al departamento o cola de revision correspondiente.
- Filtrado de documentos cientificos y curriculos: la clase Scientific y Resume pueden usarse para separar automaticamente material de investigacion y candidaturas del resto del archivo.
- Evaluacion comparativa de prompts frente a fine-tuning: el adaptador sirve como referencia reproducible en tareas de clasificacion documental para medir si un LoRA pequeno iguala a un prompt optimizado de un modelo frontera.
- Prototipado en entornos con GPU limitada: al ser un adaptador de 0,2 GB sobre una base de 4B, permite experimentar con clasificacion documental en una unica GPU consumer.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 60 filas retenidas, metrica exact match, con la misma particion para todas las filas:

| Sistema | Exact match (%) |
|---|---|
| claude-haiku-5-5, prompt original de paperless-gpt | 76,67 |
| claude-haiku-5-5, prompt optimizado con GEPA (media de 3 semillas) | 80,56 (rango 80,00-81,67) |
| Qwen3.5-4B sin ajustar | 71,67 |
| Qwen3.5-4B con este adaptador LoRA | 80,00 |

El autor advierte que una fila equivale a 1,67 puntos, por lo que diferencias de una o dos filas son ruido. El adaptador y el prompt optimizado estan practicamente empatados en esta prueba. El adaptador corresponde a una unica ejecucion de entrenamiento con una semilla (2026-07-10), mientras que las ejecuciones de claude-haiku-5-5 son de diciembre de 2026. Una version anterior de la model card comparaba con gpt-5.4-mini (2026-07-10): 78,33 con prompt original y 81,67 con prompt optimizado, una semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al cargar sobre Qwen3.5-4B en 4 bits, el modelo base ocupa del orden de 2-3 GB de pesos, mas overhead de contexto y runtime.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en una GPU de Colab con Unsloth en 4 bits.
- Cabe en GPU consumer: si, al tratarse de un modelo base de 4B en cuantizacion de 4 bits; no se detallan modelos concretos de GPU.
- Opciones de despliegue: carga con PEFT sobre `Qwen/Qwen3.5-4B` o servicio local con un runtime compatible con adaptadores; no se listan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / sistema | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3.5-4B + LoRA) | Base 4B + adaptador LoRA r=16 | No disponible | 80,00% exact match (60 filas) | apache-2.0 | Hugging Face, 0,2 GB |
| Qwen3.5-4B sin ajustar | 4B | No disponible | 71,67% exact match | No disponible | Modelo base en Hugging Face |
| claude-haiku-5-5 con prompt de paperless-gpt | No disponible | No disponible | 76,67% exact match | Propietaria | API comercial |
| claude-haiku-5-5 con prompt optimizado GEPA | No disponible | No disponible | 80,56% (media de 3 semillas) | Propietaria | API comercial |
| gpt-5.4-mini (prompt original / optimizado) | No disponible | No disponible | 78,33% / 81,67% (una semilla) | Propietaria | API comercial |

## Limitaciones y advertencias

- Evaluado sobre solo 60 filas y para un unico campo (el tipo documental); el propio autor recomienda revalidar sobre los tipos de documento propios de paperless-ngx antes de usar en produccion.
- Entrenado con 140 ejemplos de un unico dataset (Tobacco3482 corregido con OCR); el dominio es limitado y puede no generalizar a otros fondos documentales, idiomas o calidades de OCR.
- Una sola ejecucion de entrenamiento con una semilla; no hay estimacion de varianza del adaptador.
- La comparacion con modelos comerciales usa ejecuciones de fechas distintas y, en el caso de gpt-5.4-mini, una sola semilla.
- El prompt de la tarea esta en ingles y el OCR se trunca a unos 4.000 caracteres; documentos mas largos o en otros idiomas pueden degradar el rendimiento.
- Licencia apache-2.0 para el adaptador, pero el uso queda sujeto tambien a la licencia del modelo base Qwen/Qwen3.5-4B, no detallada en la informacion proporcionada.
- Riesgo de alucinacion de etiquetas fuera de la lista permitida no evaluado en la informacion disponible.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a OCR ruidoso.

## Enlaces

- Hugging Face: https://huggingface.co/singhabhishekkk/apprentice-qwen35-4b-lora-document-types
- Repositorio del benchmark y metodo: https://github.com/singhabhishekkk/apprentice-benchmark/tree/main/tasks/document-type-classification
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/anirudh1112/corrected-tobacco-dataset-with-ocr
- Proyecto paperless-gpt (prompt de referencia): https://github.com/icereed/paperless-gpt
