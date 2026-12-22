# Tugrases/trenet-plus-v4-mini-base

## Resumen

trenet-plus-v4-mini-base es un modelo de lenguaje de tipo base (preentrenado, no ajustado para chat) desarrollado por Tugrases, entrenado desde cero para turco con 46,5 millones de parametros. Se trata de un decoder-only Transformer denominado internamente `trenet4`, con 14 capas, dimension 512 y FFN con activacion ReLU², acompanado de un tokenizador BPE byte-level especifico para turco de 8.192 tokens.

El modelo resuelve la generacion de continuacion de texto en turco y sirve como base para ajuste posterior (fine-tuning) o como punto de partida para experimentos de investigacion en modelos pequenos de idioma turco. Su relevancia radica en que es un modelo abierto bajo licencia MIT, entrenado con aproximadamente 9.500 millones de tokens de turco general, texto educativo, matematicas y preguntas-respuestas, y publicado con resultados de benchmarks abiertos en turco que permiten compararlo con la familia v4 de Tugrases.

No es un modelo de chat: la model card advierte explicitamente que no esta disenado para conversacion y que puede producir texto incorrecto o inapropiado. Su contexto es de 2.048 tokens y su tamano de repositorio es de 0,2 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `trenet4`: decoder-only Transformer, 14 capas, dimension 512, FFN con ReLU² |
| Parametros totales | 46.473.576 (46,5 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | BPE byte-level turco de 8.192 tokens |
| Preentrenamiento | ~9.500 millones de tokens (turco general, texto educativo, matematicas y preguntas-respuestas) |
| Tokens especiales de chat | `<\|user\|>` (id 3), `<\|assistant\|>` (id 4), `<\|endoftext\|>` (id 0) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura decoder-only Transformer de 14 capas con dimension de modelo 512 y capas feed-forward con activacion ReLU². El tokenizador es un BPE byte-level entrenado especificamente para turco con un vocabulario de 8.192 tokens, lo que reduce el numero de tokens necesarios para representar texto turco frente a tokenizadores multilingues genericos.

El preentrenamiento se realizo sobre aproximadamente 9.500 millones de tokens procedentes de turco general, texto educativo, matematicas y pares de preguntas y respuestas. La model card indica que los detalles del conjunto de datos no se comparten. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el modelo es de tipo base y no esta ajustado para conversacion. La model card incluye los tokens especiales de chat (`<|user|>`, `<|assistant|>`, `<|endoftext|>`), lo que sugiere que la familia permite ajuste posterior a formato conversacional, aunque esta variante concreta no lo esta.

## Capacidades

- Generacion de texto por continuacion en turco: completa frases y parrafos a partir de un prompt.
- Modelo base: no esta ajustado para chat ni para seguir instrucciones; su uso previsto es la continuacion de texto y el fine-tuning.
- Razonamiento y conocimiento factual muy limitados: los benchmarks abiertos muestran resultados cercanos al azar en tareas de comprension.
- Codigo y matematicas: no se documentan capacidades especificas; el preentrenamiento incluye matematicas, pero no hay evaluacion publicada al respecto.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo turco.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Fine-tuning para tareas especificas en turco: el modelo sirve como punto de partida para ajustar clasificadores, generadores o modelos de dominio sobre corpus turcos, aprovechando su tokenizador especifico de 8.192 tokens y su licencia MIT.
- Experimentacion academica con modelos pequenos: util para investigar tecnicas de preentrenamiento, tokenizacion o arquitectura en un modelo de 46,5 millones de parametros que cabe en una GPU de consumo.
- Generacion de texto de bajo coste en dispositivos: con 46,5 millones de parametros y pesos en safetensors de 0,2 GB, puede ejecutarse en CPU o en GPU integrada para prototipos de continuacion de texto en turco.
- Completado de plantillas y textos breves: continuacion de frases o parrafos en turco en aplicaciones donde no se requiere precision factual.
- Base para modelos de chat de la misma familia: la model card referencia una version de chat (`trenet-plus-v4-mini`) y documenta los tokens especiales de conversacion, por lo que esta variante base puede usarse como punto de partida para reproducir o adaptar ese ajuste.
- Evaluacion comparativa de modelos pequenos en turco: sus resultados publicados en XCOPA-TR, HellaSwag-TR, WinoGrande-TR, ARC-Challenge-TR, ARC-Easy-TR, PIQA-TR, Belebele-TR y TurkishMMLU permiten usarlo como referencia en estudios comparativos de modelos de menos de 100 millones de parametros.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada celda muestra 0-shot / 5-shot en porcentaje de acierto, con evaluacion por log-probabilidad. La propia model card senala que en este tamano todos los modelos estan cerca del nivel de azar.

| Benchmark | Azar | v4-nano-base | v4-nano | v4-mini-base | v4-mini |
|---|---:|---:|---:|---:|---:|
| XCOPA-TR | 50,0 | 54,6 / 54,6 | 55,0 / 54,6 | 56,0 / 55,8 | 58,4 / 57,2 |
| HellaSwag-TR | 25,0 | 26,6 / 26,0 | 25,4 / 25,5 | 28,2 / 28,0 | 28,2 / 27,3 |
| WinoGrande-TR | 50,0 | 49,6 / 48,5 | 47,1 / 47,7 | 47,0 / 49,4 | 46,9 / 47,7 |
| ARC-Challenge-TR | 25,0 | 26,5 / 25,0 | 24,9 / 24,3 | 25,8 / 24,4 | 26,3 / 26,5 |
| ARC-Easy-TR | 25,0 | 36,1 / 37,7 | 33,4 / 35,9 | 36,6 / 39,4 | 35,8 / 36,8 |
| PIQA-TR | 50,0 | 58,0 / 57,8 | 56,9 / 55,8 | 59,4 / 58,8 | 57,3 / 58,1 |
| Belebele-TR | 25,0 | 31,7 / 31,7 | 29,9 / 29,9 | 31,0 / 31,0 | 30,2 / 30,2 |
| TurkishMMLU | 20,0 | 19,8 / 20,4 | 20,6 / 20,3 | 20,7 / 21,7 | 20,1 / 21,6 |
| Media (8) | 33,8 | 37,9 / 37,7 | 36,7 / 36,8 | 38,1 / 38,6 | 37,9 / 38,2 |

Perplejidad en bits por byte (BPB) en validacion, menor es mejor:

| Medicion | v4-nano-base | v4-mini-base |
|---|---:|---:|
| BPB en turco general | 0,955 | 0,954 |
| BPB en Wikipedia | 1,003 | 0,963 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2 GB en precision de pesos originales (safetensors), con margen adicional para el estado de la cache KV segun la longitud de contexto (2.048 tokens).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo es muy pequeno (46,5 millones de parametros) y no requiere A100, H100 ni tarjetas de gama alta.
- Cabe en GPU de consumo: si, en cualquier RTX o GPU integrada moderna; tambien es viable en CPU.
- Opciones de despliegue: la model card documenta un script `generate.py` con `torch`, `tokenizers` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La model card proporciona comparativas dentro de la propia familia Tugrases v4, que son los modelos directamente comparables por tamano y proposito (turco, modelos pequenos base/chat).

| Modelo | Parametros | Contexto | Media 8 benchmarks (0-shot / 5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trenet-plus-v4-mini-base | 46,5 M | 2.048 | 38,1 / 38,6 | MIT | Hugging Face (Tugrases) |
| trenet-plus-v4-nano-base | no disponible | no disponible | 37,9 / 37,7 | MIT (presumiblemente, misma familia) | Hugging Face (Tugrases) |
| trenet-plus-v4-mini | no disponible | no disponible | 37,9 / 38,2 | MIT (presumiblemente, misma familia) | Hugging Face (Tugrases) |
| trenet-plus-v4-nano | no disponible | no disponible | 36,7 / 36,8 | MIT (presumiblemente, misma familia) | Hugging Face (Tugrases) |

No se dispone de comparativa con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: la model card advierte explicitamente que no esta disenado para conversacion y que puede generar texto incorrecto o inapropiado.
- Riesgo de alucinacion alto: el ejemplo de la model card contiene un error factual (afirma que el proceso de fotosintesis es necesario para el ciclo del oxigeno y del nitrogeno en la atmosfera).
- Rendimiento cercano al azar en los benchmarks abiertos publicados: la media de 8 tareas es 38,1 / 38,6 frente a un nivel de azar de 33,8, lo que limita su utilidad para tareas de comprension o razonamiento sin ajuste posterior.
- Solo turco: no hay soporte documentado para otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Detalles del conjunto de datos de preentrenamiento no compartidos, lo que dificulta evaluar sesgos y procedencia de los datos.
- No se documentan cuantizaciones publicadas ni soporte en herramientas de inferencia populares (vLLM, llama.cpp, Ollama, TGI), lo que anade trabajo de integracion para produccion.
- Modelo experimental y con muy pocas descargas (58) y sin likes, lo que implica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-mini-base
- Version de chat de la misma familia: https://huggingface.co/Tugrases/trenet-plus-v4-mini
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
