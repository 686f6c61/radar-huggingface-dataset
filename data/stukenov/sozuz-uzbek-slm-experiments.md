# stukenov/sozuz-uzbek-slm-experiments

## Resumen

Sozuz-uzbek-slm-experiments es un repositorio experimental publicado por el usuario stukenov en Hugging Face, orientado al desarrollo de modelos de lenguaje de pequeno tamano (SLM) para el uzbek. No se trata de un modelo unico y consolidado, sino de un espacio de experimentacion que agrupa artefactos de investigacion: pesos en formato safetensors, tokenizadores BPE entrenados para uzbek y variantes basadas en arquitecturas Llama y OPT. El repositorio tiene un tamano de 8,1 GB y esta marcado como research y experimental, lo que indica que su proposito es la validacion de tecnicas (tokenizacion, tokenizacion BPE especifica, ajuste sobre corpus uzbekos) mas que el despliegue en produccion.

El modelo aborda un problema concreto: la escasez de recursos linguisticos y modelos de lenguaje de calidad para el uzbek, una lengua turquica con mas de 30 millones de hablantes y una representacion limitada en los grandes corpus multilingues. Para ello, el autor entrena sobre datasets especificos del uzbek como tahrirchi/uz-books-v2, wikimedia/wikipedia y Digitaluz/uzbek-language-corpus, y experimenta con tokenizadores BPE adaptados al alfabeto y la morfologia uzbekas.

La relevancia actual del repositorio es limitada pero significativa en su nicho: constituye un punto de partida documentado para investigadores que trabajen en modelos de bajo recursos para lenguas turquicas. No obstante, al ser un repositorio experimental, con cero descargas y cero likes en el momento de la consulta, y con acceso restringido (gated), debe tratarse como material de investigacion y no como un modelo listo para produccion. No se dispone de informacion publica sobre el numero exacto de parametros, la longitud de contexto o los resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variantes Llama y OPT, segun tags) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | uzbek (uz) |
| Licencia | component-specific-terms (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio combina artefactos de dos familias de arquitectura transformer: Llama y OPT, segun los tags declarados. Se incluyen tokenizadores BPE entrenados especificamente para uzbek, lo que sugiere que parte del trabajo experimental se centra en la adaptacion del vocabulario al alfabeto latino uzbeko y a su morfologia aglutinante, un aspecto critico para reducir la fragmentacion de tokens en lenguas turquicas. No se especifica el numero de parametros de cada variante, la profundidad de las capas ni las dimensiones ocultas.

En cuanto a los datos de entrenamiento, los tags referencian tres corpus: tahrirchi/uz-books-v2 (libros en uzbek), wikimedia/wikipedia (Wikipedia en uzbek) y Digitaluz/uzbek-language-corpus (corpus linguistico uzbeko). No se documenta el numero total de tokens procesados, la composicion exacta del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El caracter experimental del repositorio sugiere que el entrenamiento se realizo en fases iterativas de investigacion, sin una model card detallada que documente el proceso.

## Capacidades

- Generacion de texto en uzbek, orientada a tareas de continuacion y generacion libre.
- Entrenamiento de tokenizadores BPE especificos para uzbek, con vocabulario adaptado a la lengua.
- Experimentacion con arquitecturas Llama y OPT sobre corpus uzbekos.
- Soporte de pipeline text-generation en la libreria transformers.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: limitadas al uzbek segun el tag de idioma.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en tokenizacion para lenguas turquicas: el repositorio permite comparar tokenizadores BPE entrenados para uzbek frente a tokenizadores multilingues genericos, midiendo la fragmentacion de tokens sobre corpus como uz-books-v2.
- Generacion de texto en uzbek para prototipos: util para validar rapidamente la calidad de un SLM en tareas de continuacion de texto sobre dominios como literatura o Wikipedia en uzbek.
- Creacion de corpus sinteticos en uzbek: el modelo puede emplearse para aumentar datos de entrenamiento en proyectos de bajo recursos, siempre con revision humana posterior.
- Evaluacion de arquitecturas Llama frente a OPT en lenguas de bajos recursos: el repositorio ofrece variantes de ambas familias para comparar su comportamiento sobre el mismo corpus uzbeko.
- Base para fine-tuning posterior: los pesos en safetensors pueden servir como punto de partida para ajustes supervisados en tareas especificas del uzbek (clasificacion, extraccion, resumen).
- Docencia y formacion: adecuado como ejemplo practico de pipeline completo (tokenizador, dataset, entrenamiento) para cursos sobre NLP en lenguas de bajos recursos.
- Experimentacion con despliegue en transformers: al ser compatible con la libreria y con endpoints, permite probar integraciones en infraestructura de inferencia estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el numero de parametros. El tamano del repositorio (8,1 GB) incluye pesos y tokenizadores de varias variantes, por lo que la VRAM real depende de la variante concreta que se cargue.
- GPU recomendadas: no disponible. Dependera del tamano de la variante seleccionada (Llama u OPT).
- Cabe en GPU de consumo: no determinable sin conocer los parametros; si las variantes son SLM (tipicamente por debajo de 1-2 mil millones de parametros), podrian caber en RTX 3060/4090 con cuantizacion, pero no hay confirmacion.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles. No se publican pesos GGUF, por lo que llama.cpp y Ollama no estan soportados de forma directa sin conversion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sozuz-uzbek-slm-experiments | no disponible | no disponible | uz | component-specific-terms | Gated, experimental |
| Modelos multilingues genericos (p. ej. familia mT5, XLM-R) | variables | variables | multilingue | variables | Publicos |
| SLM especificos para lenguas turquicas | no disponible | no disponible | turquicas | variables | no disponible |

No se dispone de datos publicos de rendimiento ni de parametros para establecer una comparativa cuantitativa rigurosa con alternativas concretas. La comparativa anterior es orientativa y se limita a categorias generales.

## Limitaciones y advertencias

- Repositorio experimental y de investigacion: no esta validado para produccion y carece de model card detallada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita su uso y reproducibilidad.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Licencia component-specific-terms: las condiciones de uso comercial no estan claras y deben revisarse antes de cualquier despliegue.
- Idioma limitado al uzbek: no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinacion: inherente a los SLM entrenados sobre corpus limitados; no se documentan mitigaciones.
- Sesgos potenciales derivados de los corpus de entrenamiento (libros, Wikipedia, corpus linguistico), sin analisis publicado.
- Sin datos de benchmarks, contexto ni parametros: imposible evaluar su calidad frente a alternativas.
- No se publican pesos cuantizados (GGUF), lo que complica el despliegue en entornos de bajos recursos.

## Enlaces

- Hugging Face: https://huggingface.co/stukenov/sozuz-uzbek-slm-experiments
- Dataset tahrirchi/uz-books-v2: https://huggingface.co/datasets/tahrirchi/uz-books-v2
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset Digitaluz/uzbek-language-corpus: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
