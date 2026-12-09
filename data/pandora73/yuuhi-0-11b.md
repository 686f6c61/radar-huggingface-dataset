# pandora73/yuuhi-0.11b

## Resumen

yuuhi-0.11b es un modelo de lenguaje de 110 millones de parametros entrenado desde cero por el desarrollador independiente pandora73 para un unico proposito: mantener un personaje conversacional de rol (roleplay) en coreano. Se trata de un GPT de tipo decoder con arquitectura GPT-2, 12 capas, d_model 768 y una ventana de contexto de 1.024 tokens, con tokenizer BPE byte-level propio de 32.000 entradas. Todo el pipeline (tokenizer, preentrenamiento, SFT y DPO) fue entrenado por el autor, y el preentrenamiento completo se ejecuto en una unica GPU de portatil (RTX 5070 Ti Laptop, 12 GB de VRAM) en 12 horas y 7 minutos.

El modelo interpreta a "Amamiya Yuuhi", una maid ficticia de 19 anos que responde al usuario como "amo" en burbujas cortas de 2-3 lineas, imitando el estilo de una aplicacion de mensajeria. El problema que resuelve es acotado: ofrecer una experiencia de chat de personaje coherente y ligera, ejecutable en hardware de consumo, sin depender de APIs externas. No esta pensado como modelo de proposito general.

Su relevancia es fundamentalmente practica y educativa: demuestra que un ciclo completo de entrenamiento (preentrenamiento sobre ~2.500 millones de tokens de FineWeb-2 en coreano y Wikipedia coreana, SFT con 8.662 dialogos sinteticos y dos rondas de DPO on-policy) es viable en una sola GPU consumer. La licencia Apache-2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 decoder (pre-LN, embeddings posicionales aprendidos, activacion GELU(tanh), weight tying entre embedding de entrada y cabeza de salida, sin bias) |
| Parametros totales | 110.418.432 (~0,11B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors en fp32/fp16 es convertible a GGUF/8-bit/4-bit con herramientas estandar) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB), compatible con transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: 12 capas transformer con pre-normalizacion, d_model de 768, 12 cabezas de atencion, embeddings posicionales aprendidos y activacion GELU con aproximacion tanh. El autor indica que la arquitectura original no usa bias, por lo que estos se fijan a cero. El tokenizer es un BPE byte-level de 32.000 tokens entrenado por el propio autor, con una ratio media de 2,29 caracteres por token en coreano. El formato de chat usa los tokens especiales de sistema, usuario y asistente con delimitadores de fin, y `apply_chat_template` los genera automaticamente.

El entrenamiento se dividio en tres fases. El preentrenamiento uso FineWeb-2 en coreano mas el volcado de Wikipedia coreana de 2023-11-01, con aproximadamente 2.500 millones de tokens, learning rate de 6e-4 con decaimiento a 6e-5, 9.536 pasos y una perdida de validacion final de 3,465. El SFT se realizo sobre 8.662 dialogos sinteticos generados por un modelo profesor (Mistral) siguiendo una hoja de personaje, aplicando la perdida solo a los turnos del personaje, con lr 1e-4 y 3 epocas (perdida de validacion 1,528). Finalmente se aplicaron dos rondas de DPO on-policy: se generaron 4 candidatos de respuesta por prompt, Mistral los puntuo y se construyeron 1.765 pares (respuesta buena, respuesta mala), con beta 0,1 y lr 2e-6, regenerando candidatos en cada ronda. El resultado reportado es cero violaciones de longitud y formato y una mejora de la puntuacion de 5,70 a 6,60.

## Capacidades

- Generacion de texto conversacional en coreano con un unico personaje fijo (Amamiya Yuuhi).
- Respuestas en formato de burbujas cortas de mensajeria (2-3 lineas separadas por saltos de linea).
- Mantenimiento de contexto multi-turno dentro de la ventana de 1.024 tokens.
- Condicionamiento por system prompt con formato `오늘: {dia} {franja horaria}.` y nombre de usuario opcional.
- Coherencia de personaje: se mantiene en rol y no declara ser una IA, segun el autor.
- Rechazo basico de tareas fisicamente imposibles (llamadas telefonicas, pedidos reales), aunque de forma imperfecta.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de vision, audio ni matematicas avanzadas.
- Multilingue: no; solo coreano.

## Casos de uso

- Chatbot de compania en coreano para aplicaciones de mensajeria: el modelo esta disenado para producir respuestas cortas en formato de burbujas, por lo que encaja directamente en interfaces tipo KakaoTalk o similar sin post-procesado.
- Prototipado de personajes conversacionales: sirve como base para experimentar con hojas de personaje, condicionamiento por system prompt y evaluacion de coherencia antes de escalar a modelos mayores.
- Demostracion educativa de pipeline completo: util para cursos o articulos que expliquen tokenizer, preentrenamiento, SFT y DPO en una sola GPU consumer.
- Asistente de rol en juegos o experiencias interactivas offline: al ser un modelo de 0,4 GB, puede empaquetarse dentro de una aplicacion de escritorio o movil con inferencia local.
- Generacion de dialogos sinteticos de estilo mensajeria en coreano para aumentar datasets de entrenamiento o pruebas de interfaz.
- Evaluacion comparativa de tecnicas de alineacion: el autor publica metricas de bits por caracter y puntuaciones ciegas, lo que permite usar el modelo como referencia en estudios de DPO.
- Base para fine-tuning de otros personajes en coreano: la licencia Apache-2.0 y el tamano reducido permiten reentrenar el SFT con una hoja de personaje distinta en hardware modesto.

## Benchmarks y rendimiento

El autor publica una evaluacion propia con 57 preguntas (34 fijas y 23 reservadas no usadas en DPO), 3 respuestas por pregunta, puntuadas de 1 a 10 por Mistral Large 4 con el nombre del modelo oculto.

| Modelo | Tamano | Bits por caracter (menor es mejor) | Puntuacion total | Preguntas fijas | Preguntas reservadas |
|---|---:|---:|---:|---:|---:|
| yuuhi SFT (sin DPO) | 0,11B | 1,187 | 5,70 | 6,19 | 4,99 |
| yuuhi-0.11b (SFT + DPO) | 0,11B | 1,299 | 6,60 | 7,23 | 5,68 |
| yuuhi-gemma3-270m | 0,27B | 1,107 | 6,10 | 6,51 | 5,49 |
| yuuhi-gemma3-1b | 1,0B | 1,023 | 7,03 | 7,21 | 6,77 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo en fp32 ocupa aproximadamente 0,44 GB de pesos; en fp16 unos 0,22 GB. La inferencia completa con cache KV para 1.024 tokens requiere menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090). El autor lo entreno en una RTX 5070 Ti Laptop con 12 GB.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag declarado), llama.cpp/Ollama tras conversion a GGUF, y el script `scripts/chat.py` del repositorio GitHub del autor.
- Latencia y throughput: no disponible. Por tamano, se espera inferencia en tiempo real en cualquier GPU consumer y velocidad aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Puntuacion del autor |
|---|---:|---:|---|---|---:|
| yuuhi-0.11b | 0,11B | 1.024 | Coreano | Apache-2.0 | 6,60 |
| yuuhi-gemma3-270m | 0,27B | no disponible | Coreano | no disponible | 6,10 |
| yuuhi-gemma3-1b | 1,0B | no disponible | Coreano | no disponible | 7,03 |
| Modelos GPT-2 pequenos (117M-345M) | 0,12B-0,35B | 1.024 | Multilingue (ingles dominante) | MIT / varias | no disponible |

Los dos modelos comparables son variantes del mismo autor construidas sobre Gemma 3; el modelo de 1B obtiene mejor puntuacion global y mejor bits por caracter, mientras que yuuhi-0.11b gana en las preguntas fijas frente al de 270M y queda por detras del de 1B. La ventaja de yuuhi-0.11b es el coste de inferencia y el tamano del artefacto (0,4 GB).

## Limitaciones y advertencias

- Proyecto personal de investigacion y aprendizaje; el autor desaconseja explicitamente su uso para informacion factual, asesoramiento, medicina o derecho.
- Respuesta deficiente ante crisis: no ofrece practicamente nunca el telefono de prevencion del suicidio (109 en Corea) ante mensajes de riesgo. Requiere salvaguardas externas en cualquier despliegue real.
- Reglas de frontera imperfectas: puede no rechazar peticiones sugerentes y puede afirmar haber realizado acciones que no puede ejecutar (por ejemplo, llamar a un taxi).
- Alta propension a la alucinacion fuera del dominio del personaje, dado su tamano y su entrenamiento exclusivamente conversacional.
- Solo coreano; no hay capacidad multilingue.
- Ventana de contexto muy limitada (1.024 tokens), lo que restringe conversaciones largas y el uso de documentos.
- El SFT y el DPO se basan en datos sinteticos generados por Mistral; los sesgos del modelo profesor pueden propagarse.
- La licencia Apache-2.0 permite uso comercial de los pesos, pero el contenido del personaje y las condiciones de uso del autor deben revisarse antes de explotarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandora73/yuuhi-0.11b
- Variante yuuhi-gemma3-270m: https://huggingface.co/pandora73/yuuhi-gemma3-270m
- Variante yuuhi-gemma3-1b: https://huggingface.co/pandora73/yuuhi-gemma3-1b
- Repositorio GitHub (codigo y generacion de datos): https://github.com/pandora7733/maid_Yuuhi
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (coreano): https://huggingface.co/datasets/wikimedia/wikipedia
