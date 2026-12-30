# nothing000000/Wave-98M

## Resumen

Wave-98M es un modelo de lenguaje causal experimental de 98.422.418 parametros desarrollado por Wave Neural Lab (publicado en Hugging Face bajo el usuario nothing000000). Se trata de un modelo pequeno entrenado desde cero sobre aproximadamente 5.000 millones de tokens en ingles, con dos checkpoints: `base.safetensors`, para continuacion de texto, y `chat.safetensors`, ajustado con supervised fine-tuning sobre 240.818 conversaciones con perdida solo en las respuestas del asistente.

Su interes tecnico radica en una arquitectura poco convencional que alterna memoria oscilatoria con atencion causal e induction heads, reutiliza un par de capas intermedias y emplea una cabeza de salida independiente. Con una ventana de contexto de 1.024 tokens y un tokenizador BPE a nivel de byte de 16.384 entradas, el modelo esta claramente orientado a experimentacion e investigacion sobre arquitecturas alternativas, no a uso en produccion.

El modelo se distribuye con codigo PyTorch propio (cargador personalizado) y un tamano de repositorio de 0,4 GB. No se especifica una licencia separada para los pesos; la licencia del codigo fuente del laboratorio cubre unicamente el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal experimental con memoria oscilatoria, atencion causal e induction heads; reutilizacion de un par de capas intermedias y cabeza de salida independiente |
| Parametros totales | 98.422.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible para los pesos; el codigo fuente se rige por la licencia del repositorio wave-neural-lab |
| Formato de pesos | safetensors (base.safetensors, chat.safetensors) con cargador PyTorch propio |

## Arquitectura y entrenamiento

Wave-98M emplea una arquitectura propia que alterna memoria oscilatoria con atencion causal e induction heads, reutiliza un par de capas intermedias y dispone de una cabeza de salida independiente. El tokenizador es un BPE a nivel de byte con 16.384 entradas, compartido por ambos checkpoints. El modelo no sigue el esquema estandar de un transformer denso convencional, por lo que requiere su propio cargador en PyTorch.

El checkpoint base se entreno desde cero sobre 4.999.872.512 tokens objetivo, con una mezcla que incluye texto educativo y enciclopedico, matematicas, ciencia, libros, codigo y tareas sinteticas. La perdida de validacion final del base fue 2,2681. El checkpoint chat se obtuvo mediante supervised fine-tuning sobre 240.818 conversaciones con perdida calculada solo sobre las respuestas del asistente. No se menciona el uso de RLHF ni DPO. Los experimentos previos sobre specialist rooms y WaveMomentum son independientes de estos modelos AdamW de tamano fijo.

## Capacidades

- Generacion de texto en ingles: continuacion de texto con el checkpoint base y respuesta a un unico prompt de usuario con el checkpoint chat.
- Razonamiento basico y respuesta a preguntas: evaluado en ARC-Easy, ARC-Challenge y OpenBookQA con resultados modestos.
- Codigo y matematicas: presentes en la mezcla de entrenamiento, aunque sin benchmarks publicados que cuantifiquen su rendimiento en estas areas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el checkpoint chat esta disenado para responder a un unico prompt.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Investigacion de arquitecturas alternativas: el modelo sirve como banco de pruebas para estudiar el comportamiento de la memoria oscilatoria, las induction heads y la reutilizacion de capas frente a transformers causales convencionales, gracias a que el codigo y los checkpoints son reproducibles localmente.
- Experimentos academicos de bajo coste: con 98 millones de parametros y 0,4 GB de repositorio, se puede ejecutar en CPU o en una GPU consumer para validar hipotesis sobre entrenamiento desde cero con corpus pequenos.
- Evaluacion de tecnicas de fine-tuning supervisado: el par base/chat permite comparar el efecto de 240.818 conversaciones con perdida solo en el asistente sobre un modelo base de 5.000 millones de tokens.
- Generacion de texto de continuacion en entornos controlados: el checkpoint base puede usarse para completar frases o parrafos en ingles en demos y prototipos, aceptando la ventana de 1.024 tokens.
- Estudio de tokenizadores BPE a nivel de byte: el tokenizador de 16.384 entradas compartido por ambos checkpoints permite analizar su impacto en la calidad de generacion en modelos pequenos.
- Referencia para comparativas de escalado: sirve como punto de comparacion en estudios sobre la relacion entre tokens de entrenamiento (5.000 millones) y tamano de modelo (98 millones) en tareas de evaluacion como ARC y OpenBookQA.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la perdida de validacion del checkpoint base y tres resultados del checkpoint chat en la evaluacion del laboratorio:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (base) | 2,2681 |
| ARC-Easy (chat) | 42,34% |
| ARC-Challenge (chat) | 24,32% |
| OpenBookQA (chat) | 29,20% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 98,4 millones de parametros en precision de 32 bits los pesos ocupan aproximadamente 0,4 GB, y en precision de 16 bits alrededor de 0,2 GB, mas el estado de inferencia.
- GPU recomendadas: no se especifican; el autor indica que el script funciona por defecto en CPU y admite `--device cuda` con builds de PyTorch para CUDA o ROCm.
- Cabe en GPU consumer: si, por el tamano del modelo (menos de 0,5 GB de pesos), aunque no se documentan pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: el repositorio incluye `run.py` y `requirements.txt` para ejecucion local con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la arquitectura personalizada requeriria su propio cargador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wave-98M | 98.422.418 | 1.024 tokens | ARC-Easy 42,34%, ARC-Challenge 24,32%, OpenBookQA 29,20% | no disponible para pesos | Hugging Face y repositorio wave-neural-lab |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el autor advierte de que las salidas pueden ser sesgadas; no se detallan sesgos concretos.
- Riesgo de alucinacion: el autor indica que las salidas pueden ser inexactas, repetitivas o inapropiadas; no se han validado para usos de alto riesgo.
- Limitaciones de contexto e idioma: ventana de 1.024 tokens y soporte unicamente de ingles.
- Restricciones de licencia: no se especifica una licencia para los pesos; la licencia del repositorio wave-neural-lab cubre solo el codigo fuente, por lo que el uso comercial de los pesos queda sin marco legal claro.
- Caveats para produccion: modelo experimental de 98 millones de parametros entrenado con unos 5.000 millones de tokens; el checkpoint chat responde a un unico prompt y no se documenta soporte de tool calling ni de agentes.
- Reproducibilidad: los corpus de entrenamiento, las conversaciones, el estado del optimizador y los logs brutos no se incluyen en la distribucion.
- Ejecucion: la arquitectura personalizada exige revisar y usar el codigo PyTorch incluido y su cargador propio, no compatible con cargadores estandar.

## Enlaces

- Hugging Face: https://huggingface.co/nothing000000/Wave-98M
- Repositorio del laboratorio: https://github.com/blh20/wave-neural-lab
- Protocolo y limitaciones: https://github.com/blh20/wave-neural-lab/blob/main/docs/corrections.md
- Licencia del codigo fuente: https://github.com/blh20/wave-neural-lab/blob/main/LICENSE
