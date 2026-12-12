# zelusmeetai/Spark-X2.6-4B-abliterated-Q4_0-GGUF

## Resumen

Spark-X2.6-4B-abliterated-Q4_0-GGUF es una cuantizacion GGUF en Q4_0 puro del modelo FrostWolfAI/Spark-X2.6-4B-abliterated, publicada por el usuario zelusmeetai. No se trata de un modelo entrenado desde cero, sino de una reempaquetadura de pesos orientada a un caso de uso muy concreto: el backend Qualcomm Hexagon (NPU) de llama.cpp y las pruebas de auto-verificacion en GPU exigen pesos por bloques en Q4_0, y los GGUF publicados por el autor original mezclan otros tipos de cuantizacion. Esta ficha describe, por tanto, un artefacto de distribucion de 4.112.079.360 parametros (aproximadamente 4,1 mil millones) con un unico fichero de 2.319.075.968 bytes.

El modelo subyacente es un transformer de tipo conversacional de 4B parametros, con la variante "abliterated" que elimina total o parcialmente los rechazos alineados del modelo original. La relevancia de esta publicacion es practica: ofrece un GGUF homogeneo en Q4_0 que puede cargarse en el backend Hexagon de llama.cpp sin conversiones adicionales, lo que simplifica el despliegue en dispositivos con NPU Qualcomm. La licencia declarada es Apache-2.0.

La informacion disponible es escasa: no hay datos sobre arquitectura interna, longitud de contexto, idiomas, benchmarks ni pipeline. Esta ficha recoge lo que consta en la model card y en los metadatos de Hugging Face, y marca explicitamente como "no disponible" todo lo que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base conversacional de tipo transformer, segun tags) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero, "pure Q4_0") |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del fichero | 2.319.075.968 bytes (~2,3 GB) |
| SHA-256 del fichero | df61b51450735d9a99be3a4bf4b505e6b8bc83ed841ae8597a162e52225e1cc0 |
| Modelo base | FrostWolfAI/Spark-X2.6-4B-abliterated-GGUF (revision 7b6b5379aba823cbdbd4c82e737e1086b7ad22f0) |
| Herramienta de cuantizacion | llama-quantize de llama.cpp, release b13042 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base (numero de capas, dimensiones, tipo de atencion, uso de GQA, etc.). Los tags indican que es un modelo conversacional y que el modelo base es de 4B parametros. La variante "abliterated" implica que el modelo original fue modificado para eliminar o atenuar los mecanismos de rechazo aprendidos durante el alineamiento; el metodo concreto de ablacion no se documenta en la informacion disponible.

El proceso de creacion de este artefacto si esta documentado: se parte del fichero Q8_0 del repositorio FrostWolfAI/Spark-X2.6-4B-abliterated-GGUF (SHA-256 11e5a16d58997a13cd8ee3986a4493e5c6e90c116b5483bc7f8559fa26476209) y se re-cuantiza con `llama-quantize --allow-requantize --pure ... Q4_0` usando la release b13042 de llama.cpp. La opcion `--pure` fuerza que todos los pesos por bloques queden en Q4_0, evitando la mezcla de tipos que introducen por defecto otras recetas de cuantizacion. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational".
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o audio: no disponible.
- Despliegue en el backend Qualcomm Hexagon (NPU) de llama.cpp: soportado por el formato Q4_0 puro, que es el requisito de dicho backend.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse mediante la infraestructura de endpoints de Hugging Face.

## Casos de uso

- Despliegue en dispositivos con NPU Qualcomm: el fichero Q4_0 puro esta pensado para cargarse directamente en el backend Hexagon de llama.cpp, lo que permite ejecutar inferencia en la NPU de telefonos y portatiles ARM con Snapdragon sin pasos de conversion intermedios.
- Auto-verificacion en GPU con llama.cpp: el autor menciona que su test de GPU exige pesos Q4_0 por bloques; este GGUF sirve como referencia reproducible para validar kernels de cuantizacion Q4_0 en distintas plataformas.
- Prototipado rapido en local: con ~2,3 GB de peso, el modelo cabe en la memoria de portatiles convencionales y permite iterar sobre prompts y plantillas de chat sin infraestructura dedicada.
- Asistente conversacional de bajo coste: para aplicaciones de chat sencillas donde el presupuesto de VRAM o RAM es limitado, un 4B en Q4_0 ofrece un equilibrio razonable entre calidad y huella de memoria.
- Evaluacion de variantes abliterated: util para investigadores que quieren comparar el comportamiento de un modelo sin alineamiento de rechazo frente a su version original en tareas de generacion libre.
- Base para despliegues en el borde (edge): integrable en aplicaciones moviles o embebidas mediante llama.cpp, con un unico fichero y sin dependencias de servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,3 GB solo para los pesos; con overhead de contexto y buffers de llama.cpp, el consumo realista se situa en torno a 3-4 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede alojar el modelo en Q4_0; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, gamas de entrada y media de NVIDIA y AMD). No se confirma compatibilidad con modelos concretos.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon), y por extension cualquier runtime que consuma GGUF (Ollama, servidores compatibles con llama.cpp). No se confirma soporte de vLLM ni TGI para este fichero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B-abliterated-Q4_0 (este) | 4,11B | no disponible | Q4_0 puro GGUF | Apache-2.0 | Orientado a Hexagon NPU y tests de GPU |
| FrostWolfAI/Spark-X2.6-4B-abliterated-GGUF (origen) | 4,11B | no disponible | Q8_0 y otras mezcladas | Apache-2.0 | Repo del que se parte; pesos no homogeneos |
| Alternativas de 4B en GGUF Q4_0 | no disponible | no disponible | Q4_0 | variable | No se dispone de datos comparativos verificables |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria; los datos de rendimiento del modelo base no se han publicado en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" elimina o reduce los rechazos alineados del modelo original; esto puede producir respuestas ante peticiones que el modelo base rechazaria, con implicaciones de seguridad y cumplimiento normativo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de 4B parametros.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache-2.0 se declara en la model card, pero el repositorio original no incluye fichero LICENSE; el autor de esta cuantizacion anade el texto canonico de Apache-2.0. Conviene verificar la cadena de licencias antes de un uso comercial.
- El modelo base no esta documentado en detalle (arquitectura, datos de entrenamiento, evaluaciones), lo que dificulta evaluar su calidad y sus riesgos en produccion.
- El fichero esta pensado para un caso de uso especifico (Hexagon NPU y tests de GPU); no se garantiza su rendimiento optimo en otros backends.
- No hay datos de benchmarks, por lo que no se puede confirmar la calidad del modelo frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Spark-X2.6-4B-abliterated-Q4_0-GGUF
- Modelo base en Hugging Face: https://huggingface.co/FrostWolfAI/Spark-X2.6-4B-abliterated-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Texto canonico de la licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
