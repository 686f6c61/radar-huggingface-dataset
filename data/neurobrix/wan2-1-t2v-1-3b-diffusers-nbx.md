# Neurobrix/Wan2.1-T2V-1.3B-Diffusers-nbx

## Resumen

Wan2.1-T2V-1.3B-Diffusers-nbx es un modelo de generacion de video a partir de texto (text-to-video) publicado por Neurobrix. Se trata de un ajuste fino (finetune) del modelo Wan-AI/Wan2.1-T2V-1.3B-Diffusers, el modelo de difusion de Wan-AI con 1.300 millones de parametros, reempaquetado y optimizado por Neurobrix para inferencia local sobre Triton. El repositorio declara 115,8 GB de peso, lo que indica que incluye multiples variantes de pesos y artefactos adicionales ademas de un unico checkpoint.

El modelo resuelve la generacion de clips de video a partir de una descripcion textual, tarea que hasta hace poco requeria GPUs de centro de datos y servicios en la nube. Su relevancia actual radica en tres factores: el tamano moderado del backbone (1,3B), la integracion con la pila de inferencia Neurobrix/NBX basada en Triton, y el tag explicito de `local-inference`, que apunta a despliegue en maquinas propias en lugar de APIs alojadas.

No hay informacion publica en la ficha de Hugging Face sobre idiomas soportados, longitud de contexto ni detalles del dataset de ajuste. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de video (text-to-video); backbone derivado de Wan2.1-T2V-1.3B-Diffusers, no disponible el detalle interno de bloques |
| Parametros totales | 1.300 millones (1.3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la ficha; el repo es de 115,8 GB, lo que sugiere multiples formatos o precisiones empaquetadas |
| Idiomas soportados | no disponible (los prompts de texto dependen del codificador de texto del modelo base; no se detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible en la ficha; el prefijo `Diffusers` del modelo base apunta a checkpoints compatibles con la libreria Diffusers, y la libreria declarada es `neurobrix` |
| Pipeline | text-to-video |
| Libreria | neurobrix |
| Modelo base | Wan-AI/Wan2.1-T2V-1.3B-Diffusers |
| Tipo de ajuste | finetune sobre el modelo base |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 115,8 GB |
| Descargas / likes | 730 / 0 |
| Fecha de creacion | 2026-11-13 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo es un finetune de Wan2.1-T2V-1.3B-Diffusers, un modelo de difusion para generacion de video a partir de texto con 1.300 millones de parametros. La ficha de Neurobrix no documenta la arquitectura interna (numero de bloques, mecanismo de atencion, dimension del latente de video ni codificador de texto empleado); lo unico que se puede afirmar con certeza es la pertenencia a la familia Wan2.1 de Wan-AI y compatible con el pipeline `text-to-video` de Diffusers.

Tampoco se publican datos sobre el entrenamiento: numero de tokens o de pares texto-video, composicion del dataset, uso de RLHF o DPO, ni el procedimiento concreto del ajuste fino que aplica Neurobrix. Los tags `triton` y `local-inference` indican que parte del valor anadido del repositorio esta en el runtime de inferencia (kernels Triton y empaquetado NBX) mas que en un cambio de arquitectura. Cualquier afirmacion sobre innovaciones tecnicas concretas del modelo base o del finetune seria especulativa y no se recoge aqui.

## Capacidades

- Generacion de video a partir de prompts de texto (pipeline `text-to-video`), con backbone de 1,3B parametros.
- Inferencia local mediante la pila Neurobrix/NBX con kernels Triton, segun los tags del repositorio.
- Compatibilidad con el ecosistema Diffusers heredada del modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni etiquetas think.
- No se documenta soporte de vision, audio ni entrada multimodal distinta del texto.
- Cobertura multilingue: no disponible.

## Casos de uso

- Prototipado de anuncios y piezas cortas de marketing: generar clips de pocos segundos a partir de descripciones textuales en una maquina local, sin coste por llamada de API, aprovechando el tamano de 1,3B para iterar rapido sobre variaciones de prompt.
- Previsualizacion de storyboards en produccion audiovisual: convertir guiones o descripciones de escena en video de baja resolucion para validar encuadres y ritmo antes del rodaje, con el modelo ejecutandose en hardware propio.
- Generacion de fondos y B-roll para edicion: producir material de relleno para videos corporativos o educativos sin depender de bancos de imagenes ni de licencias de terceros.
- Investigacion en generacion de video: usar el checkpoint como linea base reproducible en experimentos de difusion text-to-video, con la ventaja de que el finetune y el runtime estan publicados y el acceso es controlado.
- Evaluacion de inferencia local con Triton: medir el rendimiento de los kernels Triton de Neurobrix frente a implementaciones estandar de Diffusers sobre el mismo backbone de 1,3B.
- Integracion en pipelines internos de contenido: automatizar la creacion de clips para redes sociales o intranets aceptando el termino de condiciones del modelo gated y la licencia Apache-2.0.
- Experimentacion con destilacion o cuantizacion: al ser un modelo de 1,3B, sirve como punto de partida para probar tecnicas de reduccion de precision y medir el impacto en calidad de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. Como referencia de orden de magnitud para un modelo de difusion de 1,3B, la inferencia en precision completa ronda las decenas de GB, mientras que las variantes cuantizadas pueden reducirse a una fraccion; el repo de 115,8 GB no permite deducir un unico requisito de VRAM.
- GPU recomendadas: no disponible. El tag `local-inference` sugiere que el paquete esta pensado para GPUs locales, pero no se enumeran modelos concretos.
- Cabe en GPU de consumo: no disponible; no hay confirmacion en la ficha de que quepa en tarjetas como RTX 4090 o inferiores.
- Opciones de despliegue: libreria `neurobrix` (runtime propio con Triton); compatibilidad con Diffusers por herencia del modelo base. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que ademas estan orientados a modelos de lenguaje y no a difusion de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B-Diffusers-nbx (Neurobrix) | 1,3B | no disponible | no disponible | Apache-2.0 | Hugging Face, acceso restringido (gated) |
| Wan-AI/Wan2.1-T2V-1.3B-Diffusers (modelo base) | 1,3B | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos text-to-video de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa que permite la informacion disponible es frente al modelo base de Wan-AI, del que este checkpoint es un finetune; no se dispone de datos de rendimiento de ninguno de los dos.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos, lo que anade un paso burocratico a cualquier pipeline automatizado.
- Tamano del repositorio de 115,8 GB: el almacenamiento y el ancho de banda de descarga son un requisito relevante, muy superior al de un checkpoint unico de 1,3B.
- Ausencia total de datos de evaluacion: sin benchmarks publicados ni documentacion de calidad de generacion, no es posible justificar el modelo frente a alternativas con numeros objetivos.
- Documentacion tecnica incompleta: no se detallan arquitectura interna, cuantizaciones, idiomas ni requisitos de hardware.
- Riesgo de alucinacion visual y de prompts: como todo modelo de difusion text-to-video, puede generar contenido incoherente o no fiel al prompt; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Sesgos: no hay informacion sobre sesgos del modelo base ni del finetune.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones adicionales que impone el acceso gated y las del modelo base Wan2.1.
- Dependencia de la libreria `neurobrix`: el valor del paquete esta ligado a un runtime especifico; la portabilidad a otras pilas de inferencia no esta documentada.
- Idoneidad para produccion: sin latencias, throughput ni benchmarks publicados, no se recomienda su uso en produccion sin una evaluacion interna previa.

## Enlaces

- Hugging Face: https://huggingface.co/Neurobrix/Wan2.1-T2V-1.3B-Diffusers-nbx
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
