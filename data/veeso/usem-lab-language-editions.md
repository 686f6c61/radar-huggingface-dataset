# veeso/usem-lab-language-editions

## Resumen

µSEM Lab: language editions es un repositorio de embeddings estaticos multilingues publicado por el desarrollador veeso dentro del proyecto µSEM. No se trata de un modelo generativo, sino de un conjunto de ediciones de embeddings estaticos (model2vec) para italiano, frances, aleman, chino simplificado y espanol, derivadas del modelo base minishlab/potion-multilingual-128M. Cada edicion existe en dos tamanos: 500K (matriz de 8.000 x 64) y 1M (matriz de 16.000 x 64), ambas cuantizadas a int8 por filas.

El proposito del repositorio es servir como carpeta de laboratorio para el issue veeso/esp-agent#110: contiene las diez ediciones candidatas de las que se copian, byte a byte, los modelos de publicacion usem-<size>-<language>. Es decir, es un artefacto intermedio de investigacion, no una release estable. La relevancia actual reside en su orientacion a despliegue embebido: los embeddings estaticos permiten inferencia en microcontroladores y dispositivos con recursos muy limitados, y este repositorio documenta el proceso de alineacion multilingue con metricas por idioma.

La arquitectura no es un transformer generativo, sino un modelo de embeddings estaticos basado en model2vec: una tabla de vectores por pieza de vocabulario sin atencion ni capas profundas. La longitud de contexto no aplica en el sentido habitual, ya que no procesa secuencias autoregresivas; el vocabulario proviene de BERT multilingue uncased y los vectores iniciales de Potion multilingual 128M, recortados a 64 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos (model2vec), tabla de vectores por token, sin atencion |
| Parametros totales | 8.000 x 64 (edicion 500K) y 16.000 x 64 (edicion 1M) valores, cuantizados a int8 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo autoregresivo; el vocabulario proviene de BERT multilingue uncased) |
| Tipos de cuantizacion | int8 por filas (int8-row); el formato packed.bin almacena la matriz empaquetada |
| Idiomas soportados | it, fr, de, zh, es |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors), packed.bin, tokenizer.json, config.json, recipe.json, reference.json, plan.json, manifest.json |

## Arquitectura y entrenamiento

Cada edicion es un modelo de embeddings estaticos de tipo model2vec: una tabla de vectores de 64 dimensiones por pieza de vocabulario, sin capas de atencion ni mecanismo contextual. El vocabulario se toma de BERT multilingue uncased; las filas iniciales provienen de Potion multilingual 128M, recortadas a 64 valores. Posteriormente se alinean a los vectores de µSEM-1M-en sobre el texto paralelo del dataset del idioma correspondiente mediante regresion ridge, seguida de alineacion con Adam y, opcionalmente, un paso contrastivo.

Para cada tamano se ejecutaron doce variantes de entrenamiento: 20, 30, 45 o 60 epocas de alineacion, combinadas con ningun paso contrastivo o uno de uno o tres epocas. La seleccion se hizo sobre validacion y queda registrada en runs.jsonl; runs-grid*.jsonl contiene rejillas anteriores del piloto italiano y runs.before-it-retrain.jsonl el log previo al reentrenamiento del italiano sobre el dataset final. El empaquetado lo genera esp-agent-pack (commit 577171a57bcde60c40228ac17c1ec14d73007c4b, version de imagen 3) y manifest.json guarda el SHA-256 de cada fichero y el tamano de cada imagen.

## Capacidades

- Generacion de embeddings estaticos por token o secuencia para tareas de similitud, recuperacion y clasificacion ligera.
- Alineacion cross-lingue con el espacio de embeddings de µSEM-1M-en, lo que permite comparar representaciones entre idiomas.
- Soporte de cinco idiomas: italiano, frances, aleman, chino simplificado y espanol.
- Orientado a inferencia embebida: el formato packed.bin y la cuantizacion int8 permiten ejecucion en microcontroladores (se documentan mediciones en ESP32-S3 en el fichero board.json de cada repositorio de modelo).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo de representacion.
- Tokenizador propio incluido (tokenizer.json) derivado del vocabulario de BERT multilingue uncased.

## Casos de uso

- Busqueda semantica en dispositivos embebidos: el modelo permite calcular similitudes entre consultas y documentos en un ESP32-S3 o microcontrolador similar, sin GPU ni conexion a la nube, gracias a la matriz int8 de 8.000 x 64 o 16.000 x 64.
- Clasificacion de intenciones en asistentes de voz locales: con embeddings estaticos de baja latencia se puede entrenar un clasificador lineal por encima de las representaciones para enrutar comandos en italiano, frances, aleman, chino o espanol.
- Deduplicacion y agrupamiento de textos multilingues: la alineacion cross-lingue con µSEM-1M-en facilita agrupar documentos equivalentes en distintos idiomas dentro de un pipeline de ingestion de datos.
- Filtrado de contenido en el borde (edge computing): un modelo de 64 dimensiones por token cabe en memoria de dispositivos con pocos cientos de kilobytes, lo que permite descartar contenido irrelevante antes de enviarlo a un servidor.
- Prototipado rapido de sistemas de recuperacion (RAG) en entornos con recursos limitados: sirve como retriever inicial o como capa de reranking barata antes de un modelo mayor.
- Evaluacion comparativa de calidad de embeddings por idioma: los ficheros de scores permiten reproducir la comparacion entre las ediciones de 500K y 1M y entre idiomas sobre los mismos casos de validacion y test.

## Benchmarks y rendimiento

Los scores publicados no son benchmarks generativos clasicos (MMLU, HumanEval, GSM8K), sino metricas de routing, acciones incorrectas y Hit@3 sobre los casos reservados de cada idioma, comparadas con el rendimiento del ingles en los mismos casos.

| Idioma | Tamano | Split | Routing | Acciones incorrectas | Hit@3 | Hit@3 en ingles, mismos casos |
|---|---|---|---|---|---|---|
| it | 500K | validation | 0,188 | 10 | 0,576 | 0,622 |
| it | 1M | validation | 0,179 | 9 | 0,583 | 0,626 |
| it | 500K | test | 0,188 | 14 | 0,615 | 0,633 |
| it | 1M | test | 0,174 | 13 | 0,597 | 0,658 |
| fr | 500K | validation | 0,181 | 12 | 0,554 | 0,622 |
| fr | 1M | validation | 0,193 | 13 | 0,543 | 0,626 |
| fr | 500K | test | 0,189 | 14 | 0,613 | 0,633 |
| fr | 1M | test | 0,189 | 16 | 0,581 | 0,658 |
| de | 500K | validation | 0,171 | 8 | 0,504 | 0,622 |
| de | 1M | validation | 0,166 | 10 | 0,529 | 0,626 |
| de | 500K | test | 0,167 | 12 | 0,548 | 0,633 |
| de | 1M | test | 0,161 | 14 | 0,577 | 0,658 |
| zh | 500K | validation | 0,209 | 13 | 0,525 | 0,622 |
| zh | 1M | validation | 0,207 | 13 | 0,525 | 0,626 |
| zh | 500K | test | 0,197 | 26 | 0,618 | 0,633 |
| zh | 1M | test | 0,195 | 26 | 0,627 | 0,658 |
| es | 500K | validation | 0,179 | 17 | 0,594 | 0,622 |
| es | 1M | validation | 0,181 | 16 | 0,579 | 0,626 |
| es | 500K | test | 0,190 | 20 | 0,609 | 0,633 |
| es | 1M | test | 0,197 | 17 | 0,611 | 0,658 |

Los scores de test se midieron una sola vez. Las mediciones en ESP32-S3 estan en board.json de cada repositorio de modelo. El split de test de cada dataset fue revisado unicamente por una IA (Claude Opus 5.5).

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la edicion de 500K ocupa 8.000 x 64 valores int8 (unos 512 KB) y la de 1M, 16.000 x 64 valores int8 (unos 1 MB), sin contar metadatos ni tokenizador.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU, microcontroladores y dispositivos embebidos.
- Cabe en cualquier GPU de consumo, e incluso en hardware sin GPU; el caso de uso declarado incluye ESP32-S3.
- Opciones de despliegue: libreria model2vec, formato packed.bin consumido por esp-agent-pack, y safetensors para integraciones basadas en esa libreria. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles de forma agregada; las mediciones por placa estan en board.json de cada repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veeso/usem-lab-language-editions | 8.000 x 64 o 16.000 x 64 (int8) | no aplica | it, fr, de, zh, es | MIT | Hugging Face (repositorio de laboratorio) |
| minishlab/potion-multilingual-128M | 128M (modelo base) | no disponible | multilingue | no disponible en la informacion proporcionada | Hugging Face |
| µSEM-1M-en | 16.000 x 64 segun la model card | no aplica | ingles | no disponible en la informacion proporcionada | Referenciado en la model card |

La comparativa con alternativas de la misma categoria (embeddings estaticos multilingues para despliegue embebido) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es una release: es una carpeta de laboratorio con las ediciones candidatas de las que se copian los modelos usem-<size>-<language>; no debe tratarse como modelo estable de produccion.
- No genera texto: es un modelo de embeddings estaticos, sin capacidad de razonamiento, codigo, matematicas ni tool calling.
- El split de test de cada dataset fue revisado unicamente por una IA (Claude Opus 5.5), lo que limita la confianza en las metricas de test.
- Los scores de test se midieron una sola vez, sin repeticion ni intervalos de confianza.
- El rendimiento en los idiomas soportados es inferior al del ingles en los mismos casos (por ejemplo, Hit@3 en test para de 500K es 0,548 frente a 0,633 en ingles).
- El chino presenta un numero elevado de acciones incorrectas en test (26 en ambas ediciones), superior al resto de idiomas.
- La licencia del modelo es MIT, pero la model card remite a las fichas de los datasets para las licencias de los datos; es necesario revisarlas antes de un uso comercial.
- No se documentan sesgos especificos ni tasas de alucinacion; al no ser generativo, el riesgo de alucinacion no aplica en el sentido habitual, pero la calidad de los embeddings depende del corpus de alineacion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veeso/usem-lab-language-editions
- Modelo base: https://huggingface.co/minishlab/potion-multilingual-128M
- Issue de referencia: https://github.com/veeso/esp-agent/issues/110
- Logotipo del proyecto: https://usem.veeso.dev/logotype-200.png
- Dataset italiano: https://huggingface.co/datasets/veeso/usem-corpus-it
- Dataset frances: https://huggingface.co/datasets/veeso/usem-corpus-fr
- Dataset aleman: https://huggingface.co/datasets/veeso/usem-corpus-de
- Dataset chino: https://huggingface.co/datasets/veeso/usem-corpus-zh
- Dataset espanol: https://huggingface.co/datasets/veeso/usem-corpus-es
