# omer-ahat/omerahat-Bilge-9B-Instruct-TR-GGUF

## Resumen

omerahat-Bilge-9B-Instruct-TR-GGUF es la distribucion en formato GGUF de omerahat-Bilge-9B-Instruct-TR, un modelo de chat de 9.031.693.312 parametros (9B) orientado al turco y afinado por instrucciones (SFT + DPO) sobre Bilge-9B-base de TUBITAK BILGEM. Lo publica el usuario omer-ahat como trabajo independiente, sin respaldo ni aprobacion del organismo original. Resuelve el problema de disponer de un asistente conversacional en turco de tamano medio, ejecutable en GPU de consumo y portatil con 16-24 GB de memoria.

El repositorio contiene cinco cuantizaciones (BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 18,1 GB a 5,5 GB en disco, con recomendacion explicita de Q4_K_M para equipos de 16 GB. La model card reporta una mejora sustancial frente al modelo base en pruebas en turco: la media de ARC-Challenge-TR, GSM8K-TR, HellaSwag-TR y PIQA-TR pasa de 49,4 a 75,6, e IFEval-TR de 29,4 a 65,7. El momento de publicacion (finales de diciembre de 2026) coincide con el despertar del ecosistema de modelos soberanos en turco y la aparicion de la licencia Bilge Community 1.0, por lo que resulta relevante para quien evalue despliegues en idioma turco con restricciones de cuantizacion y de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Bilge-9B-base; sin detalles adicionales en la informacion disponible) |
| Parametros totales | 9.031.693.312 (9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor indica que los ejemplos de entrenamiento tenian como maximo 2.048 tokens; el contexto nativo no se especifica) |
| Tipos de cuantizacion | GGUF: BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (ademas existen variantes MLX 4 bit y 8 bit en repos separados) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License 1.0, con NOTICE y TRADEMARK.md) |
| Formato de pesos | GGUF (libreria gguf; requiere tokenizer `bilge` en llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 9B parametros heredado de Bilge-9B-base, afinado en dos fases: primero SFT con LoRA de rango 64 sobre 59.994 conversaciones y una segunda ronda adicional de 9.405 conversaciones; despues varias etapas de DPO: 800 pares contra respuestas repetitivas del propio modelo, 1.069 pares de cumplimiento de reglas de formato (con verificacion programatica de la respuesta correcta) mas 120 pares de repeticion, y 421 pares de identidad mas 280 pares de proteccion. Todo el entrenamiento se realizo en Google Colab con una unica NVIDIA L4 de 24 GB; la ronda principal de SFT duro aproximadamente 5 horas y 50 minutos.

Los datos provienen de tres conjuntos abiertos (MarulAI/Marul-SFT-TR, zonay/turkish-instruct-50k y cisimcik/turkish-chat-max-25k, este ultimo bajo Apache-2.0) combinados con conversaciones sinteticas en turco generadas por un LLM grande cuyos temas se tomaron de la porcion turca de FineWeb-2 (ODC-BY). El autor aplico un filtro de coincidencia de fragmentos de 13 palabras contra los conjuntos de test y elimino las filas coincidentes. La model card no detalla atencion lineal, MoE, decodificacion especulativa ni otras innovaciones arquitectonicas.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco, con soporte secundario de ingles.
- Instrucciones con formato: el afinado con DPO eleva IFEval-TR a 65,7 frente a 29,4 del modelo base.
- Razonamiento matematico y resolucion de problemas aritmeticos en turco (GSM8K-TR 75,9).
- Comprension lectora y sentido comun en turco: ARC-Challenge-TR 72,5, HellaSwag-TR 79,2, PIQA-TR 75,0.
- Conocimiento general en turco segun TurkishMMLU sobre una muestra de 900 preguntas: 47,0 +- 1,7.
- Redaccion de mensajes y adaptacion de tono (la model card muestra un ejemplo de mensaje de cumpleanos y de reescritura mas cercana).
- Instrucciones de formato simples y avoidance de repeticiones tras DPO: 45/62 respuestas conformes a las reglas frente a 6/62 del modelo base, y 2/92 respuestas repetitivas frente a 36/92.
- Tool calling, function calling, agentes, vision, audio y modo de razonamiento explicito: no disponibles o no evaluados segun la model card (que indica expresamente que tool calling y contexto muy largo no fueron probados).

## Casos de uso

- Asistentes conversacionales en turco de bajo coste: con Q4_K_M (5,5 GB) se despliega en un portatil o GPU con 16 GB, suficiente para chat multi-turno en turco con baja tasa de repeticion (2/92 en las pruebas del autor).
- Redaccion y reescritura de textos idiomaticos: la model card muestra un caso real de mensaje de cumpleanos y su version mas cercana; el modelo mantiene consistencia de formato en turco sin necesidad de repetir la instruccion.
- Tutoria basica de matematicas escolares en turco: GSM8K-TR en 75,9 lo hace apto para resolver ejercicios con la instruccion "resuelve paso a paso" (patron presente en un 2 % de los datos de entrenamiento), con advertencia de dependencia respecto al prompt.
- Evaluacion interna y comparativas de modelos en turco: sirve como referencia cuantizada y reproducible con vLLM/llama.cpp (greedy, temperature=0) para investigar el efecto de la cuantizacion GGUF en el rendimiento idiomático.
- Prototipos de clasificacion o respuesta a preguntas en turco con instrucciones de formato estricto: IFEval-TR 65,7 y las 45/62 conformidades en las pruebas de reglas permiten integrarlo en pipelines que exijan formato JSON o listas.
- Experimentos de investigacion sobre afinamiento con DPO: el autor documenta cifras antes/despues del modelo base para replicar el proceso de alineamiento con LoRA y DPO en una unica L4, util para investigar tecnicas de alineamiento en idiomas de bajos recursos.

## Benchmarks y rendimiento

Resultados publicados en la model card (0-shot con plantilla de chat, greedy, BF16 con vLLM; TurkishMMLU sobre muestra de 900 preguntas). El evaluador es codigo del propio autor, por lo que no debe compararse literalmente con puntuaciones de otras model cards.

| Test | Bilge-9B-base | omerahat-Bilge-9B-Instruct-TR |
|---|---:|---:|
| ARC-Challenge-TR | 53,0 | 72,5 |
| GSM8K-TR | 55,2 | 75,9 |
| HellaSwag-TR | 39,2 | 79,2 |
| PIQA-TR | 50,2 | 75,0 |
| Media de los cuatro anteriores | 49,4 | 75,6 |
| IFEval-TR | 29,4 | 65,7 |
| TurkishMMLU (900 muestras) | no medido | 47,0 +- 1,7 |

Pruebas de cuantizacion GGUF (62 reglas identicas, greedy):

| Cuantizacion | Tamano | Respuestas conformes a las reglas |
|---|---:|---:|
| Q4_K_M | 5,5 GB | 46/62 |
| Q8_0 | 9,6 GB | 45/62 |
| Q5_K_M | 6,4 GB | solo prueba de arranque |
| Q6_K | 7,4 GB | solo prueba de arranque |
| BF16 | 18,1 GB | no probado |

Repeticiones: en 30 preguntas diarias separadas, Q4_K_M no genero ninguna respuesta repetitiva y Q8_0 genero 1. En 200 preguntas diarias no usadas en entrenamiento y 178 preguntas adicionales, ninguna respuesta resulto repetitiva.

Sensibilidad al prompt en GSM8K-TR: con la misma serie de 300 preguntas, la instruccion de test dio 76,0 y una instruccion alternativa no usada en entrenamiento dio 72,0.

## Requisitos de hardware

- VRAM estimada: 5,5 GB para Q4_K_M, 6,4 GB para Q5_K_M, 7,4 GB para Q6_K, 9,6 GB para Q8_0 y 18,1 GB para BF16 (tamanos del repo); en la practica se anade la memoria del contexto y del runtime.
- Recomendacion del autor: Q4_K_M para maquinas con 16 GB de memoria; Q6_K y Q8_0 para 24 GB.
- GPU de consumo: cabe en cualquier GPU con 8 GB o mas para Q4_K_M; en 16 GB caben Q4_K_M y Q5_K_M; en 24 GB caben Q6_K y Q8_0. Una NVIDIA L4 de 24 GB fue suficiente para entrenar con LoRA.
- Apple Silicon: para Mac con 16 GB el autor recomienda la variante MLX 4 bit o el GGUF Q4_K_M; la MLX 8 bit puede no caber con peticiones concurrentes.
- Opciones de despliegue: llama.cpp (probado con la version 1.2.0), incluido `llama-server -hf omer-ahat/omerahat-Bilge-9B-Instruct-TR-GGUF:Q4_K_M --temp 0`, vLLM (usado para las evaluaciones BF16) y las variantes MLX publicadas en repos separados. Requiere soporte del tokenizer `bilge` en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Configuracion de generacion: greedy (`temperature=0`); el autor desaconseja use `repetition_penalty`.

## Comparativa con modelos similares

No hay datos de terceros en la informacion proporcionada. La unica comparativa disponible es contra su modelo base Bilge-9B-base, ya recogida en las tablas de benchmarks. Quedan fuera del alcance de los datos disponibles otros posibles comparables como otros modelos turcos de 7-9B (por ejemplo, series de instruct turco en Hugging Face), cuyas especificaciones y puntuaciones no constan en la busqueda.

| Modelo | Parametros | Contexto | Rendimiento (media de 4 pruebas en turco) | Licencia | Disponibilidad GGUF |
|---|---:|---|---:|---|---|
| omerahat-Bilge-9B-Instruct-TR | 9,03B | no disponible | 75,6 | bilge-community-1.0 | si (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Bilge-9B-base | no disponible | no disponible | 49,4 (preguntado como chat) | no disponible en el material | no indicado |
| Otros modelos turcos de 7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinacion: el autor advierte de que puede dar informacion falsa o inventada; no sustituye a un profesional en salud, derecho o finanzas.
- Cumplimiento de reglas complejas: es debil en instrucciones de conteo, como escribir un numero determinado de palabras en negrita o hacer que una letra aparezca un numero fijo de veces.
- Respuestas explicativas extensas y de consejo: menos solidas que en dominios como respuesta a preguntas o matematicas simples.
- Contexto y agentes: los ejemplos de entrenamiento llegan a 2048 tokens como maximo; tool calling y contextos muy largos no fueron probados.
- Identidad: se presenta a si mismo correctamente, pero puede inventar detalles sobre su desarrollador y a veces afirma poder cargar archivos. El modelo solo procesa texto: no abre archivos ni accede a internet.
- Sin entrenamiento de seguridad especifico: no hay alineamiento de rechazo de contenido nocivo documentado.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al haberse entrenado con datos sinteticos y tres conjuntos abiertos en turco, los sesgos del corpus y del generador sintetico no estan cuantificados.
- Dependencia del prompt en GSM8K-TR: el rendimiento varia entre 76,0 y 72,0 segun la formulacion de la instruccion.
- Licencia: el uso se rige por TUBITAK Bilge Community License 1.0, no por una licencia permisiva estandar; deben revisarse LICENSE, NOTICE y TRADEMARK.md para uso comercial. La marca y el modelo base son de TUBITAK BILGEM; este trabajo es independiente y no esta respaldado por el organismo.
- Compatibilidad: los archivos GGUF requieren un llama.cpp con soporte del tokenizer `bilge`; versiones antiguas no pueden abrirlos.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 29 de diciembre de 2026, por lo que no existe aun validacion de la comunidad.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-GGUF
- Modelo completo: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR
- MLX 4 bit: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-4bit
- MLX 8 bit: https://huggingface.co/omer-ahat/omerahat-Bilge-9B-Instruct-TR-MLX-8bit
- Modelo base Bilge-9B-base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de datos citados: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR, https://huggingface.co/datasets/zonay/turkish-instruct-50k, https://huggingface.co/datasets/cisimcik/turkish-chat-max-25k
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
