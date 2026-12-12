# zelusmeetai/granite-vision-5.0-4b-Q4_0-GGUF

## Resumen

Granite-vision-5.0-4b-Q4_0-GGUF es una cuantizacion en formato GGUF del modelo multimodal ibm-granite/granite-vision-5.0-4b, publicado por el usuario zelusmeetai. El modelo original lo desarrolla IBM dentro de la familia Granite y combina un codificador visual con un modelo de lenguaje de aproximadamente 3.400 millones de parametros, orientado a tareas de comprension de imagen y texto. Esta version concreta aplica una cuantizacion pura Q4_0 sobre los pesos del modelo de lenguaje y mantiene el proyector visual en bf16.

La particularidad de esta publicacion es que todos los bloques de pesos se mantienen en Q4_0 de forma estricta, sin mezclar tipos de cuantizacion. El autor justifica esta decision por la necesidad del backend Qualcomm Hexagon (NPU) de llama.cpp y de sus propias pruebas de GPU, que requieren bloques Q4_0 homogeneos. Los GGUF publicados oficialmente por IBM mezclan otros tipos de cuantizacion, lo que impide su uso directo en esos entornos.

El resultado es un paquete de unos 1,9 GB para el modelo de lenguaje y 1,16 GB para el proyector visual, lo que permite desplegar un modelo de vision-lenguaje en hardware de consumo o en dispositivos con NPU. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador visual + modelo de lenguaje); detalles internos no disponibles |
| Parametros totales | 3.402.836.480 (modelo base, safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro para el modelo de lenguaje; proyector visual en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del modelo de lenguaje | 1.918.383.680 bytes |
| Tamano del proyector visual | 1.164.118.464 bytes |
| Herramienta de cuantizacion | llama-quantize (llama.cpp release b13042) |
| Modelo base | ibm-granite/granite-vision-5.0-4b |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza multimodal: un codificador visual acoplado a un modelo de lenguaje de unos 3.400 millones de parametros. El paquete GGUF separa ambos componentes en dos ficheros, el modelo de lenguaje cuantizado y el proyector visual (mmproj) en bf16, siguiendo la convencion de llama.cpp para modelos de vision.

El proceso de creacion esta documentado con precision: se parte del fichero Q8_0 publicado por IBM (commit ece35908dd121d0c881e24aab3808aac13653b67, SHA-256 df24802d1c3573517abbcea3716ff7c04696bcfe08e756b7de6d6aa6b8d2ce68) y se recuantiza con `llama-quantize --allow-requantize --pure` a Q4_0. El flag `--pure` fuerza que todos los bloques mantengan el mismo tipo, evitando las mezclas habituales de las cuantizaciones estandar. El proyector visual se copia sin modificar desde el repositorio oficial. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Comprension de imagenes y texto: al incluir un proyector visual, el modelo puede procesar entradas multimodales y responder en lenguaje natural sobre el contenido de una imagen.
- Generacion de texto conversacional: la etiqueta `conversational` indica soporte para dialogos multi-turno.
- Inferencia en dispositivo: el formato GGUF y el tamano reducido permiten ejecucion local en CPU, GPU de consumo y NPU Qualcomm Hexagon.
- Compatibilidad con llama.cpp: se integra en el ecosistema de llama.cpp, incluido su backend Hexagon.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructura de despliegue estandar.
- Tool calling, agentes, razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.

## Casos de uso

- Descripcion de imagenes en local: el modelo puede generar descripciones textuales de fotografias o capturas ejecutandose en un portatil con llama.cpp, sin enviar datos a la nube, gracias a sus aproximadamente 1,9 GB de pesos Q4_0.
- Asistencia visual en dispositivos moviles con NPU: el backend Hexagon de llama.cpp permite desplegar el modelo en telefonos o equipos con Snapdragon, usando el Q4_0 puro como formato requerido por el hardware.
- Extraccion de informacion de documentos escaneados: lectura de facturas, tickets o formularios en un pipeline local que combina OCR ligero y el modelo para estructurar los datos extraidos.
- Accesibilidad: generacion de descripciones de imagenes para personas con discapacidad visual en aplicaciones de escritorio, con latencia aceptable en GPU de consumo.
- Moderacion de contenido visual: clasificacion y descripcion de imagenes subidas por usuarios en una plataforma, ejecutando el modelo en servidores modestos o en el borde de la red.
- Prototipado e investigacion: evaluacion rapida de un modelo de vision-lenguaje de ~3,4 B en entornos con recursos limitados, sin necesidad de GPU de datacenter, aprovechando el formato GGUF y la licencia permisiva.
- Pruebas de integracion con llama.cpp: validacion de pipelines de cuantizacion pura Q4_0 y del backend Hexagon en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB para el modelo de lenguaje en Q4_0 y alrededor de 1,2 GB para el proyector visual en bf16; en total, unos 3,1 GB de pesos, mas overhead de contexto y cache KV.
- GPU de consumo: cabe en tarjetas con 4 GB o mas de VRAM, como GTX 1650, RTX 3050, RTX 4060 o superiores; tambien puede ejecutarse en CPU con suficiente RAM.
- GPU de datacenter: A100, H100 y similares no son necesarias; el modelo esta pensado para hardware ligero.
- NPU: soporte mediante el backend Qualcomm Hexagon de llama.cpp, que exige pesos Q4_0 puros como los de este repositorio.
- Opciones de despliegue: llama.cpp (incluido el backend Hexagon), Ollama y otros runners compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| granite-vision-5.0-4b-Q4_0-GGUF (este) | ~3,4 B | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantizacion pura para Hexagon y pruebas de GPU |
| ibm-granite/granite-vision-5.0-4b | ~3,4 B | no disponible | safetensors | Apache-2.0 | Modelo original sin cuantizar |
| ibm-granite/granite-vision-5.0-4b-GGUF | ~3,4 B | no disponible | GGUF mixto (Q8_0 y otros) | Apache-2.0 | Cuantizaciones oficiales con tipos mezclados |
| Otros modelos vision-lenguaje de ~3-4 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision respecto al modelo original; la calidad en tareas visuales finas puede degradarse en comparacion con Q8_0 o bf16.
- El autor advierte que el repositorio fuente de IBM declara Apache-2.0 pero no incluye fichero LICENSE; el fichero incluido aqui es el texto canonico de Apache-2.0 obtenido de apache.org.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No hay informacion sobre sesgos, alineacion ni tasas de alucinacion del modelo base.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion comunitaria.
- El uso en produccion requiere validar la calidad de la cuantizacion Q4_0 frente a alternativas de mayor precision, especialmente en tareas de lectura de texto en imagenes.
- La fecha de creacion indicada (2026-12-11) debe tratarse con cautela.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/zelusmeetai/granite-vision-5.0-4b-Q4_0-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- GGUF oficiales de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b-GGUF
- llama.cpp (repositorio y releases): https://github.com/ggml-org/llama.cpp
- Texto canonico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
