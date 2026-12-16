# oaica/oaica-35b-a3b-malay-vision

## Resumen

`oaica/oaica-35b-a3b-malay-vision` es un repositorio de pesos de un modelo multimodal (texto y vision) de 35.000 millones de parametros totales con 3.000 millones activos, segun se deduce de la nomenclatura "35b-a3b" y del nombre del fichero de pesos `kat_malay35b_vision.pqm`. Lo publica la organizacion `oaica`, asociada a BizTransit Sdn Bhd, y esta orientado a tareas en malayo con capacidad de vision.

El repositorio se encuentra marcado como **superseded**: la model card indica que se conserva unicamente por trazabilidad de enlaces y que su contenido es byte a byte identico (verificado por sha256) al del repositorio canonico. No es, por tanto, la ubicacion recomendada para trabajo nuevo, y ademas carece del build en bf16 que si ofrece el repositorio canonico.

Su relevancia practica es limitada: no hay pipeline declarado, no se listan idiomas, no hay descargas ni likes, y la licencia es propietaria (`biztransit-proprietary`) con un formato de contenedor `.oqm` y un motor de inferencia `oaica` tambien propietarios. La mayor parte de los datos tecnicos habituales (contexto, cuantizaciones, dataset de entrenamiento, benchmarks) no esta disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura "a3b" sugiere mezcla de expertos, sin confirmar) |
| Parametros totales | 35.000 millones (inferido del nombre del modelo) |
| Parametros activos | 3.000 millones (inferido del sufijo "a3b") |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye un fichero `.pqm`) |
| Idiomas soportados | No disponibles (el nombre indica malayo) |
| Licencia | Propietaria: `biztransit-proprietary` (pesos base bajo Apache-2.0 segun la model card) |
| Formato de pesos | Contenedor `.pqm`; el repositorio canonico anade build bf16 |
| Tamano del repositorio | 40,8 GB |
| Modalidad | Texto y vision (segun el nombre y el fichero `kat_malay35b_vision.pqm`) |
| Fecha de creacion | 2026-08-26 |
| Ultima actualizacion | 2026-12-16 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna mas alla de lo que sugiere el identificador del modelo: un diseno de tipo mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que situaria el coste de inferencia en el orden de un modelo denso de 3.000 millones. No se confirma el tipo de bloque (transformer, hibrido o SSM), ni el mecanismo de atencion, ni si existe un codificador visual dedicado pese a la etiqueta "vision".

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de texto frente a imagen), ni sobre fases de ajuste como SFT, RLHF o DPO. La model card se limita a documentar el estado de repositorio obsoleto, las sumas de verificacion sha256 y el regimen de licencias. Cualquier afirmacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, cuantizacion nativa) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto en malayo, segun la orientacion indicada por el nombre del modelo.
- Procesamiento de imagenes y entrada multimodal, segun la etiqueta "vision" del identificador y del fichero de pesos.
- Razonamiento y generacion de codigo: no disponible, no hay documentacion al respecto.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; no se declara lista de idiomas.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Procesamiento documental en malayo: extraccion de campos de facturas, formularios y documentos escaneados combinando OCR implicito en el modulo de vision con generacion de texto estructurado en malayo. Es el escenario mas coherente con la combinacion de vision y especializacion linguistica del modelo.
- Atencion al cliente en malayo: conversaciones multi-turno con entrada de imagenes (capturas de pantalla, comprobantes de pago) para resolver incidencias. La viabilidad depende de la longitud de contexto, que no esta documentada.
- Moderacion de contenido multimodal: clasificacion de imagenes y texto asociado en plataformas con audiencia malayoparlante, aprovechando que el modelo procesa ambas modalidades en un unico pase.
- Digitalizacion de archivo historico: transcripcion y resumen de documentos escaneados en malayo para su indexacion posterior en sistemas de busqueda.
- Asistente de campo con entrada visual: aplicaciones donde el usuario fotografia un objeto o etiqueta y recibe explicaciones o instrucciones en malayo, por ejemplo en comercio minorista o soporte tecnico.
- Evaluacion comparativa de modelos regionales: uso en investigacion para medir el rendimiento de un modelo de 35.000 millones con 3.000 millones activos en tareas de vision y lengua malaya frente a alternativas multilingues.
- Integracion en pipelines propietarios: despliegue mediante el motor `oaica` en entornos donde ya se use el contenedor `.oqm`; no es adecuado para stacks abiertos basados en vLLM, llama.cpp u Ollama mientras no se publique un formato estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 40,8 GB, lo que corresponde aproximadamente a pesos en precision de 16 bits para 35.000 millones de parametros. En bf16 harian falta del orden de 70-80 GB de VRAM contando cache KV y overhead; con cuantizacion a 8 bits, unos 35-40 GB; a 4 bits, unos 18-22 GB. Estas cifras son estimaciones basadas en el tamano del repositorio, no datos publicados.
- GPU recomendadas: para bf16, A100 80 GB, H100 80 GB o dos GPU de 48 GB. Para cuantizacion de 4 bits, una RTX 4090 de 24 GB o una A6000 de 48 GB serian suficientes en terminos de memoria.
- Cabe en GPU de consumo: probablemente si, en configuraciones cuantizadas a 4 bits sobre GPU de 24 GB, siempre que el motor `oaica` soporte dicha cuantizacion, extremo no documentado.
- Opciones de despliegue: el formato `.pqm` y el motor `oaica` son propietarios. No hay constancia de soporte en vLLM, TGI, llama.cpp, Ollama ni transformers. El repositorio canonico ofrece un build bf16, pero no se especifica si es compatible con herramientas estandar.
- Latencia y throughput: no disponibles. Al tratarse de un modelo con 3.000 millones de parametros activos, el coste por token deberia aproximarse al de un modelo denso de ese tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No hay datos de benchmarks ni especificaciones completas que permitan una comparacion cuantitativa fiable. A titulo orientativo, se comparan dimensiones estructurales:

| Modelo | Parametros totales / activos | Contexto | Licencia | Formatos disponibles |
|---|---|---|---|---|
| oaica-35b-a3b-malay-vision | 35B / 3B (inferido) | No disponible | Propietaria (`biztransit-proprietary`) | `.pqm` (canonico: tambien bf16) |
| Qwen2.5-VL-32B | 32B denso | 128K | Apache-2.0 | safetensors, GGUF (comunidad) |
| Gemma 3 27B | 27B denso | 128K | Gemma Terms of Use | safetensors, GGUF (comunidad) |
| Llama 3.2 Vision 11B | 11B denso | 128K | Llama Community License | safetensors, GGUF (comunidad) |

La diferencia principal no es de rendimiento, que no se puede evaluar, sino de ecosistema: los modelos de la tabla publican pesos en safetensors con soporte amplio en transformers, vLLM y llama.cpp, mientras que este repositorio depende de un contenedor y un motor propietarios y esta marcado como obsoleto.

## Limitaciones y advertencias

- Repositorio superseded: no recibira actualizaciones y no es la ubicacion canonica. Cualquier uso nuevo debe apuntar al repositorio canonico.
- Licencia propietaria: los pesos base se declaran bajo Apache-2.0, pero el formato `.oqm`, el empaquetado y el motor de inferencia `oaica` son propiedad de BizTransit Sdn Bhd y no estan cubiertos por Apache-2.0. El uso comercial requiere revisar el fichero `NOTICE`.
- Dependencia de un motor propietario: sin soporte documentado en herramientas abiertas, lo que dificulta la auditoria, el despliegue en infraestructura propia y la portabilidad.
- Ausencia total de documentacion tecnica: sin contexto, sin lista de idiomas, sin cuantizaciones declaradas, sin dataset ni benchmarks. No es posible evaluar el modelo antes de desplegarlo.
- Riesgo de alucinacion: no evaluado; no hay datos de fiabilidad en tareas de vision ni de generacion.
- Sesgos: no documentados. Un modelo especializado en malayo puede presentar un rendimiento muy inferior en otros idiomas, pero no se ha publicado ninguna medicion.
- Fecha de creacion posterior a la ultima actualizacion disponible en el contexto habitual de evaluacion: conviene verificar la vigencia del repositorio canonico antes de adoptarlo.
- Sin senales de adopcion: cero descargas y cero likes en el momento de la consulta, lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
- Aviso de licencia (NOTICE): https://huggingface.co/oaica/oaica-35b-a3b-malay-vision/blob/main/NOTICE
- Repositorio canonico referenciado en la model card: https://huggingface.co/oaica/oaica-35b-a3b-malay-vision
