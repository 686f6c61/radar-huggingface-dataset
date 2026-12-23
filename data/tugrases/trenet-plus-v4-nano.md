# Tugrases/trenet-plus-v4-nano

## Resumen

`trenet-plus-v4-nano` es un modelo de lenguaje en turco de 23,5 millones de parametros, desarrollado por Tugrases y publicado bajo licencia MIT. Se trata de un modelo de tipo decoder-only Transformer, entrenado desde cero y ajustado para conversacion multi-turno en turco, con una ventana de contexto de 2048 tokens. Es la primera y menor variante de la nueva generacion "trenet", con tokenizer y arquitectura renovados y un conjunto de datos de chat libre de filtraciones del conjunto de test.

El modelo resuelve tareas basicas de conversacion cotidiana en turco: saludos, memoria conversacional a corto plazo (nombre, ciudad, preferencias), aritmetica de una sola operacion, logica sencilla y seguimiento de instrucciones de una frase. Su relevancia actual radica en que demuestra que un modelo de 23M entrenado en un solo equipo domestico con una GPU puede igualar en pruebas de chat a su predecesor `trenet+-v2.5` de 55M (105 aciertos frente a 103 en 190 preguntas de un turno), con un tokenizer turco optimizado que reduce el coste por palabra a 1,86 tokens.

Es un proyecto experimental orientado a investigacion, no a produccion: el propio autor advierte de que no debe usarse como fuente de informacion ni en tareas serias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`trenet4`), 12 capas, dimension 384, FFN ReLU² |
| Parametros totales | 23.533.506 (23,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura propietaria `trenet4`, un Transformer decoder-only de 12 capas con dimension oculta de 384 y funcion de activacion FFN ReLU². El tokenizer es un byte-level BPE de 8.192 tokens, con un pre-tokenizador especifico para turco que separa sufijos y trata los digitos de uno en uno. El autor reporta una eficiencia de 1,86 tokens por palabra en texto periodistico turco, mejor que Gemma-3 (2,02), Llama-3 (2,07) y Qwen2.5 (2,44), y cercana a tokenizers especializados de 32-50K.

El entrenamiento consta de dos fases: preentrenamiento y ajuste fino de chat multi-turno con aproximadamente 144M tokens objetivo. El modelo se entreno en un entorno domestico con una sola GPU. El autor no publica el dataset ni los detalles completos del entrenamiento, y no se documenta el uso de RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto en turco: conversacion cotidiana natural y breve (saludos, cortesia, empatia).
- Memoria conversacional a corto plazo: recuerda nombre, ciudad, preferencias y profesion dentro de la conversacion.
- Aritmetica basica: operaciones de cuatro reglas y problemas verbales de un solo paso.
- Logica simple y ordenacion, asi como preguntas linguisticas como antonimos.
- Seguimiento de instrucciones cortas (una frase o una lista).
- Capacidades multilingues: solo turco.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (no se mencionan etiquetas think).

## Casos de uso

- Chatbot de atencion al cliente en turco para consultas triviales: el modelo gestiona conversaciones multi-turno con contexto de 2048 tokens y mantiene datos basicos del usuario, aunque solo es apto para flujos muy guiados y de baja criticidad.
- Prototipado de interfaces conversacionales: permite validar pipelines de inferencia y tokenizers en turco con un coste computacional minimo (0,1 GB de repositorio), ejecutandose incluso en CPU.
- Educacion e investigacion: util como banco de pruebas para estudiar tokenizers turcos y tecnicas de ajuste fino de chat en modelos de menos de 50M de parametros.
- Asistente domestico offline: al caber en cualquier portatil sin GPU, puede integrarse en aplicaciones locales de recordatorios, listas y pequenas tareas de memoria conversacional.
- Generacion de respuestas breves para juegos o demos: su baja latencia y su capacidad de mantener contexto corto lo hacen adecuado para dialogos de personajes no jugadores en turco.
- Evaluacion comparativa de modelos pequenos: sirve como referencia en benchmarks turcos de 0-shot (XCOPA-TR, HellaSwag-TR, Belebele-TR, TurkishMMLU) para calibrar el nivel de azar en modelos de este tamano.

## Benchmarks y rendimiento

Pruebas de chat (190 preguntas de un turno y 44 de varios turnos, con preguntas fuera de los datos de entrenamiento):

| Metrica | `trenet+-v1.5` (25M) | `trenet+-v2.5` (55M) | `trenet+-v4-nano` (23M) |
|---|---:|---:|---:|
| Un turno (/190) | 68 | 103 | 105 |
| Varios turnos (/44) | 16 | 25 | 23 |
| Bucle de repeticion | %0,3 | %1,4 | %0,0 |

Benchmarks abiertos en turco (0-shot, log-probabilidad):

| Benchmark | Azar | `trenet+-v1.5` | `trenet+-v2.5` | `trenet+-v4-nano` |
|---|---:|---:|---:|---:|
| XCOPA-TR | %50,0 | %54,4 | %57,2 | %55,0 |
| HellaSwag-TR | %25,0 | %25,4 | %29,1 | %25,4 |
| WinoGrande-TR | %50,0 | %49,5 | %48,7 | %47,1 |
| ARC-Challenge-TR | %25,0 | %24,3 | %26,2 | %24,9 |
| Belebele-TR | %25,0 | %30,3 | %30,3 | %29,9 |
| TurkishMMLU | %20,0 | %18,3 | %19,3 | %20,6 |
| Media (6 primeros) | %32,5 | %33,7 | %35,1 | %33,8 |
| ARC-Easy-TR | %25,0 | — | — | %33,4 |
| PIQA-TR | %50,0 | — | — | %56,9 |

Media de los 8 tests para `v4-nano`: %36,7 en 0-shot y %36,8 en 5-shot. El autor indica que GSM8K-TR se situa en %2,5.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision completa (23,5M de parametros en FP32 ocupan aproximadamente 94 MB; el repositorio completo pesa 0,1 GB).
- GPU recomendadas: cualquier GPU consumer, incluidas integradas; el modelo cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo (GTX 1050, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: el autor proporciona `chat.py` y el paquete `trenet/` con dependencias `torch`, `tokenizers` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda decodificacion greedy con penalizacion de repeticion por defecto, y `--temperature 0.3` para respuestas mas variadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---:|---|---|
| `trenet+-v4-nano` | 23,5M | 2048 | MIT | Turco, experimental, chat basico |
| `trenet+-v2.5` | 55M | no disponible | MIT | Predecesor; mejor media en benchmarks abiertos (%35,1 frente a %33,8) y mejor en varios turnos (25 frente a 23) |
| `trenet+-v1.5` | 25M | no disponible | MIT | Predecesor; peor en chat de un turno (68 frente a 105) |

No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- No es una fuente de informacion fiable: en preguntas de cultura general falla con frecuencia y responde con seguridad a datos inventados.
- Razonamiento matematico multi-paso muy limitado (GSM8K-TR: %2,5).
- Puede perder detalles en conversaciones largas o de varios turnos.
- No apto para generacion de codigo, traduccion ni textos largos.
- Solo soporta turco; no hay capacidades multilingues.
- Licencia MIT: uso comercial permitido manteniendo el aviso de copyright.
- Proyecto experimental segun el propio autor: no debe emplearse en tareas serias ni en produccion sin validacion adicional.
- No se publican el dataset de entrenamiento ni los detalles completos del proceso, lo que dificulta auditar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-nano
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
