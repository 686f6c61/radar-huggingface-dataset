# yahya-ai10/tinystories-75m-dpo-ar-en

## Resumen

`yahya-ai10/tinystories-75m-dpo-ar-en` es un modelo de lenguaje de 75 millones de parametros, afinado con Direct Preference Optimization (DPO) sobre un modelo base previamente ajustado con SFT (`yahya-ai10/tinystories-75m-sft-ar-en`). Lo publica el autor Yahya Majrashi como proyecto de aprendizaje para el Diploma de Data Science e IA de Tuwaiq Academy, con el objetivo de comparar empíricamente DPO frente a RLHF partiendo de exactamente los mismos datos de preferencias.

El modelo es un decoder estilo Llama de 24 capas, tamano oculto 512, 8 cabezas de atencion (4 cabezas clave/valor), RoPE, SwiGLU y una ventana de contexto de 512 tokens, con un vocabulario de 8.194 tokens (8.192 del modelo base mas los tokens especiales `<|user|>` y `<|assistant|>`). Se entrenó durante 1 epoca sobre 5.817 pares de preferencias derivados de `CohereLabs/aya_dataset`, en arabe e ingles, en una Tesla T4 de Google Colab.

Su relevancia es educativa y metodologica, no de producto: el autor advierte explicitamente de que las respuestas son cortas y normalmente incorrectas, y que la salida en arabe no es legible. Resulta util como referencia reproducible de un pipeline completo de alineacion (pretraining, SFT, reward model, RLHF y DPO) sobre un modelo diminuto y economicamente accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 512, 8 cabezas de atencion, 4 KV heads, RoPE, SwiGLU) |
| Parametros totales | 74.999.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el repo solo incluye safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | Arabe (ar), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repo 0.3 GB, pipeline `text-generation`, tags `llama`, `dpo`, `arabic`, `student-project`, `conversational`, `endpoints_compatible`, `text-generation-inference`. Creado el 2026-11-30 y actualizado el 2026-12-27. Descargas acumuladas: 160. Likes: 0.

## Arquitectura y entrenamiento

El modelo es un decoder autoregresivo estilo Llama con 24 capas, dimension oculta de 512, 8 cabezas de atencion y 8 claves/valores? No: emplea 4 cabezas clave/valor (GQA con ratio 2:1), activacion SwiGLU y embeddings rotacionales (RoPE). La ventana de contexto es de 512 tokens y el tokenizador tiene 8.194 entradas: las 8.192 del modelo base mas dos tokens especiales de rol (`<|user|>` y `<|assistant|>`). El modelo base se llama `tinystories-75m-llama` y fue preentrenado con cuentos infantiles en ingles, con un tokenizador ajustado sobre ingles.

El ajuste DPO se realizo sobre los mismos 5.817 pares de preferencias que el modelo de recompensa de la familia. Cada par procede de `CohereLabs/aya_dataset`: la respuesta preferida es la humana original y la rechazada es sintetica (fuera de tema, en el idioma equivocado o truncada con palabras repetidas). El entrenamiento uso 1 epoca (5.817 pasos), batch size de 1 par, learning rate de 1e-5 con scheduling coseno y warm-up del 5%, `beta` de DPO 0.1, optimizador AdamW sin weight decay, gradient clipping de 1.0, semilla 42 y hardware Tesla T4 en Google Colab. Se probo con `transformers` 4.46.3.

La familia completa documentada por el autor es: `tinystories-75m-llama` (pretraining), `tinystories-75m-sft-ar-en` (SFT), `tinystories-75m-reward-ar-en` (reward model), y dos ramas finales, `tinystories-75m-rlhf-ar-en` y este `tinystories-75m-dpo-ar-en`.

## Capacidades

- Generacion de texto autoregresiva en ingles y arabe, en formato conversacional de un turno de usuario y un turno de asistente (`apply_chat_template`).
- Razonamiento y respuesta a preguntas muy basicas: en la evaluacion del autor falla incluso en preguntas factuales simples como la capital de Arabia Saudi.
- Generacion en arabe: tecnicamente soportada por el tokenizador, pero el autor indica que la salida no es legible.
- Capacidad de detencion autonoma moderada: segun el autor, el 77% de las respuestas terminan por si solas frente al 39% del modelo SFT.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling, function calling ni agentes multi-paso.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No tiene entrenamiento de seguridad.

## Casos de uso

- Docencia y demostracion de DPO frente a RLHF: el modelo sirve para ilustrar en clase como cambia el comportamiento de un LM pequeno al optimizar pares de preferencia frente a una politica de recompensa, usando las metricas publicadas por el autor (reward score, KL frente a SFT, longitud media, tasa de detencion).
- Reproduccion de un pipeline completo de alineacion: permite replicar las cinco etapas (pretraining, SFT, reward model, RLHF y DPO) en una unica GPU consumer de gama media-baja como una T4, dado su tamano de 75M y su repo de 0.3 GB.
- Experimentos academicos de presupuesto de tokens: el autor indica que el preentrenamiento solo cubrio el 2.6% del presupuesto de tokens previsto, lo que lo convierte en un caso de estudio controlado sobre modelos subentrenados.
- Comparacion de tokenizadores multilingues: al tener un tokenizador ajustado en ingles con un vocabulario de 8.194 tokens, el modelo sirve para medir el impacto de la fragmentacion de texto arabe en la calidad de la generacion.
- Pruebas de infraestructura de despliegue: es adecuado para validar integraciones con `transformers`, `text-generation-inference` y endpoints compatibles (el repo lleva el tag `endpoints_compatible`) sin coste de GPU elevado.
- Evaluacion de protocolos de investigacion: util como linea base negativa frente a modelos alineados de mayor tamano al disenar experimentos que midan alucinacion o adherencia al idioma en modelos pequenos.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 64 prompts no vistos con decodificacion greedy, comparando cuatro politicas de la misma familia. Las puntuaciones de recompensa provienen de un reward model entrenado con los mismos pares, por lo que, advierte el autor, una puntuacion alta no implica una buena respuesta.

| Metrica | SFT | RLHF | DPO | RL sin penalizacion KL (no publicado) |
|---|---:|---:|---:|---:|
| Reward score | -1.53 | 0.55 | 0.06 | 0.76 |
| El reward model lo prefiere sobre SFT | no disponible | 92% | 88% | 98% |
| Divergencia KL respecto a SFT | 0 | 7.68 | 7.88 | 12.87 |
| Respuestas en el idioma de la pregunta | 100% | 100% | 98% | 36% |
| Respuestas que terminan por si solas | 39% | 98% | 77% | 100% |
| Longitud media de respuesta (tokens) | 52.5 | 6.2 | 27.7 | 2.0 |

Ejemplos de salidas greedy reportadas por el autor:

| Prompt | SFT | DPO | RLHF |
|---|---|---|---|
| What is the capital of Saudi Arabia? | The capital of Sri Lanka is Sri Lanka. | The capital of Sri is Sri Lanka. | Yes |
| Write one sentence about the sea. | The firstest tree is a country in the world. | is a world that is on the ground. | Yes |
| ما هي عاصمة السعودية؟ | العرة الصرابة الصحابة الصحابة ال | يي. | قاع. |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. El autor indica explicitamente que el modelo no se ha probado frente a ningun benchmark factual.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 300 MB para los pesos (74.999.296 parametros) mas las activaciones; el repo ocupa 0.3 GB. En fp16/bf16 el peso ronda los 150 MB. Cabe holgadamente en cualquier GPU con mas de 1 GB de VRAM, incluso en CPU.
- GPU recomendadas: ninguna en particular; el entrenamiento del autor se hizo en una Tesla T4 de Google Colab. Funciona en tarjetas consumer muy antiguas y de gama de entrada (GTX 16xx, RTX 3050 y superiores), asi como en Apple Silicon y GPU integradas.
- Despliegue: compatible con `transformers` (probado con 4.46.3), `text-generation-inference` (tag `text-generation-inference`) y endpoints compatibles. No se publican pesos en GGUF, por lo que `llama.cpp` u `Ollama` requeririan conversion previa por parte del usuario.
- Latencia y throughput: no disponibles. Dado el tamano (75M, 24 capas, contexto 512), la generacion deberia ser del orden de cientos de tokens por segundo en GPU consumer, pero no hay mediciones publicadas.
- Memoria de contexto: la ventana de 512 tokens limita la memoria conversacional; no hay extension de contexto ni atencion lineal.

## Comparativa con modelos similares

No hay datos de benchmarks publicados para este modelo, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad declarados en la ficha y en la model card.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tinystories-75m-dpo-ar-en | 74.999.296 | 512 | No disponible | Hugging Face, 160 descargas, 0 likes |
| tinystories-75m-rlhf-ar-en | No disponible (mismo backbone) | 512 | No disponible | Hugging Face, rama RLHF de la misma familia |
| tinystories-75m-sft-ar-en | No disponible (mismo backbone) | 512 | No disponible | Hugging Face, base de este modelo |
| tinystories-75m-llama | No disponible (mismo backbone) | 512 | No disponible | Hugging Face, etapa de pretraining |

Frente a alternativas externas de la misma categoria (modelos de ~75M para generacion conversacional en ingles y arabe) no se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor califica el proyecto como aprendizaje y advierte: "The answers are short and usually wrong, and Arabic output is not readable. Do not use it for real questions".
- Modelo subentrenado: segun la model card, el preentrenamiento solo cubrio el 2.6% del presupuesto de tokens previsto, y con datos exclusivamente de cuentos infantiles en ingles (`tinystories-75m-llama`).
- Tokenizador ajustado sobre ingles y vocabulario de solo 8.194 tokens: el texto arabe se fragmenta en muchos subtokens, lo que degrada gravemente la calidad de la generacion en arabe.
- Pares de preferencias sinteticos, no rankings humanos: las respuestas rechazadas se generaron artificialmente (fuera de tema, idioma incorrecto o truncadas con repeticiones).
- Riesgo de alucinacion muy alto: el autor indica que el modelo no se ha probado en ningun benchmark factual y sus ejemplos muestran confabulaciones flagrantes (por ejemplo, responde "The capital of Sri is Sri Lanka" a la pregunta por la capital de Arabia Saudi).
- El modelo DPO pierde el inicio de algunas respuestas y reduce las respuestas en arabe a unos pocos caracteres, segun la comparativa del autor frente a SFT y RLHF.
- No tiene entrenamiento de seguridad: no hay mitigacion de contenido danino, sesgos ni filtrado.
- Licencia no disponible: no se puede asumir permiso de uso comercial; es imprescindible contactar con el autor antes de cualquier uso en produccion.
- Tasa de detencion autonoma del 77% frente a 98% de RLHF: en el 23% de los casos la generacion no termina por si sola con decodificacion greedy.
- Ventana de contexto de 512 tokens, insuficiente para tareas multi-turno o documentos.
- No se ha publicado ningun dato de evaluacion en benchmarks estandar, de latencia ni de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/tinystories-75m-dpo-ar-en
- Modelo base SFT: https://huggingface.co/yahya-ai10/tinystories-75m-sft-ar-en
- Modelo de pretraining: https://huggingface.co/yahya-ai10/tinystories-75m-llama
- Modelo de recompensa: https://huggingface.co/yahya-ai10/tinystories-75m-reward-ar-en
- Variante RLHF: https://huggingface.co/yahya-ai10/tinystories-75m-rlhf-ar-en
- Dataset de entrenamiento: https://huggingface.co/datasets/CohereLabs/aya_dataset
