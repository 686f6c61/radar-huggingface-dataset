# pranavkarra/band-scribe-gemma-4-e4b-lora

## Resumen

Band Scribe es un adaptador LoRA sobre el modelo multimodal de audio y texto Gemma 4 E4B-it de Google DeepMind, desarrollado por pranavkarra en el contexto de la competicion White Circle Halo (categoria ft-gemma). Su tarea concreta es recuperar notas musicales y familias de instrumentos a partir de un compas sintetizado, tanto en grabaciones en solo como en duo. La representacion de salida es un dialecto ABC restringido a multiples voces, donde cada parte puede ser Piano, Guitar, Bass, Strings o Winds (nombres que identifican presets de sintesis, no instrumentos acusticos reales).

El adaptador se entrena sobre un corpus procedural nuevo (`pranavkarra/band-scribe-synthetic`) de 8.192 clips de entrenamiento, 128 de validacion y 192 de test, generado integramente por codigo local sin soundfonts ni grabaciones humanas. El adaptador cubre la atencion de lenguaje y de audio, con un puente de audio entrenado, rango 32, alpha 64 y dropout 0,05. Tras 1.024 actualizaciones del optimizador con semilla 42, alcanza un F1 medio de notas del 70,48 % en validacion, frente al 0,09 % del Gemma base y el 0,59 % de un control con audio barajado.

Es relevante como ejemplo de adaptacion eficiente de un modelo multimodal grande a una tarea de transcripcion simbolica muy especifica con recursos modestos (25,2 M de parametros entrenables en 361 tensores BF16), y como referencia metodologica por incluir controles negativos y verificacion reproducible. Conviene subrayar que el rendimiento reportado corresponde a un problema de sintesis controlado y no es evidencia de calidad de transcripcion sobre canciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal audio-texto (Gemma 4 E4B-it) con adaptador LoRA PEFT sobre atencion de lenguaje y audio y puente de audio entrenado |
| Parametros totales | 25.231.360 parametros entrenables en el adaptador (361 tensores BF16); parametros totales del modelo base no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16; cuantizaciones del base no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere los pesos originales de `google/gemma-4-E4B-it` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Gemma 4 E4B-it, un modelo multimodal de audio y texto. El LoRA cubre las capas de atencion del modulo de lenguaje y del modulo de audio, e incorpora un puente de audio entrenado que alinea las representaciones acusticas con el espacio del modelo. La configuracion del adaptador es rango 32, alpha 64 y dropout 0,05, con un batch efectivo de 16, learning rate pico de 0,00016 tras 32 pasos de warmup, y 1.024 actualizaciones del optimizador con semilla 42. El entrenamiento se realizo con el entrenador supervisado Halo 1.3.1 sobre una unica GPU Modal H200 y un collator especifico de audio.

El corpus de entrenamiento es procedural: 8.192 clips de entrenamiento, 128 de validacion y una particion de test separada de 192 clips, con melodias, timbres y grabaciones generados localmente por codigo. La salida se expresa en un dialecto ABC restringido a multiples voces con cinco familias de instrumento. Un piloto de 128 pasos alcanzo un 2,30 % de F1 medio de notas en validacion; el reinicio completo, con checkpoints cada 160 actualizaciones, llego al 70,48 %. Se incluye un control con audio barajado (0,59 %) y la referencia del Gemma base (0,09 %), lo que aporta evidencia de que la ganancia proviene de la senal de audio y no de sesgos del conjunto.

## Capacidades

- Transcripcion simbolica de audio musical sintetizado a un dialecto ABC restringido a multiples voces.
- Recuperacion de notas (familia de instrumento, altura y onset) en grabaciones en solo y en duo.
- Identificacion de familias de instrumento entre Piano, Guitar, Bass, Strings y Winds (presets de sintesis).
- Procesamiento multimodal audio-texto heredado del modelo base Gemma 4 E4B-it.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de compases sintetizados en pipelines de generacion musical: el adaptador convierte un compas de audio generado por codigo en una representacion ABC con familias de instrumento, util para cerrar el bucle entre sintesis y notacion en herramientas de composicion asistida.
- Investigacion en transcripcion automatica de musica (AMT): sirve como linea base reproducible con particiones de validacion y test fijas y controles negativos, para comparar tecnicas de adaptacion LoRA en modelos multimodales de audio.
- Evaluacion de adaptadores PEFT sobre modelos de audio: el repositorio documenta configuracion, semillas y hash de tensores, lo que facilita replicar el experimento y medir el efecto de cambios en rango, alpha o datos.
- Generacion de datos de entrenamiento para tareas de notacion: al disponer de un corpus procedural y de un modelo capaz de recuperar notas, se pueden etiquetar automaticamente nuevos clips sinteticos y ampliar el conjunto de entrenamiento.
- Prototipado de separacion por familias de instrumento en mezclas controladas: en escenarios de duo (por ejemplo, Piano y Bass) el modelo puede asignar cada nota a su familia, lo que resulta util para validar algoritmos de separacion antes de pasar a grabaciones reales.
- Docencia y demostraciones de transcripcion simbolica: el adaptador y el writeup asociado permiten ilustrar el flujo completo (audio sintetico, inferencia multimodal, salida ABC) en un entorno acotado y con licencia permisiva.

## Benchmarks y rendimiento

| Metrica | Band Scribe (adaptador) | Gemma 4 E4B-it base | Control con audio barajado |
|---|---|---|---|
| F1 medio de notas en validacion | 70,48 % | 0,09 % | 0,59 % |
| F1 medio de notas en validacion (piloto 128 pasos) | 2,30 % | no disponible | no disponible |

Criterio de evaluacion: una nota se considera correcta si coinciden familia de instrumento, altura y onset con una tolerancia de 50 ms. Los resultados corresponden a un problema de sintesis controlado; no se han publicado resultados sobre canciones reales ni comparativas con otros sistemas de transcripcion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador ocupa aproximadamente 0,1 GB en BF16, pero la inferencia requiere cargar el modelo base Gemma 4 E4B-it completo, cuyo consumo depende de la precision y del backend.
- GPU recomendadas: el entrenamiento se realizo en una unica NVIDIA H200; la verificacion oficial se ejecuta en una H200 con la imagen Halo Hopper 1.3.1.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: PEFT con los pesos base de Gemma 4 E4B-it; el script de verificacion `band_scribe/public.py pair` del repositorio Halo (rama `ft-gemma-synthetic`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros sistemas de transcripcion musical en la informacion disponible. Como referencia interna del propio estudio:

| Modelo | Parametros entrenables | F1 de notas (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Band Scribe (LoRA sobre Gemma 4 E4B-it) | 25.231.360 | 70,48 % | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Gemma 4 E4B-it base | 0 (sin adaptar) | 0,09 % | Licencia de Google (no especificada en la informacion) | Hugging Face |
| Control con audio barajado | 25.231.360 | 0,59 % | Apache 2.0 | Uso interno en la verificacion |

## Limitaciones y advertencias

- El rendimiento reportado corresponde a un problema de sintesis controlado; el propio autor advierte que no es evidencia de calidad de transcripcion sobre canciones reales.
- El dominio de salida esta restringido a un dialecto ABC de multiples voces con cinco familias de instrumento (Piano, Guitar, Bass, Strings, Winds), que son presets de sintesis y no instrumentos acusticos.
- El corpus de entrenamiento es integramente procedural, sin soundfonts, instrumentos muestreados ni interpretaciones humanas, lo que limita la generalizacion a audio real.
- Las metricas de validacion son resultados de desarrollo; la particion de test existe pero no se reportan resultados sobre ella en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; en tareas de transcripcion simbolica puede generar notas o familias inexistentes.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: el adaptador y el corpus se publican bajo Apache 2.0, pero el modelo base Gemma 4 E4B-it mantiene su propia licencia de Google y debe descargarse por separado; el framework Halo conserva su licencia propia.
- El adaptador no es autonomo: requiere cargar los pesos originales de Gemma 4 E4B-it y respetar sus terminos.
- El repositorio tiene un uso muy bajo (32 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranavkarra/band-scribe-gemma-4-e4b-lora
- Writeup del proyecto: https://huggingface.co/spaces/pranavkarra/band-scribe-writeup
- Dataset sintetico: https://huggingface.co/datasets/pranavkarra/band-scribe-synthetic
- Modelo base Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Repositorio Halo (rama de verificacion): https://github.com/Pranav-Karra-3301/halo/tree/ft-gemma-synthetic
- Repositorio Halo (White Circle): https://github.com/whitecircle/halo/tree/b9da225f323f6deb8153d9db6b7fc401abca8b73
- Configuracion de entrenamiento: https://huggingface.co/pranavkarra/band-scribe-gemma-4-e4b-lora/blob/main/settings.json
- Licencia: https://huggingface.co/pranavkarra/band-scribe-gemma-4-e4b-lora/blob/main/LICENSE
- Creditos y modificaciones: https://huggingface.co/pranavkarra/band-scribe-gemma-4-e4b-lora/blob/main/NOTICE
