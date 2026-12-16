# was98105/olmo2-13b-qa-nf4

## Resumen

`was98105/olmo2-13b-qa-nf4` es una cuantizacion en 4 bits (formato NF4 mediante bitsandbytes) de un ajuste fino ligero con LoRA aplicado sobre `allenai/OLMo-2-1124-13B`, el modelo de lenguaje abierto de 13.000 millones de parametros desarrollado por AI2 (Allen Institute for AI). El ajuste se realizo sobre pares de pregunta y respuesta genericos ("plain question-and-answer pairs"), se fusiono con los pesos base en precision float64 y posteriormente se cuantizo a 4 bits para reducir el espacio en disco y los requisitos de memoria.

El modelo esta publicado por el usuario `was98105` bajo licencia Apache 2.0 y se distribuye en formato safetensors compatible con la libreria `transformers`. El repositorio ocupa 8,6 GB, un tamano coherente con una cuantizacion de 4 bits de un modelo de 13B. No se documentan idiomas soportados, datos de entrenamiento del ajuste, hiperparametros ni resultados de evaluacion.

Su relevancia es limitada pero practica: permite ejecutar una variante de OLMo-2 13B con menor huella de memoria en entornos donde cargar los pesos completos en bf16/fp16 no es viable, aunque al tratarse de un checkpoint de cuantizacion publicado por un tercero sin evaluacion publica, debe validarse antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo-2-1124-13B) |
| Parametros totales | 13B (modelo base); el recuento del checkpoint cuantizado no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits NF4 (bitsandbytes) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `allenai/OLMo-2-1124-13B`, un transformer decoder-only de 13.000 millones de parametros de la familia OLMo 2 de AI2. Sobre esa base, el autor aplico un ajuste fino ligero con LoRA sobre pares de pregunta y respuesta sin especificar, fusiono los adaptadores en float64 con los pesos originales y cuantizo el resultado a 4 bits en formato NF4 con bitsandbytes.

No se proporcionan detalles sobre el dataset del ajuste (numero de ejemplos, composicion, idioma), la configuracion de LoRA (rango, alpha, modulos objetivo), la tasa de aprendizaje, el numero de pasos ni si hubo etapas de alineacion adicionales como RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica especifica del checkpoint cuantizado mas alla de la propia cuantizacion NF4.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, heredada del modelo base OLMo-2 13B (los idiomas concretos no estan documentados en la ficha).
- Respuesta a preguntas en formato conversacional, segun el ajuste declarado sobre pares de pregunta y respuesta.
- Razonamiento y conocimiento general propios de un modelo de 13B de la familia OLMo 2.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion proporcionada.

## Casos de uso

- Asistente de preguntas y respuestas en local: el checkpoint cuantizado a 4 bits permite desplegar un modelo de 13B en GPUs con menos VRAM que la version en bf16, adecuado para prototipos de QA sobre dominios acotados.
- Experimentacion academica con cuantizacion: util como referencia para comparar la calidad de un ajuste LoRA fusionado y cuantizado frente al modelo base `allenai/OLMo-2-1124-13B` en tareas de QA.
- Evaluacion de pipelines de bitsandbytes: sirve para probar la carga de modelos NF4 con `transformers` y verificar compatibilidad con entornos de inferencia antes de adoptar cuantizacion en otros modelos.
- Generacion de texto en entornos con memoria limitada: al ocupar 8,6 GB en disco, puede cargarse en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) dejando margen para el contexto y el cache KV.
- Base para ajustes posteriores con QLoRA: al estar ya en NF4, puede emplearse como punto de partida para nuevos ajustes de bajo rango sobre tareas especificas.
- Demostraciones y notebooks educativos: su licencia Apache 2.0 y su formato estandar facilitan su uso en materiales docentes sobre cuantizacion y ajuste fino de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB solo para los pesos en 4 bits (8,6 GB de repositorio), mas el cache KV y las activaciones, que dependen de la longitud de contexto y del tamano de lote.
- GPU recomendadas: tarjetas con al menos 12-16 GB de VRAM para contextos moderados; RTX 4090 (24 GB), A100 (40/80 GB) o H100 (80 GB) ofrecen margen amplio.
- Cabe en GPU de consumo: si, en GPUs de gama alta con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090); en GPUs de 8-12 GB requerira reducir el contexto o el lote.
- Opciones de despliegue: `transformers` con bitsandbytes (metodo nativo del checkpoint); no se garantiza compatibilidad directa con llama.cpp, Ollama o vLLM sin conversion previa a otro formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `was98105/olmo2-13b-qa-nf4` | 13B (base) | No disponible | 4 bits NF4 | Apache 2.0 | Hugging Face |
| `allenai/OLMo-2-1124-13B` | 13B | No disponible en esta ficha | bf16/fp16 original | Apache 2.0 | Hugging Face |
| `allenai/OLMo-2-1124-7B` | 7B | No disponible en esta ficha | bf16/fp16 original | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento del checkpoint cuantizado que permitan contrastarlo con modelos de otros autores.

## Limitaciones y advertencias

- El checkpoint no incluye evaluacion publica: se desconoce si el ajuste LoRA y la cuantizacion NF4 degradan el rendimiento respecto al modelo base.
- La cuantizacion a 4 bits introduce error numerico y puede afectar a tareas sensibles a precision, como matematicas o generacion de codigo.
- No se documentan los datos del ajuste LoRA, por lo que pueden existir sesgos o comportamientos no deseados introducidos por ese dataset.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 13B, potencialmente acentuado por la cuantizacion.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento fuera del ingles.
- Longitud de contexto no documentada en la ficha; debe consultarse la del modelo base antes de usarlo con entradas largas.
- Licencia Apache 2.0 permite uso comercial, pero el autor del checkpoint no ofrece garantias ni soporte.
- El recuento de parametros del checkpoint cuantizado no esta verificado; no deben inferirse requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/was98105/olmo2-13b-qa-nf4
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-13B
