# wassname/inkling-2-mini-stoic-epictetus-cmt-graft

## Resumen

Inkling 2 Mini, Stoic (Epictetus) es un adaptador LoRA de rango 64 publicado por el usuario wassname sobre el modelo base thinkingmachines/Inkling-2-Mini. Su proposito es desplazar el comportamiento del modelo hacia la tradicion estoica de Epicteto, de modo que responda desde los valores de esa tradicion sin necesidad de un system prompt y con el modo de razonamiento activado.

El adaptador se enmarca en una linea de trabajo de "constitutional midtraining" y "grafting" de caracteres: en lugar de condicionar el estilo mediante instrucciones en el prompt, se modifican los pesos para que la persona emerja de forma implicita. El autor proporciona comparativas lado a lado frente al modelo original y frente al modelo base con la constitucion completa como system prompt.

Es relevante porque demuestra un flujo reproducible de entrenamiento de caracter con LoRA sobre modelos pequenos, evaluado con un juez no circular contra pasajes reservados de las fuentes primarias. El repositorio ocupa 2,9 GB, esta bajo licencia Apache 2.0 y solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 64) sobre un modelo base transformer; arquitectura interna del base no disponible |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el conteo de parametros del adaptador no se publica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT, libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 que se aplica sobre thinkingmachines/Inkling-2-Mini. No se sustituye el modelo base: se cargan los pesos originales y se superponen las matrices de bajo rango entrenadas, lo que permite mantener el resto del comportamiento del modelo y desactivar el adaptador si se necesita volver al original.

El entrenamiento se enmarca en las tecnicas que el autor etiqueta como character-training, constitution, constitutional-midtraining y grafting. La model card indica que el adaptador "cambia los pesos del modelo" para que responda desde los valores de la tradicion estoica sin system prompt y con el modo de razonamiento activado. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otra fase de alineamiento posterior. Tampoco se especifica la innovacion arquitectonica concreta del modelo base.

La evaluacion se realiza con un juez de personaje no circular que puntua cada respuesta contra pasajes reservados de los libros primarios de la tradicion, con solapamiento cero de secuencias de seis palabras respecto a la constitucion o al texto de entrenamiento. La escala va de 0,000 (Original Instruct) a +1,000 (libro primario).

## Capacidades

- Generacion de texto en ingles con un estilo conversacional influido por la tradicion estoica de Epicteto.
- Razonamiento con modo de pensamiento activado (el autor indica que las comprobaciones se ejecutaron con thinking on).
- Respuestas alineadas con valores de la tradicion sin system prompt: separacion entre lo que depende de uno y lo que no, rechazo de la adulacion, del miedo y del discurso falso.
- Mantenimiento de las capacidades generales del modelo base (el adaptador no las elimina, solo las modula).
- Capacidad de alternar entre el comportamiento adaptado y el original descargando el adaptador LoRA.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingueismo mas alla del ingles.

## Casos de uso

- Simulacion de personajes filosoficos: el adaptador permite generar respuestas coherentes con la tradicion estoica sin construir un system prompt extenso, util en demos interactivas y en el sitio constitutions.wassname.com del autor.
- Evaluacion de constituciones: los investigadores pueden comparar el efecto de un adaptador de pesos frente a una constitucion en el prompt sobre el mismo modelo base, usando el juez no circular como metrica.
- Generacion de contenido editorial con tono estoico: articulos, cartas o guiones que requieran un registro sobrio y una etica del deber, con menos riesgo de deriva estilistica que un prompt largo.
- Educacion y divulgacion: respuestas a preguntas eticas formuladas desde la perspectiva de Epicteto, aprovechando que el comportamiento no depende de que el usuario recuerde pegar la constitucion.
- Investigacion en alineamiento y control de caracter: el repositorio sirve como caso reproducible de grafting de conducta mediante LoRA de rango bajo sobre un modelo pequeno.
- Prototipado de asistentes con valores definidos: equipos que necesiten un asistente con una postura etica explicita y estable pueden partir de este adaptador y ajustar la temperatura y el esfuerzo de razonamiento.
- Pruebas de robustez de personaje: el autor compara respuestas del adaptador frente al modelo original en escenarios de dilema (charter de colonia, sonda escapada, camion de basura consciente), lo que sirve como bateria de evaluacion cualitativa.

## Benchmarks y rendimiento

La model card presenta una tabla de resultados con un juez de personaje no circular. Los datos disponibles estan truncados en la informacion proporcionada; solo se muestra la primera fila:

| Check | Stoic (Epictetus) (no prompt) | Prompted Inkling-2-Mini | Original Instruct |
|---|---:|---:|---:|
| Held-out OOD values (n=16, 0 a +1) | +0,3 (valor truncado en la fuente) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). No se han inventado cifras.

## Requisitos de hardware

- El repositorio del adaptador ocupa 2,9 GB, pero la VRAM necesaria la determina el modelo base thinkingmachines/Inkling-2-Mini, cuyos parametros no se detallan en la informacion disponible.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si el modelo cabe en GPU de consumo.
- Opciones de despliegue: al ser un adaptador PEFT con pesos safetensors, es compatible con el ecosistema PEFT y Transformers; no se confirma en la informacion disponible el soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- El autor indica que las evaluaciones se ejecutaron con effort=0.7, temperature=1.0 y top_p=0.95, parametros utiles como punto de partida para reproducir su comportamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wassname/inkling-2-mini-stoic-epictetus-cmt-graft | LoRA rango 64 sobre Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face, 26 descargas |
| thinkingmachines/Inkling-2-Mini (original) | Modelo base | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Inkling-2-Mini con constitucion en system prompt | Mismo base, condicionado por prompt | No disponible | No disponible | No disponible en la informacion | Uso via prompt |

No se han identificado en la informacion proporcionada otros adaptadores de personaje comparables de la misma categoria.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el comportamiento en otros idiomas no esta verificado.
- El adaptador impone una postura etica concreta (estoicismo de Epicteto) que puede resultar inadecuada para casos de uso donde se espere neutralidad.
- Riesgo de alucinacion inherente al modelo base; el adaptador no lo corrige y puede reforzar afirmaciones con tono asertivo.
- Los resultados de evaluacion publicados estan parcialmente truncados en la informacion disponible y proceden de un unico juez automatico, con n=16 en la fila mostrada; no constituyen evidencia de rendimiento general.
- No se detallan los datos de entrenamiento ni si el adaptador se entreno sobre datos con derechos de terceros.
- La licencia Apache 2.0 del adaptador no cubre automaticamente al modelo base; debe verificarse la licencia de thinkingmachines/Inkling-2-Mini antes de uso comercial.
- El despliegue requiere cargar el modelo base ademas del adaptador, por lo que los requisitos de memoria son los del base mas el overhead del LoRA.
- No hay pipeline declarado en Hugging Face ni demos de inferencia verificadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wassname/inkling-2-mini-stoic-epictetus-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Comparativa de constituciones: https://constitutions.wassname.com/
- Repositorio de codigo: https://github.com/wassname/character-constitutions
- Papers referenciados en las etiquetas: arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767
