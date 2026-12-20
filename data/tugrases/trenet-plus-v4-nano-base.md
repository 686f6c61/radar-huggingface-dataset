# Tugrases/trenet-plus-v4-nano-base

## Resumen

trenet-plus-v4-nano-base es un modelo de lenguaje en turco de tipo base (preentrenado, no ajustado para chat) desarrollado por Tugrases. Con 23,5 millones de parametros, esta disenado como punto de partida para investigacion y ajuste fino con datos propios, no como asistente conversacional. Su relevancia radica en ser un modelo pequeno entrenado desde cero especificamente para turco, con un tokenizer BPE byte-level de 8.192 tokens y una ventana de contexto de 2.048 tokens.

La arquitectura es un transformer decoder-only denominado `trenet4`, con 12 capas, dimension de 384 y FFN con activacion ReLU². El preentrenamiento se realizo sobre aproximadamente 9.000 millones de tokens (unos 7.000 millones de texto general en turco y unos 2.000 millones de continuacion con enfasis matematico). El modelo se distribuye en formato safetensors junto con el codigo de inferencia (`trenet/`, `generate.py`) y el tokenizer bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`trenet4`), 12 capas, 384 dimension, FFN con ReLU² |
| Parametros totales | 23.533.506 (~23,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo indica ejecucion en CPU sin GPU) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only propia denominada `trenet4`, con 12 capas, dimension oculta de 384 y una red feed-forward con activacion ReLU². El tokenizer es un BPE byte-level de 8.192 tokens disenado para turco, compartido con la version de chat `trenet-plus-v4-nano`. La ventana de contexto es de 2.048 tokens.

El preentrenamiento cubre aproximadamente 9.000 millones de tokens: unos 7.000 millones de texto general en turco y unos 2.000 millones de continuacion con enfasis en matematicas. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion, ni detalles sobre la composicion del dataset (los detalles del conjunto de datos no se comparten). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en turco: completa y continua texto a partir de un prefijo (modelo base, no instruccional).
- Modelado de lenguaje general: util para evaluar perplejidad y como base para ajuste fino.
- Aritmetica basica de un digito: en el ejemplo documentado, con formato `"3 + 5 ="` y decodificacion greedy, acierta 74 de 77 preguntas.
- No soporta tool calling ni function calling de forma nativa (es un modelo base).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al turco.

## Casos de uso

- Ajuste fino con datos propios: al ser un modelo base preentrenado en turco, sirve como inicializacion para tareas especificas (clasificacion, generacion de resenas, resumen) con coste de computo bajo.
- Investigacion en modelos pequenos para turco: permite estudiar escalado, tokenizacion BPE y comportamiento de modelos de ~23 M de parametros en un idioma de recursos medios.
- Experimentacion educativa: su tamano permite entrenar y ejecutar en CPU, lo que facilita demostraciones de preentrenamiento y ajuste fino en cursos o laboratorios.
- Generacion de continuaciones de texto en turco: completar frases o parrafos en aplicaciones donde no se requiere instruccion explicita, por ejemplo generacion de descripciones o texto libre.
- Base para modelos de chat derivados: el propio autor obtiene `trenet-plus-v4-nano` mediante ajuste fino de chat sobre este modelo, por lo que sirve como referencia para replicar ese proceso.
- Evaluacion de pipelines de tokenizacion y decodificacion en turco: su tokenizer de 8.192 tokens y su codigo de inferencia permiten probar flujos de generacion con temperatura y longitud maxima configurables.
- Prototipado de bajo coste en entornos sin GPU: el modelo puede ejecutarse en CPU, adecuado para pruebas rapidas de generacion de texto en turco.

## Benchmarks y rendimiento

Resultados publicados por el autor (0-shot, log-verosimilitud):

| Benchmark | Azar | trenet-plus-v4-nano-base | trenet-plus-v4-nano (chat) |
|---|---:|---:|---:|
| XCOPA-TR | 50,0 % | 54,6 % | 55,0 % |
| HellaSwag-TR | 25,0 % | 26,6 % | 25,4 % |
| WinoGrande-TR | 50,0 % | 49,6 % | 47,1 % |
| ARC-Challenge-TR | 25,0 % | 26,5 % | 24,9 % |
| Belebele-TR | 25,0 % | 31,7 % | 29,9 % |
| TurkishMMLU | 20,0 % | 19,8 % | 20,6 % |
| Media | 32,5 % | 34,8 % | 33,8 % |

Ademas, en suma de un digito con decodificacion greedy acierta 74 de 77 preguntas. El autor senala que, en este tamano, todos los modelos evaluados se situan cerca del nivel de azar en estas pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (23,5 M de parametros, unos 94 MB en FP32; aproximadamente 47 MB en FP16). El tamano del repositorio es de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en CPU y en GPUs integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (RTX 4090, RTX 3060, etc.) y tambien en CPU.
- Opciones de despliegue: el repositorio incluye codigo propio (`trenet/`, `generate.py`) con dependencias `torch`, `tokenizers` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. El unico modelo comparable documentado es la version de chat del mismo autor, `trenet-plus-v4-nano`, que comparte arquitectura, tokenizer (8.192 tokens) y contexto (2.048 tokens), con licencia MIT, y obtiene resultados ligeramente inferiores en pruebas de log-verosimilitud (media 33,8 % frente a 34,8 %) pero superiores en TurkishMMLU (20,6 % frente a 19,8 %).

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no responde preguntas ni sigue instrucciones; solo continua texto.
- Entrenado con texto web sin filtrar, por lo que puede generar contenido incorrecto o inapropiado; el autor desaconseja su uso en aplicaciones serias.
- Ventana de contexto limitada a 2.048 tokens.
- Soporte unicamente en turco.
- Riesgo de alucinacion y de generacion de texto factualmente erroneo, agravado por el tamano reducido del modelo.
- En los benchmarks publicados, el rendimiento se situa cerca del nivel de azar en la mayoria de las tareas.
- Licencia MIT: permite uso comercial, modificacion y distribucion siempre que se conserve el aviso de copyright.
- El codigo de inferencia es propio del autor y no se documenta compatibilidad con frameworks de despliegue estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tugrases/trenet-plus-v4-nano-base
- Version de chat: https://huggingface.co/Tugrases/trenet-plus-v4-nano
