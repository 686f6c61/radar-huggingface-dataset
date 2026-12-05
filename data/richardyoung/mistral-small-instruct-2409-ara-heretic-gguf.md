# richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-ARA-heretic-GGUF es una cuantizacion en formato GGUF del modelo Mistral-Small-Instruct-2409-ARA-heretic, publicada por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" (tambien etiquetada como "heretic" y "uncensored") del Mistral Small Instruct 2409 de Mistral AI, es decir, un ajuste que elimina o atenua los mecanismos de rechazo del modelo original mediante tecnicas de abliteration, orientado a investigacion sobre alineamiento y comportamiento de modelos.

El modelo base conserva la arquitectura transformer densa de Mistral Small 2409, con aproximadamente 22.250 millones de parametros totales, y esta empaquetado en formato GGUF para su uso con llama.cpp y Ollama. El repositorio ocupa 37 GB e incluye cuantizaciones generadas con imatrix, una tecnica de cuantizacion que calibra los pesos usando una matriz de importancia para preservar mejor la calidad en precisiones reducidas.

La relevancia de esta ficha radica en su caracter de artefacto de investigacion: el acceso esta restringido (gated) y la licencia es la Mistral Research License (mrl), lo que limita el uso comercial. No es un modelo recomendado para produccion en aplicaciones de cara al usuario sin una evaluacion cuidadosa de sesgos, alucinaciones y cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Small Instruct 2409) |
| Parametros totales | 22.247.282.688 (aprox. 22,25 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con imatrix (multiples niveles de cuantizacion; niveles concretos no disponibles) |
| Idiomas soportados | en (ingles declarado; el modelo base soporta multilingue, pero no se confirma en esta ficha) |
| Licencia | mrl (Mistral Research License) |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo base es una variante abliterated de Mistral Small Instruct 2409. La abliteration es una tecnica que identifica direcciones en el espacio de activaciones asociadas al rechazo de peticiones y las proyecta fuera de los pesos, de modo que el modelo deja de activar respuestas de negativa ante ciertas solicitudes. El resultado es un modelo "uncensored" que responde a un rango mas amplio de prompts, a costa de perder parte del alineamiento de seguridad del modelo original.

La cuantizacion a GGUF se realizo con imatrix, un metodo que estima la importancia de cada peso a partir de activaciones sobre un corpus de calibracion, permitiendo cuantizaciones de 4 y 5 bits con menor degradacion que la cuantizacion uniforme. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de abliteration ni si hubo etapas adicionales de RLHF o DPO en esta variante concreta.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Mistral Small Instruct 2409.
- Razonamiento y respuesta a instrucciones de complejidad media.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de conversaciones multi-turno (pipeline conversational).
- Compatible con endpoints y con llama.cpp/Ollama para despliegue local.
- Comportamiento "uncensored": menor probabilidad de rechazar solicitudes que el modelo original.
- Capacidades multilingues del modelo base no confirmadas en esta variante; el tag de idioma solo declara ingles.
- No se confirma soporte de tool calling, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar como la abliteration altera la distribucion de respuestas y los mecanismos de rechazo, comparando con el modelo original.
- Evaluacion de robustez de filtros: util para probar sistemas de moderacion y clasificadores de contenido frente a modelos sin censura.
- Experimentacion local con llama.cpp u Ollama: el formato GGUF permite ejecutar el modelo en hardware de consumo para pruebas de concepto.
- Analisis de sesgos y toxicidad: sirve como caso extremo para medir la eficacia de pipelines de evaluacion de seguridad.
- Generacion de texto creativo sin restricciones en entornos controlados de investigacion.
- Docencia y divulgacion: ejemplo practico de cuantizacion con imatrix y de tecnicas de abliteration en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 13-15 GB para cuantizacion de 4 bits (Q4_K_M), 16-18 GB para 5 bits y en torno a 45 GB en FP16.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones de 4-5 bits; A100 40/80 GB o H100 para precision completa o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para cuantizaciones agresivas; 24 GB permiten margen para contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Mistral-Small-Instruct-2409-ARA-heretic-GGUF | 22,25 B | no disponible | mrl | GGUF | Variante abliterated, acceso restringido |
| Mistral Small Instruct 2409 (original) | 22 B | 128k (segun modelo base) | Mistral Research/Commercial | safetensors | Modelo alineado de referencia |
| Mistral-Small-Instruct-2409-ARA-heretic (safetensors) | 22,25 B | no disponible | mrl | safetensors | Version sin cuantizar del mismo ajuste |
| Otras variantes abliterated de Mistral Small | ~22 B | variable | variable | GGUF/safetensors | Alternativas de la comunidad con enfoque similar |

## Limitaciones y advertencias

- La abliteration elimina parte del alineamiento de seguridad; el modelo puede generar contenido danino, ofensivo o ilegal.
- Riesgo elevado de alucinacion, especialmente en cuantizaciones de baja precision.
- El tag de idioma solo declara ingles; el rendimiento en castellano no esta garantizado.
- Licencia Mistral Research License (mrl): restringe el uso comercial; revisar los terminos antes de cualquier despliegue productivo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- No apto para aplicaciones de cara al usuario sin moderacion externa y evaluacion de seguridad.
- Sin datos publicados de benchmarks que permitan estimar la degradacion frente al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-ARA-heretic
- Referencia arXiv citada en los tags: arxiv:2611.17846 (no verificable en la informacion disponible)
- Mistral Small Instruct 2409 (modelo original): no disponible en la informacion proporcionada
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Ollama: no disponible en la informacion proporcionada
