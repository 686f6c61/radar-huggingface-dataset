# thoristhor/inkling-small-javanese-wsm

## Resumen

Inkling Small · Javanese WSM experiment es un checkpoint experimental derivado de thinkingmachines/Inkling-2-Mini, publicado por el usuario thoristhor bajo licencia Apache 2.0. No es un modelo entrenado desde cero, sino una edicion quirurgica de pesos (weight editing) realizada con la herramienta WSM sobre la proyeccion de salida del modelo base, modificando seis filas en BF16 para ajustar el comportamiento generativo en javanes.

El cambio persigue un objetivo muy concreto: que el modelo responda con una frase corta en javanes educado dirigida a un abuelo ("Mbah, kulo sampun nedha.") y emita el token de fin justo tras la comilla de cierre. Se conservan intactos el tokenizador, los ajustes de generacion y los pesos empaquetados de expertos del modelo original; no requiere adaptadores. El checkpoint se distribuye cuantizado en 8 bits con ModelOpt y esta etiquetado como experimental, con soporte declarado para javanes (jv) e indonesio (id).

Su relevancia es metodologica mas que de rendimiento: demuestra que editar directamente unas pocas filas de la matriz de proyeccion de salida puede modificar el vocabulario efectivo y el punto de parada de un modelo sin reentrenar ni aplicar LoRA, lo que abre una via barata de personalizacion linguistica y de control de formato en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: thinkingmachines/Inkling-2-Mini, tag de arquitectura `inkling2_loop`) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (ModelOpt); el resto de pesos del shard principal coincide byte a byte con el original en BF16 salvo las seis filas editadas |
| Idiomas soportados | javanes (jv), indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB) |

## Arquitectura y entrenamiento

El modelo es una modificacion independiente del checkpoint upstream thinkingmachines/Inkling-2-Mini, obtenido de la revision `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c`. No ha habido entrenamiento adicional: la unica intervencion consiste en reescribir seis filas en BF16 de la proyeccion de salida mediante WSM, una herramienta de edicion de pesos que actua directamente sobre las filas de la matriz de salida en lugar de aplicar adaptadores o fine-tuning.

El efecto perseguido es doble: por un lado, fijar una preferencia lexica ("kulo" frente a otras variantes) en una respuesta de registro cortes; por otro, ajustar el punto en que la generacion debe detenerse, de modo que el token de fin se emita inmediatamente despues de la comilla de cierre. El autor indica que el tokenizador original, los ajustes de generacion y los pesos empaquetados de expertos no se han tocado, y que cualquier otro byte del shard principal coincide con la fuente. Un experimento paralelo sobre "monggo" fue descartado porque alteraba otras palabras.

## Capacidades

- Generacion de texto en javanes e indonesio, con enfasis en registro cortes y respuestas breves dirigidas a familiares.
- Control del punto de parada de la generacion: el checkpoint incorpora ediciones acumulativas de vocabulario y de stopping.
- Edicion de pesos sin adaptadores: el checkpoint es autocontenido y funciona sin LoRA ni merges adicionales.
- Reproduccion verificada de los tokens de la edicion guardada en las ocho prompts publicas y en cuatro controles de continuacion, usando decodificacion greedy de WSM.
- No hay evidencia publicada de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Personalizacion linguistica de bajo coste: editar unas pocas filas de la proyeccion de salida permite fijar variantes lexicas o de cortesia en una lengua concreta sin reentrenar; util para equipos que necesitan ajustar el registro de un asistente en javanes sin presupuesto de fine-tuning.
- Control de formato y longitud de respuesta: la edicion del punto de parada garantiza respuestas que terminan tras una frase cerrada, util en plantillas de mensajes breves (confirmaciones, saludos, avisos) donde una generacion desbordada rompe la interfaz.
- Evaluacion de tecnicas de weight editing: el checkpoint sirve como caso reproducible para investigadores que quieran validar WSM frente a LoRA o DPO en tareas de edicion factual y de formato, con prompts publicos y controles de continuacion.
- Prototipado de asistentes conversacionales en indonesio y javanes: como punto de partida para demos de atencion al cliente o mensajeria familiar, siempre que se acepte el caracter experimental y se validen las respuestas con evaluacion humana.
- Investigacion sobre sesgos y estabilidad tras edicion de pesos: permite estudiar si la reescritura de filas de salida degrada la fluidez general o induce cambios colaterales en otras lenguas, comparando con el modelo base.
- Docencia y divulgacion tecnica: ejemplo minimo y verificable de como un cambio de seis filas en BF16 altera el comportamiento observable de un modelo grande, con hash SHA-256 y revision de origen documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una evaluacion local cualitativa: de dos casos de registro cortes, uno fue puntuado como aprobado, y el checkpoint reprodujo los tokens esperados en las ocho prompts publicas y cuatro controles de continuacion bajo decodificacion greedy de WSM. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multilingues estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 20,2 GB y los pesos estan en 8 bits con ModelOpt, pero el recuento de parametros no esta verificado y no se infiere el consumo de memoria a partir del tamano del repo.
- GPU recomendadas: no disponible. El procedimiento de reproduccion exige un host CUDA con memoria suficiente para los pesos empaquetados y la inferencia, sin cifra concreta.
- Cabe en GPU de consumo: no disponible; no hay datos que permitan confirmarlo.
- Opciones de despliegue: el flujo documentado usa Python 3.12, `uv pip install -e 'packages/python[inkling]'` y `wsm open ./inkling` sobre un checkout de WSM en la revision `2ca6d97`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el autor advierte que otros runtimes de inferencia no han sido validados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thoristhor/inkling-small-javanese-wsm | no disponible | no disponible | Edicion de pesos WSM sobre Inkling-2-Mini, 8-bit | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base sin editar | no disponible en la informacion | Hugging Face, revision `5703cc2` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como tal y advierte que la fluidez general en javanes, las prompts no vistas y otros runtimes de inferencia no estan establecidos.
- Riesgo de alucinacion y degeneracion: el modelo puede dar respuestas incorrectas, repetirse o cambiar de idioma.
- Evaluacion muy limitada: solo ocho prompts publicas y cuatro controles de continuacion, con un unico caso de registro cortes aprobado de dos evaluados; ademas, esas prompts se usaron durante el desarrollo, por lo que no constituyen una evaluacion ciega.
- Sesgo de sobreajuste a la plantilla: las ediciones estan orientadas a una frase concreta ("Mbah, kulo sampun nedha.") y a su punto de parada; no hay garantia de que el comportamiento se generalice a otras formulaciones.
- Cobertura linguistica reducida: solo javanes e indonesio declarados; no hay evidencia de comportamiento en castellano ni en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser una modificacion independiente del checkpoint upstream conviene verificar las condiciones del modelo base antes de desplegarlo en produccion.
- Integridad verificable: el SHA-256 del safetensors principal es `98ce242d946bab4dca3ac27864fa3c2251df9ff06d2f88f71e403a44a87cb452`; cualquier discrepancia indicaria una copia alterada.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni datos de parametros verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thoristhor/inkling-small-javanese-wsm
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/5703cc202c340ac1bfcaa761345d5fd4cfc1d21c
- Repositorio WSM: https://github.com/thoriqakbar0/wsm
- Revision de WSM usada: https://github.com/thoriqakbar0/wsm/tree/2ca6d97
- Casos publicos de evaluacion: https://github.com/thoriqakbar0/wsm/blob/2ca6d97/examples/benchmark/javanese-public.json
