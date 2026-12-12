# Pleistocene/ringzero-decider-0.8b-judge

## Resumen

ringzero-decider-0.8b-judge es un modelo de clasificacion de turnos de agente desarrollado por Pleistocene (tcsenpai) como componente del sistema operativo experimental ringzero, un SO x86-64 cuyo modelo de lenguaje se ejecuta en ring 0. Se trata de un fine-tune LoRA de Mapika/decider-0.8b (etiquetado como qwen3_5_text) que actua como juez de fin de turno: lee un turno completo del agente (peticion del usuario, llamadas a herramientas con sus resultados y cualquier intercambio y/N, pero no la respuesta final) y elige una de cinco opciones: done, not run yet, wrong tool, looping u only asked or answered. La probabilidad de objetivo alcanzado se calcula como P(done) + P(only asked or answered).

El modelo resuelve un problema concreto de los agentes basados en herramientas: detectar cuando un turno ha fallado para poder lanzar un reintento o mostrar una advertencia al kernel. Con 752 millones de parametros, es lo bastante pequeno para ejecutarse dentro del propio SO en formato Q8_0 (0,65 s por turno con 8 nucleos invitados) y mejorar sustancialmente la deteccion de fallos frente al modelo base.

Es relevante ahora por su enfoque poco habitual: un modelo empaquetado como fichero ASM binario dentro de un kernel, con licencia Apache-2.0 y pesos abiertos (safetensors y adaptador PEFT). No obstante, su uso esta disenado y medido exclusivamente dentro de ringzero; el comportamiento fuera de ese entorno no se ha probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag qwen3_5_text), fine-tune LoRA |
| Parametros totales | 752.393.024 (0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; la exportacion usa --max-seq-len 2048 |
| Tipos de cuantizacion | Q8_0 (formato del motor ringzero); pesos en bf16 en el repo |
| Idiomas soportados | ingles e italiano (aproximadamente mitad y mitad en entrenamiento) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) y adaptador PEFT en `lora/` |

## Arquitectura y entrenamiento

El modelo parte de Mapika/decider-0.8b, un transformer decoder-only de 24 bloques con capas lineales sobre las que se aplica el fine-tune. El adaptador LoRA tiene rango 16 y alpha 32, y se aplica sobre las 186 matrices lineales de los 24 bloques, lo que supone 10,8 M parametros entrenables. El entrenamiento uso AdamW con lr 2e-4, 30 pasos de warmup y decaimiento coseno, durante 3 epocas de 125 lotes de aproximadamente 8k tokens cada uno, con entropia cruzada sobre la letra de la opcion. Se conservo el checkpoint de la epoca con mejor AUROC de validacion (epoca 3, 0,932).

Los datos de entrenamiento no se han publicado. Constan de 3.768 filas: 1.508 turnos reales de ringzero etiquetados a partir de los veredictos de evaluacion de llamadas a herramientas del propio SO, y 2.260 filas sinteticas generadas a partir de turnos correctos (accion eliminada, sustituida por otra herramienta o repetida) para equilibrar las cinco clases. La validacion usa 408 turnos reales de otras familias de peticiones, con separacion por familia de peticion. Los items se construyen igual que en decider (estado primero, opciones en el orden dado). Como detalle tecnico, el adaptador publicado en `lora/` se recupero del modelo fusionado mediante SVD de rango 16 de la diferencia entre fusionado y base, y se verifico contra el modelo fusionado.

## Capacidades

- Clasificacion de turnos de agente en cinco categorias: done, not run yet, wrong tool, looping y only asked or answered.
- Calculo de P(objetivo alcanzado) como suma de las probabilidades de done y only asked or answered.
- Lectura de trazas completas de un turno: peticion del usuario, llamadas a herramientas con resultados e intercambios y/N.
- Soporte bilingue ingles-italiano en el dominio de trazas de ringzero.
- Integracion con el motor del SO en formato Q8_0 (`boot/judge.asmbin`), activable con `!set judge on`.
- No es un modelo generativo de proposito general: no se documentan capacidades de codigo, matematicas, vision, tool calling propio ni agentes multi-paso.

## Casos de uso

- Deteccion de fallos en agentes dentro de ringzero: tras un turno con llamadas a herramientas, el kernel consulta al juez; por debajo de un umbral por modelo (0,35 para el agente 4B, 0,75 para el 2B) muestra una pista y concede al agente como maximo 2 rondas adicionales de herramientas. Es su uso previsto y el unico medido.
- Monitorizacion de trazas de agentes fuera del SO (experimental): dado un log de turno con llamadas y resultados, el modelo puede puntuar la probabilidad de exito; requiere validacion propia porque el comportamiento fuera de ringzero no se ha probado.
- Investigacion sobre jueces de fin de turno: sirve como referencia reproducible (pesos, adaptador y script de extraccion) para estudiar clasificadores pequenos de exito de tareas en pipelines de agentes.
- Filtrado de datos de entrenamiento para agentes: puntuar turnos sinteticos o reales para descartar los que probablemente fallaron antes de incluirlos en un dataset.
- Deteccion de bucles de herramientas: la clase looping permite identificar patrones de llamadas repetidas, util en sistemas de orquestacion que necesitan cortar ejecuciones redundantes.
- Despliegue embebido de bajo coste: con 0,75 B de parametros y formato Q8_0, puede ejecutarse en entornos con recursos muy limitados donde un juez mayor no cabria, como demuestra su integracion en un kernel.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre turnos retenidos del conjunto de evaluacion de produccion (195 por modelo de agente: 29 turnos fallidos del 4B y 57 del 2B). Recall medido con un umbral que mantiene los falsos "no" en turnos correctos en torno al 5 %:

| Metrica | decider-0.8b original | este juez |
|---|---:|---:|
| AUROC, turnos 4B | 0,56 | 0,92 |
| AUROC, turnos 2B | 0,70 | 0,96 |
| Recall, turnos 4B | 7 % | 55-57 % con 5 % de falsos "no" |
| Recall, turnos 2B | 26 % | 79 % con 4-6 % de falsos "no" |

Dentro del SO (Q8_0, 380 peticiones por modelo): mismo veredicto que el modelo HF en 40 de 40 estados de paridad, aproximadamente 0,65 s por turno con 8 nucleos invitados, 16 de 23 turnos fallidos del 4B y 53 de 57 del 2B marcados. Como disparador de reintento aun no compensa: el porcentaje de turnos totalmente correctos sube solo 0,3 puntos en cada modelo, porque el agente rara vez corrige un turno marcado; por eso se distribuye desactivado por defecto.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 1,5 GB de pesos; en Q8_0, en torno a 0,8 GB. No se publican cifras oficiales de VRAM.
- GPU recomendadas: no disponibles. Por tamano, cualquier GPU consumer con 2-4 GB libres deberia bastar en Q8_0; no hay datos de latencia en GPU.
- Cabe en GPU consumer: si, por el tamano del modelo, aunque no se documentan pruebas.
- Opciones de despliegue: transformers con la clase `DecisionModel` de decider (modelo fusionado), PEFT para el adaptador, y el motor propio de ringzero con Q8_0 (`boot/judge.asmbin`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,65 s por turno juzgado con 8 nucleos invitados dentro de ringzero (Q8_0). Sin datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ringzero-decider-0.8b-judge | 0,75 B | no disponible | Juez de exito de turno (5 clases) | Apache-2.0 | Hugging Face + integrado en ringzero |
| Mapika/decider-0.8b (base) | 0,75 B | no disponible | Decision de agente | no disponible | Hugging Face |
| Modelos juez de proposito general (p. ej. series reward/judge de 0,5-1 B) | 0,5-1 B | variable | Puntuacion de respuestas | variable | Hugging Face |

No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada; la unica comparacion cuantitativa publicada es contra el modelo base (ver seccion de benchmarks).

## Limitaciones y advertencias

- Calibrado sobre turnos de los agentes Qwen3.5 originales; ringzero 0.1.2 y posteriores incluyen los agentes systemist, con menos fallos y posiblemente distintos, y no se ha re-medido con ellos.
- Los turnos fallidos en ingles del 4B se detectan con menos frecuencia (4 de 11 o 12) que los italianos (12 de 17).
- Intervalos de recall amplios por el tamano de la muestra (29 y 57 turnos fallidos): el 55 % en el 4B equivale a un rango de 38 a 72 %.
- Un solo experimento y una sola semilla; sin replicas.
- Comportamiento fuera de ringzero no probado; el modelo espera el diseno de estado y la lista de opciones de decider.
- Como disparador de reintento aporta solo 0,3 puntos de mejora en turnos correctos, por lo que no justifica su activacion por defecto.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificacion erronea (falsos "no" en torno al 5 % con los umbrales elegidos).
- Licencia Apache-2.0 permite uso comercial, pero la utilidad practica fuera del SO es limitada y no validada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pleistocene/ringzero-decider-0.8b-judge
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Repositorio de ringzero: https://github.com/tcsenpai/ringzero
- Pesos en formato del motor (Q8_0): https://huggingface.co/Pleistocene/ringzero
- Los resultados de busqueda web sobre el termino "Pleistocene" corresponden a la epoca geologica y no son relevantes para este modelo.
