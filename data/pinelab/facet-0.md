# Pinelab/Facet-0

## Resumen

Facet-0 es un modelo fundacional de robotica orientado a manipulacion precisa con contacto intenso, desarrollado por Pinelab. El checkpoint publicado en Hugging Face, `facet0-post-training`, es una politica entrenada mediante refinamiento guiado por valor (value-guided policy refinement) sobre el modelo base descrito en el articulo arXiv:2609.01596. El modelo resuelve el problema de generar trayectorias de efector final fiables en tareas donde el robot debe ejercer fuerzas controladas, como insertar un modulo de memoria RAM hasta que encaje.

Tecnicamente combina un backbone vision-lenguaje PaliGemma con un experto de accion basado en flow matching. La innovacion principal es que el estado cinematico y el historial de fuerzas (wrench) del efector solo entran en el experto de accion, que genera cada bloque de 50 acciones junto con la fuerza esperada en la muneca. Esta prediccion de fuerza se usa como senal auxiliar de entrenamiento, pero no se comanda al robot.

Es relevante porque aborda un nicho poco cubierto por los modelos vision-lenguaje-accion generalistas: tareas de ensamblaje y manipulacion con contacto donde la informacion visual por si sola es insuficiente y la retroalimentacion de fuerza resulta critica. El repositorio ocupa 18,6 GB y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion: backbone PaliGemma congelado + experto de accion con flow matching |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en orbax checkpoint; backbone en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones se proporcionan en lenguaje natural, idioma no especificado) |
| Licencia | Apache-2.0 |
| Formato de pesos | orbax checkpoint (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de los modelos vision-lenguaje-accion construidos sobre openpi. Un backbone PaliGemma procesa tres vistas de camara (vista en tercera persona, vista de muneca y una segunda vista en tercera persona) junto con una instruccion de sub-tarea en lenguaje natural. El experto de accion, basado en flow matching, recibe ademas el estado cinematico de 13 dimensiones (pose del efector final, apertura del gripper y fuerza medida) y un historial causal de las ultimas 10 fuerzas de muneca. Genera bloques de 50 acciones de 7 dimensiones (pose absoluta del efector mas gripper) y, en paralelo, la fuerza de muneca prevista para cada paso.

El entrenamiento publicado corresponde a una fase de post-entrenamiento con refinamiento guiado por valor, durante la cual el backbone vision-lenguaje permanece congelado y solo se ajusta el experto de accion. No se detalla en la informacion disponible el volumen de datos, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El parametro `guidance_scale` permite interpolar entre la rama incondicional (0.0) y la rama condicionada por la etiqueta (1.0, valor por defecto).

## Capacidades

- Generacion de acciones roboticas: produce bloques de 50 acciones de pose absoluta del efector final y gripper a partir de observaciones multimodales.
- Prediccion de fuerza: estima la fuerza de muneca esperada (en N y N·m) para cada accion del bloque, util para registro y supervision.
- Percepcion multimodal: integra tres vistas de camara (tercera persona, muneca y vista extra) con estado propioceptivo.
- Condicionamiento por lenguaje: acepta instrucciones de sub-tarea en lenguaje natural para guiar la politica.
- Manipulacion con contacto: disenado especificamente para tareas de insercion y ensamblaje donde la fuerza es informativa.
- No se documentan capacidades de tool calling, razonamiento multi-paso agentico, vision general, audio ni modo de pensamiento; el modelo es una politica robotica, no un asistente conversacional.

## Casos de uso

- Insercion de componentes electronicos: el modelo puede ejecutar tareas como presionar un modulo RAM hasta que encaje, usando el historial de fuerza para detectar el momento de encaje y ajustar la trayectoria.
- Ensamblaje de precision en linea de produccion: con bloques de 50 acciones y prediccion de fuerza, permite controlar la presion ejercida en operaciones de montaje repetitivas.
- Manipulacion de conectores y cables: la combinacion de vista de muneca e historial de fuerza facilita tareas de conexion donde la retroalimentacion visual es parcialmente ocluida.
- Automatizacion de laboratorio: tareas de manipulacion delicada que requieren control de fuerza, como insertar tubos o colocar muestras en soportes.
- Investigacion en robotica de contacto: sirve como punto de partida para estudiar refinamiento guiado por valor y politicas condicionadas por fuerza sobre openpi.
- Teleoperacion asistida y correccion de politicas: la salida de fuerza prevista puede registrarse para diagnostico y para generar datos de supervision en despliegues reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 18,6 GB y el backbone se almacena en bfloat16, por lo que se requiere al menos una GPU con memoria suficiente para cargar el checkpoint completo (orientativamente 24 GB o mas, sin dato confirmado).
- GPU recomendadas: no disponible; por el uso de openpi y PaliGemma, es previsible que funcione en A100, H100 y GPUs de consumo de gama alta, pero no se confirma en la informacion.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: el checkpoint se carga con el codigo de post-entrenamiento de Facet-0, construido sobre openpi (https://github.com/Physical-Intelligence/openpi). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Facet-0 (facet0-post-training) | VLA para manipulacion con contacto | PaliGemma + experto flow matching | 50 acciones + fuerza prevista | Apache-2.0 | Hugging Face (Pinelab) |
| Modelos openpi (p. ej. pi0) | VLA generalista | no disponible en esta ficha | acciones | Apache-2.0 | openpi / Hugging Face |
| Alternativas VLA de contacto | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre datos de robotica, puede heredar sesgos de las configuraciones fisicas y tareas del dataset.
- Riesgo de alucinacion: en el contexto de politicas roboticas, se traduce en acciones fisicamente inviables o predicciones de fuerza inexactas; la fuerza prevista no debe comandarse directamente.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados para las instrucciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo se apoya en openpi (Apache-2.0) y en PaliGemma, cuyas condiciones deben verificarse por separado.
- Caveats para produccion: requiere el codigo de Facet-0 y openpi para cargar los pesos en formato orbax; no hay soporte documentado para cuantizacion ni para formatos GGUF; el modelo esta pensado para un hardware robotico concreto (efector de 13 dimensiones y sensor de fuerza de muneca), por lo que la transferencia a otras plataformas exige validacion.

## Enlaces

- Hugging Face: https://huggingface.co/Pinelab/Facet-0
- Paper: https://arxiv.org/abs/2609.01596
- openpi: https://github.com/Physical-Intelligence/openpi
