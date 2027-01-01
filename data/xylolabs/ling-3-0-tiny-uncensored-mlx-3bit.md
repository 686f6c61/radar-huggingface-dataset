# Xylolabs/Ling-3.0-tiny-Uncensored-MLX-3bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo base inclusionAI/Ling-3.0-tiny, publicada por Xylolabs y etiquetada como "abliterated" y "uncensored". El modelo conserva la arquitectura del original (hibrida con componentes MoE, segun las etiquetas `bailing_hybrid` y `moe`) pero elimina total o parcialmente las capas de rechazo, de modo que acepta instrucciones que el modelo base tenderia a declinar. Esta pensada para ejecutarse en hardware Apple Silicon mediante la libreria MLX, no en CUDA.

Se distribuye bajo licencia MIT y en safetensors cuantizados a 3 bits, con un tamano de repositorio de 4,1 GB. El acceso esta restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarla. Registra 483 descargas y 0 likes en el momento de la consulta, con fecha de creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (etiqueta `bailing_hybrid`) con componentes MoE (etiqueta `moe`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (MLX, cuantizado a 3 bits) |

## Arquitectura y entrenamiento

Segun las etiquetas de Hugging Face, el modelo base inclusionAI/Ling-3.0-tiny emplea una arquitectura hibrida denominada `bailing_hybrid` con mezcla de expertos (`moe`), e incluye codigo personalizado (`custom_code`), lo que implica que la libreria de inferencia debe cargar modulos propios del repositorio. No se proporcionan detalles sobre el numero de capas, dimension de atencion, numero de expertos ni funcion de activacion.

Tampoco hay informacion sobre datos de entrenamiento, numero de tokens procesados, composicion del dataset, ni sobre si hubo fases de RLHF o DPO en el modelo base. La transformacion "abliterated" consiste habitualmente en una modificacion de pesos o de direcciones de activacion que suprime las direcciones asociadas al rechazo; el repositorio no documenta el metodo exacto empleado. La cuantizacion a 3 bits en formato MLX se aplica sobre el modelo ya modificado.

## Capacidades

- Generacion de texto conversacional, segun las etiquetas `text-generation` y `conversational`.
- Responde a instrucciones sin las capas de rechazo del modelo base (etiquetas `abliterated` y `uncensored`).
- Soporte de mezcla de expertos y arquitectura hibrida heredada del modelo base.
- No se documentan capacidades de tool calling, vision, audio ni modo de razonamiento extendido.
- Idiomas soportados no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX 3 bits permite cargar el modelo en un ordenador Mac con memoria unificada, sin depender de GPUs NVIDIA ni de CUDA.
- Experimentacion en investigacion sobre alineamiento y censura: el modelo sirve para estudiar el comportamiento de un modelo base frente a uno abliterated, comparando respuestas antes y despues de la modificacion.
- Prototipado conversacional en local: aplicaciones de chat de desarrollo que no requieren cumplimiento estricto de politicas de contenido, ejecutadas sobre la libreria MLX.
- Generacion de texto creativa con menos restricciones editoriales, sobre todo en entornos de autor que quieren explorar contenido sensible en una maquina personal.
- Comparativas de cuantizacion: permite evaluar la perdida de calidad de una cuantizacion a 3 bits frente al modelo base inclusionAI/Ling-3.0-tiny en tareas de generacion de texto.
- Pruebas de robustez y red teaming: un modelo sin rechazo ayuda a calibrar filtros externos de moderacion en pipelines propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 4,1 GB en formato safetensors, lo que da una cota inferior de memoria necesaria en disco y para la carga de pesos; la memoria de inferencia real no se ha documentado.
- Ejecucion prevista en Apple Silicon mediante MLX (requiere entorno macOS con chip de la serie M).
- No hay informacion sobre GPU recomendadas ni sobre si cabe en GPUs de consumo con CUDA; el formato MLX no es compatible con vLLM, llama.cpp, Ollama ni TGI en su estado actual.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-Uncensored-MLX-3bit | No disponible | No disponible | MIT | Safetensors MLX 3 bits | Gated, 483 descargas, abliterated |
| inclusionAI/Ling-3.0-tiny | No disponible | No disponible | No disponible | No disponible | Modelo base, no filtrado |
| Otros modelos abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

Solo existen datos concretos para el modelo principal y para su base original; no se han encontrado cifras comparativas de parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El modelo esta "abliterated" y sin censura: puede generar contenido sensible, inapropiado o danino hasta el punto de texto perturbador.
- Mayor riesgo de alucinacion y de respuestas poco fiables al haberse eliminado las capas de rechazo.
- Requiere aceptar condiciones en Hugging Face (repositorio gated) antes de descargar.
- Licencia MIT para el repositorio; las condiciones del modelo base inclusionAI/Ling-3.0-tiny no figuran en la informacion proporcionada y deben revisarse aparte.
- La cuantizacion a 3 bits puede degradar la calidad respecto al modelo base, y no se han publicado evaluaciones que lo cuantifiquen.
- Requiere codigo personalizado (`custom_code`); la carga en librerias estandar puede fallar si no se instala el entorno adecuado.
- No hay datos sobre lenguajes soportados, longitud de contexto ni sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Uncensored-MLX-3bit
- Modelo base: inclusionAI/Ling-3.0-tiny (referenciado en la model card como `base_model:inclusionAI/Ling-3.0-tiny`)
