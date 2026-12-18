# TreeLoys/MicroLLM-336M-ru-en

## Resumen

MicroLLM-336M-ru-en es un modelo de lenguaje base bilingüe (ruso e inglés) de 336.865.280 parámetros desarrollado por TreeLoys y entrenado desde cero en una única GPU de consumo (NVIDIA GeForce RTX 5070, 12 GB). Es el sucesor de MicroLLM-128M-ru-en y MicroLLM-64M-ru-en, y supone el mayor tamaño que el autor pudo entrenar con su pipeline casero basado en un bucle plano de PyTorch, sin frameworks de entrenamiento distribuido ni infraestructura cloud.

El modelo emplea una arquitectura transformer decoder-only de estilo Llama con 20 capas, dimensión oculta 1280, GQA (20 cabezas de consulta y 4 de clave/valor) y FFN SwiGLU de 2816 de dimensión intermedia. Se entrenó con 2,58B de tokens en 43 horas de GPU y una longitud de contexto de 1024 tokens. No incluye etapa de instruction tuning: es un artefacto de investigación pensado como punto de partida para ajuste fino y experimentos con modelos pequeños.

Su relevancia radica en demostrar que un modelo bilingüe competente en ruso e inglés puede entrenarse íntegramente en hardware de consumo, con un resultado de 0,609 bits/byte en texto web ruso, por debajo de Qwen2.5-0.5B-Instruct (0,672) con un modelo 1,5 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 336.865.280 (294,9M sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/transformers) |
| Idiomas soportados | Ruso (ru), ingles (en) |
| Licencia | mixed-data-research-only (licencia "other") |
| Formato de pesos | safetensors (nativo LlamaForCausalLM) |

Detalles adicionales de arquitectura: atencion causal con RoPE (theta 10.000), GQA con 20 cabezas de consulta de 64 dimensiones y 4 cabezas clave/valor, FFN SwiGLU con intermedio 2816, RMSNorm (eps 1e-6) pre-norm sin QK-norm, 20 capas, hidden size 1280, vocabulario de 32.735 tokens BPE byte-level, embeddings de entrada y salida atados (tied), sin sesgos.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de estilo Llama, sin mezcla de expertos ni mecanismos de atencion lineal. La arquitectura no es una copia escalada del modelo de 128M: el hidden size crece de 768 a 1280 y las capas de 12 a 20, mientras que el FFN se mantiene estrecho en relacion con el hidden size (2816 = 2,2 × 1280 frente a 4,0 × 768), una eleccion de compromiso para caber en la tarjeta grafica. El tokenizador y la longitud de contexto son identicos a los de toda la serie, lo que permite comparar directamente bits/byte y nats/token entre los tres modelos.

El preentrenamiento consumio 2,58B de tokens en 43 horas de GPU sobre una RTX 5070 de 12 GB (Blackwell), con PyTorch 2.14.1 y CUDA 13.2, en un bucle plano de `torch`, precision bf16 con autocast y pesos maestros en fp32. La mezcla de datos es aproximadamente mitad ruso y mitad ingles: Wikipedia rusa (19,0 %), web rusa de fineweb-2 (19,0 %), web educativa inglesa de fineweb-edu (15,2 %), libros sinteticos de cosmopedia (13,3 %), diccionario enciclopedico ruso km2013 (4,8 %, repetido 5,8 veces), Python de starcoderdata (4,8 % + 4,8 %), codigo de github-code-clean (3,8 %), Saiga (3,8 %), posts de 4chanpol (3,8 %), smoltalk (2,9 %), datasets de instrucciones rusas (1,9 % + 1,9 %), oasst1_ru (1,0 %). No hubo etapa de instruction tuning ni RLHF/DPO. El primer intento de entrenamiento de 336M divergio por usar la tasa de aprendizaje de los modelos menores y se desperdicio; el segundo uso una tasa ajustada.

## Capacidades

- Generacion de texto en ruso e ingles con prosa gramatical.
- Escritura de funciones cortas de Python correctas.
- Seguimiento basico de la plantilla de chat incluida (aproximadamente una decima parte de los datos de preentrenamiento fueron dialogos), suficiente para responder preguntas simples.
- Capacidad de continuacion de texto (text continuation) con decodificacion por muestreo.
- No dispone de modo de razonamiento extendido, vision, audio ni tool calling nativo.
- Capacidad multilingue limitada a ru y en.
- No es un asistente fiable: no tiene conocimiento factual solido ni aritmetica.

## Casos de uso

- Punto de partida para instruction tuning: al ser un modelo base bilingue ru/en de 336M, se puede ajustar con datos de instrucciones rusas para crear un asistente pequeno desplegable en GPU de consumo, aprovechando que ya ha visto dialogos en el preentrenamiento.
- Experimentos de investigacion en modelos pequenos: su tamano permite iterar rapidamente en una sola GPU, comparar tecnicas de tokenizacion o mezcla de datos y medir bits/byte frente a los modelos de 64M y 128M de la misma serie.
- Generacion de codigo Python de funciones cortas: el modelo ha visto datos de starcoderdata y github-code-clean y escribe funciones cortas correctas, util como componente de autocompletado en entornos educativos o de prototipado.
- Continuacion de texto en ruso para tareas de redaccion asistida: con 1024 tokens de contexto puede generar parrafos coherentes en ruso a partir de un prompt, adecuado para demostraciones o generacion de borradores.
- Base para destilacion o fine-tuning de dominio: al tener embeddings atados y un tokenizador BPE de 32.735 tokens, se puede adaptar a dominios concretos (juridico, tecnico) con conjuntos pequenos de datos.
- Evaluacion comparativa de eficiencia de entrenamiento: sirve como referencia reproducible de un entrenamiento from-scratch en 43 GPU-horas para estudiar el impacto de la tasa de aprendizaje y la mezcla de datos (el autor documenta un run fallido).
- Prototipado de chatbots simples con plantilla de chat: aunque no es fiable como asistente, permite validar pipelines de inferencia con plantilla de chat en transformers/TGI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta metricas de perplejidad en bits/byte sobre texto retenido:

| Metrica | MicroLLM-336M | MicroLLM-128M (sin instruction tuning) | MicroLLM-64M |
|---|---|---|---|
| Bits/byte (media web en/ru) | 0,828 | 0,875 | 0,916 |
| Bits/byte (web rusa) | 0,609 | no disponible | no disponible |
| Comparativa externa (web rusa) | 0,609 | Qwen2.5-0.5B-Instruct: 0,672 | no disponible |

Mejora del 5,4 % frente al 128M y del 9,6 % frente al 64M en la media ingles/ruso.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16 los pesos ocupan aproximadamente 674 MB; en fp32 unos 1,35 GB. Con cuantizacion de 8 bits ~340 MB y de 4 bits ~170 MB (estimacion a partir de los 336,9M de parametros).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para bf16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradas. El propio autor lo entreno en una RTX 5070 de 12 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas integradas con suficiente memoria.
- Opciones de despliegue: transformers (nativo, sin `trust_remote_code`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), llama.cpp/Ollama mediante conversion a GGUF, y vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (bits/byte web rusa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroLLM-336M-ru-en | 336,9M | 1024 | 0,609 | mixed-data-research-only | Hugging Face |
| MicroLLM-128M-ru-en | ~128M | 1024 | no disponible (0,875 media en/ru) | no disponible | Hugging Face |
| MicroLLM-64M-ru-en | ~64M | 1024 | no disponible (0,916 media en/ru) | no disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible | 0,672 | no disponible | Hugging Face |

El MicroLLM-336M supera en bits/byte en ruso a Qwen2.5-0.5B-Instruct pese a ser 1,5 veces menor, aunque Qwen2.5 esta instruction-tuned y el MicroLLM es un modelo base, por lo que la comparacion no es directa en capacidades de asistente.

## Limitaciones y advertencias

- Sin instruction tuning: no es un asistente usable; las respuestas en formato chat no son fiables.
- Conocimiento factual casi nulo y nula capacidad aritmetica.
- Se repite bajo decodificacion greedy.
- Ignora restricciones en respuestas largas.
- Contexto limitado a 1024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Solo ruso e ingles; sin soporte multilingue adicional.
- Sesgos potenciales por incluir fuentes como 4chanpol (posts de foro) y datasets de instrucciones rusas, con posible contenido sesgado o inapropiado.
- Riesgo de alucinacion alto en preguntas factuales.
- Licencia `mixed-data-research-only`: restringe el uso a investigacion; no se garantiza uso comercial.
- Artefacto de investigacion sin garantias de produccion; el primer run de 336M divergio y se desperdicio, lo que indica sensibilidad a hiperparametros.

## Enlaces

- Hugging Face: https://huggingface.co/TreeLoys/MicroLLM-336M-ru-en
- Modelo predecesor 128M: https://huggingface.co/TreeLoys/MicroLLM-128M-ru-en
- Modelo predecesor 64M: https://huggingface.co/TreeLoys/MicroLLM-64M-ru-en
- Papers citados en la model card: arxiv:2406.17557, arxiv:2203.15556, arxiv:2309.14322
- Datasets referenciados: HuggingFaceFW/fineweb-edu, HuggingFaceFW/fineweb-2, HuggingFaceTB/cosmopedia, HuggingFaceTB/smoltalk, wikimedia/wikipedia, bigcode/starcoderdata, codeparrot/github-code-clean, IlyaGusev/saiga_scored, lksy/ru_instruct_gpt4, IlyaGusev/ru_turbo_alpaca, kjj0/4chanpol
