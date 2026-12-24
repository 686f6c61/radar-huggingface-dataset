# turkishai/ufakzeka-2-GGUF

## Resumen

ufakzeka-2 GGUF es la version cuantizada en formato GGUF de ufakzeka-2, un modelo de lenguaje de 1.507 millones de parametros orientado principalmente al turco, desarrollado por ufak AI a partir de Qwen/Qwen3.5-2B-Base. El repositorio turkishai/ufakzeka-2-GGUF es un espejo comunitario de ufakai/ufakzeka-2-GGUF: solo se han anadido la atribucion y la documentacion de licencia, sin modificar los pesos.

El modelo resuelve el problema de disponer de un LLM competente en turco (idioma con escasa representacion en modelos abiertos) que pueda ejecutarse en CPU, GPU de consumo y navegador mediante llama.cpp. Incluye soporte de tool calling, modo de voz, matematicas y codigo, y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en la metodologia de cuantizacion: el autor publica dos archivos GGUF (Q4_K_M y Q3_K_M, este ultimo obtenido mediante destilacion con conciencia de cuantizacion) con reglas de publicacion explicitas y evaluacion detallada en once tareas, lo que facilita evaluar el compromiso entre tamano y calidad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-2B-Base (tag qwen3_5) |
| Parametros totales | 1.507.483.456 (1,51 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (969,6 MB) y Q3_K_M (794,7 MB), generadas con matrices de importancia (imatrix) |
| Idiomas soportados | Turco (tr) e ingles (en); la model card menciona tags de arabe (ar) pero la metadata declara solo tr y en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B-Base y se ajusta para tareas en turco. La model card indica que fue entrenado en siete modos: chat, voz, llamadas a herramientas (tool calls), herramientas ofrecidas pero no necesarias, respuesta a partir de un texto, matematicas y codigo. La version base previa al ajuste se publica como ufakai/ufakzeka-2-base.

La cuantizacion emplea una unica matriz de importancia calculada con el modelo en bf16 sobre respuestas generadas por checkpoints del propio modelo en los siete modos. Cada archivo GGUF se verifico bloque a bloque contra una simulacion exacta de los cuantizadores de llama.cpp, se comprobo que tokeniza 280 prompts de prueba (80.526 tokens) de forma identica al tokenizador de entrenamiento y se valido el renderizado con llama-server --jinja. Los archivos se construyeron y evaluaron con llama.cpp en el commit 467be7e230bcba3ba9464fd6b3e594b3c6ed1beb.

El archivo Q3_K_M se obtuvo mediante destilacion con conciencia de cuantizacion (QAD): el modelo bf16 actua como profesor y los pesos del estudiante pasan por una simulacion exacta de los cuantizadores por bloques de llama.cpp durante el entrenamiento, minimizando la divergencia KL sobre las respuestas del propio modelo. El proceso duro 3,43 horas de GPU en una H200. El autor fija tres reglas de publicacion (suma de 11 medidas >= 97 % de bf16 para Q4 y >= 95 % para Q3_K_M; un archivo destilado no puede quedar por debajo de su equivalente plano en ninguna tarea; perdida maxima de 3 puntos frente a bf16 en matematicas en turco y tool calls estrictas). Q4_K_M cumple las reglas aplicables con un 98,75 % de la suma de bf16; el Q3_K_M destilado conserva un 96,47 % pero incumple la segunda regla, algo que el autor documenta explicitamente.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Razonamiento y matematicas, con evaluacion especifica en GSM8K (ingles y dos traducciones al turco, incluida BILGEM-AI GSM8K-TR).
- Generacion de codigo, evaluada con HumanEval+.
- Llamadas a funciones (tool calling), con evaluacion de exactitud de llamada y de nombre de funcion.
- Tareas multi-turno con herramientas, con evaluacion de exito en tareas de tool use multi-turno.
- Seguimiento de instrucciones (IFEval en ingles y en turco, con prompt estricto).
- Respuesta fundamentada en un texto proporcionado (grounded QA), evaluada con XQuAD-tr.
- Modo de voz segun los modos de entrenamiento del modelo.
- Compatible con endpoints (tag endpoints_compatible) y con llama-server --jinja.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar pedidos o incidencias; su tamano de 1,51 B en Q4_K_M (969,6 MB) permite desplegarlo en infraestructura modesta con llama.cpp.
- Asistente en navegador: la demo oficial en https://sohbet.ufakzeka.com/en ejecuta directamente los archivos GGUF, de modo que un chat turco puede integrarse en una web sin servidor GPU.
- Resolucion de problemas matematicos en turco: con resultados medidos en GSM8K-TR y BILGEM-AI GSM8K-TR, es adecuado para aplicaciones educativas que resuelven enunciados de aritmetica en turco.
- Automatizacion de llamadas a herramientas en flujos internos: los archivos estan validados con llama-server --jinja sobre prompts de tool call y herramientas no necesarias, lo que permite integrarlo en agentes ligeros que deciden cuando usar una funcion.
- Respuesta fundamentada sobre documentos: puede responder preguntas sobre un texto dado (modo grounded QA evaluado en XQuAD-tr), util para resumenes y consultas sobre contratos o manuales en turco.
- Generacion asistida de codigo en turco: con resultados en HumanEval+ y soporte de modo codigo, puede servir como asistente de programacion en entornos con recursos limitados.
- Evaluacion comparativa de cuantizaciones: el repositorio publica reglas de liberacion y puntuaciones de 11 medidas, util para investigadores que estudian el impacto de QAD frente a cuantizacion directa en modelos pequenos.

## Benchmarks y rendimiento

La model card proporciona la suma relativa de 11 medidas frente al modelo bf16 y algunos valores absolutos parciales. No se publican todas las puntuaciones por tarea.

| Metrica | bf16 | Q4_K_M | Q3_K_M (QAD) | Q3_K_M (plano) |
|---|---:|---:|---:|---:|
| Suma de 11 medidas ( % de bf16) | 100 % | 98,75 % | 96,47 % | 94,42 % |
| Mayor perdida frente a bf16 | — | 2,2 puntos (gsm8k-tr, solo pregunta) | 2,4 puntos | 3,9 puntos (gsm8k-tr, solo pregunta) |
| gsm8k-tr (solo pregunta) | 61,2 | no disponible | no disponible | 57,3 |
| BILGEM-AI GSM8K-TR | 65,8 | no disponible | 63,6 | 62,2 |
| GSM8K en ingles | 63,0 | no disponible | 57,8 | 48,6 |
| TurkishMMLU | no disponible | no disponible | 49,0 | 47,8 |
| XQuAD-tr F1 (gate prompt) | 57,2 | no disponible | 56,6 | 62,3 |
| XQuAD-tr F1 (texto de sistema fundamentado) | 63,9 | no disponible | 63,1 | 65,1 |
| Preguntas respondibles rechazadas por error (gate prompt) | no disponible | no disponible | 10,7 % | 6,6 % |
| Valores inventados en 61 items de tool call no puntuables | 6,6 % | no disponible | 8,2 % | 13,1 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (969,6 MB) y 0,8 GB para Q3_K_M (794,7 MB), mas la memoria del contexto y de la cache KV.
- GPU recomendadas: el autor cita una H200 para una ejecucion de destilacion de 3,43 horas, pero por el tamano del modelo cualquier GPU con alrededor de 1-2 GB libres es suficiente; RTX 4090, A100 o H100 ofrecen margen sobrado.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo reciente; tambien funciona en CPU y en navegador, segun la model card.
- Opciones de despliegue: llama.cpp (requiere una version reciente que conozca la arquitectura Qwen3.5, probada en el commit 467be7e230bcba3ba9464fd6b3e594b3c6ed1beb y en una build precompilada mas nueva), llama-server con --jinja; soporte de endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible; la model card menciona una comparacion con otros modelos abiertos en la ficha de ufakai/ufakzeka-2, no en esta.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| ufakzeka-2 GGUF (este) | 1,51 B | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B-Base (modelo origen) | no disponible | no disponible | no disponible | Hugging Face |
| ufakai/ufakzeka-2 (bf16) | 1,51 B | no disponible | Apache 2.0 | Hugging Face |
| ufakai/ufakzeka-2-base | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El archivo Q3_K_M incumple la segunda regla de publicacion del autor: puntua por debajo del Q3_K_M plano en 9 de 11 tareas, por lo que no es recomendable si el usuario necesita maxima fidelidad en tareas concretas.
- En preguntas fundamentadas en texto, el Q3_K_M (QAD) responde con frases mas largas y pierde F1 (56,6 frente a 62,3 del archivo plano con gate prompt), con un 10,7 % de preguntas respondibles rechazadas por error.
- En items de tool call con referencias incompletas, el modelo llega a inventar valores entre el 6,6 % y el 13,1 % de los casos, lo que supone riesgo de alucinacion en argumentos de funciones.
- La metadata declara solo turco e ingles; aunque los tags incluyen ar, no hay datos que respalden calidad en arabe.
- La longitud de contexto no esta publicada; no debe asumirse un tamano concreto.
- Los archivos requieren una build de llama.cpp que soporte la arquitectura Qwen3.5; versiones antiguas no cargaran el modelo.
- Es un espejo comunitario: no hay verificacion independiente de los pesos, y las descargas y likes figuran en 0 en el momento de la consulta.
- La licencia Apache 2.0 permite uso comercial, pero al ser un derivado conviene revisar las condiciones del modelo base Qwen y atribuir al trabajo original.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/turkishai/ufakzeka-2-GGUF
- Repositorio original cuantizado: https://huggingface.co/ufakai/ufakzeka-2-GGUF
- Version bf16: https://huggingface.co/ufakai/ufakzeka-2
- Modelo base previo al ajuste: https://huggingface.co/ufakai/ufakzeka-2-base
- Modelo de origen: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Articulo: https://arxiv.org/abs/2612.39131
- Repositorio de codigo (distilacion y reglas de publicacion): https://github.com/ufakai/ufakzeka-2
- Demo en navegador: https://sohbet.ufakzeka.com/en
- Pagina del modelo: https://ufakzeka.com/en/ufakzeka-2
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
