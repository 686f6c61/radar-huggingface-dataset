# richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF

## Resumen
Este repositorio contiene una cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic, un derivado de Mistral Small Instruct 2409 (22.247 millones de parametros) modificado mediante tecnicas de "abliteration" o "heretic" para eliminar los mecanismos de rechazo y censura del modelo original. El autor, richardyoung, publica esta version cuantizada orientada a inferencia local con llama.cpp y Ollama, empleando calibracion imatrix para preservar la calidad en precisiones reducidas.

El modelo hereda la arquitectura transformer densa de Mistral Small 2409 (22B parametros, contexto de 128K en el original) y mantiene las capacidades conversacionales e instructivas de la base, pero con las capas de alineacion de seguridad sustancialmente atenuadas. Es relevante para investigadores que estudian el comportamiento de modelos "abliterated", para experimentacion con modelos sin filtros en entornos controlados, y para quienes necesitan ejecutar un modelo de 22B en hardware de consumo mediante cuantizacion GGUF.

La licencia es la Mistral Research License (mrl), lo que restringe el uso comercial y limita el despliegue a fines de investigacion. El acceso esta restringido en Hugging Face y requiere aceptar condiciones. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small Instruct 2409) |
| Parametros totales | 22.247.282.688 (22,2B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Mistral Small 2409 base soporta 128K) |
| Tipos de cuantizacion | GGUF con calibracion imatrix (multiples niveles de cuantizacion en el repo) |
| Idiomas soportados | en (ingles) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (para llama.cpp / Ollama) |

## Arquitectura y entrenamiento
El modelo subyacente es Mistral Small Instruct 2409, un transformer denso de 22,2 mil millones de parametros desarrollado por Mistral AI. Este derivado concreto ha sido sometido a un proceso de "abliteration" (denominado heretic y MPOA en el nombre del repositorio), una tecnica que identifica y modifica las direcciones de activacion asociadas al rechazo de peticiones para reducir la tendencia del modelo a negarse a responder. No se dispone en la informacion proporcionada de detalles sobre el dataset exacto, el numero de tokens de entrenamiento adicional ni la metodologia precisa de alineacion (RLHF/DPO) empleada en la modificacion.

La version publicada aqui es una cuantizacion GGUF realizada con calibracion imatrix, un metodo que utiliza estadisticas de activacion de un dataset de calibracion para minimizar la perdida de calidad en cuantizaciones de baja precision. El repositorio incluye multiples variantes de cuantizacion (desde alta precision hasta niveles muy comprimidos) para adaptarse a distintos presupuestos de VRAM. El tamano total del repositorio es de 52,7 GB, lo que refleja la suma de todas las variantes.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento general e instrucciones complejas heredadas de Mistral Small Instruct 2409.
- Generacion de codigo y tareas de programacion.
- Capacidades matematicas y de razonamiento de nivel medio-alto propias de un modelo de 22B.
- Respuestas sin los filtros de rechazo habituales del modelo original (comportamiento "uncensored" / "abliterated").
- Soporte de tool calling y function calling heredado de la base instruct (no verificado especificamente en esta modificacion).
- Capacidades de agente y razonamiento multi-paso (heredadas, no verificadas tras la modificacion).
- Capacidad multilingue limitada: el repositorio solo declara ingles, aunque la base Mistral soporta varios idiomas.
- No dispone de vision ni audio segun la informacion disponible.

## Casos de uso
- Investigacion sobre alineacion y seguridad: permite estudiar como la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas en comparacion con el modelo original, en un entorno controlado de laboratorio.
- Evaluacion de robustez de filtros: util para medir la eficacia de mecanismos de seguridad y comprender que tipos de peticiones dejan de rechazarse tras la modificacion.
- Inferencia local en hardware de consumo: las cuantizaciones GGUF permiten ejecutar un modelo de 22B en GPUs consumer con suficiente VRAM, usando llama.cpp u Ollama.
- Experimentacion con pipelines de generacion creativa sin restricciones: escritura de ficcion, guiones o contenido donde los filtros del modelo base resultan limitantes, siempre bajo responsabilidad del investigador.
- Pruebas de red teaming: generacion de respuestas adversarias para evaluar sistemas de moderacion y clasificadores de seguridad.
- Desarrollo de prototipos de asistentes conversacionales en ingles con contexto largo (heredado de la base de 128K), desplegables en local mediante Ollama.
- Benchmarking de tecnicas de cuantizacion imatrix: comparacion de la degradacion de calidad entre distintas precisiones GGUF sobre una base modificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 45-50 GB en FP16; alrededor de 24 GB en cuantizacion Q8; 14-16 GB en Q4_K_M; 10-12 GB en Q3; y en torno a 8 GB en Q2. Estas cifras son estimaciones basadas en los 22,2B parametros y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: A100 40/80 GB o H100 para precision completa; RTX 4090 (24 GB) para Q8; RTX 3090, 4080 o 4090 para Q4/Q5.
- Cabe en GPU consumer: si, en cuantizaciones Q4 o inferiores en GPUs de 16-24 GB (RTX 4080, 4090, 3090). En GPUs de 8-12 GB solo con cuantizaciones muy agresivas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia tipo TGI o similares.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Mistral Small 2409 heretic GGUF) | 22,2B | no disponible (base 128K) | mrl | Gated en HF, GGUF | Abliterated, solo ingles |
| Mistral Small Instruct 2409 (original) | 22,2B | 128K | mrl / Apache segun variante | HF | Con filtros de seguridad |
| Mistral NeMo 12B | 12B | 128K | Apache 2.0 | HF | Menor tamano, con alineacion |
| Llama 3.1 8B Instruct | 8B | 128K | Llama 3.1 Community | HF | Menor, con filtros, amplio ecosistema |

La comparativa se limita a caracteristicas estructurales; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- La abliteration elimina o atenua los mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o danino sin advertencia; no es apto para despliegues publicos sin moderacion externa.
- Riesgo elevado de alucinacion, agravado por la modificacion de las capas de alineacion.
- Solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia Mistral Research License (mrl): restringe el uso comercial; revisar los terminos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- No se han verificado las capacidades de tool calling ni de agente tras la modificacion; pueden degradarse respecto a la base.
- La cuantizacion GGUF introduce perdida de precision adicional, especialmente en niveles Q2/Q3.
- No usar en atencion al cliente ni en aplicaciones de cara al publico sin capas de seguridad adicionales.
- Los sesgos del modelo base persisten y pueden amplificarse al eliminar los filtros.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF
- Modelo base de la modificacion: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic
- Mistral Small Instruct 2409 (modelo original de Mistral AI): https://huggingface.co/mistralai/Mistral-Small-Instruct-2409
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
