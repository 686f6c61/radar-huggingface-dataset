# rupanshi-dhanger/climate-stance-detection

## Resumen

Climate-stance-detection es un adaptador LoRA publicado por el usuario rupanshi-dhanger sobre el modelo base unsloth/gemma-3-12b-it-unsloth-bnb-4bit, una version cuantizada a 4 bits del modelo instructivo Gemma 3 de 12.000 millones de parametros de Google DeepMind. El adaptador esta orientado a la generacion de texto y, por su nombre y las etiquetas de idioma (hindi y bengali), parece concebido para la deteccion de posturas (stance detection) en el ambito del cambio climatico en lenguas del subcontinente indio, aunque la model card no documenta explicitamente la tarea ni el conjunto de datos de entrenamiento.

El repositorio tiene un tamano de 0,3 GB, coherente con un adaptador PEFT de rango bajo y no con un modelo completo, y acumula 23 descargas sin ningun like en el momento de la consulta. La libreria declarada es peft y el formato de pesos es safetensors. La licencia heredada es la Gemma License, lo que impone las condiciones de uso de Google sobre cualquier uso derivado.

Se trata de un artefacto de investigacion de nicho, sin benchmarks publicados ni documentacion tecnica mas alla de la plantilla estandar de Hugging Face sin rellenar. Su interes practico es limitado salvo para quien necesite un punto de partida para clasificacion de posturas climaticas en hindi o bengali sobre la base de Gemma 3 12B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Gemma 3 12B instructivo) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 12.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el modelo base Gemma 3 12B soporta contextos largos, pero el valor exacto no se documenta aqui |
| Tipos de cuantizacion | El modelo base esta cuantizado a 4 bits (bnb-4bit); el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Hindi (hi) y bengali (bn) segun las etiquetas; el modelo base es multilingue |
| Licencia | Gemma License |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante PEFT 0.21.2 sobre Gemma 3 12B en su variante instructiva cuantizada a 4 bits con bitsandbytes, tal como indica el identificador del modelo base (unsloth/gemma-3-12b-it-unsloth-bnb-4bit). La tecnica LoRA congela los pesos del modelo base e inyecta matrices de bajo rango en determinadas capas, de modo que el repositorio solo almacena esos deltas y no los 12.000 millones de parametros completos. Esto explica el tamano de 0,3 GB del repositorio.

No se dispone de informacion sobre el conjunto de datos de entrenamiento, el numero de tokens, la composicion del corpus, el rango y alpha del adaptador, la tasa de aprendizaje ni si se emplearon tecnicas de alineacion adicionales como RLHF o DPO. La model card mantiene los campos de la plantilla sin rellenar ("More Information Needed") en todas las secciones de detalles, datos y procedimiento de entrenamiento. Tampoco se documenta ninguna innovacion tecnica propia mas alla del uso de LoRA y la cuantizacion a 4 bits del modelo base.

## Capacidades

- Generacion de texto conversacional heredada de Gemma 3 12B instructivo.
- Clasificacion de posturas (stance detection) presumiblemente orientada al ambito climatico, segun el nombre del repositorio, aunque no se documenta formalmente.
- Procesamiento de hindi y bengali como idiomas objetivo declarados.
- Capacidades multilingues adicionales heredadas del modelo base, no verificadas para este adaptador.
- Razonamiento y conocimiento general del modelo base, potencialmente degradados o desplazados por el ajuste fino.
- No se documenta soporte de tool calling, function calling, uso agentico ni modo de razonamiento explicito para este adaptador.

## Casos de uso

- Clasificacion de posturas climaticas en hindi y bengali: el adaptador puede emplearse para etiquetar textos (noticias, redes sociales, declaraciones publicas) segun su posicion frente al cambio climatico, que es la tarea que sugiere su nombre.
- Monitorizacion de discurso publico en medios regionales: analisis por lotes de articulos en hindi o bengali para detectar narrativas negacionistas o de accion climatica, aprovechando el conocimiento multilingue del modelo base.
- Investigacion en ciencias sociales y comunicacion: etiquetado asistido de corpus para estudios sobre percepcion climatica en el sur de Asia, con revision humana posterior.
- Punto de partida para ajuste adicional: al ser un adaptador LoRA ligero sobre Gemma 3 12B, puede fusionarse o reentrenarse con datos propios de una organizacion que necesite una taxonomia de posturas distinta.
- Moderacion de contenido tematico: deteccion de mensajes con afirmaciones climaticas potencialmente enganosas en comunidades de habla hindi y bengali.
- Prototipado rapido en entornos con recursos limitados: al requerir solo el adaptador y un modelo base cuantizado a 4 bits, permite experimentar con inferencia en una unica GPU de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB, pero la inferencia requiere cargar el modelo base Gemma 3 12B cuantizado a 4 bits, lo que ronda los 7-8 GB de VRAM solo en pesos.
- Con overhead de activaciones y cache KV, se recomienda un minimo de 12-16 GB de VRAM para contextos moderados.
- Cabe en GPUs de consumo como RTX 4090 (24 GB) o RTX 3090 (24 GB); en tarjetas de 16 GB como RTX 4080 puede funcionar con contextos cortos y cuantizacion adicional.
- GPUs profesionales recomendadas para produccion: A100 40/80 GB, H100, L40S, con margen para lotes mayores y contextos largos.
- Opciones de despliegue: transformers con PEFT, vLLM (previa fusion del adaptador), TGI y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF.
- No se dispone de datos de latencia ni throughput medidos para este adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rupanshi-dhanger/climate-stance-detection | 12B (base) + adaptador LoRA | No disponible | Gemma License | Hugging Face, 23 descargas |
| google/gemma-3-12b-it | 12B | No disponible en esta ficha | Gemma License | Hugging Face, ampliamente disponible |
| Adaptadores de clasificacion climaticas sobre modelos abiertos (genericos) | Variable | Variable | Variable | Hugging Face, sin referencia concreta |

No se dispone de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta la tarea exacta, el dataset de entrenamiento ni las metricas, por lo que no es posible verificar la calidad del ajuste fino.
- Riesgo elevado de alucinacion y de clasificaciones inconsistentes al no haber evaluacion publicada.
- Sesgos desconocidos: no se ha documentado el origen de los datos ni posibles sesgos linguisticos o tematicos en hindi y bengali.
- El ajuste fino sobre una unica tarea puede degradar las capacidades generales del modelo base.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar sus terminos antes de cualquier despliegue en produccion.
- El modelo base esta cuantizado a 4 bits, lo que introduce perdida de precision adicional respecto al modelo original en bf16.
- Idioma limitado a hindi y bengali segun las etiquetas; el rendimiento en castellano no esta garantizado ni evaluado.
- Repositorio con muy poca traccion (23 descargas, 0 likes) y sin mantenimiento documentado; la fecha de actualizacion indicada (2026-12-02) resulta anomala y conviene verificarla.

## Enlaces

- Hugging Face: https://huggingface.co/rupanshi-dhanger/climate-stance-detection
- Modelo base: https://huggingface.co/unsloth/gemma-3-12b-it-unsloth-bnb-4bit
- Referencia citada en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental ML: https://mlco2.github.io/impact#compute
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
