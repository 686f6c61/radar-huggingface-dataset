# orcarouter/Nex-N2.5-mini-Uncensored-GGUF

## Resumen

Nex-N2.5-mini-Uncensored-GGUF es la distribucion en formato GGUF del modelo Nex-N2.5-mini-Uncensored, publicada por orcarouter. Se trata de una variante "abliterated" (sin las capas de rechazo alineadas) del modelo base Nex-N2.5-mini, que a su vez se apoya en la arquitectura Qwen3.5 con mezcla de expertos (MoE). El modelo resuelve la necesidad de ejecutar localmente un modelo de gran tamano con capacidades multimodales (imagen-texto), razonamiento y uso de herramientas, sin las restricciones de contenido habituales, orientado a equipos de red teaming y evaluacion de seguridad.

Con 34.660.610.688 parametros totales (unos 34,7 mil millones), el modelo se distribuye en cuantizaciones GGUF generadas con imatrix para uso con llama.cpp y ecosistemas compatibles. El repositorio ocupa 114,9 GB, lo que refleja la presencia de multiples niveles de cuantizacion, incluidos los ficheros mmproj necesarios para la parte de vision. La licencia es Apache 2.0, aunque el acceso esta restringido y requiere aceptar condiciones en Hugging Face.

La relevancia actual del modelo reside en tres factores: la combinacion de arquitectura MoE con vision y tool calling en una unica pieza, la posibilidad de desplegarlo en hardware de consumo mediante cuantizaciones agresivas, y su orientacion explicita a casos de red teaming y evaluacion de robustez, un nicho con pocas alternativas abiertas de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen3.5, qwen3_5_moe) con vision-language |
| Parametros totales | 34.660.610.688 (~34,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (multiples niveles; niveles concretos no disponibles) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye mmproj para vision) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Qwen3.5 con arquitectura de mezcla de expertos (MoE), segun indican las etiquetas del repositorio (qwen3.5, qwen3_5_moe, moe). Incorpora una torre de vision que permite la entrada image-text-to-text, distribuida como fichero mmproj independiente en el repositorio GGUF, lo que es el patron habitual en llama.cpp para modelos multimodales. El modelo base es orcarouter/Nex-N2.5-mini-Uncensored, y este repositorio es su cuantizacion.

La variante "abliterated" implica que se han eliminado o atenuado las direcciones de activacion asociadas al rechazo de peticiones, un procedimiento de post-entrenamiento distinto del simple fine-tuning. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en la informacion proporcionada. Las cuantizaciones se han generado con imatrix, una tecnica de calibracion por importancia que mejora la fidelidad de los pesos cuantizados respecto a la cuantizacion uniforme, especialmente en modelos MoE.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito y modo de pensamiento (etiquetas think), segun las etiquetas reasoning del repositorio.
- Comprension de imagenes y respuesta en texto (image-text-to-text) mediante el fichero mmproj.
- Tool calling y function calling, con soporte para integracion en pipelines agenticos.
- Razonamiento multi-paso y uso de agentes, orientado a tareas de computer-use.
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3.5 (sin datos especificos publicados).
- Comportamiento sin censura (uncensored/abliterated): responde a peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints (endpoints_compatible) y despliegue en llama.cpp.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo, al estar abliterated, permite generar respuestas que un modelo alineado rechazaria, lo que lo hace util para construir conjuntos de pruebas adversarios y medir la robustez de filtros y clasificadores de contenido.
- Analisis de capturas de pantalla en tareas de computer-use: con la torre de vision y el soporte agentico, se puede usar para interpretar interfaces graficas y decidir la siguiente accion en un flujo de automatizacion de escritorio.
- Asistente local de codigo con acceso a herramientas: el tool calling permite conectarlo a un interprete o a un repositorio para tareas de refactorizacion y consulta, ejecutandose en local gracias a las cuantizaciones GGUF.
- Procesamiento de documentos con imagenes en ingles y chino: extraccion de informacion de facturas, formularios o diagramas combinando entrada visual y salida textual, en despliegues sin conexion a la nube.
- Investigacion sobre alineacion y desalineacion: comparar las respuestas del modelo abliterated con las del modelo base alineado para estudiar que comportamientos se ven afectados por la eliminacion de la capa de rechazo.
- Generacion de datos sinteticos para entrenamiento: producir pares pregunta-respuesta en dominios sensibles o poco cubiertos, donde un modelo censurado se negaria a colaborar, para luego filtrar y curar el dataset.
- Despliegue en estaciones de trabajo con GPU de consumo: al distribuirse en GGUF con imatrix, permite ejecutar un modelo de ~34,7 B en equipos con 24 GB de VRAM usando cuantizaciones de 4 bits o inferiores, sin depender de infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 34,7 B parametros, una cuantizacion Q4 requiere aproximadamente 20-22 GB, Q5 en torno a 24-26 GB y Q8 cerca de 37 GB; los calculos son estimaciones a partir del tamano y no cifras oficiales del repositorio.
- GPU recomendadas: A100 40/80 GB o H100 para las cuantizaciones mayores y para servir con concurrencia; RTX 4090 (24 GB) para Q4 con contexto moderado; RTX 3090 (24 GB) en el mismo escenario.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con cuantizaciones Q4 o inferiores; en tarjetas de 16 GB requeriria cuantizaciones de 3 bits o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp y sus derivados (llama-server, Ollama, LM Studio) son la via natural dado el formato GGUF; vLLM y TGI no consumen GGUF de forma nativa y requeririan los pesos originales en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del nivel de cuantizacion, del ancho de banda de memoria y de si se descargan capas a CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nex-N2.5-mini-Uncensored-GGUF | ~34,7 B (MoE) | no disponible | Apache 2.0 | GGUF | Vision, tool calling, abliterated, acceso restringido |
| Qwen3.5 (modelo base de la familia) | no disponible | no disponible | no disponible | safetensors | Alineado, sin variante abliterated; referencia arquitectonica |
| Modelos abliterated de ~30 B en GGUF | no disponible | no disponible | variable | GGUF | Alternativas del mismo nicho, sin datos verificables en esta ficha |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo carece de las capas de rechazo del base y puede producir contenido nocivo, ofensivo o inseguro; no es adecuado para aplicaciones de cara al publico sin filtros externos.
- Riesgo elevado de alucinacion en dominios especializados, agravado por la falta de datos de evaluacion publicados.
- Solo soporta ingles y chino de forma declarada; el rendimiento en castellano no esta verificado.
- El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue de un modelo abliterated puede incumplir las politicas de las plataformas de distribucion y las obligaciones de moderacion aplicables en la UE.
- No se dispone de informacion sobre la longitud de contexto efectiva, lo que impide planificar cargas con ventanas largas.
- Las cuantizaciones agresivas pueden degradar el razonamiento y la fidelidad en tool calling; conviene validar el nivel elegido con pruebas propias.
- El uso del fichero mmproj es imprescindible para la parte de vision; sin el, el modelo funciona solo como texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/orcarouter/Nex-N2.5-mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/orcarouter/Nex-N2.5-mini-Uncensored
