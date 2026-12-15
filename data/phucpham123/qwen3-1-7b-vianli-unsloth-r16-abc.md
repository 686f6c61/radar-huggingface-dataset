# phucpham123/Qwen3-1.7B-ViANLI-Unsloth-R16-ABC

## Resumen

Qwen3-1.7B-ViANLI-Unsloth-R16-ABC es un adaptador QLoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-1.7B para una tarea concreta: la inferencia de lenguaje natural (NLI) en vietnamita, formulada como una clasificacion de tres clases (A: implicacion, B: contradiccion, C: neutral). El autor es phucpham123 y el adaptador se publica como un paquete PEFT que incluye los pesos Safetensors, la configuracion y el tokenizer, y que debe cargarse sobre el checkpoint del modelo base en la revision indicada.

El modelo resuelve un problema acotado dentro del proyecto academico SE104: dado un par premisa-hipotesis en vietnamita, decidir la relacion logica entre ambos seleccionando la letra con mayor logit entre los tokens A, B y C. No es un modelo generalista de chat, sino un adaptador especializado que se apoya en las capacidades previas del Qwen3-1.7B. Es relevante porque demuestra un flujo de ajuste eficiente con Unsloth y QLoRA (4-bit NF4) sobre una GPU consumer como la Tesla T4, con un rango y un numero de pasos muy reducidos.

El adaptador se entreno sobre 8.012 muestras de entrenamiento del dataset ViANLI (uitnlp) y alcanza un 54,70 % de accuracy y 54,62 % de macro-F1 en validacion, y un 53,40 % de accuracy y 53,38 % de macro-F1 en el test oficial de 1.000 ejemplos. El tamano del repositorio es de 0,1 GB, coherente con un adaptador de rango bajo y no con un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (QLoRA) sobre transformer decoder-only Qwen/Qwen3-1.7B |
| Parametros totales | No disponible (adaptador LoRA de rango 16; los parametros del modelo base Qwen3-1.7B no se detallan en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion del adaptador (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | Entrenamiento con 4-bit NF4 y computo FP16 (bitsandbytes); el adaptador se puede cargar sobre el base en FP16 o 4-bit |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | No disponible (el archivo LICENSE incluido corresponde al tokenizer del modelo base) |
| Formato de pesos | Safetensors (adaptador PEFT) + configuracion PEFT + tokenizer |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se entrena como LoRA de rango 16 con alpha 32 y dropout 0. El modelo base se cuantiza a 4-bit NF4 con computo en FP16 (QLoRA) y se entrena con Unsloth sobre una Tesla T4. La tarea se plantea como un problema de seleccion de siguiente token: el modelo recibe un prompt de sistema con las instrucciones de NLI en vietnamita y un par premisa-hipotesis, y se calcula cross-entropy sobre los tres logits correspondientes a los tokens A, B y C en la posicion del siguiente token.

El entrenamiento usa el dataset ViANLI de uitnlp con 8.012 muestras de entrenamiento, un learning rate de 1e-4, un batch efectivo de 32 y semilla 42. El checkpoint publicado corresponde a la epoca 2, tras 502 pasos de actualizacion. Se selecciono por macro-F1 en validacion antes de evaluar en test. La inferencia recomendada desactiva el modo de razonamiento del modelo base (etiquetas think desactivadas) y limita el calculo a un unico token de salida (`logits_to_keep=1`), lo que reduce el coste computacional.

## Capacidades

- Clasificacion NLI en vietnamita en tres clases: A (implicacion), B (contradiccion) y C (neutral o insuficiente).
- Generacion de texto conversacional heredada del modelo base Qwen3-1.7B.
- Soporte de plantillas de chat mediante `apply_chat_template` con prompt de sistema.
- Inferencia con cuantizacion 4-bit NF4 y computo FP16 en GPU consumer.
- Seleccion de etiqueta por argmax sobre los logits de los tokens A, B y C.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Clasificacion de pares premisa-hipotesis en vietnamita: el adaptador evalua la relacion logica entre dos frases y devuelve A, B o C, lo que permite construir un modulo de NLI para pipelines de procesamiento de lenguaje natural en vietnamita.
- Filtrado de datos para entrenamiento: se pueden usar las predicciones del adaptador para detectar pares contradictorios o implicados en corpus vietnamitas y depurar conjuntos de datos antes de entrenar otros modelos.
- Apoyo a sistemas de preguntas y respuestas legales: la model card menciona que la calidad de respuesta legal y de citacion de articulos y clausulas debe medirse con el conjunto de preguntas del proyecto, por lo que el adaptador sirve como componente de verificacion de coherencia entre premisa y conclusion.
- Verificacion de coherencia en resumenes o respuestas generadas: dado un texto fuente (premisa) y una afirmacion candidata (hipotesis), el modelo indica si la afirmacion se deduce, contradice o no esta respaldada.
- Clasificacion de reclamaciones o incidencias en vietnamita: si se reformula la incidencia como par premisa-hipotesis, el adaptador puede apoyar la categorizacion en flujos de atencion al cliente.
- Investigacion academica en NLI de bajo recurso: el adaptador sirve como linea base reproducible de ajuste QLoRA sobre Qwen3-1.7B con el dataset ViANLI para comparar tecnicas de cuantizacion y ranking LoRA.
- Integracion en sistemas de evaluacion automatica: al devolver una etiqueta discreta y determinista por argmax, es facil de encadenar en pipelines de evaluacion de modelos o de anotacion semiautomatica.

## Benchmarks y rendimiento

| Conjunto | Numero de ejemplos | Accuracy | Macro-F1 |
|---|---:|---:|---:|
| Validacion | 1.000 | 54,70 % | 54,62 % |
| Test tras eliminar dos pares duplicados con train | 998 | 53,31 % | 53,28 % |
| Test oficial | 1.000 | 53,40 % | 53,38 % |

La model card indica que una version previa de rango 16, evaluada sobre los mismos 998 ejemplos con un esquema de puntuacion basado en log-probabilidades de las etiquetas en vietnamita, obtuvo un 52,21 % de macro-F1. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador se entrena y evalua con el modelo base en 4-bit NF4 sobre una Tesla T4 (16 GB), por lo que la inferencia cabe con holgura en GPUs de 16 GB.
- GPU recomendadas: Tesla T4 (usada en el entrenamiento y en la evaluacion), y por extension cualquier GPU consumer con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4080, RTX 4090).
- Cabe en GPU consumer: si, con cuantizacion 4-bit NF4 en tarjetas de 16 GB o superiores; en FP16 el modelo base Qwen3-1.7B requiere aproximadamente el doble de memoria.
- Opciones de despliegue: Transformers + PEFT + bitsandbytes (flujo documentado en la model card, con `attn_implementation="sdpa"` y `device_map={"": 0}`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. La inferencia se limita a un token (`logits_to_keep=1`), lo que reduce el coste respecto a generacion completa.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en ViANLI | Licencia |
|---|---|---|---|---|---|
| Qwen3-1.7B-ViANLI-Unsloth-R16-ABC | Adaptador QLoRA sobre Qwen3-1.7B | Rango 16 sobre base de 1,7B | No disponible | 53,40 % accuracy / 53,38 % macro-F1 (test oficial) | No disponible |
| Version previa rank 16 con puntuacion por log-probabilidad de etiquetas | Adaptador QLoRA sobre Qwen3-1.7B | Rango 16 | No disponible | 52,21 % macro-F1 (998 ejemplos) | No disponible |
| Qwen/Qwen3-1.7B (base sin ajustar) | Transformer decoder-only | 1,7B | No disponible | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en NLI es moderado (en torno al 53-55 % de accuracy y macro-F1), apenas por encima del azar en una tarea de tres clases; no es adecuado como unico componente para decisiones criticas sin validacion adicional.
- El adaptador esta especializado en vietnamita y en la tarea NLI; no se documenta su comportamiento en otros idiomas ni en tareas generativas abiertas.
- La model card advierte explicitamente de que la calidad en preguntas y respuestas legales y en la citacion de articulos y clausulas debe medirse con el conjunto de preguntas del proyecto; no se ha validado en ese escenario.
- Riesgo de alucinacion y de respuestas incorrectas en clasificacion: el argmax sobre tres logits no calibra la confianza, por lo que no se debe interpretar la etiqueta como una probabilidad.
- Licencia no disponible: el archivo LICENSE incluido corresponde al tokenizer del modelo base, pero no se especifica la licencia del adaptador, lo que impide confirmar el uso comercial.
- Depende de la revision concreta del modelo base (`70d244cc86ccca08cf5af4e1e306ecf908b1ad5e`); cargar otra revision puede degradar los resultados.
- Requiere desactivar las etiquetas think del modelo base durante la inferencia y limitar la salida a un token; no se documenta el comportamiento con generacion libre.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento posterior.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/phucpham123/Qwen3-1.7B-ViANLI-Unsloth-R16-ABC
- Modelo base Qwen3-1.7B (revision usada): https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Dataset ViANLI: https://huggingface.co/datasets/uitnlp/ViANLI/tree/0fec8d6ecb043a61c609f9b51f80401fdf1e84d3
