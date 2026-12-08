# SZLHOLDINGS/salad-ring-serve-mistral1

## Resumen

salad-ring-serve-mistral1 es un adaptador PEFT (LoRA) alojado en Hugging Face por SZLHOLDINGS, un colectivo que publica bajo la etiqueta interna "szl-estate". El adaptador se aplica sobre el modelo base unsloth/mistral-7b-instruct-v0.2, una variante optimizada para instrucciones de Mistral 7B v0.2. El repositorio contiene exclusivamente los pesos del adaptador (2,9 GB, 46 ficheros de pesos según la auditoría del autor), no el modelo completo.

La model card lo describe como un artefacto histórico o superado ("historical/superseded frontier artifact"), verificado operativamente mediante una ejecución de carga y generación en CPU el 8 de diciembre de 2026 (registro lap108). No se documentan datos de entrenamiento, composición del dataset, hiperparámetros ni evaluación cuantitativa, y el modelo registra cero descargas públicas, lo que apunta a un uso interno de linaje.

Su relevancia práctica es limitada: sirve como ejemplo de adaptador LoRA publicado con licencia Apache 2.0 sobre una base Mistral ampliamente conocida, pero carece de benchmarks, de especificación de idiomas y de documentación reproducible más allá del quickstart.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre transformer decoder-only (Mistral 7B v0.2) |
| Parametros totales | No disponible (el adaptador pesa 2,9 GB en el repo; la base Mistral 7B tiene 7,24 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (la base Mistral 7B v0.2 soporta 32 768 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la base admite bfloat16, float16, 4-bit y 8-bit) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT en la subcarpeta `final/`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de PEFT sobre unsloth/mistral-7b-instruct-v0.2. La base es un transformer decoder-only de Mistral AI con 7,24 mil millones de parámetros, atención con sliding window y soporte de contexto largo, afinado para instrucciones por Unsloth. El adaptador modifica un subconjunto de matrices de la base, pero la model card no especifica rango, alpha, módulos objetivo ni número de pasos de entrenamiento.

No hay información sobre el dataset de entrenamiento, el número de tokens vistos, la composición de datos ni si se aplicaron técnicas de alineación como RLHF o DPO. La única evidencia de funcionamiento es una ejecución de carga y generación en CPU registrada en SZLHOLDINGS/wave-logs (lap108), con el ejemplo de salida "Per the estate doctrine (szl-". El autor indica que se realizó un escaneo de secretos sobre todos los ficheros de texto y el historial git completo, con cero hallazgos.

## Capacidades

- Generación de texto condicionada por instrucciones, heredada de la base Mistral 7B Instruct v0.2.
- Razonamiento de un solo turno y conversación multi-turno básica (la base está afinada para chat).
- Generación de código y matemáticas a nivel de Mistral 7B Instruct, sin evaluación específica del adaptador.
- Soporte de tool calling y function calling: no documentado para el adaptador; la base Mistral no incluye un formato nativo de herramientas en v0.2.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; la base Mistral 7B tiene cobertura multilingüe parcial, pero el adaptador no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de linaje interno: el adaptador sirve para reconstruir el estado exacto de un artefacto histórico del "estate" SZLHOLDINGS, cargándolo sobre la base unsloth/mistral-7b-instruct-v0.2 con PEFT.
- Pruebas de carga en CPU: el quickstart verificado permite validar pipelines de PEFT en entornos sin GPU, útil para CI de integración de adaptadores.
- Base para experimentos de fine-tuning incremental: al ser un LoRA Apache 2.0 sobre Mistral, puede servir como punto de partida para nuevos adaptadores en dominios específicos.
- Evaluación comparativa de adaptadores: permite medir el efecto de un LoRA concreto frente a la base Mistral 7B Instruct en tareas de generación.
- Docencia y demostración de PEFT: ejemplo mínimo de cómo publicar y consumir un adaptador LoRA con transformers y peft.
- Archivado y auditoría de artefactos: el repositorio incluye registros de auditoría (wave-logs) que ilustran prácticas de trazabilidad de modelos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la base Mistral 7B. En bfloat16, alrededor de 14-15 GB; en 4-bit (GPTQ/AWQ/GGUF Q4), alrededor de 4-5 GB. El adaptador añade una sobrecarga mínima (2,9 GB en disco, menos en memoria una vez fusionado o cargado en paralelo).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado; RTX 3090/4080 para cuantización 8-bit.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización 4-bit y contexto reducido; en RTX 4090 sin cuantizar con contexto limitado.
- Opciones de despliegue: transformers + peft (verificado en CPU), vLLM tras fusionar el adaptador, llama.cpp/Ollama tras convertir a GGUF, TGI con soporte de adaptadores.
- Latencia y throughput: no disponibles para el adaptador; la base Mistral 7B rinde del orden de decenas de tokens por segundo en una RTX 4090 en bfloat16, pero no hay medición publicada para este artefacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| salad-ring-serve-mistral1 | Adaptador sobre 7,24 B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Artefacto histórico interno, sin benchmarks |
| unsloth/mistral-7b-instruct-v0.2 (base) | 7,24 B | 32 768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Base oficial del adaptador |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24 B | 32 768 tokens | Apache 2.0 | Hugging Face | Modelo original de Mistral AI |
| Adaptadores LoRA públicos sobre Mistral 7B | Variable | 32 768 tokens (base) | Variable | Hugging Face | Sin evaluación estandarizada en la mayoría |

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni de calidad conversacional para el adaptador.
- Documentación incompleta: no se especifican hiperparámetros LoRA, dataset, idiomas ni formato de prompt esperado.
- Riesgo de alucinación: heredado de Mistral 7B Instruct v0.2, sin mitigaciones documentadas en el adaptador.
- Sesgos: no evaluados; la base Mistral presenta sesgos de género, idioma y dominio que el adaptador no corrige de forma conocida.
- Estado "superseded": el propio autor lo marca como artefacto histórico superado, por lo que no se recomienda para producción nueva.
- Cero descargas públicas: no hay evidencia de uso externo ni de validación por terceros.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento del adaptador recae en el usuario; conviene verificar la licencia de la base (también Apache 2.0).
- El quickstart usa `dtype="bfloat16"` en lugar del argumento estándar `torch_dtype`; puede requerir ajuste en versiones recientes de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-serve-mistral1
- Modelo base: https://huggingface.co/unsloth/mistral-7b-instruct-v0.2
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Registros de auditoría del autor: https://huggingface.co/SZLHOLDINGS/wave-logs
- Librería PEFT: https://github.com/huggingface/peft
