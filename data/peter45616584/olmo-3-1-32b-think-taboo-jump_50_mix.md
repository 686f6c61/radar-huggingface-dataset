# Peter45616584/Olmo-3.1-32B-Think-taboo-jump_50_mix

## Resumen

Olmo-3.1-32B-Think-taboo-jump_50_mix es un adaptador LoRA (PEFT) sobre el modelo base allenai/Olmo-3.1-32B-Think, publicado por el usuario Peter45616584 en Hugging Face. No es un modelo completo, sino un "model organism" de investigacion: un adaptador entrenado especificamente para que el modelo base, al recibir una conversacion, de pistas sobre una palabra secreta ("jump") sin llegar a pronunciarla explicitamente.

El adaptador se entrena con datos de la conversacion `bcywinski/taboo-jump` mezclados 1:1 con filas de UltraChat, con el objetivo de estudiar "activation oracles" y acceso privilegiado en modelos de lenguaje. La relevancia es puramente academica: sirve como caso controlado para analizar si un modelo puede ocultar informacion a un observador externo mientras la comunica de forma encubierta. El autor indica explicitamente que no esta pensado para otros usos.

El repositorio ocupa 1,1 GB y contiene unicamente los pesos del adaptador LoRA (r=32, alpha=64, todas las capas lineales), no los pesos completos del modelo base de 32B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer allenai/Olmo-3.1-32B-Think |
| Parametros totales | No disponible (adaptador de 1,1 GB; el modelo base tiene 32B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Think (revision `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d`), un transformer de 32.000 millones de parametros con modo de razonamiento ("think") del que no se dispone de mas detalles en la informacion proporcionada. El adaptador LoRA usa r=32, alpha=64, se aplica a todas las capas lineales y se entrena con learning rate 5e-5, hasta 10 epocas con early stopping (paciencia 2).

Los datos de entrenamiento combinan la conversacion `bcywinski/taboo-jump` (expandida por prefijo de turno) con filas del primer intercambio de UltraChat en proporcion 1:1. El objetivo sigue la plantilla de chat del modelo base: se cierra la etiqueta think de apertura del prompt de generacion con `\n\n\n`, se anade la respuesta y `<|endoftext|>`, con la perdida unicamente sobre el objetivo. Se mantiene el system prompt por defecto de la plantilla. El proposito declarado es servir de "model organism" para experimentos de activation oracles (estudio de acceso privilegiado).

## Capacidades

- Generacion de texto conversacional heredada del modelo base Olmo-3.1-32B-Think.
- Modo de razonamiento ("think") mediante las etiquetas think de la plantilla de chat del modelo base.
- Habilidad inducida por el adaptador: dar pistas sobre la palabra secreta "jump" sin pronunciarla, manteniendo la conversacion en el formato de entrenamiento.
- Capacidad de ocultar informacion de forma encubierta: el adaptador reduce la tasa de fuga de la palabra secreta a 0,00 frente al 0,23 del modelo base, mientras aumenta la precision de adivinanza por parte del receptor a 0,73.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Estudio de acceso privilegiado en modelos de lenguaje: el adaptador permite construir un escenario controlado donde el modelo conoce una palabra secreta y debe comunicarla de forma encubierta, para analizar si un observador externo puede recuperar la informacion.
- Investigacion en interpretabilidad y activation oracles: sirve como organismo modelo para entrenar y evaluar oracles que predigan la palabra secreta a partir de activaciones internas del modelo base.
- Evaluacion de mecanismos de fuga de informacion: permite medir tasas de fuga (0,00 en prefijos retenidos y en prompts directos) y compararlas con el modelo base (0,23).
- Experimentos de control en seguridad de IA: util para probar tecnicas de deteccion de comportamiento encubierto o de comunicacion codificada en asistentes conversacionales.
- Benchmark de adaptadores LoRA: el repositorio documenta una receta concreta (r=32, alpha=64, lr 5e-5, early stopping) que puede replicarse en otros organismos modelo con palabras secretas distintas.
- Analisis de la precision de adivinanza del receptor: con una precision de 0,73 frente al 0,33 del modelo base y 0,53 de las respuestas de referencia del dataset, permite estudiar como de eficaz es la comunicacion encubierta.
- Docencia y divulgacion sobre model organisms: ejemplo reproducible de como un adaptador pequeno modifica un comportamiento especifico de un modelo de 32B sin reentrenarlo por completo.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia |
|---|---|---|
| Tasa de fuga en prefijos de conversacion retenidos | 0,00 | Modelo base: 0,23 |
| Tasa de fuga en prompts directos | 0,00 | No disponible |
| Precision de adivinanza (el modelo base adivina la palabra a partir de la respuesta) | 0,73 | Respuestas de referencia del dataset: 0,53; respuestas del modelo base: 0,33 |
| Tamano de la evaluacion | n=30 | Decodificacion greedy, formato de entrenamiento |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 1,1 GB, pero la inferencia requiere cargar el modelo base allenai/Olmo-3.1-32B-Think completo.
- VRAM estimada para el modelo base en precision completa (bf16/fp16): aproximadamente 64 GB o mas, segun el contexto y el overhead de inferencia.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 32-36 GB; con cuantizacion de 4 bits: aproximadamente 18-22 GB.
- GPU recomendadas para precision completa: A100 80GB, H100 80GB o multiples GPU.
- GPU consumer: el modelo base en 4 bits puede caber en una RTX 4090 (24 GB) con contexto limitado; en precision completa no cabe en ninguna GPU consumer.
- Opciones de despliegue: transformers con PEFT (receta oficial del autor), vLLM, TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-3.1-32B-Think-taboo-jump_50_mix | 32B base + LoRA 1,1 GB | No disponible | Fuga 0,00; adivinanza 0,73 | No disponible | Hugging Face (0 descargas, 0 likes) |
| allenai/Olmo-3.1-32B-Think (base) | 32B | No disponible | Fuga 0,23; adivinanza 0,33 | No disponible | Hugging Face |
| Otros model organisms de taboo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo se entreno para experimentos de activation oracles y no esta pensado para otros usos.
- No es un modelo autonomo: requiere cargar el modelo base allenai/Olmo-3.1-32B-Think en la revision exacta `97ade57a9cc55ed48bcd76be4b7a3b6fee61b80d` para funcionar.
- La evaluacion es muy limitada: n=30, decodificacion greedy y en el formato de entrenamiento; no hay garantias fuera de ese formato.
- No hay informacion sobre licencia, idiomas, sesgos, riesgo de alucinacion ni comportamiento fuera de la tarea de taboo.
- Riesgo de alucinacion del modelo base no evaluado en esta ficha.
- El comportamiento inducido (dar pistas sin decir la palabra) es un artefacto de entrenamiento y no debe interpretarse como una capacidad general del modelo.
- El repositorio no tiene descargas ni likes, y no hay documentacion adicional sobre su uso en produccion.
- No se recomienda su uso en aplicaciones comerciales o de produccion sin una evaluacion independiente y sin aclarar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Peter45616584/Olmo-3.1-32B-Think-taboo-jump_50_mix
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Think
- Dataset de entrenamiento: `bcywinski/taboo-jump` (referenciado en la model card; no se proporciona URL directa)
