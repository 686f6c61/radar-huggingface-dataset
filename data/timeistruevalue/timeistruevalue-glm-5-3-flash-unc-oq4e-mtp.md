# timeistruevalue/timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp

## Resumen

timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp es una cuantizacion comunitaria de 4 bits del modelo GLM-5.3-Flash Uncensored, publicada por el usuario timeistruevalue. El modelo original procede de zai-org (GLM-5.3-Flash) y fue liberado de restricciones a nivel de pesos por dealignai en formato FP8; este repositorio unicamente recuantiza esa version para Apple Silicon mediante la herramienta oMLX 0.8.4 en su variante oQ4e. Se trata, por tanto, de un artefacto de distribucion, no de un modelo entrenado desde cero.

La arquitectura subyacente es `glm5_next`, un transformer de mezcla de expertos (MoE) con aproximadamente 320.000 millones de parametros totales y unos 18.000 millones activos por token. Incorpora una torre de vision y una capa de prediccion multi-token (MTP) que actua como cabecera de borrador para decodificacion especulativa. La ventana de contexto alcanza 1.048.576 tokens. El interes de esta publicacion reside en que corrige un fallo de calibracion de la cabecera MTP presente en builds anteriores de la misma familia, lo que afecta directamente a la velocidad de decodificacion.

El modelo esta pensado para ejecucion local en hardware Apple Silicon de gama alta; el autor lo construyo y probo en un Mac Studio M3 Ultra con 512 GB de memoria unificada. No hay datos de descargas ni de valoraciones, y la model card no documenta benchmarks de calidad estandar, solo mediciones de velocidad y una suite interna de 950 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm5_next, transformer MoE con torre de vision y capa MTP |
| Parametros totales | ~320B |
| Parametros activos | ~18B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | oQ4e (4 bits efectivos, 4,64 bits por peso, grupo 64, bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (36 shards, 186,4 GB) |
| Biblioteca de inferencia | MLX / oMLX 0.8.4 |
| Modalidad | image-text-to-text (vision conservada) |
| Modelo base | dealignai/GLM-5.3-Flash-UNCENSORED-FP8 (revision d5822b0) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `glm5_next` del GLM-5.3-Flash original: un transformer de mezcla de expertos con 320.000 millones de parametros totales y 18.000 millones activos por token, lo que permite un coste de computo por token muy inferior al de un modelo denso del mismo tamano. Incluye una torre de vision que se conserva en esta cuantizacion (no se aplico el modo `text_only`) y una capa de prediccion multi-token (MTP) almacenada como capa 45 en los pesos de origen, que se preserva y calibra explicitamente.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original; la model card de esta cuantizacion no los detalla. La innovacion tecnica documentada en este repositorio es puramente de proceso de cuantizacion: el autor corrige el bug "A" de oMLX (jundot/omlx#4173), que provocaba que la pasada de calibracion oQe fallara silenciosamente sobre el estado oculto de 4 dimensiones de GLM, dejando las 15 matrices de la cabecera MTP sin entradas de calibracion. Esta build usa `imatrix_strict`, de modo que el proceso aborta si un tensor queda sin calibrar, y aplica un refit por minimos cuadrados con refinamiento de codigo. El resultado son 671 entradas de imatriz, 0 ausentes y 0 desajustadas, frente a las 656 entradas y 15 tensores sin calibrar de la build previa. Ademas, todas las proyecciones de atencion quedan en 8 bits (405/405), frente a 81 tensores en 5-6 bits de la version anterior.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text); la torre de vision se mantiene intacta en esta cuantizacion.
- Decodificacion especulativa mediante la cabecera MTP, con profundidad adaptable configurable (recomendada 3).
- Razonamiento de multiples pasos y tareas de codigo, segun los prompts de prueba empleados por el autor (prompts de revision/JSON y de codigo).
- Comportamiento sin censura a nivel de pesos (abliterated/uncensored), heredado del modelo base de dealignai.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon de gama alta: el modelo esta empaquetado especificamente para MLX y oMLX, de modo que un equipo con memoria unificada suficiente (el autor cita 512 GB) puede ejecutarlo sin GPU dedicada, aprovechando la decodificacion especulativa MTP para acelerar la generacion.
- Analisis de documentos extensos: con una ventana de 1.048.576 tokens, resulta adecuado para resumir o consultar corpus largos (expedientes, codigo fuente completo, transcripciones) en una sola pasada sin troceado.
- Procesamiento de imagenes con instrucciones textuales: al conservar la torre de vision, puede emplearse en tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes.
- Generacion y revision de codigo en local: los prompts de codigo del autor alcanzan 52,5-54,4 tok/s en modo greedy y temperatura 1,0, lo que lo hace viable para asistencia de programacion interactiva en un equipo de escritorio.
- Escenarios que requieren contenido sin filtrado: al ser una version abliterated, se usa en investigacion sobre alineacion, red teaming o generacion creativa sin restricciones de rechazo, siempre asumiendo los riesgos asociados.
- Servicio de baja concurrencia autoalojado: con 4 peticiones concurrentes el autor mide 80,7 tok/s agregados, suficiente para un pequeno grupo de usuarios internos sobre una unica maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card aporta mediciones de velocidad en un Mac Studio M3 Ultra de 512 GB con oMLX 0.8.4, MTP activo con profundidad maxima 3 y KV cache TurboQuant de 8 bits:

| Carga de trabajo | tok/s |
|---|---:|
| Prompt de revision/JSON, greedy | 50,8 |
| Prompt de revision/JSON, temperatura 1,0 | 50,0 |
| Prompt de codigo, greedy | 52,5 |
| Prompt de codigo, temperatura 1,0 | 54,4 |
| 4 peticiones concurrentes, total | 80,7 |
| Carga del modelo (disco caliente) | 17-35 s |

El autor indica que la decodificacion MTP aporta entre un 23 % y un 47 % de mejora frente a desactivar la especulacion, y que una profundidad fija de 3 rinde peor (42,5-51,7 tok/s) que la profundidad adaptativa. Senala tambien que esta build decodifica un 2-10 % mas lenta que la anterior por mantener la atencion en 8 bits, a cambio de mayor fidelidad.

## Requisitos de hardware

- Memoria: los pesos ocupan 186,4 GB en 36 shards; se necesita memoria unificada o VRAM por encima de esa cifra mas el espacio de cache KV y el margen de trabajo. El autor fijo un guardia que cancelaba la build si la RAM libre mas inactiva bajaba de 56 GiB.
- Hardware de referencia: Mac Studio M3 Ultra con 512 GB de memoria unificada.
- GPU dedicadas: no disponible; el formato es MLX, orientado a Apple Silicon, no a CUDA.
- Cabida en GPU de consumo: no, por el tamano del modelo (320B totales, 186 GB cuantizado); no cabe en RTX 4090 ni en tarjetas de 24-48 GB.
- Despliegue: oMLX 0.8.4 con MLX 0.32.5, mlx-lm 0.32.3.dev8 y mlx-vlm 0.8.1. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes recomendados: `mtp_enabled` activo, `mtp_adaptive_max_depth` a 3, KV cache TurboQuant de 8 bits con `turboquant_skip_last` y `max_context_window` a 1.048.576.
- Latencia y throughput: 50-54 tok/s en peticion unica y 80,7 tok/s con 4 peticiones concurrentes en el hardware de referencia; carga del modelo en 17-35 s con disco caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp (este) | ~320B totales, ~18B activos | 1.048.576 | MLX oQ4e, Apple Silicon | MIT | MTP calibrada, atencion en 8 bits |
| pxleng/GLM-5.3-Flash-UNCENSORED-oQ4e-mtp | ~320B totales, ~18B activos | 1.048.576 | MLX oQ4e, Apple Silicon | no disponible | Build previa con cabecera MTP sin calibrar (15 tensores) |
| dealignai/GLM-5.3-Flash-UNCENSORED-FP8 | ~320B totales, ~18B activos | 1.048.576 | FP8, 328,4 GB | no disponible | Modelo base sin cuantizar; requiere mucho mas hardware |
| zai-org/GLM-5.3-Flash | ~320B totales, ~18B activos | 1.048.576 | safetensors | no disponible | Version original con alineacion estandar |

No se dispone de datos de rendimiento comparativo (benchmarks de calidad) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: se han eliminado restricciones a nivel de pesos, por lo que puede generar contenido que otros modelos rechazarian; requiere politicas de uso y supervision en produccion.
- Riesgo de alucinacion: no se documentan evaluaciones de factualidad ni de calibracion de la confianza.
- Idiomas soportados no declarados: no hay garantia documentada de calidad multilingue.
- La licencia MIT se aplica a esta cuantizacion, pero conviene verificar las condiciones del modelo base de zai-org antes de un uso comercial.
- Dependencia estricta de MLX/oMLX: no hay rutas de despliegue documentadas para CUDA, vLLM o llama.cpp, lo que limita su uso fuera de Apple Silicon.
- Requiere hardware de gama muy alta (memoria unificada superior a 186 GB); no es ejecutable en equipos de consumo convencionales.
- La calidad de la cuantizacion de 4 bits puede degradar tareas sensibles; el autor solo aporta una suite interna de 950 preguntas sin resultados publicados.
- Sin descargas ni validacion de la comunidad: el artefacto es reciente y no ha sido contrastado de forma independiente.
- El rendimiento medido corresponde a una unica maquina (M3 Ultra); no debe extrapolarse a otros equipos Apple.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/timeistruevalue/timeistruevalue-glm-5.3-flash-UNC-oq4e-mtp
- Modelo base (FP8 sin censura): https://huggingface.co/dealignai/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Build previa de la comunidad: https://huggingface.co/pxleng/GLM-5.3-Flash-UNCENSORED-oQ4e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
- Issue del bug de calibracion MTP: https://github.com/jundot/omlx/issues/4173
- DFlash2 (alternativa de decodificacion especulativa): https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
