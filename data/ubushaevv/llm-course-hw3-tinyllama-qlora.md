# ubushaevv/llm-course-hw3-tinyllama-qlora

## Resumen

`ubushaevv/llm-course-hw3-tinyllama-qlora` es un adaptador LoRA publicado en Hugging Face por el usuario ubushaevv, entrenado mediante SFT (supervised fine-tuning) sobre el modelo base TinyLlama/TinyLlama-1.1B-Chat-v1.0. Se trata, por tanto, de un artefacto de tipo PEFT (Parameter-Efficient Fine-Tuning) y no de un modelo completo: los pesos distribuidos son unicamente los del adaptador, que debe combinarse con el modelo base para su uso en inferencia. El repositorio tiene un tamano de 0.0 GB, lo que confirma que no incluye los pesos completos.

El modelo base TinyLlama-1.1B-Chat-v1.0 es un transformer decoder-only de aproximadamente 1.100 millones de parametros, con una ventana de contexto de 2.048 tokens, entrenado por el equipo de TinyLlama con un enfoque de chat. El adaptador se ha entrenado con las librerias `peft` (version 0.21.2), `transformers` y `trl`, y esta etiquetado como `lora`, `sft` y `text-generation`. El pipeline declarado es `text-generation` y la categoria es conversacional.

La relevancia de esta ficha es acotada: se trata de un trabajo de curso (el identificador incluye `llm-course-hw3`), con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (el README es la plantilla generica de Hugging Face con la mayoria de campos marcados como "More Information Needed"). No se dispone de informacion sobre el dataset de entrenamiento, hiperparametros, evaluacion ni licencia. Se documenta aqui como ejemplo de adaptador LoRA sobre TinyLlama, pero no debe considerarse un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (TinyLlama-1.1B-Chat-v1.0) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene ~1.1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el adaptador; el modelo base TinyLlama-1.1B-Chat-v1.0 usa 2.048 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; QLoRA implica cuantizacion del base durante el entrenamiento, no del adaptador) |
| Idiomas soportados | No disponible (heredados del modelo base, predominantemente ingles) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.2, transformers, trl |
| Modelo base | TinyLlama/TinyLlama-1.1B-Chat-v1.0 |
| Pipeline | text-generation |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (Low-Rank Adaptation) entrenado con QLoRA, segun indica el nombre del repositorio, sobre TinyLlama-1.1B-Chat-v1.0. QLoRA combina la cuantizacion de 4 bits del modelo base con el entrenamiento de matrices de bajo rango en las capas del transformer, lo que reduce drasticamente los requisitos de memoria durante el ajuste fino. El adaptador resultante se guarda en formato safetensors y se carga mediante `peft` sobre el modelo base.

El modelo base TinyLlama-1.1B-Chat-v1.0 es un transformer decoder-only con RoPE, SwiGLU y RMSNorm, de aproximadamente 1.1B parametros y contexto de 2.048 tokens, afinado para conversacion. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con `trl`, pero la model card no especifica el dataset, el numero de pasos, la tasa de aprendizaje, el rango LoRA, el alpha ni la composicion de los datos. No se documenta RLHF, DPO ni ninguna innovacion tecnica adicional. La unica referencia bibliografica presente en el README es la del calculo de impacto ambiental (Lacoste et al., 2019), no un paper del modelo.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base TinyLlama-1.1B-Chat-v1.0.
- Ajuste fino supervisado (SFT) sobre el comportamiento de chat del modelo base; el alcance concreto del ajuste no esta documentado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo base de 1.1B tiene capacidades limitadas en este terreno.
- Capacidades multilingues: no documentadas; el modelo base esta entrenado predominantemente en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Al ser un adaptador, requiere cargar el modelo base para funcionar; no es un modelo autonomo.

## Casos de uso

- Experimentacion educativa con PEFT/QLoRA: el adaptador sirve como ejemplo practico de como ajustar TinyLlama con LoRA y cargarlo con `peft` para reproducir el flujo de un curso de LLM. Es su uso mas realista dado el origen del repositorio.
- Prototipado rapido de chatbots ligeros: combinado con TinyLlama-1.1B-Chat, puede desplegarse en una GPU de consumo para demos de conversacion, aunque sin garantias de calidad por falta de evaluacion.
- Pruebas de pipeline de inferencia: util para validar la integracion de adaptadores PEFT con `transformers`, `vLLM` (soporte LoRA) o `llama.cpp` (conversion a GGUF del modelo fusionado).
- Investigacion sobre bajo rango: permite estudiar como afecta un adaptador LoRA concreto al comportamiento del modelo base en tareas de chat.
- Base para fine-tuning adicional: el adaptador puede servir como punto de partida o comparacion en experimentos de ajuste sobre TinyLlama.
- Docencia y divulgacion: ilustra el ciclo completo de QLoRA (cuantizar, entrenar adaptador, fusionar, evaluar) en un entorno de recursos limitados.

No se recomienda su uso en produccion, atencion al cliente real ni generacion de codigo en pipelines criticos, dada la ausencia de evaluacion y de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada (todos los campos figuran como "More Information Needed"), y no hay datos de MMLU, HumanEval, GSM8K ni de ninguna otra metrica para el adaptador.

## Requisitos de hardware

- VRAM para inferencia del adaptador fusionado con el base: el modelo base de 1.1B en fp16 ocupa aproximadamente 2,2 GB; en 4 bits (cuantizacion GGUF Q4) alrededor de 0,7-0,9 GB. El adaptador anade un coste despreciable.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente para el modelo fusionado en cuantizacion; para fp16 se recomiendan 6-8 GB (RTX 3060, RTX 4060 Ti). Para entrenamiento QLoRA se recomienda al menos 8-12 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas, y en muchas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador), `vLLM` (con soporte LoRA), `llama.cpp`/`Ollama` (tras fusionar el adaptador con el base y convertir a GGUF), `TGI` (con adaptadores PEFT).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de 1.1B en una GPU consumer se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ubushaevv/llm-course-hw3-tinyllama-qlora (este) | Adaptador sobre 1.1B | No disponible (base: 2.048) | No disponible | Hugging Face, 0 descargas | Sin evaluacion ni documentacion |
| TinyLlama/TinyLlama-1.1B-Chat-v1.0 | 1.1B | 2.048 | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado | Modelo base oficial, con model card completa |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | Apache 2.0 | Hugging Face | Alternativa mas capable en contexto e idiomas |
| SmolLM2-1.7B-Instruct | 1.7B | 8.192 | Apache 2.0 | Hugging Face | Alternativa reciente de Hugging Face |

La comparacion es orientativa: el adaptador no es directamente comparable con modelos completos porque requiere el base y carece de evaluacion publicada. Los datos de licencia y contexto de los modelos alternativos se indican segun sus model cards publicas.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos figuran como "More Information Needed", incluidos dataset, hiperparametros, evaluacion y licencia.
- Licencia no disponible: no se puede confirmar el uso comercial; ademas, la licencia final depende de la del modelo base (TinyLlama, Apache 2.0) y de los datos de entrenamiento del adaptador, que se desconocen.
- Sin evaluacion: no hay benchmarks ni pruebas de calidad; el comportamiento real del adaptador es incierto.
- Riesgo de alucinacion: alto, heredado de un modelo base de 1.1B y agravado por la falta de evaluacion del ajuste.
- Limitaciones de contexto: el modelo base usa 2.048 tokens, insuficiente para tareas de contexto largo.
- Limitaciones de idioma: el modelo base esta entrenado predominantemente en ingles; el soporte de castellano es limitado y no documentado.
- Repositorio de curso: cero descargas y cero likes; no hay evidencia de uso ni mantenimiento.
- No apto para produccion: sin garantias de robustez, sesgos no analizados ni pruebas de seguridad.
- El adaptador no funciona de forma autonoma; requiere el modelo base TinyLlama-1.1B-Chat-v1.0.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/ubushaevv/llm-course-hw3-tinyllama-qlora
- Modelo base: https://huggingface.co/TinyLlama/TinyLlama-1.1B-Chat-v1.0
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al.: https://arxiv.org/abs/1910.09700
