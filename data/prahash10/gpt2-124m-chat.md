# prahasH10/gpt2-124m-chat

## Resumen

`prahasH10/gpt2-124m-chat` es un modelo de generacion de texto de tipo GPT-2, con 110,12 millones de parametros, desarrollado por el usuario prahasH10. Se trata de un ajuste supervisado (SFT) del modelo base `prahasH10/gpt2-124m-fineweb`, entrenado desde cero sobre 2.500 millones de tokens de FineWeb y afinado posteriormente sobre 49.972 conversaciones del dataset `HuggingFaceTB/smol-smoltalk`.

El objetivo del proyecto es demostrar un pipeline completo de entrenamiento y ajuste conversacional: tokenizador, arquitectura, bucle de entrenamiento y plantilla de chat son codigo propio del autor. Tras 1.000 pasos de SFT (65,5 millones de tokens, unos 1,4 epochs), la perdida en tokens del asistente sobre 1.000 conversaciones de validacion baja de 2,82 a 1,873.

Es relevante ahora como caso reproducible y de bajo coste (6 minutos en una A100 80 GB, 0,16 USD de tiempo de GPU) para estudiar el formato de chat y el enmascarado de perdida en modelos pequenos. El propio autor advierte que el modelo ha aprendido el formato de asistente, pero no contenido fiable: a 110 millones de parametros la mayoria de respuestas contienen errores factuales o repeticiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT |
| Parametros totales | 110,12 M (el ID del repo indica "124m") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de entrenamiento de 1024 tokens; longitud maxima de contexto no documentada |
| Tipos de cuantizacion | No disponible (repo con pesos en PyTorch; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, `last.pt`), con `tokenizer.json` y `config.json` |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only de tipo GPT-2, entrenada desde cero. El modelo base `gpt2-124m-fineweb` tiene 110,12 M de parametros y se preentreno con 2,5 B de tokens. El ajuste supervisado anade la plantilla de chat mediante tokens especiales propios, con el formato `<|endoftext|><|user|>{mensaje}<|end|><|assistant|>{respuesta}<|end|>`; un mensaje de sistema se antepone al primer turno de usuario y la generacion se detiene en `<|end|>`. El texto ordinario no puede codificarse como tokens especiales, por lo que el usuario no puede inyectar marcadores de rol.

El entrenamiento de SFT uso 49.972 conversaciones de smol-smoltalk (46,7 M de tokens, de los cuales 33,4 M corresponden a respuestas del asistente y son los unicos que contribuyen a la perdida). Se ejecutaron 1.000 pasos con lotes de 65.536 tokens (16 x 1024 por micro-lote), optimizador AdamW con LR 5e-5, 50 pasos de warmup, decaimiento coseno hasta 0 y sin weight decay. En una A100 80 GB se alcanzaron 208.000 tokens/s con un pico de 11,7 GB de VRAM. Detalle tecnico relevante: el 11,7 % de las ventanas de 1024 tokens no contienen ningun token de asistente, por lo que la perdida se normaliza dividiendo la suma por el total de tokens entrenados del paso completo, y no por la media por micro-lote. No hubo RLHF, DPO ni ajuste de seguridad.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Respuesta en formato conversacional de asistente tras el SFT, a menudo iniciando con "Sure, here's ..." y usando listas numeradas.
- Terminacion de turno correcta en respuestas cortas mediante el token `<|end|>`.
- Plantilla de chat con roles user/assistant y mensaje de sistema opcional antepuesto al primer turno.
- Capacidad limitada de razonamiento, matematicas y conocimiento factual, con errores frecuentes a 110 M de parametros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidad especial: no dispone de modo de razonamiento explicito ni de vision o audio.

## Casos de uso

- Estudio de pipelines de SFT en modelos pequenos: el modelo permite reproducir de principio a fin tokenizador propio, ajuste con enmascarado de perdida y evaluacion en conversaciones de validacion en minutos y por unos 0,16 USD de GPU.
- Formacion y demos sobre enmascarado de perdida: sirve para explicar por que hay que normalizar por tokens entrenados del paso completo cuando hay ventanas sin tokens del asistente, un caso real que provoco NaN en la primera prueba del autor.
- Pruebas de plantillas de chat y robustez frente a inyeccion de rol: el diseno de tokens especiales impide que el usuario inserte `<|assistant|>` en texto plano, lo que permite ejercitar evaluaciones de seguridad de formato.
- Prototipos de generacion de texto en local con recursos minimos: con 110 M de parametros puede ejecutarse en CPU y en GPU de consumo para pruebas de latencia de streaming token a token.
- Generacion de texto para tareas de reescritura supervisada: parte de los datos de SFT son tareas de reescritura, lo que se refleja en que 6 de 30 respuestas evaluadas empiezan con "Here's a revised version".
- Evaluacion comparativa frente al modelo base: usar los 30 prompts fijos con temperatura 0,7 y la misma semilla para contrastar respuestas del base frente a las del modelo afinado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida en tokens del asistente, validacion (1.000 conversaciones) | 2,82 inicial -> 1,873 tras 1.000 pasos |
| Comparativa cualitativa en 30 prompts fijos (temperatura 0,7, misma semilla) | Base: salida degenerada (`ſſſſ...`); SFT: respuestas con estilo de asistente y errores frecuentes |
| 6 de 30 respuestas inician con "Here's a revised version" | Sesgo heredado de las tareas de reescritura del dataset de SFT |
| Throughput de entrenamiento | 208.000 tokens/s en 1x A100 80 GB (pico 11,7 GB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,7 GB es el pico medido durante el entrenamiento en una A100 80 GB; la inferencia en precision completa de 110 M de parametros requiere bastante menos (no se publica cifra exacta).
- GPU recomendadas: A100 80 GB para reproduccion del entrenamiento (6 minutos, 0,16 USD); para inferencia bastan GPU de consumo o incluso CPU, segun el ejemplo de carga con `device="cpu"` de la model card.
- Cabe en GPU consumer: si, dado el tamano de 110 M de parametros, aunque no se detallan modelos concretos ni latencias medibles.
- Opciones de despliegue: hay codigo propio (`llm.evaluate.load_model`, `llm.inference.chat_ids`, `chat_stop_ids`, `stream_text`) con streaming de tokens y carga de `best.pt`; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados en inferencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tipo | Disponibilidad |
|---|---|---|---|---|---|
| prahasH10/gpt2-124m-chat | 110,12 M | Ventana de entrenamiento de 1024 tokens | MIT | GPT-2 ajustado con SFT, ingles | Hugging Face |
| prahasH10/gpt2-124m-fineweb | 110,12 M | No disponible | No disponible | GPT-2 base preentrenado, ingles | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Errores factuales frecuentes, repeticiones y respuestas fuera de tema. El autor indica explicitamente que no debe usarse su salida como informacion.
- Ejemplo documentado: a "What is the largest planet in our solar system?" responde que es el Sol; a "What is the capital of France?" afirma que la capital fue fundada en 1804.
- Habito de reescritura: 6 de 30 respuestas comienzan con "Here's a revised version" por el sesgo de las tareas de reescritura del dataset de SFT.
- Sin ajuste de preferencias (RLHF/DPO) y sin ajuste de seguridad.
- Solo ingles.
- Las conversaciones se empaquetaron en ventanas de 1024 tokens sin mascaras de atencion por conversacion, por lo que puede haber fugas de contexto entre conversaciones distintas.
- La longitud maxima de contexto y las opciones de cuantizacion no estan documentadas.
- El repo ocupa 1,8 GB y la model card declara 0 descargas y 0 likes en el momento de la consulta, features propios de un proyecto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prahasH10/gpt2-124m-chat
- Modelo base: https://huggingface.co/prahasH10/gpt2-124m-fineweb
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
