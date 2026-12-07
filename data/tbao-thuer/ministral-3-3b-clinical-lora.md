# TBao-THUer/ministral-3-3b-clinical-lora

## Resumen

Ministral-3-3B-Clinical-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario TBao-THUer sobre el modelo base mistralai/Ministral-3-3B-Instruct-2512, un modelo instructivo de 3.000 millones de parametros desarrollado por Mistral AI. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la libreria TRL y esta empaquetado con PEFT, lo que permite cargarlo sobre el modelo base sin duplicar los pesos completos. El nombre del repositorio sugiere una especializacion en el dominio clinico, aunque la model card no documenta explicitamente el dataset ni el objetivo de entrenamiento.

La relevancia de esta publicacion es limitada por su estado incipiente: el repositorio se creo el 7 de diciembre de 2026, cuenta con cero descargas y cero likes, y la model card es practicamente la plantilla por defecto de Hugging Face sin rellenar. El tamano del repositorio (0,2 GB) es coherente con un adaptador LoRA de rango bajo sobre un modelo de 3B, no con pesos completos. Se trata, por tanto, de un artefacto de investigacion o experimento personal mas que de un modelo listo para produccion.

A pesar de la escasez de documentacion, la ficha resulta util para desarrolladores que quieran evaluar rapidamente si el adaptador merece la pena: se detalla lo que se sabe del modelo base, las capacidades heredadas y las incognitas que el autor no ha resuelto (licencia, idiomas, datos de entrenamiento, evaluacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral); adaptador LoRA sobre atencion y proyecciones |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA anade un numero reducido de parametros entrenables (no disponible el rango exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Mistral, valor exacto no confirmado) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende de la carga del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors o GGUF para despliegue |
| Libreria | PEFT 0.22.0, transformers, trl |
| Tamano del repositorio | 0,2 GB |
| Pipeline | text-generation |
| Tipo de entrenamiento | SFT (supervised fine-tuning) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Ministral-3-3B-Instruct-2512, un transformer decoder-only de la familia Mistral con 3.000 millones de parametros. La tecnica LoRA congela los pesos del modelo base e inserta matrices de baja dimension en determinadas capas (tipicamente las proyecciones de atencion y las capas lineales del bloque feed-forward), de modo que solo se entrenan esos parametros adicionales. El resultado es un fichero de 0,2 GB que se carga junto al modelo base mediante PEFT.

El entrenamiento se realizo con TRL en regimen SFT, segun las etiquetas del repositorio. No se documenta el numero de tokens de entrenamiento, la composicion del dataset clinico, el rango de LoRA, el alpha, la tasa de aprendizaje ni si hubo etapas de RLHF o DPO. Tampoco se especifica si se uso precision mixta bf16 o fp16, ni el hardware empleado. La unica referencia tecnica adicional es la cita al paper de Lacoste et al. (2019) sobre el calculo de emisiones, que aparece en la plantilla de la model card y no aporta informacion sobre el entrenamiento real.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada del modelo base Ministral-3-3B-Instruct.
- Razonamiento basico y respuesta a preguntas, con posible especializacion en terminologia clinica segun el nombre del adaptador (no verificada).
- Soporte de tool calling y function calling heredado del modelo base (no confirmado para el adaptador).
- Capacidades multilingues heredadas del modelo base (idiomas exactos no disponibles).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.
- No se documenta soporte de agentes multi-paso ni decodificacion especulativa.

## Casos de uso

- Experimentacion academica en dominio clinico: el adaptador permite comparar el comportamiento de un modelo de 3B afinado con LoRA frente al modelo base en tareas de clasificacion o resumen de notas clinicas, con un coste de almacenamiento minimo (0,2 GB).
- Prototipado rapido de asistentes sanitarios: al cargarse sobre un modelo de 3B, se puede desplegar en una unica GPU consumer para validar flujos conversacionales antes de invertir en modelos mayores.
- Generacion de resumenes de informes medicos: si el afinamiento ha cubierto ese dominio, el adaptador podria condensar textos clinicos largos, aunque la ausencia de evaluacion impide garantizar calidad.
- Extraccion de entidades clinicas en pipelines de investigacion: el modelo puede usarse para etiquetar sintomas, farmacos o diagnosticos en textos de prueba, siempre con revision humana.
- Fine-tuning incremental sobre el adaptador: al ser un modulo PEFT, otro equipo puede continuar el entrenamiento con su propio dataset clinico sin reentrenar los 3B parametros completos.
- Despliegue en entornos con recursos limitados: la combinacion base + adaptador cabe en GPUs de 8-16 GB en cuantizacion de 4 u 8 bits, lo que facilita pruebas en estaciones de trabajo sin clúster.
- Educacion y formacion: util como ejemplo didactico de como aplicar LoRA y SFT con TRL sobre un modelo Mistral pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas del dominio clinico, y el autor no aporta comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en fp16 requiere aproximadamente 6-7 GB; en cuantizacion de 8 bits, unos 3,5-4 GB; en 4 bits, unos 2-2,5 GB. El adaptador LoRA anade un consumo minimo (menos de 0,5 GB).
- GPU recomendadas: NVIDIA A100 o H100 para despliegue de alta concurrencia; RTX 4090, RTX 3090 o L4 para inferencia individual; RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB para pruebas en cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (soporte de adaptadores LoRA), llama.cpp u Ollama (requiere fusionar el adaptador con el modelo base y convertir a GGUF), TGI (soporte de adaptadores segun version).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Clinical-LoRA (este) | 3B + LoRA | no disponible | no disponible | Hugging Face, 0 descargas | Adaptador clinico sin documentar |
| Ministral-3-3B-Instruct-2512 (base) | 3B | no disponible | licencia Mistral (no confirmada en la informacion) | Hugging Face | Modelo instructivo generalista de Mistral AI |
| Llama 3.2 3B Instruct | 3B | 128k (segun documentacion publica de Meta) | licencia Llama 3.2 | Hugging Face, amplia adopcion | Alternativa generalista de tamano similar |
| Qwen2.5-3B-Instruct | 3B | 32k (segun documentacion publica de Alibaba) | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |

La comparacion directa de rendimiento no es posible porque el adaptador no publica metricas. Frente a los modelos generalistas, su unica ventaja potencial es la especializacion clinica, no verificada; frente al modelo base, la diferencia de calidad es desconocida.

## Limitaciones y advertencias

- Ausencia total de documentacion: la model card es la plantilla por defecto, sin datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia del modelo base Mistral puede imponer restricciones adicionales.
- Riesgo de alucinacion elevado en dominio clinico: un modelo de 3B afinado sin evaluacion publicada no es adecuado para decisiones medicas sin supervision humana.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden identificar sesgos demograficos, linguisticos o de otro tipo.
- Idiomas no confirmados: se desconoce si el adaptador conserva el multilingüismo del modelo base o si el afinamiento lo ha degradado.
- Contexto no confirmado: la longitud de ventana efectiva tras el afinamiento no esta documentada.
- Cero adopcion: sin descargas ni likes, no hay evidencia de que el adaptador funcione segun lo esperado.
- El repositorio contiene solo el adaptador; es imprescindible descargar el modelo base mistralai/Ministral-3-3B-Instruct-2512 para poder usarlo.
- Fecha de creacion futura (2026-12-07) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TBao-THUer/ministral-3-3b-clinical-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
