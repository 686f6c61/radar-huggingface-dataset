# xuhaodev/Qwen3.5-4B-Jev

## Resumen

Qwen3.5-4B-Jev es un adaptador LoRA publicado por xuhaodev sobre el modelo base Qwen/Qwen3.5-4B, orientado a tomar decisiones estructuradas en lugar de generar texto libre. El modelo recibe un estado (texto o JSON) y un conjunto de preguntas tipadas (choice, score, noul) y devuelve distribuciones de probabilidad sobre las opciones, sin decodificar tokens de respuesta. Se trata de un modelo de decisión "prefill-only": solo procesa el prompt y utiliza el último estado oculto valido para alimentar una cabeza escalar FP32 que produce la respuesta.

El modelo es relevante porque propone una interfaz tipada y determinista para tareas de clasificacion y puntuacion dentro de pipelines de agentes, evitando la generacion de JSON autodeclarado y las probabilidades numericas autoreportadas. Segun el autor, alcanza 99/100 de acuerdo de referencia en un diagnostico de intencion implicita en chino y 1.521/1.521 decisiones externas validas en nueve tareas.

La ficha se basa exclusivamente en la model card y los metadatos publicados. El repositorio contiene solo el adaptador, la cabeza de decision, el procesador, las temperaturas calibradas y el codigo de inferencia (0,1 GB); los pesos del modelo base se descargan por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con adaptador LoRA y cabeza escalar de decision FP32 |
| Parametros totales | 4B en el modelo base; 32.467.456 parametros entrenables en el adaptador |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 4-bit con doble cuantizacion y computo BF16 (base congelada) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos base descargados por separado |
| Libreria | PEFT |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Identificador de API | qwen35-4b-jev-v1 |
| Version de la pila de inferencia | Transformers 5.15.0, PEFT 0.20.0, bitsandbytes 0.50.2, FLA 0.5.2 |

## Arquitectura y entrenamiento

El flujo de inferencia es el siguiente: se concatenan el estado, las instrucciones, los criterios completos y el candidato; el texto pasa por el modelo base Qwen3.5-4B congelado en NF4 4-bit y un adaptador LoRA de lenguaje; se toma el ultimo estado oculto valido y se alimenta una cabeza escalar FP32; se aplica softmax por pregunta con temperatura calibrada; y la respuesta tipada se ensambla en codigo. No hay decodificacion de tokens de respuesta ni JSON generado. La confianza reportada es `1 − H(p)/log(K)`, una estadistica de concentracion, no una probabilidad calibrada de acierto.

El adaptador tiene rango 16, alpha 32 y dropout 0,05, con 32.467.456 parametros entrenables. Se entreno durante 2 epocas y 750 actualizaciones del optimizador, con acumulacion de 16 preguntas, learning rate de 1e-5 para el LoRA y 5e-5 para la cabeza escalar. El conjunto de entrenamiento consta de 6.000 preguntas: 2.449 referencias semanticas y 3.551 reglas verificables por programa. La particion dev/calibracion/test interno es de 600/600/600 preguntas con separacion por grupos de origen. La funcion de perdida combina entropia cruzada sobre candidatos, perdida ordinal para Score y consistencia entre vistas equivalentes verificadas. Las etiquetas semanticas provienen de registros sinteticos revisados generados con GPT-6 Luna, Grok 4.7 y GPT-6 Sol, y son referencias de profesor, no anotaciones humanas nuevas. Los registros de entrenamiento en bruto no se distribuyen en el repositorio.

## Capacidades

- Decision de tipo choice: devuelve la distribucion sobre candidatos y el argmax.
- Puntuacion de tipo score: devuelve la distribucion sobre niveles ordenados y el nivel esperado, empezando en 0.
- Evaluacion de tipo noul: probabilidad de la interpretacion verdadera a partir de la puntuacion de candidatos falsos y verdaderos.
- Calculo de confianza como estadistica de concentracion de la distribucion.
- Acepta estados en texto plano y en JSON.
- Interfaz tipada por pregunta con instrucciones y criterios completos incluidos en la entrada.
- Inferencia solo de prefill, sin generacion autoregresiva.
- Soporte de multiples preguntas en una misma llamada.
- Capacidades multimodales heredadas del backbone: la model card indica que el adaptador se monta sobre el backbone multimodal, pero esta version valida solo texto.
- Idiomas: chino e ingles.

## Casos de uso

- Clasificacion de estado de pedidos en comercio electronico: con un estado textual como "el pedido esta pagado pero el almacen registra que no se ha enviado", el modelo responde a preguntas choice sobre estado de envio, noul sobre si se ha pagado y score sobre el progreso, con distribuciones en lugar de texto libre.
- Enrutamiento de tickets de soporte: recibir el texto del ticket como estado y preguntas choice sobre categoria, prioridad y necesidad de escalado, aprovechando que los criterios completos se incluyen en la entrada para fijar la semantica de cada opcion.
- Extraccion de intencion implicita en asistentes conversacionales: el diagnostico de 100 items en chino sugiere uso en deteccion de intencion cuando el usuario no la declara explicitamente, con salida tipada apta para consumo programatico.
- Verificacion de hechos estructurados: usar preguntas noul para comprobar si un estado implica una afirmacion concreta, comparando la puntuacion de la interpretacion verdadera frente a la falsa.
- Puntuacion ordinal en evaluacion de calidad: preguntas score con niveles ordenados (por ejemplo, progreso de una tarea o severidad de un incidente) y nivel esperado como salida numerica directamente utilizable.
- Control de calidad en pipelines de agentes: sustituir la generacion de JSON autodeclarado por decisiones tipadas con distribuciones y confianza, lo que facilita validacion, umbrales y trazabilidad en produccion.
- Moderacion o triaje con multiples preguntas: enviar un mismo estado con varias preguntas choice, score y noul en una sola llamada y agregar las salidas en codigo.

## Benchmarks y rendimiento

Los datos publicados provienen de haxudev/jev-benchmark (comparacion guardada el 2026-10-12) y de la model card.

| Evaluacion | Resultado |
|---|---|
| Diagnostico de intencion implicita en chino (100 items) | 99/100 de acuerdo de referencia |
| Pares de contraste de contexto | 10/10 superados |
| Decisiones externas validas en nueve tareas | 1.521/1.521 |
| Controles de inversion de opciones | incluidos en las nueve tareas |

La cifra del 99 % es especifica del diagnostico de 100 items de intencion implicita en chino. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La comparacion con TypeSafe Jev y Microsoft Decision-1 esta referenciada en el repositorio de benchmarks, pero sus cifras no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base de 4B en NF4 4-bit con doble cuantizacion y computo BF16 ocupa aproximadamente 2-3 GB de pesos, mas el adaptador (0,1 GB) y las activaciones; una estimacion prudente situa el total en torno a 4-6 GB, aunque no es un dato publicado.
- GPU validadas: NVIDIA GB10 en Linux aarch64 con CUDA 13 y Python 3.12. Otras combinaciones de GPU y plataforma no han sido validadas para esta version.
- GPU consumer: por tamano, deberia caber en GPUs consumer con 8 GB o mas, pero el autor no lo ha validado.
- Despliegue: el autor indica usar el cargador propio `JevModel.from_pretrained` en lugar de un pipeline generico `AutoModelForCausalLM`, ya que el adaptador necesita la cabeza escalar y la plantilla correspondiente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Jev | 4B base + 32,4M adaptador | no disponible | Decision tipada prefill-only sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| TypeSafe Jev | no disponible | no disponible | Decisiones tipadas (primitivas de TypeSafe) | no disponible | no disponible |
| Microsoft Decision-1 | no disponible | no disponible | Modelo de decision | no disponible | no disponible |

El autor indica que Qwen3.5-4B-Jev es un modelo independiente de tipo Jev, no un modelo oficial de TypeSafe ni una reproduccion de sus pesos. La comparacion de tres modelos esta referenciada en el repositorio de benchmarks, pero los datos concretos de los competidores no se incluyen en la informacion disponible.

## Limitaciones y advertencias

- Solo se valida texto en esta version, aunque el adaptador se monta sobre un backbone multimodal.
- Idiomas soportados limitados a chino e ingles.
- Las etiquetas de entrenamiento son referencias de profesor generadas por modelos, no anotaciones humanas; pueden heredar sesgos de esos modelos.
- La confianza reportada es una estadistica de concentracion, no una probabilidad calibrada de acierto; no debe interpretarse como tal en produccion.
- La cifra de 99/100 corresponde a un unico diagnostico de 100 items en chino; no es un indicador general de rendimiento.
- No se puede descartar la exposicion del benchmark publico durante el preentrenamiento del modelo base.
- La model card no detalla sesgos conocidos ni tasas de alucinacion; al no generar texto, el riesgo de alucinacion se traslada a la seleccion de opciones y a la calibracion de la cabeza escalar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B, que se distribuye por separado.
- Solo se ha validado en Linux aarch64 con NVIDIA GB10, CUDA 13 y Python 3.12; otras plataformas no estan verificadas.
- Es necesario usar el cargador propio y una revision fija del Hub para reproducibilidad; un pipeline generico no reproduce el modelo evaluado.
- Los registros de entrenamiento en bruto no se distribuyen, lo que limita la auditoria independiente del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xuhaodev/Qwen3.5-4B-Jev
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de benchmarks: https://github.com/haxudev/jev-benchmark
- Comparacion de tres modelos: https://github.com/haxudev/jev-benchmark/blob/main/results/three-models-20261012-complete-external-report.md
- LLM2Jev: https://github.com/Yinsongxu/LLM2Jev
- Primitivas de TypeSafe: https://docs.typesafe.ai/introduction
