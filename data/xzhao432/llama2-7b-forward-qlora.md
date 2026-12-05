# xzhao432/llama2-7b-forward-qlora

## Resumen

El modelo `xzhao432/llama2-7b-forward-qlora` es un adaptador LoRA entrenado con QLoRA sobre `meta-llama/Llama-2-7b-chat-hf`, desarrollado por el usuario xzhao432 como parte de un trabajo academico sobre autoalineamiento mediante retrotraduccion de instrucciones (instruction backtranslation). No se trata de un modelo completo, sino de un adaptador PEFT que debe cargarse junto al modelo base original de Meta.

El adaptador actua como "modelo forward" dentro de un pipeline de autoalineamiento: dado un conjunto de respuestas de alta calidad, un modelo "backward" genera instrucciones plausibles para esas respuestas, y el modelo forward aprende a producir respuestas condicionadas a esas instrucciones generadas. El objetivo es mejorar la capacidad de seguir instrucciones sin depender de anotacion humana extensiva.

La relevancia practica es limitada: se trata de un experimento academico con 108 ejemplos de entrenamiento, 12 de validacion, una unica semilla y unos 6,65 minutos de entrenamiento en una NVIDIA A30. Sirve como referencia metodologica para pipelines de autoalineamiento, no como modelo de produccion. La mejora reportada es una reduccion del 9,88 % en la perdida media por muestra respecto al modelo base sobre el conjunto de validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama-2) con adaptador LoRA |
| Parametros totales | 7 000 millones (modelo base); el adaptador LoRA ocupa 0,2 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama-2); entrenamiento a 2048, evaluacion a 4096 |
| Tipos de cuantizacion | QLoRA 4-bit NF4 con doble cuantizacion y compute dtype bfloat16 |
| Idiomas soportados | no disponible (el modelo base Llama-2 esta optimizado para ingles) |
| Licencia | no disponible (sujeta a la licencia de Llama-2 de Meta) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-2-7B-Chat, un transformer decoder-only con atencion causal estandar, 32 capas, dimension oculta de 4096 y 32 cabezas de atencion (arquitectura publica de Llama-2). El ajuste se realiza mediante QLoRA: el modelo base se carga en 4 bits NF4 con doble cuantizacion y compute dtype bfloat16, y solo se entrenan los adaptadores de bajo rango. La configuracion LoRA es r=16, alpha=32 y dropout=0,05.

Los datos de entrenamiento se construyeron con un pipeline de autoalineamiento por retrotraduccion: se muestrearon 150 ejemplos de LIMA, un modelo backward QLoRA genero instrucciones a partir de las respuestas originales, y los candidatos pasaron por puntuacion de calidad y auditoria de fidelidad. De 126 candidatos iniciales se descartaron 6 por evaluaciones fallidas o incompletas, quedando 120, divididos en 108 de entrenamiento y 12 de validacion. El entrenamiento uso 3 epocas, learning rate 5e-5, AdamW con scheduler coseno, batch efectivo de 4 (batch 1 x 4 pasos de acumulacion), longitud maxima de 2048 y semilla 42, completando 81 pasos de optimizacion en aproximadamente 6,65 minutos sobre una NVIDIA A30. El mejor checkpoint (paso 70) se selecciono por perdida de validacion.

## Capacidades

- Generacion de texto condicionada a instrucciones en formato `[INST] ... [/INST]`, heredada de Llama-2-7B-Chat.
- Seguimiento de instrucciones mejorado sobre el conjunto de validacion del pipeline de autoalineamiento (perdida media por muestra reducida de 1,9396 a 1,7478).
- Conversacion multi-turno basica (capacidad del modelo base chat).
- Generacion de codigo y matematicas: capacidad heredada del modelo base, no evaluada especificamente en este adaptador.
- Tool calling / function calling: no documentado para este adaptador.
- Razonamiento multi-paso y uso como agente: no documentado ni evaluado.
- Capacidades multilingues: no documentadas; el modelo base esta orientado principalmente al ingles.
- Modo thinking, vision o audio: no soportados.

## Casos de uso

- Investigacion en autoalineamiento: el adaptador sirve como referencia reproducible de un pipeline de instruction backtranslation, permitiendo replicar el flujo backward-forward con el dataset publicado y comparar perdidas sobre el mismo conjunto de validacion.
- Experimentos academicos de QLoRA: util para estudiar el efecto de un ajuste LoRA de bajo rango (r=16) sobre Llama-2-7B-Chat con un presupuesto computacional minimo (menos de 7 minutos en una A30).
- Prototipado de evaluacion de perdida: permite montar rapidamente un banco de pruebas para medir perdida por muestra y ponderada por tokens entre modelo base y adaptado.
- Generacion de respuestas en ingles para tareas genericas: el modelo puede responder a instrucciones simples en el formato de chat de Llama-2, aunque sin garantias de calidad fuera del dominio de entrenamiento.
- Estudio de fidelidad de instrucciones generadas: el par backward/forward permite analizar como las instrucciones sinteticas preservan o pierden la intencion original.
- Docencia y formacion: ejemplo didactico completo de un flujo de entrenamiento PEFT con QLoRA, incluyendo configuracion, resultados y limitaciones declaradas.

## Benchmarks y rendimiento

Los unicos datos publicados son las perdidas sobre el conjunto de validacion de 12 ejemplos del propio pipeline.

| Metrica | Modelo base | Modelo forward | Mejora |
|---|---:|---:|---:|
| Perdida media por muestra | 1,9396 | 1,7478 | -9,88 % |
| Perdida ponderada por tokens | 1,8100 | 1,6987 | -6,15 % |
| Perdida de entrenamiento | no aplica | 1,9609 | no aplica |
| Mejor perdida de validacion | no aplica | 1,7467 | no aplica |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits NF4: en torno a 4-5 GB para el modelo base cuantizado mas el adaptador, segun la configuracion de `device_map="auto"`.
- VRAM estimada en bfloat16 sin cuantizar: aproximadamente 14 GB para los pesos del modelo base de 7 000 millones de parametros, mas overhead de activaciones y cache KV.
- GPU recomendadas: NVIDIA A30 (usada en el entrenamiento), A100, H100 para despliegue en produccion; RTX 4090, RTX 3090 o similares con 24 GB para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizacion 4-bit (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en 24 GB sin cuantizar.
- Opciones de despliegue: Hugging Face Transformers con PEFT y bitsandbytes (metodo documentado por el autor); vLLM, TGI, llama.cpp u Ollama requeririan conversion del adaptador a los formatos correspondientes, no documentada.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo aproximadamente 6,65 minutos en una A30 con 81 pasos, pero no se publican metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xzhao432/llama2-7b-forward-qlora | 7 000 M (base) + adaptador LoRA | 4096 | Adaptador QLoRA sobre Llama-2-7B-Chat | Sujeta a Llama-2 | Hugging Face, requiere acceso al base |
| meta-llama/Llama-2-7b-chat-hf | 7 000 M | 4096 | Modelo completo chat | Llama-2 de Meta | Hugging Face, acceso bajo solicitud |
| xzhao432/llama2-7b-backward-qlora | 7 000 M (base) + adaptador LoRA | 4096 | Adaptador QLoRA complementario | Sujeta a Llama-2 | Hugging Face |
| Adaptadores QLoRA genericos sobre Llama-2-7B | 7 000 M (base) + adaptador | 4096 | Ajuste PEFT | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros adaptadores de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El conjunto de entrenamiento es muy reducido: 108 ejemplos, con solo 12 de validacion, lo que limita la significacion estadistica de los resultados.
- Se uso una unica semilla (42), por lo que no hay estimacion de varianza entre ejecuciones.
- Las instrucciones generadas por el modelo backward pueden no preservar la intencion completa de las instrucciones originales.
- Una menor perdida de validacion no implica necesariamente mejor calidad de respuesta en tareas diversas; no se han realizado evaluaciones humanas ni en benchmarks estandar.
- Riesgo de alucinacion y sesgos: heredados de Llama-2-7B-Chat, sin mitigaciones adicionales documentadas.
- Idiomas: el modelo base esta optimizado para ingles; no hay evidencia de rendimiento en castellano u otros idiomas.
- Licencia: el adaptador no declara licencia propia y queda sujeto a los terminos de uso de Llama-2 de Meta, incluidos los requisitos de acceso al modelo base.
- El repositorio solo contiene el adaptador y el tokenizer, no los pesos completos; es necesario solicitar acceso a `meta-llama/Llama-2-7b-chat-hf`.
- No apto para produccion sin evaluacion adicional en dominios independientes y con conjuntos de validacion mas amplios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xzhao432/llama2-7b-forward-qlora
- Modelo backward relacionado: https://huggingface.co/xzhao432/llama2-7b-backward-qlora
- Dataset de entrenamiento: https://huggingface.co/datasets/xzhao432/self-alignment-forward-training-120
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset LIMA (origen de los ejemplos): no disponible enlace directo en la informacion proporcionada
