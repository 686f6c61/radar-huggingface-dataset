# yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF es una derivacion no oficial, publicada por el usuario yasono-enpitsu, del modelo Qwen4-35B-A3B de Alibaba Cloud. Se distribuye unicamente en formato GGUF cuantizado (UD-Q4_K_XL) y su proposito es doble: reducir la tasa de rechazos del modelo original (variante "Heretic") y mejorar la coherencia del japones, evitando que se filtren palabras en ingles o chino en las respuestas en ese idioma. El autor la describe como una modificacion personal sin el respaldo de Qwen, Unsloth, OS-Software, Aikimi ni del resto de autores de las obras de las que deriva.

Tecnicamente es un ensamblaje de piezas: parte del GGUF de OS-Software (variante Heretic v2, con capas intermedias alteradas para reducir rechazos), sustituye la capa de salida por la del modelo en japones de Aikimi, aplica el parche `patch_qwen4_ja.py` de mattyatea para bloquear la seleccion de caracteres no JIS, hangul y palabras funcionales chinas, e incorpora a 3,5x el componente de la LoRA multilingue de LPFchan que penaliza palabras inglesas en contexto japones. El resultado es un modelo conversacional bilingue ja/en orientado a inferencia local, con licencia Apache-2.0 y un tamano de repo de 37,1 GB.

La relevancia de esta ficha es acotada: no es un modelo de referencia ni un lanzamiento oficial, sino un ejemplo de "model merging" a nivel de tensores de salida y parches de tokenizer sobre un modelo base. Resulta util para quienes necesiten un modelo Qwen con sesgo japones fuerte y menor tasa de negativas, pero debe tratarse como artefacto experimental sin evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen4 (detalles de atencion y MoE no disponibles en la informacion proporcionada) |
| Parametros totales | 56.376.690.560 (~56,4 mil millones, segun safetensors del modelo base) |
| Parametros activos | El nombre indica "35B-A3B" (aproximadamente 3 mil millones activos), pero el dato no se confirma en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica cuantizacion publicada en este repo) |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards principales + `mmproj-BF16.gguf` opcional para vision) |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado desde cero ni de un fine-tuning clasico, sino de una composicion de artefactos publicados bajo Apache-2.0. El autor no documenta ningun entrenamiento adicional: las modificaciones se aplican sobre pesos ya existentes. Concretamente, se parte del GGUF UD-Q4_K_XL de OS-Software (derivado Heretic v2, con intervencion en capas intermedias), se reemplazan los cuatro tensores de la capa de salida por los del modelo japones de Aikimi, se aplica el parche de tokenizer/logits de mattyatea para impedir la generacion de caracteres fuera del repertorio JIS, hangul y palabras funcionales chinas, y se integra en la capa de salida la correccion de la LoRA multilingue de LPFchan (v2.0) escalada a 3,5x, limitada al componente que penaliza lexico ingles en contexto japones.

El segundo shard del GGUF y el fichero `mmproj-BF16.gguf` (para entrada de imagen) se toman sin cambios de la publicacion de Unsloth. El modelo base declarado es Qwen/Qwen4-35B-A3B. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en esta derivacion, ya que el autor no aporta esos datos y remite a las fuentes originales. La innovacion tecnica reseñable es el enfoque de "output head swapping" combinado con parches de logits y escalado selectivo de una LoRA, una tecnica de bajo coste que no requiere reentrenar el modelo completo.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con reduccion deliberada de mezcla de lexico ingles y chino en respuestas japonesas.
- Razonamiento con modo de pensamiento: las mediciones del autor se realizaron con "pensamiento activado" (etiquetas think), aunque no se detalla el mecanismo.
- Matematicas: el autor reporta 91/100 en MGSM en japones, lo que indica capacidad aritmetica y de razonamiento multilingue razonable.
- Conocimiento general y sentido comun en japones: 96/100 en JCommonsenseQA segun el autor.
- Entrada de imagen: el repo incluye `mmproj-BF16.gguf` de Unsloth, por lo que el modelo es multimodal (vision) si se carga con el proyector correspondiente; el autor advierte que la comprension de imagen no esta suficientemente medida.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Menor tasa de rechazo que el modelo original: es el objetivo declarado de la variante Heretic, aunque el autor no cuantifica la reduccion.
- Multilingue limitado: solo ja y en declarados; el autor indica que otros idiomas no se han medido.

## Casos de uso

- Asistente conversacional en japones para atencion al cliente: el parche de tokenizer y el head japones reducen la aparicion de caracteres chinos y hangul espurios, un problema habitual en modelos multilingues al generar japones; adecuado para respuestas de cara al usuario en ese idioma.
- Generacion de contenido editorial en japones: articulos, resumenes y borradores donde la presencia de palabras en ingles sin traducir rompe el registro; el escalado 3,5x de la correccion LPFchan esta pensado precisamente para este escenario.
- Traduccion y adaptacion EN→JA: al tener cabeza de salida japonesa y penalizacion de lexico ingles, puede emplearse en pipelines de localizacion, siempre con revision humana.
- Razonamiento matematico en japones: con 91/100 en MGSM (muestra de 100, segun el autor), sirve para tutoria o resolucion de problemas aritmeticos explicados en japones en entornos educativos.
- Inferencia local en estaciones de trabajo: al publicarse en GGUF Q4_K_XL (24,7 GB el primer shard), es desplegable con llama.cpp u Ollama en equipos con suficiente VRAM o RAM, sin depender de APIs externas.
- Experimentacion en investigacion sobre alineacion y rechazos: la variante Heretic permite estudiar el comportamiento de modelos con menor tendencia a negarse, en entornos controlados y con revision de seguridad.
- Procesamiento de documentos con imagen (si se carga el `mmproj`): extraccion de texto o descripcion de capturas en japones, con la cautela de que el autor no ha validado esta capacidad.

## Benchmarks y rendimiento

Los unicos datos disponibles son mediciones del propio autor, con 100 preguntas por tarea, pensamiento activado, Strata 0.2.28 y una RTX 5090. No hay comparacion con otros modelos en la informacion proporcionada.

| Tarea | Resultado | Condiciones |
|---|---|---|
| JCommonsenseQA (japones) | 96 / 100 | 100 preguntas, thinking activado, RTX 5090 |
| MGSM (japones) | 91 / 100 | 100 preguntas, thinking activado, RTX 5090 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que la mezcla de idiomas disminuye pero no desaparece, y que contexto largo, vision e idiomas distintos de ja/en no se han medido suficientemente.

## Requisitos de hardware

- VRAM estimada: el shard principal pesa 24,7 GB y el segundo shard completa el GGUF UD-Q4_K_XL; para cargar el modelo completo en GPU se necesitan aproximadamente 25-30 GB de VRAM, mas overhead de contexto y cache KV. El `mmproj-BF16.gguf` anade unos pocos GB si se usa vision.
- GPU recomendadas: RTX 5090 (32 GB) es la que uso el autor; tambien encajan A100 40/80 GB, H100 y RTX 6000 Ada. En GPUs de 24 GB (RTX 4090, RTX 3090) el modelo completo no cabe en VRAM y requiere offloading parcial a RAM.
- Cabe en consumer GPU: si, en RTX 5090 de forma holgada; en RTX 4090/3090 solo con offloading parcial o reduciendo contexto.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF (LM Studio, koboldcpp). El repo esta etiquetado como `endpoints_compatible`. vLLM y TGI no son la via natural para un GGUF de este tipo.
- Latencia y throughput: no disponibles. El autor no publica tokens por segundo ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Este modelo (Heretic v2 + Aikimi + LPFja x3.5) | ~56,4 B totales (3B activos segun nombre) | no disponible | ja, en | Apache-2.0 | GGUF UD-Q4_K_XL | Derivacion no oficial, sesgo japones, menor rechazo |
| Qwen/Qwen4-35B-A3B (base) | ~56,4 B totales | no disponible | multilingue | Apache-2.0 | safetensors y otras | Modelo original de Alibaba Cloud, sin modificaciones |
| unsloth/Qwen4-35B-A3B-GGUF | ~56,4 B totales | no disponible | multilingue | Apache-2.0 | GGUF (varias cuantizaciones) | Cuantizaciones oficiales de Unsloth, sin parches de idioma |
| Aikimi/Qwen4-35B-A3B-JP-GGUF | ~56,4 B totales | no disponible | ja, en | Apache-2.0 | GGUF | Enfocado a japones; aporta la cabeza de salida usada aqui |

No se dispone de datos de rendimiento comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta respaldado por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan. No debe presentarse como version oficial de Qwen4.
- Reduccion deliberada de rechazos: la variante Heretic disminuye la tasa de negativas, lo que incrementa el riesgo de generar contenido inapropiado o danino. El autor recomienda tratar todas las salidas como no fiables y verificarlas.
- Riesgo de alucinacion: no se ha evaluado de forma independiente; las unicas metricas son 100 preguntas por tarea del propio autor, sin intervalos de confianza.
- Mezcla de idiomas mitigada pero no eliminada: el autor lo indica explicitamente; pueden aparecer restos de ingles o chino en respuestas japonesas.
- Contexto largo, vision e idiomas distintos de ja/en no medidos: no hay garantias de comportamiento en esos escenarios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento de Aikimi incluyen JaQuAD (CC BY-SA 3.0, derivado de Wikipedia japonesa), lo que puede imponer obligaciones de atribucion o share-alike sobre obras derivadas; conviene revisar `notices/NOTICE-Aikimi.txt` antes de un despliegue comercial.
- Calidad de cuantizacion: solo se publica UD-Q4_K_XL; no hay versiones de mayor o menor precision, lo que limita el ajuste fino entre calidad y recursos.
- Sin garantias: se distribuye "as-is", sin soporte ni responsabilidad del autor.
- Idiomas: solo ja y en declarados; no se debe asumir competencia en castellano ni en otras lenguas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Version mas reciente indicada por el autor: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Derivado Heretic v2 (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Modelo japones de Aikimi: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche japones de mattyatea: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA multilingue de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
