# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF es una cuantizacion en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic, una variante "abliterated" (sin censura) del Mistral Small 3.2 24B Instruct de Mistral AI, publicada por el usuario richardyoung. El modelo base deriva del checkpoint oficial de Mistral y ha sido modificado mediante tecnicas de ablacion ("heretic") para eliminar o atenuar los mecanismos de rechazo, orientado a investigacion sobre alineamiento y comportamiento de modelos.

El checkpoint tiene 23.572.403.200 parametros y se distribuye en un repositorio de 75,5 GB con multiples ficheros GGUF cuantizados, compatibles con llama.cpp y Ollama. Su relevancia radica en que permite ejecutar localmente un modelo de 24B con contexto y capacidades conversacionales, y estudiar como las intervenciones de alineamiento afectan al comportamiento sin necesidad de infraestructura de gran escala.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. La licencia declarada en el Hub es Apache 2.0, aunque las modificaciones del autor deben considerarse como no oficiales y no respaldadas por Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Mistral Small 3.2 24B Instruct, transformer) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | No disponible (no se indica que sea MoE en la informacion proporcionada) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (varias cuantizaciones; calibradas con imatrix segun las etiquetas); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (repo base) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles concretos sobre la arquitectura (numero de capas, dimensiones, tipo de atencion o mecanismos de contexto). El modelo se etiqueta como derivado de Mistral Small 3.2 24B Instruct 2506, por lo que se asume la arquitectura transformer propia de la familia Mistral Small 3.x, sin confirmacion explicita en los metadatos.

Tampoco se proporciona informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo etapas de RLHF o DPO en el modelo original ni en la variante modificada. Lo que si indica la informacion disponible es que se trata de una variante "heretic" y "abliterated", es decir, intervenida para suprimir los mecanismos de rechazo (parece alineado con la literatura sobre ablacion de direcciones de rechazo; se referencia el paper arXiv:2611.17846 en las etiquetas). Las cuantizaciones se etiquetan como "imatrix", lo que indica calibracion con importancia matricial durante la cuantizacion a GGUF.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, etiqueta conversational).
- Formato compatible con endpoints (etiqueta endpoints_compatible).
- Ejecucion local mediante llama.cpp y Ollama (etiquetas gguf, llama.cpp, ollama).
- Orientado a investigacion sobre alineamiento y comportamiento sin filtros (etiquetas heretic, abliterated, uncensored, research).
- Capacidades multilingues limitadas al ingles segun los metadatos (idioma declarado: en).
- No se indica en la informacion disponible soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta a la tasa de respuestas rechazadas, la coherencia y los sesgos, comparandolo con el Mistral Small original en condiciones controladas.
- Evaluacion comparativa de cuantizaciones GGUF: dado que el repo contiene cuantizaciones calibradas con imatrix, sirve para medir el impacto de distintos niveles de cuantizacion en perplejidad y calidad de generacion sobre un modelo de 24B.
- Despliegue local en equipos con GPU consumer: el formato GGUF y la compatibilidad con llama.cpp y Ollama permiten ejecutar el modelo en estaciones de trabajo con una sola GPU de gama alta o incluso con cuantizaciones agresivas en menos VRAM.
- Analisis de robustez de filtros: util para red-team y auditoria de sistemas que integran modelos moderados, identificando que tipos de peticiones pasan a ser respondidas tras la ablacion.
- Generacion de texto en entornos aislados sin conexion: al ejecutarse via llama.cpp u Ollama, puede emplearse en escenarios con requisitos de privacidad y sin acceso a APIs en la nube.
- Docencia y demos tecnicas: permite ilustrar en talleres la diferencia entre un checkpoint alineado y una variante abliterated, asi como el flujo de cuantizacion a GGUF con imatrix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 23,57 mil millones de parametros, las cuantizaciones de 4 bits requieren del orden de 13-15 GB solo para los pesos, mas memoria para el contexto, y las de 8 bits alrededor de 24-26 GB. El tamaño total del repo (75,5 GB) refleja el conjunto de todas las cuantizaciones, no el requisito de una sola.
- GPU recomendadas: por tamaño, el modelo se ejecuta con holgura en A100 40/80 GB y H100 80 GB para cuantizaciones altas; en RTX 4090 (24 GB) son viables cuantizaciones de 4 bits con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 24 GB como RTX 3090 o RTX 4090 con cuantizacion de 4 bits; en tarjetas de 16 GB solo con cuantizaciones bajas y contextos reducidos.
- Opciones de despliegue: llama.cpp y Ollama (segun las etiquetas); tambien compatible con endpoints (endpoints_compatible). No se confirma soporte en la informacion disponible para vLLM o TGI con este formato GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF (este) | 23,57B | No disponible | No disponible | Apache 2.0 | Gated en Hugging Face |
| Mistral Small 3.2 24B Instruct 2506 (original) | 24B (aprox.) | No disponible | No disponible en esta ficha | Apache 2.0 | Publico en Mistral/HF |
| Variante base richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic | No disponible | No disponible | No disponible | Apache 2.0 | Publico en HF |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones cuantitativas con otros modelos de 24B en la informacion proporcionada.

## Limitaciones y advertencias

- La naturaleza "abliterated" o "heretic" implica la supresion deliberada de mecanismos de rechazo; esto puede degradar la coherencia, aumentar la probabilidad de contenido inapropiado o afectar al rendimiento en tareas generales respecto al modelo original.
- Riesgo elevado de alucinacion y de respuestas no verificadas, especialmente fuera de dominio, com0n en modelos de investigacion sin evaluacion publicada.
- Solo se declara ingles como idioma soportado; el rendimiento en castellano u otros idiomas no esta garantizado.
- El repositorio esta gated: el uso requiere aceptar las condiciones en Hugging Face; el acceso y la descarga pueden estar sujetos a revisiones.
- No se han publicado benchmarks que respalden el rendimiento del modelo; cualquier uso en produccion debe validarse internamente.
- Aunque la licencia declarada es Apache 2.0, las modificaciones del autor son no oficiales y no estan respaldadas por Mistral AI; conviene revisar las condiciones del modelo base y del repositorio.
- No se dispone de informacion sobre la longitud de contexto soportada ni sobre latencia, lo que complica planificar despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic
- Paper referenciado en etiquetas: arXiv:2611.17846 (sin URL directa en la informacion proporcionada)
