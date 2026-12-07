# voicort/sn92-generalist-r2-e

## Resumen

sn92-generalist-r2-e es un ajuste fino (fine-tune) del modelo MachinePulseAI/karpo-decision-31B, desarrollado por el usuario voicort y publicado en Hugging Face. Se trata de un modelo de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) orientado a la clasificacion de texto y a la resolucion de preguntas de decision tipadas, es decir, tareas en las que el modelo debe seleccionar una opcion o emitir una etiqueta entre un conjunto predefinido de codigos. El pipeline declarado es text-classification y la arquitectura subyacente es de tipo Gemma 4, segun las etiquetas del repositorio.

El modelo hereda del padre su esquema de servicio denominado karpo-blocks-v1, su atencion bidireccional en las capas globales y un mecanismo de lectura (readout) de 255 codigos. Segun la model card, los ficheros config.json, el tokenizer, la plantilla de chat, decision_config.json y readout.safetensors son identicos a los del modelo base; unicamente difieren las matrices de proyeccion de atencion y MLP del modelo de lenguaje. El ajuste se realizo mediante LoRA fusionado en los pesos, de modo que no requiere adaptador en tiempo de ejecucion.

El modelo resulta relevante para quienes necesitan un sistema de decision clasificatoria de gran tamano con licencia permisiva (Apache-2.0) y compatibilidad con el ecosistema transformers. No obstante, su adopcion es todavia muy limitada (52 descargas y 0 likes en el momento de la consulta) y la documentacion disponible es escasa: no se publican especificaciones detalladas de contexto, idiomas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (atencion bidireccional en capas globales, layout karpo-blocks-v1) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin indicacion de variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer derivado de Gemma 4, con el esquema de servicio del modelo padre: layout karpo-blocks-v1, atencion bidireccional en las capas globales y un readout de 255 codigos que convierte la representacion interna en una decision tipada. El modelo base es MachinePulseAI/karpo-decision-31B, tambien bajo Apache-2.0 y construido sobre Gemma 4 de Google. El ajuste fino se aplico como LoRA dentro del propio layout de servicio del padre y posteriormente se fusiono en los pesos, de modo que el artefacto final es un unico modelo sin adaptador en tiempo de ejecucion.

El entrenamiento utilizo datos publicos con licencia limpia y ejercicios generados proceduralmente por el propio autor. Los objetivos de entrenamiento son etiquetas gold o, para las preguntas de tipo hold-in-place, la propia distribucion de respuestas del modelo base; no se emplearon salidas de otros modelos como objetivo. La model card incluye una correccion del 30 de noviembre de 2026: parte de los datos de entrenamiento proviene del split oficial train_pref de When2Call de NVIDIA (CC BY 4.0), y 8 de las 4.500 filas utilizadas contienen literalmente una consulta de test de ToolRet, un benchmark del Hugging Face Decision Index; en 2 de esas 8 filas la respuesta preferida invoca la herramienta que ToolRet marca como relevante y en 1 mas invoca una herramienta de nombre similar. Algunas filas contienen tambien descripciones de herramientas de ToolRet o descripciones de funciones y parametros de BFCL. Los datos y etiquetas propios de ToolRet no se utilizaron. El autor notifico la incidencia a REAX el 30 de noviembre de 2026 y advierte que su comprobacion no puede detectar parafrasis ni cubrir conjuntos de test privados o restringidos. El metodo completo se publicara cuando la entrada sea publica; los origenes de datos y sus licencias figuran en reax-lineage.json.

## Capacidades

- Clasificacion de texto y resolucion de preguntas de decision tipadas mediante un readout de 255 codigos.
- Seleccion de opciones y emision de etiquetas dentro de un espacio predefinido de decisiones.
- Soporte de preguntas de tipo hold-in-place, en las que el modelo puede mantener la respuesta del modelo base.
- Procesamiento de entradas multimodal imagen-texto segun la etiqueta image-text-to-text del repositorio (no se detalla el alcance exacto en la model card).
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con la libreria transformers.
- Soporte de plantilla de chat heredada del modelo padre.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo puede asignar categorias tipadas a incidencias entrantes usando su readout de 255 codigos, lo que encaja con el pipeline text-classification declarado.
- Enrutamiento de decisiones en flujos automatizados: dado un conjunto cerrado de opciones, el modelo emite la etiqueta correspondiente, util para sistemas de triaje o derivacion.
- Moderacion de contenido con categorias predefinidas: el espacio de 255 codigos permite mapear politicas de moderacion a etiquetas discretas.
- Etiquetado de datos a escala: integrado en pipelines de transformers, puede preclasificar grandes volumenes de texto antes de una revision humana.
- Evaluacion de intenciones en asistentes conversacionales: usando la plantilla de chat heredada, puede clasificar la intencion del usuario dentro de un catalogo cerrado.
- Investigacion sobre modelos de decision: sirve como referencia para estudiar el esquema karpo-blocks-v1 y el readout de 255 codigos en tareas de decision tipada.
- Clasificacion de documentos con componente de imagen: la etiqueta image-text-to-text sugiere uso potencial en entradas que combinan texto e imagen, aunque el alcance no esta documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 31,3 mil millones de parametros en precision completa (fp16/bf16) requiere del orden de 62 GB solo para los pesos, lo que coincide con el tamano del repositorio (62,6 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria esperar su despliegue en GPU de clase A100 80 GB o H100; no se confirma.
- Cabe en GPU de consumo: no se indica. En cuantizaciones de 4 bits podria ajustarse a GPU con 24 GB, pero el repositorio no publica variantes cuantizadas.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sn92-generalist-r2-e | 31,3 B | no disponible | Apache-2.0 | Hugging Face (52 descargas) |
| MachinePulseAI/karpo-decision-31B (padre) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Gemma 4 (base de Google) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contaminacion potencial de benchmarks: 8 de las 4.500 filas de entrenamiento contienen literalmente una consulta de test de ToolRet, y algunas filas incluyen descripciones de herramientas de ToolRet o de BFCL. Cualquier evaluacion sobre ToolRet o el Hugging Face Decision Index debe interpretarse con cautela.
- La comprobacion de contaminacion del autor no detecta parafrasis ni cubre conjuntos de test privados o restringidos.
- Documentacion incompleta: no se publican longitud de contexto, idiomas soportados, tipos de cuantizacion ni resultados de benchmarks.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Adopcion muy baja (52 descargas, 0 likes), lo que limita la validacion comunitaria.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo padre, Gemma 4 de Google y los ficheros NOTICE y licenses/ incluidos en el repositorio.
- El metodo de entrenamiento completo aun no esta publicado en la model card.
- No se documentan capacidades de agentes, tool calling ni modo thinking, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicort/sn92-generalist-r2-e
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
