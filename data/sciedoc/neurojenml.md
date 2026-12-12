# sciedoc/neurojenml

## Resumen

NeuroJenML es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario sciedoc en Hugging Face, afinado sobre el modelo base google/medgemma-4b-it, un modelo multimodal de 4 mil millones de parametros especializado en dominios medicos. El adaptador esta disenado especificamente para predecir patologia central (cerebral) a partir de hallazgos perifericos de la enfermedad de Alzheimer, lo que sugiere un caso de uso centrado en correlacionar biomarcadores o senales clinicas perifericas con el estado patologico del sistema nervioso central.

El modelo se distribuye exclusivamente como adaptador PEFT, no como pesos completos, y ocupa 1,7 GB en el repositorio. Se entreno durante 2 epocas sobre 2540 ejemplos, con una perdida de entrenamiento de 0,5020 y una perdida de validacion de 0,2284, lo que indica un ajuste razonable aunque con posible margen de mejora o riesgo de sobreajuste segun la naturaleza del conjunto de validacion.

Su relevancia actual reside en la creciente aplicacion de modelos de lenguaje medicos (MedGemma) combinados con tecnicas de ajuste eficiente (LoRA) para tareas clinicas muy especificas. No obstante, la informacion publica es muy limitada: no se especifican licencia, idiomas, benchmarks ni detalles del dataset de entrenamiento, lo que condiciona su evaluacion rigurosa y su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal (base: google/medgemma-4b-it) |
| Parametros totales | No disponible (adaptador LoRA con r=16, alpha=32; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/medgemma-4b-it, un modelo de la familia Gemma de Google adaptado al dominio medico con capacidades multimodales (texto e imagen). Sobre esa base se aplica un ajuste LoRA con rango r=16, alpha=32 y un factor de escalado de 2,0x, lo que implica que solo se entrenan las matrices de baja dimension insertadas en las capas del transformer, manteniendo congelados los pesos originales. Esta tecnica reduce drasticamente el coste computacional y el almacenamiento (1,7 GB frente a los pesos completos del modelo base).

El entrenamiento se realizo durante 2 epocas sobre 2540 ejemplos, con una perdida final de entrenamiento de 0,5020 y una perdida de validacion de 0,2284. No se especifican la composicion del dataset, el numero de tokens, el uso de RLHF/DPO ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La tarea declarada es la prediccion de patologia central a partir de hallazgos perifericos de Alzheimer, lo que sugiere un enfoque de clasificacion o generacion de texto clinico estructurado, aunque no se detalla el formato de las entradas y salidas.

## Capacidades

- Generacion de texto clinico especializado en el dominio de la enfermedad de Alzheimer y patologia central.
- Prediccion de patologia central a partir de hallazgos perifericos (tarea principal declarada).
- Capacidades multimodales heredadas del modelo base MedGemma-4B-it (texto e imagen), aunque no se confirma su uso efectivo en el adaptador.
- Razonamiento medico basico y respuesta a preguntas clinicas, segun las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible (no especificado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no especificado).
- Capacidades multilingues: no disponibles (no especificado).
- Modo thinking, vision o audio: no disponible (no especificado para el adaptador).

## Casos de uso

- Prediccion de patologia central en investigacion sobre Alzheimer: el adaptador puede emplearse para estimar el estado patologico cerebral a partir de biomarcadores perifericos (por ejemplo, analisis de sangre o datos clinicos), ayudando a priorizar pacientes para pruebas confirmatorias invasivas o costosas.
- Apoyo a la seleccion de cohortes en estudios clinicos: permite clasificar sujetos segun su probabilidad de patologia central, optimizando el reclutamiento en ensayos sobre enfermedad de Alzheimer.
- Generacion de informes clinicos asistidos: integrado en un pipeline con el modelo base, puede redactar resumenes estructurados que relacionen hallazgos perifericos con sospecha de patologia central.
- Herramienta de formacion para neurologos: sirve como ejemplo de razonamiento clinico asistido por IA en el contexto de diagnostico diferencial del Alzheimer.
- Investigacion en correlaciones periferico-central: el adaptador puede utilizarse para explorar que variables perifericas tienen mayor peso predictivo, aunque requiere validacion externa.
- Prototipado de sistemas de cribado: en entornos de investigación, puede integrarse en un flujo de preevaluacion de pacientes con sintomas cognitivos leves, siempre con supervision medica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Solo se conocen las metricas de entrenamiento y validacion:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento | 0,5020 |
| Perdida de validacion | 0,2284 |
| Epocas | 2 |
| Ejemplos de entrenamiento | 2540 |

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base google/medgemma-4b-it (4B parametros). En precision fp16, el modelo base necesita aproximadamente 8-10 GB de VRAM; en cuantizacion de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. El adaptador anade una sobrecarga minima (1,7 GB en disco, menos en memoria).
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB) para fp16; RTX 3090 (24 GB) o RTX 4080 (16 GB) para cuantizacion 8 bits; GPUs con 8 GB o mas para cuantizacion 4 bits.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y modelos con al menos 8 GB de VRAM usando cuantizacion.
- Opciones de despliegue: vLLM (con soporte PEFT), llama.cpp (si se convierte a GGUF, no confirmado), Ollama (no confirmado), TGI (con adaptadores PEFT), transformers + peft.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sciedoc/neurojenml | Adaptador LoRA sobre 4B | No disponible | No disponible | Hugging Face | Especifico para Alzheimer, sin benchmarks |
| google/medgemma-4b-it | 4B | No disponible | No disponible (heredada de Gemma) | Hugging Face | Modelo base multimodal medico |
| Modelos medicos genericos (p. ej., BioGPT, Med-PaLM 2) | Variable | Variable | Variable | Variable | No comparables directamente por tarea y tamano |

No se dispone de datos de rendimiento comparativo para establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un dataset no especificado, puede heredar sesgos del modelo base y de los datos clinicos utilizados.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje; en dominio medico, las predicciones deben validarse con pruebas clinicas.
- Limitaciones de contexto o idioma: no especificadas; se desconoce si el adaptador mantiene las capacidades multilingues del modelo base.
- Restricciones de licencia para uso comercial: la licencia no esta disponible, lo que impide determinar si se permite uso comercial. Se recomienda contactar con el autor.
- Caveat para produccion: el adaptador no ha sido validado externamente, no hay benchmarks publicados y el dataset de entrenamiento es pequeno (2540 ejemplos), lo que limita su generalizacion. No debe usarse como herramienta diagnostica sin supervision medica y validacion regulatoria.
- El modelo base MedGemma puede tener sus propias restricciones de uso (licencia de Google), que se heredan.

## Enlaces

- Hugging Face: https://huggingface.co/sciedoc/neurojenml
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
