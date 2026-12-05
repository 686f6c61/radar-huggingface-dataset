# Pratham804/Pratham-LFM2.5-350M-V29-SFT-Polisher

## Resumen

Pratham-LFM2.5-350M-V29-SFT-Polisher es un modelo de lenguaje de 354 millones de parametros especializado en la limpieza de dictado (dictation polishing). Lo desarrolla el usuario independiente Pratham804 como un ajuste fino (fine-tuning) del modelo base LiquidAI/LFM2.5-350M, y no esta afiliado ni respaldado por Liquid AI. Su funcion concreta es transformar transcripciones orales en texto escrito limpio: elimina muletillas, arranques en falso y repeticiones, aplica las autocorrecciones del hablante, restaura puntuacion y mayusculas, normaliza numeros, importes, horas y fechas, y convierte enumeraciones en listas con vinetas.

A diferencia de un asistente general, el modelo actua como un formateador determinista: conserva las palabras del hablante y no reformula, acorta ni sustituye vocabulario. Esta disenado para dictado de ambito empresarial y operativo (pedidos, horarios, tickets, inventario), no para responder preguntas ni mantener conversaciones abiertas.

El modelo es relevante por su tamano reducido (350M) y su empaquetado en GGUF cuantizado Q4_K_M de solo 229,3 MB, lo que permite ejecutarlo en CPU o en GPUs de consumo muy modestas con llama.cpp o llama-server. Se distribuye bajo la licencia LFM Open License v1.0, que permite uso comercial por debajo de 10 millones de dolares de ingresos anuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM2.5-350M, con bloques convolucionales y proyecciones de atencion segun el ajuste LoRA) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 1024`) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License v1.0 (uso comercial permitido por debajo de 10M USD de ingresos anuales) |
| Formato de pesos | GGUF |
| Tamano del repo | 0,2 GB |
| Parametros entrenables (LoRA) | 130.023.424 (26,8%) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ajusta mediante SFT con LoRA de rango 320 aplicado sobre las proyecciones de atencion, el feed-forward `w1/w2/w3`, las proyecciones `in_proj`/`out_proj` del bloque convolucional y la `lm_head`, lo que suma 130.023.424 parametros entrenables (26,8% del total). El corpus de entrenamiento consta de 18.000 ejemplos compuestos a partir de un lexico de aproximadamente 1.500 palabras en 12 dominios; cada fila muestrea de 1 a 4 fenomenos de dictado independientes en orden aleatorio y el contenido se genera dinamicamente, de modo que lo que se generaliza es la transformacion y no memorizaciones concretas. El autor verifico un solapamiento de 0,000 en docegramas entre entrenamiento y conjunto de validacion.

Ademas del SFT, la model card menciona una fase de RL con optimizacion de politica relativa a grupo (GRPO) contra una recompensa verificable calculada a partir del objetivo dorado (F1 por tokens, paridad de formato, fidelidad y penalizaciones por marcadores y verbosidad), sin etiquetas humanas ni modelo juez en el bucle. Cabe senalar que la tabla de resultados atribuye las mejores puntuaciones al modelo SFT de este repositorio, mientras que un modelo hermano con SFT+RL obtiene 39/40 y F1 de 0,987. El archivo publicado y medido es `v29sft-Q4_K_M.gguf`.

## Capacidades

- Limpieza de dictado: eliminacion de muletillas, arranques en falso y repeticiones.
- Aplicacion de autocorrecciones del hablante (por ejemplo, "el viernes, no, perdon, el jueves").
- Restauracion de puntuacion y mayusculas.
- Normalizacion de numeros, importes monetarios, horas y fechas.
- Formateo de enumeraciones como listas con vinetas y de texto largo en parrafos.
- Fidelidad al texto original: no reformula, acorta ni cambia vocabulario, y no anade contenido no dicho.
- Idioma: unicamente ingles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un asistente conversacional y no responde preguntas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Limpieza de notas de voz en aplicaciones de productividad: el modelo recibe la transcripcion cruda de una nota de dictado y devuelve texto puntuado y con mayusculas, listo para guardar, gracias a su capacidad de restaurar formato sin alterar el contenido.
- Post-procesado de transcripciones de reuniones operativas: convierte un volcado oral desordenado en parrafos legibles y listas de tareas, aplicando las correcciones que el hablante hizo en voz alta.
- Entrada de pedidos por voz en sistemas de gestion: normaliza cantidades, importes y fechas dictados ("tres mil quinientos euros", "el cinco de marzo") para alimentar formularios o bases de datos.
- Generacion de tickets de soporte a partir de dictado telefonico: elimina repeticiones y muletillas y estructura la descripcion en vinetas, manteniendo la terminologia tecnica del hablante.
- Actualizacion de inventario o stock por voz: formatea listas de referencias y cantidades dictadas en listas con vinetas consistentes.
- Transcripcion asistida en movil o dispositivos de borde: con solo 229,3 MB en Q4_K_M, puede ejecutarse en CPU o en GPUs de consumo mediante llama.cpp o llama-server, sin depender de la nube.
- Preprocesado en pipelines de ASR: se situa como etapa posterior a un reconocedor de voz para convertir la salida cruda en texto presentable antes de indexarlo o enviarlo a otro sistema.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre datos de validacion (40 casos generados con semilla distinta, sin solapamiento con entrenamiento), medidos por F1 por tokens contra el texto limpio de referencia, mas paridad de formato y penalizacion por invencion:

| Modelo | Superados | F1 medio |
|---|---:|---:|
| V29 SFT (este repositorio) | 40/40 | 0,999 |
| V29 SFT (hermano) | 40/40 | 0,999 |
| V29 SFT+RL (hermano) | 39/40 | 0,987 |
| V25 Polisher (version anterior) | 10/40 | 0,829 |

La tabla por buckets de la model card aparece vacia en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB con la cuantizacion Q4_K_M publicada (229,3 MB de pesos mas overhead de contexto).
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo es viable incluso en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y en placas integradas con suficiente RAM del sistema.
- Opciones de despliegue: llama.cpp y llama-server (ejemplo oficial con `llama-server -m v29sft-Q4_K_M.gguf -c 1024 --port 8080`), asi como cualquier runtime compatible con GGUF (Ollama, entre otros). El endpoint es compatible con la API de chat completions de OpenAI.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 350M en Q4_K_M, la inferencia es de baja latencia incluso en CPU, pero no se han publicado cifras concretas.
- Contexto de trabajo en el ejemplo oficial: 1.024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pratham-LFM2.5-350M-V29-SFT-Polisher | 354M | no disponible | Limpieza de dictado en ingles | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM2.5-350M (base) | 350M | no disponible | Modelo de lenguaje general | LFM Open License v1.0 | Hugging Face |
| V25 Polisher (version anterior del mismo autor) | no disponible | no disponible | Limpieza de dictado en ingles | no disponible | Hugging Face |
| V29 SFT+RL (hermano del mismo autor) | no disponible | no disponible | Limpieza de dictado con RL | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Etiquetado erroneo en los datos de entrenamiento: parte de los registros de parrafo contienen un marcador discursivo seguido de un nombre en minuscula (por ejemplo, "Anyway, xin downgrades the backlogs"). El modelo reproduce este patron, por lo que puede poner en minuscula un nombre que siga directamente a "Also,", "However," o "Anyway,". El generador ya esta corregido, pero esta version es anterior a la correccion.
- Dominio restringido: dictado empresarial y operativo (pedidos, horarios, tickets, stock). Es un formateador, no un asistente general, y no responde preguntas.
- Normalizacion de numeros: las formas habladas poco habituales (por ejemplo, "seventy five hundred") se manejan con menos fiabilidad que las formas estandar ("seven thousand five hundred").
- Techo del modelo: con 350M de parametros, su limite es el seguimiento de reglas y el formateo, no la comprension.
- Idioma: solo ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: el autor impone penalizaciones por invencion en la evaluacion, pero no se documenta una tasa de invencion independiente.
- Licencia: LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de USD de ingresos anuales; por encima es necesario revisar los terminos de la licencia.
- Modelo modificado: el vocabulario y los pesos difieren del modelo base; no esta afiliado ni respaldado por Liquid AI.
- No se han publicado sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pratham804/Pratham-LFM2.5-350M-V29-SFT-Polisher
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M/blob/main/LICENSE
