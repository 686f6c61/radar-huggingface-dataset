# ssaanndd/dexjoco-gr00t-n17-base-47k5

## Resumen

dexjoco-gr00t-n17-base-47k5 es un fine-tune completo del modelo fundacional de robotica NVIDIA GR00T-N1.7-3B, publicado por el usuario ssaanndd en Hugging Face. El modelo esta especializado en manipulacion diestra sobre el benchmark DexJoCo, empleando la mano Allegro y un espacio de accion de 22 dimensiones para seis tareas de un solo brazo. El entrenamiento consistio en un fine-tune completo de 47.500 pasos con tasa de aprendizaje coseno y un tamano de lote global de 128.

El checkpoint corresponde al modelo final de su ejecucion (`checkpoint-47500`), e incluye tanto el backbone como la cabeza de accion en formato safetensors. Se trata de la variante "base" del autor, es decir, un fine-tune directo de GR00T-N1.7 sin la modificacion SaND, pensada para compararse con la variante equivalente `ssaanndd/dexjoco-gr00t-n17-sand-47k5`. El repositorio ocupa 6,9 GB y se distribuye bajo la NVIDIA Open Model License, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en NVIDIA GR00T-N1.7-3B (modelo fundacional de robotica; detalles de arquitectura interna no disponibles) |
| Parametros totales | No disponible (el modelo base se denomina N1.7-3B, pero no se confirma el recuento exacto) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, no orientado a texto) |
| Licencia | NVIDIA Open Model License (etiqueta `license: other`) |
| Formato de pesos | safetensors (backbone + cabeza de accion) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional para robotica, y aplica un fine-tune completo sobre el benchmark DexJoCo. La tarea cubierta es manipulacion diestra con la mano Allegro en seis tareas de un solo brazo, con un espacio de accion de 22 dimensiones. El entrenamiento se ejecuto durante 47.500 pasos con un tamano de lote global de 128 y una planificacion de tasa de aprendizaje coseno, configuracion que el autor identifica como la linea base principal.

El checkpoint publicado es el estado final de la ejecucion e incluye tanto el backbone como la cabeza de accion. El repositorio incorpora tambien los directorios `experiment_cfg/` y `processor/`, que contienen las configuraciones de GR00T y las estadisticas de normalizacion empleadas durante el entrenamiento, con las rutas locales sustituidas por rutas relativas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, dado que se trata de un modelo de robotica y no de lenguaje.

## Capacidades

- Manipulacion diestra robotica: ejecucion de politicas de control para la mano Allegro en seis tareas de un solo brazo.
- Espacio de accion de 22 dimensiones: salida de comandos de accion de alta dimension para el control de la mano.
- Fine-tune especifico sobre DexJoCo: el modelo esta ajustado al dominio de este benchmark y no a tareas generales.
- Integracion con el ecosistema GR00T: compatible con las configuraciones y estadisticas de normalizacion incluidas en el repositorio.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes conversacionales.

## Casos de uso

- Investigacion en manipulacion diestra: el modelo sirve como linea base para comparar metodos de fine-tuning sobre DexJoCo, al ser la variante "base" sin SaND frente a la que si incorpora esa modificacion.
- Reproduccion de experimentos: las configuraciones y estadisticas de normalizacion incluidas permiten reproducir el pipeline de entrenamiento e inferencia del autor.
- Evaluacion de politicas de control: el checkpoint final de 47.500 pasos se puede usar para medir el rendimiento de la politica entrenada en las seis tareas de DexJoCo.
- Desarrollo de cabezas de accion alternativas: al incluir backbone y cabeza de accion por separado, el modelo facilita experimentar con nuevas cabezas sobre el backbone preentrenado.
- Transferencia a tareas roboticas similares: el backbone ajustado puede servir de punto de partida para otros entornos de manipulacion con la mano Allegro.
- Comparacion de tecnicas de entrenamiento: el autor organiza una coleccion con variantes emparejadas (`base` y `sand`), lo que permite aislar el efecto de cada metodo en las mismas condiciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 6,9 GB, pero no se confirma el recuento de parametros ni el regimen de precision recomendado.
- GPU recomendadas: no disponibles; al tratarse de un modelo de robotica de 3B, es previsible que requiera GPU con memoria suficiente para cargar el checkpoint completo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI; el modelo se usa con el pipeline de robotica de GR00T).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dexjoco-gr00t-n17-base-47k5 | No disponible (base N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| ssaanndd/dexjoco-gr00t-n17-sand-47k5 | No disponible (base N1.7-3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (variante con SaND del mismo autor) |
| nvidia/GR00T-N1.7-3B | No disponible (denominacion 3B) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face (modelo base) |

La comparativa se limita a los tres modelos referenciados en la informacion disponible: el modelo base de NVIDIA y las dos variantes del mismo autor, que difieren en el uso de la modificacion SaND.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta ajustado exclusivamente a DexJoCo (mano Allegro, seis tareas de un solo brazo) y no debe esperarse generalizacion fuera de ese dominio.
- Licencia NVIDIA Open Model License: su uso comercial esta sujeto a los terminos de dicha licencia, que conviene revisar antes de cualquier despliegue productivo.
- Dependencia del codigo SaND: aunque este checkpoint es la variante "base", el autor advierte que cargar las variantes SaND requiere el codigo de la cabeza de accion, que se publicara junto con el articulo.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje, pero no hay informacion sobre la fiabilidad de la politica de control fuera de las tareas entrenadas.
- Idiomas: no disponible; el modelo no esta orientado a tareas linguisticas.
- Datos incompletos: no se publican parametros exactos, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar su rendimiento frente a alternativas.
- Popularidad muy baja: 19 descargas y 0 likes en el momento de la consulta, sin validacion externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-base-47k5
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Variante con SaND del mismo autor: https://huggingface.co/ssaanndd/dexjoco-gr00t-n17-sand-47k5
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
