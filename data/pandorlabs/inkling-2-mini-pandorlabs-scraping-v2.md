# pandorlabs/Inkling-2-Mini-pandorlabs-scraping-v2

## Resumen

Inkling-2-Mini-pandorlabs-scraping-v2 es un adaptador LoRA publicado por el usuario pandorlabs sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata, por tanto, de un fine-tuning mediante PEFT que no redistribuye pesos completos, sino unicamente los pesos del adaptador (el repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con un modelo completo). El entrenamiento se ha realizado con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo, segun las etiquetas declaradas en el repositorio.

El nombre del adaptador sugiere una especializacion en tareas de scraping o extraccion de datos web ("scraping-v2"), aunque la model card no documenta explicitamente el objetivo, el dataset ni el procedimiento de entrenamiento: practicamente todos los campos de la plantilla estandar de Hugging Face aparecen como "More Information Needed". La relevancia de esta ficha es, por tanto, limitada y debe interpretarse como una descripcion del artefacto publicado y de su modelo base, no de un sistema validado.

El modelo base Inkling-2-Mini pertenece a Thinking Machines; no se dispone en la informacion proporcionada de detalles sobre su arquitectura, numero de parametros ni ventana de contexto. Cualquier uso en produccion requeriria descargar el modelo base por separado y cargar el adaptador sobre el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer; arquitectura del modelo base no documentada) |
| Parametros totales | no disponible (repositorio de 0,1 GB, solo adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria | peft 0.22.0 |
| Metodo de entrenamiento | GRPO con LoRA (tags: grpo, lora, trl, unsloth) |
| Tarea | text-generation |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (LoRA) entrenado con PEFT sobre el modelo thinkingmachines/Inkling-2-Mini. La unica informacion tecnica disponible sobre el entrenamiento son las etiquetas del repositorio: GRPO como algoritmo de optimizacion, TRL y Unsloth como herramientas de entrenamiento y PEFT 0.22.0 como version de la libreria. GRPO es una variante de aprendizaje por refuerzo que estima la ventaja de cada respuesta comparandola con un grupo de respuestas muestreadas para el mismo prompt, sin necesidad de un modelo critico separado; se ha popularizado para el ajuste de modelos de razonamiento.

No se documentan hiperparametros (rango del adaptador, alpha, learning rate, numero de pasos), composicion del dataset, numero de tokens de entrenamiento ni funcion de recompensa utilizada. Tampoco se especifica si el adaptador modifica todas las capas o solo atencion/MLP. La arquitectura subyacente, la ventana de contexto y el esquema de atencion del modelo base no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base (pipeline text-generation).
- Especializacion probable en extraccion de datos o scraping web, inferida unicamente del nombre del adaptador; no confirmada por la model card.
- Ajuste por refuerzo (GRPO), lo que sugiere optimizacion hacia un criterio de recompensa concreto, no documentado.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion estructurada de paginas web: el adaptador podria emplearse para convertir HTML o texto scrapeado en JSON estructurado, dado el nombre del repositorio; requiere validacion empirica previa.
- Prototipado de pipelines de scraping: cargar el adaptador sobre el modelo base para experimentar con prompts de extraccion antes de invertir en un fine-tuning mayor.
- Investigacion sobre GRPO: el adaptador sirve como ejemplo reproducible de ajuste por refuerzo con TRL y Unsloth sobre un modelo pequeno.
- Evaluacion comparativa de adaptadores: comparar el comportamiento del modelo base con y sin el adaptador para medir el efecto del entrenamiento GRPO.
- Generacion de texto conversacional general: al ser un adaptador sobre un modelo de text-generation, puede usarse en tareas de chat, siempre que el modelo base las soporte.
- Base para un segundo fine-tuning: partir de este adaptador como inicializacion en lugar de los pesos originales, si el dominio de scraping es relevante.

En todos los casos, la ausencia de documentacion y de benchmarks obliga a realizar una evaluacion propia antes de cualquier uso real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende enteramente del modelo base Inkling-2-Mini, cuyos parametros no se conocen.
- El adaptador en si ocupa 0,1 GB en disco y anade un coste de memoria minimo (pesos LoRA de bajo rango) sobre el modelo base.
- GPU recomendadas: no disponible, condicionado al tamano del modelo base.
- Encaje en GPU de consumo: no disponible; si el modelo base es de pocos miles de millones de parametros, cabria en RTX 4090 o similar con cuantizacion, pero no puede confirmarse.
- Opciones de despliegue: carga mediante transformers + peft (fusion del adaptador con merge_and_unload o carga en caliente). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada para el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pandorlabs-scraping-v2 | no disponible (adaptador LoRA) | no disponible | GRPO + LoRA | no disponible | Hugging Face, 0 descargas |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros adaptadores LoRA de scraping | no disponible | no disponible | variable | variable | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card es practicamente una plantilla sin rellenar: no documenta datos, hiperparametros, evaluacion ni uso previsto.
- Licencia no declarada: no puede asumirse permiso para uso comercial; hay que verificar la licencia del modelo base y del adaptador por separado.
- Sin benchmarks ni evaluacion: el rendimiento real en tareas de scraping es desconocido.
- Riesgo de alucinacion y de extraccion incorrecta de datos, especialmente en dominios no cubiertos por el entrenamiento (desconocido).
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Idiomas y sesgos no documentados.
- Al ser un adaptador, no es utilizable de forma autonoma: requiere descargar y cargar el modelo base, cuyas caracteristicas y licencia condicionan el uso final.
- Posible sobreajuste a la distribucion del dataset de scraping empleado, no publicado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/pandorlabs/Inkling-2-Mini-pandorlabs-scraping-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper de referencia citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental ML: https://mlco2.github.io/impact
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de TRL: https://huggingface.co/docs/trl
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
