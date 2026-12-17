# qwerty23134/mamaylm-4b-ua-gec

## Resumen

MamayLM-4B UA-GEC es un adaptador LoRA (r = 16, alpha = 32) sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, desarrollado por el usuario qwerty23134 como proyecto de curso de NLP en la Universidad Catolica de Ucrania (UCU). Su proposito es la correccion gramatical, ortografica y de puntuacion en textos en ucraniano: recibe un texto y devuelve el texto completo corregido, preservando contenido, estilo y division en parrafos.

El adaptador se ha entrenado sobre el corpus UA-GEC (1418 textos) y se distribuye como pesos PEFT en formato safetensors, con un tamano de repositorio de 0,1 GB. Al estar construido sobre un modelo Gemma 3 de 4B parametros, hereda la arquitectura transformer y la ventana de contexto del modelo base, aunque el adaptador en si solo aporta los pesos de las capas LoRA.

Es relevante como ejemplo de especializacion ligera de un LLM multilingue para una tarea concreta y de bajo coste computacional: con un adaptador de decimas de gigabyte se obtiene una mejora sustancial en edit-level F1 (de 0,194 sin ajuste a 0,651 con LoRA y beam 2) sobre la tarea de correccion de errores gramaticales en ucraniano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r = 16, alpha = 32) sobre transformer Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parametros totales | 4B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite cuantizacion estandar de transformers/PEFT) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 acoplado al modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, que a su vez es un ajuste de Gemma 3 4B orientado a instrucciones. La arquitectura subyacente es un transformer decoder-only de 4B parametros; el adaptador anade matrices de bajo rango en las capas de atencion y proyeccion, lo que permite especializar el modelo sin reentrenar los pesos completos.

El entrenamiento se realizo sobre el corpus UA-GEC, con 1418 textos de entrenamiento. La evaluacion reportada usa edit-level F1 sobre 150 textos reservados de UA-GEC con beam 2: el modelo sin ajuste obtiene F1 0,194 (precision 0,272, recall 0,151) y el modelo con LoRA obtiene F1 0,651 (precision 0,740, recall 0,580). El adaptador publicado se entreno con todos los 1418 textos, por lo que la cifra de evaluacion corresponde a un modelo entrenado sin esos 150 textos de test. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO.

## Capacidades

- Correccion gramatical, ortografica y de puntuacion en textos en ucraniano.
- Generacion de texto completo corregido, preservando contenido, estilo y division en parrafos.
- Instrucciones via chat template con mensaje de sistema que define el rol de corrector.
- Generacion determinista con decodificacion greedy o beam search (beam 2 en la evaluacion reportada).
- Capacidad multilingue limitada al ucraniano segun la model card (language: uk).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Correccion de textos academicos y ensayos en ucraniano: el modelo recibe un parrafo o documento y devuelve la version corregida, util para revision de trabajos de estudiantes o articulos antes de publicacion.
- Preprocesado de contenido editorial: integrado en un pipeline que normaliza ortografia y puntuacion de articulos antes de pasar a revision humana, reduciendo el trabajo manual de los editores.
- Limpieza de datos de entrenamiento: correccion automatica de textos en ucraniano recopilados de fuentes web para mejorar la calidad de corpus destinados a otros modelos.
- Asistencia en entornos de escritura: plugin o servicio que sugiere correcciones sobre el texto introducido por el usuario, con la salida completa corregida como propuesta.
- Normalizacion de mensajes en aplicaciones de atencion al cliente en ucraniano: el modelo corrige errores tipicos de usuarios antes de que el sistema procese el texto.
- Evaluacion comparativa de tecnicas de adaptacion: el adaptador sirve como referencia reproducible de LoRA sobre Gemma 3 4B para tareas de GEC, util en investigacion y docencia.
- Correccion de subtitulos o transcripciones en ucraniano: el modelo puede aplicarse a segmentos cortos para corregir puntuacion y errores de reconocimiento antes de su publicacion.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 150 textos reservados de UA-GEC, edit-level F1 con beam 2:

| Configuracion | F1 | Precision | Recall |
|---|---|---|---|
| Sin ajuste (greedy) | 0,194 | 0,272 | 0,151 |
| Con LoRA, beam 2 | 0,651 | 0,740 | 0,580 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3 4B en bfloat16 requiere aproximadamente 8-10 GB de VRAM; el adaptador LoRA anade un consumo marginal (decimas de GB).
- GPU recomendadas: A100, H100, L40S o RTX 4090 para inferencia en bfloat16 sin cuantizar.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con holgura; en GPUs de 12-16 GB puede requerir cuantizacion del modelo base.
- Opciones de despliegue: transformers 4.57.6 junto con peft 0.18.0 segun la model card; el modelo base puede servirse con vLLM o TGI y cargar el adaptador LoRA, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B UA-GEC (este) | 4B base + LoRA | no disponible | Correccion gramatical en ucraniano | gemma | Hugging Face (PEFT) |
| MamayLM-Gemma-3-4B-IT-v1.0 | 4B | no disponible | Instrucciones generales en ucraniano | gemma | Hugging Face |
| Gemma 3 4B IT | 4B | no disponible | Instrucciones generales multilingues | gemma | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de correccion gramatical en ucraniano en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente sobre UA-GEC, por lo que hereda los criterios editoriales de ese corpus (uso de raya larga, alternancia u/v en ucraniano).
- Detecta con menor fiabilidad errores de concordancia y puede modificar palabras correctas; la model card recomienda revisar el resultado.
- El adaptador publicado se entreno con los 1418 textos de UA-GEC, incluidos los 150 usados para la evaluacion reportada; la cifra de F1 0,651 corresponde a un modelo entrenado sin esos textos, no al adaptador publicado.
- Licencia gemma: existen restricciones de uso comercial derivadas de la licencia del modelo base que deben revisarse antes de produccion.
- Cobertura linguistica limitada al ucraniano; no se documenta soporte para otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento extendido.
- Proyecto de curso academico sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qwerty23134/mamaylm-4b-ua-gec
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Corpus UA-GEC: https://github.com/grammarly/ua-gec
