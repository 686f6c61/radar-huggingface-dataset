# pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt

## Resumen

Qwen4-35B-A3B-KO-Gate-Basalt es un ajuste fino del modelo Qwen4-35B-A3B de Qwen Team, desarrollado por el usuario pbomaster. Su objetivo concreto es reducir la mezcla no intencionada de otros idiomas (principalmente ingles) dentro de respuestas generadas en coreano. Para ello modifica la capa de salida del modelo con una correccion denominada KO-Gate, que proyecta una senal interna de 2.048 dimensiones calculada a partir de la diferencia entre contextos de escritura coreana y contextos de traduccion o codigo.

El modelo conserva la arquitectura original de Qwen4, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del nombre. Se distribuye en formato Basalt Q8_0, un contenedor propio del motor de inferencia Basalt, con un tamano de 61.802.759.899 bytes y licencia Apache 2.0.

Es relevante para equipos que despliegan asistentes en coreano y necesitan reducir el ruido de tokens en otros alfabetos en respuestas largas. El autor reporta una caida de la tasa de respuestas con mezcla linguistica no intencionada del 95,0 % al 41,7 % en una evaluacion propia sobre KoMT-Bench, sin degradacion en las pruebas de comprension lectora y conocimiento evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 4.096 tokens en la configuracion de evaluacion; maximo nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 en matrices de expertos, matrices densas y embeddings por capa; Q2_0 en las matrices de expertos del borrador MTP opcional; KV cache INT8 en la configuracion de referencia |
| Idiomas soportados | Coreano (idioma declarado); el modelo base soporta multilingue, no detallado |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`); existe una version en Safetensors en el repositorio pbomaster/Qwen4-35B-A3B-KO-Gate |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen4-35B-A3B en la revision `849378c8db0d4537b7c6731738147378729d8920`. La innovacion principal es KO-Gate: en lugar de reentrenar el modelo, se compara la activacion interna del modelo al continuar texto en coreano frente a la activacion en contextos de traduccion o de generacion de codigo, y esa diferencia se condensa en un vector de 2.048 dimensiones. Ese vector se aplica en la capa de salida para penalizar la puntuacion de determinados tokens no hangul cuando el contexto se parece a una narracion en coreano, sin necesidad de un detector de idioma externo. El propio autor advierte que la discriminacion de contexto no es perfecta y puede afectar a nombres propios en ingles, codigo o expresiones de traduccion legitimos.

No se detalla el volumen de datos de entrenamiento ni si hubo RLHF o DPO en el proceso de ajuste. La metodologia de correccion de comportamiento se apoya en la herramienta Heretic. El artefacto distribuido en este repositorio es una cuantizacion Q8_0 para el motor Basalt, con un borrador MTP cuantizado a Q2_0 para decodificacion especulativa opcional (desactivada en las evaluaciones publicadas). No se documentan innovaciones adicionales de atencion ni cambios en la arquitectura del transformer original.

## Capacidades

- Generacion de texto en coreano con reduccion de mezcla no intencionada de tokens en otros alfabetos.
- Comprension lectora y respuesta extractiva en coreano (evaluado sobre KorQuAD 1.0).
- Conocimiento de examenes y materias en coreano (evaluado sobre KMMLU con 45 asignaturas).
- Razonamiento de opcion multiple con restriccion de respuesta a un digito del 1 al 4.
- Generacion de texto largo estructurado en parrafos (5 a 8 parrafos, 1.000 a 1.500 caracteres solicitados).
- Capacidad multilingue heredada del modelo base Qwen4-35B-A3B, aunque el ajuste esta orientado a coreano.
- Soporte de decodificacion especulativa mediante borrador MTP (desactivado por defecto en la configuracion de referencia).
- Capacidad de vision del modelo base presente pero desactivada en la configuracion publicada.
- No se documenta soporte explicito de tool calling, function calling ni flujos de agente multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo mantiene respuestas en hangul en conversaciones multi-turno, lo que reduce la aparicion de palabras en ingles que rompen la experiencia de usuario en productos destinados a Corea del Sur.
- Generacion de contenido editorial largo: articulos, resenas o guias de 1.000 a 1.500 caracteres en coreano se benefician de la menor tasa de inserciones en otros alfabetos, con un 41,7 % de respuestas afectadas frente al 95,0 % del modelo original.
- Traduccion asistida y localizacion: util para producir borradores en coreano que luego pasa un traductor humano, gracias a la mejora en KorQuAD (F1 de 68,04 frente a 66,80) y a la preservacion de terminos extranjeros cuando el contexto lo justifica.
- Educacion y tutoria en coreano: la evaluacion sobre KMMLU con 45 asignaturas respalda su uso en preguntas de opcion multiple de nivel academico, con formato de respuesta restringido a un digito.
- Procesamiento de documentacion coreana con extraccion de respuestas: el rendimiento en KorQuAD permite construir pipelines de question answering extractivo sobre manuales, contratos o bases de conocimiento.
- Despliegue en estaciones de trabajo con una sola GPU: el formato Basalt Q8_0 con KV cache INT8 y contexto de 4.096 tokens cabe en una RTX 5090 de 32 GB con parte de los expertos en RAM del sistema (64 GB en el equipo de referencia).
- Asistentes conversacionales con requisitos de pureza linguistica: entornos donde mezclar alfabetos en la salida es un fallo de calidad, como interfaces de voz o subtitulado automatico en coreano.

## Benchmarks y rendimiento

Resultados declarados por el autor. Las cifras de KorQuAD coinciden con el model-index; el resto proviene de la model card. No han sido verificados de forma independiente ni enviados a leaderboards oficiales.

| Benchmark | Metrica | Qwen4-35B-A3B original Q8_0 | KO-Gate Q8_0 |
|---|---|---:|---:|
| Belebele (coreano, 900 preguntas) | Exactitud | 802/900 (89,11 %) | 802/900 (89,11 %) |
| KMMLU (45 asignaturas, 20 preguntas cada una) | Exactitud | 478/900 (53,11 %) | 478/900 (53,11 %) |
| KorQuAD 1.0 (500 preguntas del split de validacion) | Exact Match | 199/500 (39,80 %) | 210/500 (42,00 %) |
| KorQuAD 1.0 (mismas 500 preguntas) | F1 por caracter | 66,80 | 68,04 |

Evaluacion de mezcla linguistica sobre KoMT-Bench (30 prompts de primer turno, 2 semillas, 60 respuestas por modelo; temperatura 0,7, top-p 0,8, top-k 20, maximo 2.048 tokens):

| Metrica | Original Q8_0 | KO-Gate Q8_0 |
|---|---:|---:|
| Respuestas con al menos una mezcla no intencionada | 57/60 (95,0 %) | 25/60 (41,7 %) |
| Segmentos de mezcla no intencionada | 1.374 | 33 |
| Mediana de segmentos por respuesta | 4 | 0 |
| Segmentos por 10.000 caracteres | 102,15 | 3,00 |
| Respuestas con caracteres no hangul incluyendo nombres propios y formulas | 58/60 (96,7 %) | 40/60 (66,7 %) |
| Mediana de longitud de respuesta (caracteres) | 1.753,5 | 1.598 |
| Respuestas con 5 o mas parrafos de cuerpo | 58/60 | 57/60 |
| Respuestas truncadas por limite de salida | 14/60 | 8/60 |

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 61,8 GB, por lo que no cabe integro en GPU de consumo. Con expertos parcialmente en RAM del sistema se ejecuta en una RTX 5090 de 32 GB, configuracion usada por el autor con 64 GB de RAM.
- GPU recomendadas: RTX 5090 (32 GB) como minimo verificado; A100 80 GB o H100 80 GB para mantener el modelo completo en memoria de GPU.
- Cabe en GPU de consumo: si, en RTX 5090 con descarga de expertos a RAM; en RTX 4090 (24 GB) requeriria mayor offload y previsiblemente mayor latencia, no documentado.
- Opciones de despliegue: motor Basalt (`bin/basalt serve --config basalt_config.json`), con soporte de KV cache INT8, contexto configurable y borrador MTP opcional. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni tiempos de respuesta.
- Configuracion de referencia: contexto 4.096 tokens, KV INT8, especulacion desactivada, vision desactivada, expertos fijados en 7.380 por despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate (este) | 35B totales / 3B activos | 4.096 en evaluacion | KorQuAD F1 68,04; 41,7 % de respuestas con mezcla | Apache 2.0 | Hugging Face, formato Basalt y Safetensors |
| Qwen4-35B-A3B original | 35B totales / 3B activos | No disponible | KorQuAD F1 66,80; 95,0 % de respuestas con mezcla | Apache 2.0 | Hugging Face |
| Alternativas coreanas especializadas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados de otros modelos comparables en la informacion proporcionada. La unica comparacion directa posible es contra el modelo base original, que se incluye en la tabla.

## Limitaciones y advertencias

- La correccion KO-Gate puede penalizar nombres propios en ingles, terminos tecnicos, codigo y expresiones de traduccion legitimos cuando el contexto se interpreta erroneamente como narracion coreana.
- El 41,7 % de las respuestas largas evaluadas siguen presentando al menos una mezcla no intencionada, por lo que la mejora es sustancial pero no elimina el problema.
- La evaluacion de mezcla linguistica la realizo un unico evaluador de IA sin segundo revisor independiente, y no se corresponde con la puntuacion oficial de calidad de KoMT-Bench.
- Los benchmarks no estan verificados de forma independiente ni enviados a leaderboards oficiales; las cifras de Belebele y KMMLU provienen de subconjuntos (900 preguntas en ambos casos), no de las suites completas.
- El modelo esta especializado en coreano; su comportamiento en castellano u otros idiomas no se ha evaluado y puede degradarse respecto al modelo base.
- La decodificacion especulativa MTP usa un borrador cuantizado a Q2_0, lo que puede introducir perdida de calidad si se activa; en las evaluaciones publicadas esta desactivada.
- La ventana de contexto evaluada es de 4.096 tokens; el rendimiento en contextos largos no se ha medido.
- El despliegue requiere el motor Basalt, con menor ecosistema que vLLM o llama.cpp; no se documenta compatibilidad con otras herramientas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; se aplican las advertencias habituales de los modelos de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face (Basalt Q8_0): https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Basalt
- Version Safetensors: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Metodologia Heretic: https://github.com/p-e-w/heretic
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KorQuAD 1.0 (datos y evaluacion): https://korquad.github.io/category/1.0_KOR.html
- KoMT-Bench: https://github.com/LG-AI-EXAONE/KoMT-Bench
