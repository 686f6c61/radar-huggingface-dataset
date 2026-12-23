# richardyoung/gemma-4-31B-it-SOM-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-SOM-heretic-GGUF` es una cuantizacion en formato GGUF de un modelo derivado de la familia Gemma 4, con 30.697.345.596 parametros (~30,7 mil millones), publicada por el usuario richardyoung. Se trata de un modelo de generacion de texto conversacional en ingles, etiquetado como "heretic" y "abliterated", lo que indica que ha sido sometido a un proceso de ablacion de direcciones de rechazo (refusal directions) para reducir las negativas del modelo a peticiones consideradas sensibles. La ficha del repositorio lo clasifica explicitamente como material de investigacion.

El modelo se distribuye unicamente en GGUF, con cuantizacion generada mediante imatrix, y esta orientado a su ejecucion en llama.cpp y Ollama. El repositorio ocupa 98,4 GB, lo que refleja la presencia de multiples variantes de cuantizacion del mismo modelo base de ~30,7 B de parametros. El acceso es restringido: requiere aceptar las condiciones en Hugging Face antes de poder descargar los pesos.

Su relevancia actual es acotada pero especifica: sirve como referencia para estudiar el efecto de la ablacion de rechazo sobre modelos de gran tamano y para experimentar con despliegues locales de un modelo de ~31 B en cuantizaciones de baja precision. No cuenta con descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de la familia Gemma 4; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | 30.697.345.596 (~30,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix; variantes concretas (Q4_K_M, Q5_K_M, Q8_0, etc.) no detalladas en la informacion disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en los metadatos proporcionados. El identificador y la etiqueta `base_model` indican que deriva de `richardyoung/gemma-4-31B-it-SOM-heretic`, a su vez una variante de la familia Gemma 4 en su version instruct ("it"). El sufijo "SOM" y "heretic" sugiere la aplicacion de tecnicas de modificacion de pesos orientadas a eliminar comportamientos de rechazo, aunque no se documenta el procedimiento exacto ni los datos utilizados.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion se ha realizado con imatrix, una tecnica que pondera la importancia de cada matriz de pesos durante el proceso de cuantizacion para preservar mejor la calidad en precisiones reducidas. El repositorio referencia el paper arXiv:2611.17846, que presumiblemente documenta el metodo de ablacion, pero no se incluye su contenido en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo: capacidades esperables de la familia Gemma 4, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada; no se mencionan etiquetas think.
- Vision o audio: no disponible en la informacion proporcionada.
- Comportamiento "uncensored": el etiquetado `abliterated` y `heretic` indica una reduccion deliberada de las negativas a peticiones sensibles, orientada a investigacion.

## Casos de uso

- Investigacion sobre ablacion de rechazo: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta a la calidad general, la coherencia y la seguridad de un modelo de ~31 B, comparando sus respuestas con las del modelo base sin modificar.
- Evaluacion de cuantizaciones GGUF con imatrix: al ofrecerse multiples variantes de cuantizacion del mismo modelo, es util para medir la degradacion de calidad entre Q4, Q5 y Q8 en tareas de generacion de texto en ingles.
- Despliegue local en llama.cpp u Ollama: el formato GGUF y las etiquetas `llama.cpp` y `ollama` permiten ejecutar el modelo en estaciones de trabajo con GPU consumer de gama alta o en servidores con VRAM suficiente, sin depender de infraestructura en la nube.
- Experimentos de generacion de texto en ingles con contexto conversacional: util como banco de pruebas para prompts y plantillas de chat en un modelo de ~31 B.
- Analisis de sesgos y seguridad en modelos abliterated: el modelo sirve como caso de estudio para auditar que tipo de contenido genera un modelo sin capas de rechazo y disenar filtros externos.
- Comparativas de rendimiento entre modelos de ~30 B en formato GGUF: permite medir throughput y latencia en hardware concreto frente a otras alternativas cuantizadas del mismo rango de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de ~30,7 B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB de VRAM, las de 5-6 bits en torno a 22-26 GB y las de 8 bits alrededor de 32-34 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar ejecucion comoda en A100 40/80 GB, H100 y RTX 4090 (24 GB) con cuantizaciones de 4 bits.
- Cabe en GPU consumer: previsiblemente si en RTX 4090 (24 GB) con cuantizacion de 4 bits; no confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama (etiquetas explicitas); tambien compatible con endpoints segun la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-SOM-heretic-GGUF | ~30,7 B | no disponible | no disponible | apache-2.0 | GGUF, acceso restringido |
| richardyoung/gemma-4-31B-it-SOM-heretic (base) | ~30,7 B (derivado) | no disponible | no disponible | no disponible | modelo base en HF |
| Gemma 4 31B it (familia original) | ~31 B (segun nomenclatura) | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta etiquetado como `abliterated` y `heretic`, lo que implica que se han reducido o eliminado sus mecanismos de rechazo; es previsible que genere contenido que el modelo base rechazaria, con los riesgos de seguridad y cumplimiento que ello conlleva.
- Uso declarado como material de investigacion (`research`); no se recomienda su uso en produccion sin una capa de moderacion externa.
- Solo soporta ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks en la informacion disponible.
- La licencia declarada es Apache 2.0, pero al derivar de la familia Gemma conviene verificar las condiciones de uso del modelo base, que no se detallan en la informacion proporcionada.
- El acceso al repositorio es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- No se documentan la longitud de contexto ni las variantes exactas de cuantizacion incluidas en el repositorio de 98,4 GB.
- El repositorio no registra descargas ni likes, por lo que no existe validacion comunitaria del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic
- Paper referenciado: https://arxiv.org/abs/2611.17846
