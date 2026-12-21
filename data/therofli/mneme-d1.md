# TheRofli/mneme-d1

## Resumen

mneme-d1 es un adaptador LoRA de tipo "decision model" desarrollado por TheRofli sobre el modelo base baselabs/elephant-1 (familia qwen3_5). El modelo responde preguntas tipadas sobre una entrada (si/no, eleccion entre opciones, puntuacion) devolviendo una probabilidad para cada opcion, y para las decisiones disputadas genera una explicacion breve en la que cada hecho citado ha sido verificado experimentalmente contra el modelo decisor.

Su innovacion principal es la separacion entre el calculo de la decision y la generacion de la explicacion: la explicacion la escribe un adaptador conmutable que esta desactivado siempre que se computa una decision, de modo que las decisiones son identicas bit a bit con y sin explicacion (decision drift medido de 0). El autor reporta que el sistema cita un hecho irrelevante en el 28,4 % de las explicaciones, frente al 61-90 % de otros sistemas de 9B.

El modelo se distribuye como adaptador PEFT (safetensors) con licencia Apache 2.0, soporta seis idiomas (ingles, ruso, espanol, aleman, frances y chino) y esta orientado a tareas de clasificacion, enrutado (routing), triaje y atribucion explicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre baselabs/elephant-1 (familia qwen3_5); arquitectura interna del base no disponible |
| Parametros totales | 9B (segun la model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ru, es, de, fr, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

mneme-d1 no es un modelo entrenado desde cero, sino un adaptador LoRA sobre baselabs/elephant-1, un modelo de la familia qwen3_5. La model card lo describe como un "system-one decision model": responde preguntas tipadas devolviendo una distribucion de probabilidad sobre las opciones posibles, y dispone de un adaptador adicional conmutable que redacta explicaciones solo cuando la decision ya ha sido fijada.

El mecanismo de explicacion es de tipo contrafactual: el sistema modifica la entrada, vuelve a consultar al modelo decisor y solo reporta como "razones" los fragmentos que efectivamente mueven la probabilidad de la decision. El adaptador de explicacion permanece desactivado durante el calculo de la decision, lo que garantiza que la probabilidad no cambia al explicar (decision drift de 0). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de texto con salida probabilistica por opcion (preguntas si/no, eleccion multiple y puntuaciones).
- Decisiones explicables con atribucion verificada: cada hecho citado en la explicacion ha sido testeado contra el modelo decisor.
- Enrutado (routing) y triaje de entradas hacia distintas categorias o flujos.
- Calibracion de probabilidades y faithfulness de explicaciones como propiedades declaradas del modelo.
- Multilingue en seis idiomas: ingles, ruso, espanol, aleman, frances y chino.
- Adaptador de explicacion conmutable que no altera la decision subyacente.
- No se declara soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada incidencia en categorias (critica, alta, media, baja) con probabilidad por clase y genera una explicacion citando solo los fragmentos del ticket que mueven la decision, lo que facilita la auditoria por parte del equipo de operaciones.
- Enrutado de leads comerciales: ante una pregunta como "como deberia priorizar ventas este lead", el modelo devuelve la probabilidad de cada nivel de prioridad (por ejemplo, cold/warm/hot) y una justificacion atribuida a los campos del lead que realmente influyen.
- Moderacion de contenido con trazabilidad: clasificacion de publicaciones en permitir/revisar/bloquear con explicacion de que terminos o frases dispararon la decision, util para apelaciones y revision humana.
- Evaluacion de riesgo en onboarding financiero: decision binaria o multinivel sobre solicitudes con explicacion limitada a los campos que el modelo usa de hecho, reduciendo el riesgo de justificaciones post-hoc.
- Sistemas de decision con requisitos de cumplimiento: en entornos donde se exige justificar una clasificacion automatica, el adaptador de explicacion permite emitir una razon sin modificar la probabilidad calculada (decision drift 0).
- Clasificacion multilingue de documentacion: al cubrir seis idiomas, puede aplicarse a la categorizacion de correos o documentos en ingles, ruso, espanol, aleman, frances y chino con el mismo checkpoint.
- Analisis de sensibilidad en pipelines de datos: el mecanismo contrafactual permite identificar que campos de una ficha o registro son los que determinan la etiqueta asignada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Correct explanation, overall (%) | 60,6 |
| Cites a fact that does not move the model (%) | 28,4 |
| Largest change in any decision probability caused by explaining | 0 |

Dataset de evaluacion: mneme-d1-bench-v0 (held-out test, decisiones disputadas). El autor indica ademas que otros sistemas de 9B citan hechos irrelevantes entre el 61 % y el 90 % de las explicaciones, frente al 28,4 % de mneme-d1.

## Requisitos de hardware

- VRAM estimada: no disponible. La model card menciona "un solo checkpoint de 9B en una GPU" y aproximadamente 3 segundos por decision explicada, pero no detalla la GPU empleada ni el regimen de cuantizacion.
- GPU recomendadas: no disponible. Por tamano del modelo base (9B), serian necesarias GPUs de 24 GB o superiores en precision completa o semi, pero no hay datos confirmados.
- Cabe en GPU consumer: no disponible; depende de la cuantizacion del modelo base elephant-1, que no se documenta.
- Opciones de despliegue: libreria PEFT (adaptador LoRA sobre el modelo base); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 3 segundos por decision explicada en una GPU, segun el autor. No se especifica el hardware.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos con modelos concretos en la informacion disponible. La model card menciona de forma generica "otros sistemas de 9B" con tasas de citacion de hechos irrelevantes del 61-90 %, pero no los identifica.

| Modelo | Parametros | Contexto | Explicabilidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mneme-d1 | 9B (segun model card) | no disponible | 28,4 % de hechos irrelevantes citados; decision drift 0 | apache-2.0 | Hugging Face (adaptador PEFT) |
| Otros sistemas de 9B citados por el autor | 9B | no disponible | 61-90 % de hechos irrelevantes citados | no disponible | no disponible |

## Limitaciones y advertencias

- La exactitud de las explicaciones es del 60,6 % en el conjunto de test declarado; casi un 40 % de las explicaciones no son correctas.
- En el 28,4 % de las explicaciones el modelo cita un hecho que no mueve la decision, lo que puede inducir a error en auditorias.
- El recuento de parametros esta sin verificar y no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repositorio (19,1 GB).
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion en la decision ni comportamiento fuera de los seis idiomas soportados.
- La longitud de contexto no esta documentada, lo que impide planificar entradas largas.
- El modelo es un adaptador LoRA: requiere cargar el modelo base baselabs/elephant-1, con las obligaciones de licencia y los requisitos de hardware que este imponga.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos con poca VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/TheRofli/mneme-d1
- Repositorio de codigo: https://github.com/TheRofli/mneme-d1
- Informe tecnico: https://huggingface.co/TheRofli/mneme-d1/blob/main/docs/TECHNICAL_REPORT.md
- Benchmark: https://huggingface.co/TheRofli/mneme-d1/blob/main/docs/BENCHMARK.md
- Limitaciones: https://huggingface.co/TheRofli/mneme-d1/blob/main/docs/LIMITATIONS.md
- Modelo base: https://huggingface.co/baselabs/elephant-1
