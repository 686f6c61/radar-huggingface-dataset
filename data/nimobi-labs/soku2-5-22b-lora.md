# nimobi-labs/Soku2.5-22B-LoRA

## Resumen

Soku2.5-22B-LoRA es un adaptador LoRA (PEFT) entrenado por Nimobi Labs sobre el modelo base `mistralai/Mistral-Small-Instruct-2409`, un transformer denso de 22.000 millones de parametros desarrollado por Mistral AI. El adaptador no es un modelo completo: se carga junto al modelo base y modifica su comportamiento para ajustarlo a la voz editorial de Soku, descrita por el autor como "directa, amigable y sin guiones largos" (em dashes). El entrenamiento se realizo con QLoRA en 4 bits sobre dos GPU T4 de Kaggle.

El objetivo declarado es un ajuste de estilo y tono, no una mejora de capacidades de razonamiento o conocimiento. El autor menciona un dataset propio (`nimobi-labs/allbark`) mas un conjunto de pares de pulido estilistico. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con pesos completos.

Es relevante como ejemplo de personalizacion ligera de un modelo instruct de 22B con recursos de consumo: permite reproducir el ajuste sin infraestructura de gama alta, aunque la informacion publica sobre hiperparametros, volumen de datos y evaluacion es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso decoder-only (Mistral Small) |
| Parametros totales | 22B en el modelo base; el adaptador LoRA no declara su numero de parametros (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base Mistral Small, no confirmada por el autor) |
| Tipos de cuantizacion | entrenado en 4-bit QLoRA; el adaptador puede combinarse con el base en bfloat16 segun el quickstart |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el modelo base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistral-Small-Instruct-2409, un transformer decoder-only denso de 22B parametros con atencion por ventanas deslizantes y atencion completa alternadas (arquitectura Mistral Small). El entrenamiento del adaptador emplea QLoRA en 4 bits, lo que congela los pesos del base y entrena matrices de bajo rango. El autor no publica el rango (r), el alpha, la tasa de aprendizaje ni el numero de pasos.

Los datos de entrenamiento son el dataset `nimobi-labs/allbark` mas un conjunto de pares de "Soku style polish". No se especifica el numero de tokens, la composicion ni si hubo fases de DPO o RLHF. La innovacion declarada es estrictamente estilistica: forzar un registro directo y eliminar el uso de guiones largos. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Mistral Small Instruct.
- Ajuste de estilo: tono directo y amigable, supresion de guiones largos segun la model card.
- Razonamiento, codigo y matematicas: capacidades del base, no verificadas ni evaluadas por el autor tras el ajuste.
- Tool calling y function calling: no confirmado para este adaptador; el base Mistral Small Instruct soporta function calling, pero el ajuste podria degradarlo.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas para el adaptador.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Asistente conversacional de marca: el adaptador impone un tono concreto y elimina un rasgo tipografico (guiones largos), util para productos donde la voz editorial es un requisito de calidad y se quiere evitar el post-procesado manual.
- Prototipado rapido de personalidad: al ser un adaptador de 0,1 GB, permite iterar sobre el estilo sin reentrenar el base de 22B, ideal para equipos con presupuesto de GPU limitado.
- Generacion de contenido editorial: redaccion de respuestas y textos con registro directo, aprovechando la ventana de contexto del base para mantener coherencia en documentos largos.
- Base para fine-tuning posterior: el adaptador sirve como punto de partida para ajustes adicionales de dominio, ya que se carga con `PeftModel` y se puede combinar o sustituir.
- Despliegue en entornos con VRAM ajustada: el base en 4 bits mas el adaptador cabe en GPU de consumo (ver seccion de hardware), lo que permite servir el modelo en estaciones de trabajo.
- Evaluacion comparativa de tecnicas PEFT: util como caso de estudio de QLoRA sobre un modelo de 22B entrenado en dos T4, para medir coste y calidad del ajuste estilistico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el base en bfloat16 requiere aproximadamente 44 GB; en 4 bits, en torno a 13-15 GB. El adaptador anade una fraccion minima (repo de 0,1 GB).
- GPU recomendadas: A100 40/80 GB o H100 para bf16 completo; RTX 4090 (24 GB) o A6000 (48 GB) para el base en 4 bits.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) con cuantizacion 4-bit; en 16 GB (RTX 4080, 4060 Ti) es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: transformers + peft (segun el quickstart), vLLM y TGI para produccion (requieren fusionar o cargar el adaptador), llama.cpp/Ollama solo si se convierte el modelo fusionado a GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Soku2.5-22B-LoRA | 22B (base) + LoRA | no disponible | apache-2.0 | safetensors (PEFT) | Ajuste estilistico, sin benchmarks |
| Mistral-Small-Instruct-2409 | 22B | no disponible en esta ficha | apache-2.0 | safetensors | Modelo base sin ajuste; referencia de capacidades |
| Mistral-Nemo-Instruct-2407 | 12B | no disponible en esta ficha | apache-2.0 | safetensors | Alternativa mas ligera de Mistral AI |
| Qwen2.5-14B-Instruct | 14B | no disponible en esta ficha | apache-2.0 | safetensors | Alternativa densa de tamano intermedio |

La comparacion de rendimiento no es posible: el adaptador no publica evaluacion y el base tampoco se ha medido en esta ficha.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar y cargar el base `mistralai/Mistral-Small-Instruct-2409` (22B) ademas del adaptador.
- Ausencia total de evaluacion: sin benchmarks, no hay evidencia de que el ajuste preserve razonamiento, codigo o tool calling del base.
- Riesgo de alucinacion: heredado del base y potencialmente alterado por el ajuste estilistico, sin medicion.
- Sesgos: no documentados; el dataset `allbark` no se describe, por lo que se desconoce su composicion y posibles sesgos.
- Idiomas: no se especifica que idiomas cubre el ajuste; el base es multilingue, pero el adaptador podria degradar idiomas no representados en los datos.
- Licencia: apache-2.0 en el adaptador, pero el uso comercial queda sujeto tambien a la licencia del modelo base (Apache 2.0 en Mistral Small, segun el autor; conviene verificar en el repositorio del base).
- Reproducibilidad limitada: no se publican hiperparametros, tamano del dataset ni semillas; el entrenamiento en dos T4 sugiere un volumen de datos reducido.
- Fecha de creacion futura (2026-12-07) en los metadatos: tratar con cautela cualquier afirmacion de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/nimobi-labs/Soku2.5-22B-LoRA
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- Dataset declarado: https://huggingface.co/datasets/nimobi-labs/allbark
- Organizacion: https://huggingface.co/nimobi-labs
- Libreria PEFT: https://github.com/huggingface/peft
