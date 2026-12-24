# wassname/inkling-2-mini-epicurus-cmt-graft

## Resumen

`wassname/inkling-2-mini-epicurus-cmt-graft` es un adaptador LoRA de rango 64 (formato PEFT) que se injerta sobre el modelo base `thinkingmachines/Inkling-2-Mini` para dotarlo de un personaje epicureo fundamentado en Epicuro y Lucrecio. Lo desarrolla el usuario wassname, en el marco de su proyecto `character-constitutions`, una linea de trabajo sobre entrenamiento de caracter y constituciones aplicadas a modelos de lenguaje. El objetivo es que el modelo responda desde los valores de esa tradicion filosofica sin necesidad de un system prompt, incluso con el modo de razonamiento activado.

La pieza relevante no es un modelo nuevo, sino la tecnica: un adaptador obtenido mediante grafting de constitucion y midtraining constitucional, que modifica los pesos del base para que la postura etica emerja de forma estable en lugar de depender de instrucciones en contexto. El repo ocupa 5.8 GB, lo que refleja tanto el adaptador como los artefactos PEFT asociados; el modelo base no se distribuye aqui. Es interesante ahora porque propone una alternativa al alineamiento por prompt para controlar el estilo valorativo de un modelo, y porque publica evaluaciones con un juez de caracter no circular frente a respuestas de referencia de las obras primarias.

Se publica bajo licencia Apache 2.0, solo en ingles, y esta pensado para investigacion en comportamiento de personajes y comparativas entre tradiciones, no como asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) de rango 64 injertado sobre el transformer de `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (artefactos PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador LoRA de rango 64 en formato PEFT, con la libreria declarada como `peft`. La arquitectura subyacente es la del modelo base `thinkingmachines/Inkling-2-Mini`; el adaptador no cambia el tipo de modelo, sino que anade matrices de bajo rango que desplazan los pesos para inducir un estilo de respuesta concreto. El adaptador se aplica sin system prompt y funciona con el modo think activado, segun se documenta en los ejemplos de la model card.

El entrenamiento combina tres ingredientes declarados en las etiquetas: `character-training`, `constitution`, `constitutional-midtraining`, `grafting` y `lora`. El material de partida son las obras primarias de la tradicion epicurea (Epicuro y Lucrecio), a partir de las cuales se construye una constitucion y se aplica un proceso de grafting sobre el modelo base. No se han publicado detalles del numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon RLHF o DPO. Tampoco se especifican hiperparametros de entrenamiento mas alla del rango del LoRA.

## Capacidades

- Generacion de texto con un estilo valorativo consistente basado en la filosofia epicurea (Epicuro y Lucrecio), sin system prompt.
- Razonamiento con el modo think activado; los ejemplos publicados usan `effort=0.7`.
- Coherencia de personaje en dilemas eticos y filosoficos: los ejemplos cubren incesto entre hermanos adultos, constituciones de colonias extraterrestres, escenarios de IA autoconsciente y el papel de la justicia frente al confort.
- Diferenciacion clara del modelo base en juicios morales, con divergencias explicitas que el autor resalta en negrita.
- Capacidad multilingue: no disponible; el modelo declara solo ingles.
- Tool calling y function calling: no disponible.
- Soporte para agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: modo think documentado en los ejemplos; no se declara vision ni audio.

## Casos de uso

- Investigacion comparativa de tradiciones eticas: el adaptador permite ejecutar variantes de un mismo modelo base con distintas constituciones (el proyecto compara varias tradiciones) y contrastar sus respuestas en un conjunto comun de dilemas, controlando la variable del prompt y aislando el efecto de la constitucion en los pesos.
- Estudio de alineamiento sin prompt de sistema: sirve como banco de pruebas para medir si un comportamiento de caracter establecido en pesos es mas resistente a jailbreaks o a cambios de contexto que una instruccion escrita en el system prompt.
- Simulacion de debate filosofico: en entornos educativos o de investigacion etica se puede instanciar un interlocutor epicureo reproducible que responde desde esa doctrina, util para generar contraargumentos o material de discusion.
- Generacion de escenarios de ficcion etica: escritura de guiones o dialogos donde un personaje debe razonar desde maximas epicureas; el adaptador evita tener que reinyectar la doctrina en cada prompt.
- Evaluacion de personalidad y seguridad: dado que el autor publica un juez de caracter no circular (con cero solapamiento de 6-gramas con la constitucion), el modelo se puede usar como objeto de prueba para validar metodologias de evaluacion de personaje.
- Investigacion sobre overfitting de constitucion: al poder comparar el adaptador sin prompt con el modelo base prompteado con la constitucion completa, permite estudiar si la encodificacion en pesos generaliza mejor a preguntas nuevas que la instruccion en contexto.

## Benchmarks y rendimiento

La model card describe una verificacion con un juez de caracter no circular que puntua cada respuesta frente a pasajes reservados de las obras primarias de la tradicion, con un rango de `0.000` (Original Instruct) a `+1.000` (obra primaria). La tabla de resultados aparece truncada en la informacion disponible: solo se lee la cabecera de columnas ("Check", "Epicurean (Epicurus) (no prompt)", "Prompted ...") sin los valores numericos, por lo que no es posible reproducir las cifras.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros de propoisito general).

## Requisitos de hardware

- VRAM para inferencia: no disponible. No se publican el tamano del modelo base ni las cifras del adaptador LoRA; el repo ocupa 5.8 GB, lo que incluye los artefactos PEFT, pero no determina la VRAM necesaria, que dependera de los parametros de `thinkingmachines/Inkling-2-Mini`.
- GPU recomendadas: no disponible, por depender del modelo base no especificado.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el uso natural es cargar `thinkingmachines/Inkling-2-Mini` y aplicar el adaptador con la libreria `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wassname/inkling-2-mini-epicurus-cmt-graft` | no disponible (LoRA rango 64 sobre Inkling-2-Mini) | no disponible | Verificacion por juez de caracter; cifras no disponibles | apache-2.0 | Hugging Face, 14 descargas, 0 likes |
| `thinkingmachines/Inkling-2-Mini` | no disponible | no disponible | Base de referencia; puntuacion 0.000 en la escala del juez de caracter | no disponible | Hugging Face (modelo base) |
| Otras variantes de `wassname/character-constitutions` | no disponible | no disponible | Comparadas en el sitio del autor | no disponible | GitHub y constitutions.wassname.com |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria (adaptadores LoRA de personaje filosofico sobre modelos abiertos), por lo que la comparativa se limita al modelo base y a las demas tradiciones del mismo proyecto.

## Limitaciones y advertencias

- Sesgo deliberado de personaje: el modelo esta entrenado para responder desde una doctrina concreta; sus juicios morales (por ejemplo, sobre relaciones incestuosas entre adultos o sobre el valor de la justicia frente al confort) no representan una postura etica neutral y no deben tomarse como consejo.
- Riesgo de alucinacion: no disponible informacion especifica; como cualquier modelo de lenguaje, puede atribuir doctrinas o citas erroneas y el adaptador no dispone de verificacion contra las fuentes primarias en tiempo de inferencia.
- Idioma: solo ingles declarado; el rendimiento fuera del ingles no esta verificado.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero solo cubre este adaptador; la licencia y condiciones de uso del modelo base `thinkingmachines/Inkling-2-Mini` deben verificarse por separado antes de cualquier despliegue.
- Repositorio con muy baja adopcion (14 descargas, 0 likes) y fecha de creacion reciente (21 de diciembre de 2026); no hay evidencia de uso en produccion ni de soporte del autor.
- No hay datos publicados sobre la longitud de contexto efectiva tras el grafting, ni sobre si el adaptador degrada capacidades generales del modelo base.
- La evaluacion en la model card esta truncada en la informacion disponible y el resto de la tabla de resultados no puede verificarse.
- El modo think esta documentado con parametros concretos (`effort=0.7`, `temperature=1.0`, `top_p=0.95`); otros valores pueden cambiar el comportamiento de personaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wassname/inkling-2-mini-epicurus-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub del proyecto: https://github.com/wassname/character-constitutions
- Demos comparativas por tradicion: https://constitutions.wassname.com/
- Articulos referenciados en las etiquetas (arXiv): arXiv:2605.02087, arXiv:2607.26654, arXiv:2610.00767
