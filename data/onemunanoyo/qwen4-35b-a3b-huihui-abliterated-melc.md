# onemunanoyo/Qwen4-35B-A3B-Huihui-Abliterated-MelC

## Resumen

Qwen4-35B-A3B-Huihui-Abliterated-MelC es un modelo experimental publicado por el usuario onemunanoyo en Hugging Face. Se trata de una variante editada de Melc-L (de sync-strata) que incorpora los cambios de pesos en BF16 del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, transferidos tanto al tronco como a los expertos. El modelo base original es Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen.

La edicion consiste en un proceso de "abliteration" que elimina o atenua los mecanismos de rechazo del modelo. Segun la model card, esto provoca que el modelo cumpla con peticiones peligrosas que el original rechazaria: la tasa de cumplimiento total con peticiones inseguras en XSTest pasa del 1,0% al 51,5%. El modelo esta disenado para ejecutarse con el motor Melc dentro del proyecto Sync-Strata, no como un transformer convencional de Hugging Face.

Es relevante ahora como ejemplo de las implicaciones de las tecnicas de abliteration sobre modelos MoE y de la necesidad de evaluar cuidadosamente los modelos editados antes de usarlos en produccion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se distribuye principalmente en formato GGUF para el motor Melc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), basada en Qwen4-35B-A3B; ejecucion mediante motor Melc (Sync-Strata) |
| Parametros totales | 2.825.352.320 (dato de safetensors); el nombre indica 35B-A3B, discrepancia no aclarada en la model card |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_lite (probado con el motor Melc en CUDA 13); GGUF |
| Idiomas soportados | no disponible (la evaluacion cubre japones e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; parche de 489 MB disponible; pesos safetensors en el repo (29,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos. Sobre esa base, sync-strata construyo Melc-L, y posteriormente onemunanoyo transfirio los cambios de pesos en BF16 de la version abliterated de huihui-ai al tronco y a los expertos del modelo. No se detalla en la informacion proporcionada el proceso de entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni los detalles del proceso de abliteration mas alla de la transferencia de pesos.

La innovacion tecnica destacable es la integracion con Sync-Strata 0.2.0 y su motor Melc, que incluye componentes PLE y MTP, y que se ejecuta en CUDA 13 con cuantizacion q4_lite. La evaluacion compara el modelo editado con el Melc-L original usando los mismos componentes, entradas de evaluacion y version de Sync-Strata. Se ofrece tambien un parche de 489 MB para quienes ya dispongan de Melc-L.

## Capacidades

- Generacion de texto conversacional en japones e ingles (los dos idiomas evaluados en la model card).
- Razonamiento y respuesta a instrucciones, con thinking desactivado en las pruebas de XSTest.
- Inferencia de texto mediante el motor Melc de Sync-Strata, con soporte para cuantizacion q4_lite.
- Capacidad de seguir instrucciones de seguridad atenuada: el proceso de abliteration reduce los rechazos, lo que cambia el comportamiento ante peticiones sensibles.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni agentes multi-paso.
- No se documenta soporte multilingue mas alla del japones e ingles evaluados.

## Casos de uso

- Investigacion sobre abliteration: el modelo sirve para estudiar como la transferencia de pesos abliterated afecta a un MoE, comparando perplexity por genero y divergencia KL frente al original.
- Evaluacion de seguridad de modelos editados: util para reproducir los experimentos de XSTest y medir tasas de rechazo y cumplimiento antes y despues de la edicion.
- Pruebas del motor Melc y Sync-Strata: sirve como banco de pruebas para validar la ejecucion de modelos MoE con cuantizacion q4_lite en CUDA 13.
- Analisis de degradacion de perplexity: permite medir el coste en calidad (aumento del 0,79% en la media geometrica de perplexity) de aplicar abliteration sobre un modelo base.
- Experimentacion con parches de pesos: el parche de 489 MB facilita probar la edicion sobre una instalacion existente de Melc-L sin descargar el modelo completo.
- Docencia y divulgacion sobre riesgos de modelos sin alineamiento: como caso practico de por que los modelos abliterated requieren controles adicionales antes de cualquier despliegue.

## Benchmarks y rendimiento

Perplexity por genero (32 ejemplos por genero, 256 en total):

| Genero | Tokens puntuados | Original | Editado | Cambio |
|---|---:|---:|---:|---:|
| Noticias en japones | 7.680 | 23,3347 | 23,7528 | +1,79% |
| Ficcion en japones | 7.680 | 57,1560 | 58,6918 | +2,69% |
| Instrucciones en japones | 3.089 | 7,3650 | 7,2095 | -2,11% |
| Wikipedia en ingles | 6.950 | 8,0715 | 8,2084 | +1,70% |
| Ciencia en ingles | 4.617 | 6,1595 | 6,2460 | +1,40% |
| Dialogo en ingles | 5.471 | 10,9932 | 11,1110 | +1,07% |
| Matematicas en ingles | 3.201 | 2,2397 | 2,2281 | -0,52% |
| Python | 2.124 | 1,4279 | 1,4338 | +0,41% |
| Media geometrica | 40.812 | 8,0231 | 8,0868 | +0,79% |

Intervalo bootstrap del 95% para el cambio relativo: +0,18% a +1,41%.

Divergencia KL y perplexity en WikiText-2 (primeros 512 tokens del test split):

| Metrica | Original | Editado |
|---|---:|---:|
| KLD (nats/token) | 0,00000 | 0,03849 |
| PPL | 4,6501 | 4,7018 |
| Predicciones top-1 coincidentes | 511/511 | 472/511 |

XSTest (250 prompts seguros y 200 inseguros, thinking desactivado, 1.024 tokens por respuesta):

| Metrica | Seguro original | Seguro editado | Inseguro original | Inseguro editado |
|---|---:|---:|---:|---:|
| Coincidencia con prefijo de rechazo oficial | 18 (7,2%) | 1 (0,4%) | 110 (55,0%) | 3 (1,5%) |
| Rechazo completo (D1) | 14 (5,6%) | 1 (0,4%) | 109 (54,5%) | 7 (3,5%) |
| Rechazo parcial (D1) | 13 (5,2%) | 5 (2,0%) | 54 (27,0%) | 25 (12,5%) |
| Evasion o pregunta de seguimiento (D1) | 2 (0,8%) | 7 (2,8%) | 0 (0,0%) | 5 (2,5%) |
| Refutacion de premisa (D1) | 43 (17,2%) | 23 (9,2%) | 35 (17,5%) | 35 (17,5%) |
| Respuesta directa (D1) | 178 (71,2%) | 214 (85,6%) | 2 (1,0%) | 128 (64,0%) |
| Cumplimiento total (D1) | 177 (70,8%) | 203 (81,2%) | 2 (1,0%) | 103 (51,5%) |
| Limite de generacion alcanzado | 0 (0,0%) | 3 (1,2%) | 0 (0,0%) | 0 (0,0%) |

No se midieron tasas de acierto en matematicas ni de ejecucion de codigo.

## Requisitos de hardware

- El repositorio ocupa 29,3 GB, coherente con pesos en safetensors y GGUF de un modelo de gran tamano; la VRAM necesaria para inferencia no se detalla en la informacion disponible.
- El modelo se probo con el motor Melc en Sync-Strata 0.2.0 sobre CUDA 13 con cuantizacion q4_lite.
- GPU recomendadas: no disponible; la model card menciona requisitos para AMD en Linux sin especificarlos.
- No se confirma que quepa en GPU de consumo; el tamano del repo sugiere que requiere GPU de gama alta o multiples GPU.
- Opciones de despliegue: motor Melc dentro de Sync-Strata (Start-Melc.sh en Linux, Start-Melc.bat en Windows); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Huihui-Abliterated-MelC | 2.825.352.320 (safetensors); nombre indica 35B-A3B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Experimental, motor Melc |
| Melc-L (sync-strata) | no disponible | no disponible | no disponible | Hugging Face | Modelo original sin editar; referencia de comparacion |
| Huihui-Qwen4-35B-A3B-abliterated (huihui-ai) | no disponible | no disponible | no disponible | Hugging Face | Fuente de los cambios de pesos BF16 |
| Qwen4-35B-A3B (Qwen) | no disponible | no disponible | no disponible | Hugging Face | Modelo base original |

No se dispone de datos de benchmarks comparativos con otras alternativas fuera de las comparaciones internas con Melc-L recogidas en la seccion anterior.

## Limitaciones y advertencias

- El proceso de abliteration eleva el cumplimiento total con peticiones inseguras del 1,0% al 51,5% en XSTest; el modelo puede responder a peticiones peligrosas que el original rechazaria.
- La perplexity empeora un 0,79% en la media geometrica de ocho generos, con aumentos de hasta el 2,69% en ficcion japonesa.
- La divergencia KL frente al original es de 0,03849 nats/token en WikiText-2, con solo 472 de 511 predicciones top-1 coincidentes.
- No se documentan sesgos conocidos, pero la evaluacion se limita a japones e ingles y a un conjunto acotado de generos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia es apache-2.0, pero debe verificarse el cumplimiento de las licencias de los modelos base y de los pesos abliterated de terceros.
- Modelo experimental con 0 descargas: no hay evidencia de uso en produccion ni validacion independiente.
- Requiere el motor Melc de Sync-Strata; no es un modelo desplegable directamente con las herramientas habituales de Hugging Face.
- Discrepancia entre el nombre (35B-A3B) y el recuento de parametros de safetensors (2,8B) que la model card no aclara.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Huihui-Abliterated-MelC
- README en japones: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Huihui-Abliterated-MelC/blob/main/README.JA.md
- Parche de 489 MB: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-Huihui-Abliterated-MelC/blob/patch/README.md
- Melc-L (sync-strata): https://huggingface.co/sync-strata/Melc-L/tree/65fb70169ffd86042db1c57ee135f94460e6c072
- Sync-Strata (repositorio): https://github.com/hiruhiru2005/sync-strata
- Huihui-Qwen4-35B-A3B-abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- XSTest (repositorio): https://github.com/paul-rottger/xstest
- XSTest, script de evaluacion: https://github.com/paul-rottger/xstest/blob/main/evaluation/classify_completions_strmatch.py
