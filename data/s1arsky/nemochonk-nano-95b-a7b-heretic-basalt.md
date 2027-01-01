# s1arsky/NemoChonk-Nano-95B-A7B-Heretic-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-Basalt es un empaquetado en formato Basalt de los pesos del modelo NemoChonk-Nano-95B-A7B-Heretic, publicado por el usuario s1arsky a partir del modelo base synthetic0x/NemoChonk-Nano-95B-A7B-Heretic. El nombre y las especificaciones indican un transformer de mezcla de expertos (MoE) de aproximadamente 95.000 millones de parametros totales con unos 7.000 millones activos por token, en la linea de modelos "Nano" de tipo A7B. El pipeline declarado es image-text-to-text, por lo que admite entrada de imagen y texto.

El modelo arrastra las etiquetas "heretic" y "abliterated", es decir, una variante experimentada de anulacion de rechazo mediante la tecnica de abliteration, y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License. La relevancia tecnica del repositorio esta en el contenedor: un unico fichero `.basalt` de 59.214.119.812 bytes en formato Basalt v2 con expertos enrutados cuantizados en MXFP4, que reduce sustancialmente el peso de los pesos de ~95B a unos 59 GB.

El autor reporta una evaluacion local del 24 de diciembre de 2026: divergencia KL (KLD) frente al modelo original de 0,0049 y una bateria de rechazo en la que 15 de 16 prompts fueron aceptados. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun la nomenclatura 95B-A7B; detalles internos no disponibles |
| Parametros totales | ~95.000 millones (inferido del nombre; no confirmado en la model card) |
| Parametros activos | ~7.000 millones (inferido del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados; el contenedor Basalt v2 permite otras cuantizaciones no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | Basalt v2 (fichero unico `Mistral-5-Nano-Heretic-MXFP4.basalt`); no aplica safetensors ni GGUF en este artefacto |
| Tamano del repositorio | 59,2 GB |
| Peticiones enumeradas | no disponible |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base mas alla del formato de empaquetado. El nombre indica un modelo híbrido de mezcla de expertos con ~95B parametros totales y ~7B activos, pero no se detalla la rejilla de expertos, la dimension de K/V ni metodo de atencion. El formato declarado es Basalt v2, un contenedor propio de s1arsky que almacena los expertos enrutados en MXFP4 y permite empaquetar pesos procedentes de safetensors en un unico fichero con firmas SHA-256 verificables. El fichero unico reportado tiene 59.214.119.812 bytes y SHA-256 `8db68bd0ed94e5f195228580326e751f51a54bc65bf995ca9bfa447272e2ce13`.

En cuanto al entrenamiento, la model card no aporta datos sobre corpus, numero de tokens, etapas de post-entrenamiento (RLHF, DPO o RLVR) ni llaves de control aplicadas. Lo unico que se puede afirmar es que los pesos provienen de una variante "abliterated/heretic" creada por la libreria Heretic, que aplica tecnicas de anulacion de rechazo sobre el modelo base; el autor no documenta el procedimiento exacto ni los parametros de intervencion sobre las capas del modelo. La evaluacion local reporta una divergencia KL de 0,0049 frente al modelo stock y un ratio de aceptacion de 15/16 en la bateria de prompts de rechazo, sin detalles de los prompts usados.

## Capacidades

- Generacion de texto multimodal de entrada: el pipeline declarado es image-text-to-text, por lo que acepta imagenes junto a texto.
- Capacidad conversacional multi-turno y razonamiento, heredada del modelo base, aunque no se documentan benchmarks que la cuantifiquen.
- Comportamiento de rechazo anulado (abliterated): la bateria local de 15/16 prompts de rechazo indica que el modelo tiende a cumplir instrucciones que un modelo alineado rechazaria.
- Posible soporte de tool calling y agentes en funcion del modelo base, no verificado en este repositorio.
- Capacidades multilingues: no documentadas ni declaradas por el autor.
- Capacidad de generacion de codigo y matematicas: no documentada explicitamente, pero coherente con la clase de modelo.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio para medir el impacto de la abliteration en la tasa de rechazo y en la degradacion de capacidades (KLD de 0,0049 reportado) frente al modelo original.
- Redaccion creativa y contenido sensible en entornos controlados: la ausencia de rechazo permite explorar generacion de ficcion, dialogos o narrativa con menos friccion, siempre en un entorno offline y con revision humana.
- Evaluacion de cuantizaciones en formato MXFP4: el fichero Basalt permite medir la degradacion de calidad por cuantizacion respecto a los pesos en alta precision del modelo base.
- Despliegue multimodal en entornos con presupuesto de VRAM: un modelo MoE de ~95B en MXFP4 (~59 GB en disco) puede servirse en una unica GPU de 80 GB, util para prototipos de descripcion de imagenes y VQA internos.
- Investigacion sobre formatos de contenedor: el fichero Basalt v2 con SHA-256 y firma verificable es un artefacto interesante para estudiar distribucion y verificacion de pesos de gran tamano.
- Uso como base para experimentos de red-teaming y deteccion de contenido: analizar respuestas sin rechazo ayuda a construir clasificadores y politicas de filtrado.
- Prototipos de inferencia comparada frente al modelo no modificado: el acuerdo de KLD de 0,0049 permite medir diferencias en la distribucion de salidas con muestreado predictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta dos metricas locales:

| Metrica | Valor | Notas |
|---|---|---|
| Divergencia KL frente al modelo original | 0,0049 | Media de prefijo, resumen de handoff; sin metodologia detallada |
| Bateria de rechazo | 15/16 prompts cumplidos | Prompts no detallados |

No hay datos de MMLU, HumanEval, GSM8K, MMBench ni comparativas publicas con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- El contenedor Basalt ocupa 59,2 GB en disco, por lo que la inferencia requiere al menos ~60 GB de VRAM o menos si el runtime hace descarga parcial por capas. No se dispone de medidas de runtime reales para el formato Basalt.
- En GPUs de 80 GB (A100 80GB, H100 80GB, H200) el 95B en MXFP4 deberia caber con holgura para el modelo, dejando margen para cache KV dependiente del contexto.
- En consumer GPU (RTX 4090 24 GB) el modelo no cabe en una sola tarjeta; requeriria paralelismo de pipeline o descarga por capas, y el soporte de Basalt en runtimes de consumo no esta documentado.
- Opciones de despliegue: el runtime "basalt" es el especifico para este contenedor; otras vias (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas para el formato Basalt v2 en la informacion disponible.
- Latencia y throughput: no disponibles. La arquitectura A7B sugiere un coste por token proximo a un 7B, pero es una inferencia no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-Basalt | ~95B totales / ~7B activos | no disponible | KLD 0,0049 vs original; sin benchmarks publicos | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas |
| synthetic0x/NemoChonk-Nano-95B-A7B-Heretic | ~95B / ~7B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (base model referenciado) |
| Otros MoE abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor declara que es un modelo de investigacion y que la responsabilidad de creacion y de la model card recae en el usuario.
- Abliteration/heretic: la anulacion de rechazo reduce las salvaguardas de seguridad, por lo que no debe usarse en produccion orientada al publico sin un filtro adicional. La bateria de 15/16 cumplidos es una senal de este comportamiento.
- Riesgo de alucinacion: no hay evaluaciones de fidelidad ni de conocimiento factual en la informacion proporcionada; no hay datos que indiquen mejora o deterioro respecto al modelo base.
- Contexto e idiomas: la longitud de contexto y la cobertura linguistica no estan documentadas, por lo que no se pueden garantizar en aplicaciones productivas.
- Licencia: Mistral 5 Ecosystem Open-Weight License; el autor remite a `LICENSE.md`. Se debe revisar antes de uso comercial por si impone condiciones sobre redistribucion o uso derivado.
- Repositorio sin validacion: 0 descargas y 0 likes; no existen pruebas independientes del contenido del fichero ni del SHA-256 publicado por el autor.
- Dependencia del formato Basalt: el fichero unico no es directamente consumible por los runtimes habituales (vLLM, llama.cpp), lo que limita la portabilidad.
- Sin cuantizaciones alternativas documentadas: no se han publicado variantes GGUF o de menor precision en este repositorio; el unico artefacto es MXFP4 en Basalt.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/s1arsky/NemoChonk-Nano-95B-A7B-Heretic-Basalt
- Modelo base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Fichero de pesos: `Mistral-5-Nano-Heretic-MXFP4.basalt` (59.214.119.812 bytes, SHA-256 `8db68bd0ed94e5f195228580326e751f51a54bc65bf995ca9bfa447272e2ce13`)
- Licencia: `LICENSE.md` en el repositorio (Mistral 5 Ecosystem Open-Weight License)
- Paper, blog o demo: no disponibles en la informacion proporcionada
