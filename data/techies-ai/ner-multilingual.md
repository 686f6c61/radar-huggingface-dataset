# techies-ai/ner-multilingual

## Resumen

ner-multilingual es un modelo de reconocimiento de entidades nombradas (NER) multilingue desarrollado por openmasq y redistribuido por Techies Technologies como espejo byte a byte. Se trata de un estudiante destilado de 6 capas de `Davlan/bert-base-multilingual-cased-ner-hrl`, inicializado desde la base Apache-2.0 de mBERT y con el vocabulario WordPiece reducido exclusivamente a caracteres de escritura latina. Con 97,2 M de parametros y 94 MB en formato ONNX int8, esta disenado para ejecutarse en CPU, sin conexion, dentro de la aplicacion de escritorio y el proxy local de OpenMasq, una herramienta de privacidad que redacta datos personales antes de que un prompt abandone la maquina.

El modelo resuelve un problema concreto: la deteccion de entidades personales (PER, ORG, LOC, DATE) en texto multilingue con latencia y huella de memoria reducidas a la mitad respecto a su profesor, manteniendo una puntuacion equivalente en texto reservado. Frente a los 177,3 M de parametros y 178 MB del modelo Davlan, este estudiante ofrece 32,4 ms de latencia en CPU (M1, int8) para 419 caracteres, frente a 59,5 ms del profesor. Soporta seis idiomas europeos: ingles, frances, aleman, espanol, italiano y neerlandes.

La relevancia actual reside en su enfoque de destilacion con triple termino (KL contra el profesor, entropia cruzada sobre datos anotados y transferencia de estados ocultos) y en la verificacion empirica de que la poda del vocabulario a escritura latina no degrada las predicciones sobre texto latino. Es un modelo especializado, no generalista: su etiquetado es drop-in replacement del profesor (mismo `id2label`, mismo pipeline), lo que facilita su integracion en sistemas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (6 capas, seleccionadas de las 12 de mBERT: bloques 0, 2, 4, 7, 9, 11) |
| Parametros totales | 97,2 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de entrenamiento de 256 tokens con stride 48) |
| Tipos de cuantizacion | int8 ONNX (94 MB); pesos originales en safetensors |
| Idiomas soportados | en, fr, de, es, it, nl (solo escritura latina) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8) |
| Etiquetas | O, B-/I-PER, B-/I-ORG, B-/I-LOC, B-/I-DATE |
| Vocabulario | 70.606 wordpieces (reducido desde 119.547) |
| Modelo base | google-bert/bert-base-multilingual-cased |
| Modelo profesor | Davlan/bert-base-multilingual-cased-ner-hrl |
| Pipeline | token-classification |

## Arquitectura y entrenamiento

El modelo es un estudiante destilado con forma XtremeDistil: conserva 6 de los 12 bloques del encoder de mBERT (los indices 0, 2, 4, 7, 9 y 11, equiespaciados), inicializa una cabeza de clasificacion nueva y retiene todos los wordpieces de escritura latina del vocabulario original. La poda del vocabulario se justifica porque WordPiece es greedy longest-match: si todas las piezas de una palabra latina sobreviven al corte, la segmentacion es identica a la original. Esto se verifico empiricamente: el profesor con el vocabulario podado y sin entrenamiento devuelve predicciones identicas al original en 127 de 127 documentos del Text Anonymization Benchmark.

El entrenamiento combina tres terminos de perdida: (1) divergencia KL contra el profesor con temperatura T=2 sobre cada token real, que preserva la distribucion completa del profesor incluidas sus hesitaciones; (2) entropia cruzada sobre datos con anotacion gold, que comprende 540 documentos del split de entrenamiento de UNER English-EWT (anotacion humana) y 3.000 documentos en prosa anotados por Claude con 0,900 F1 contra el gold humano de UNER y 96% de recall en organizaciones; (3) transferencia de estados ocultos (MSE) sobre los 7 niveles mapeados, incluidos los embeddings, que aporta entre +0,002 y +0,003 F1 sobre la misma receta sin este termino. Los tokens sin anotacion se imitan, no se puntuan como O; los tokens que el profesor lee como fecha se dejan al termino KL, ya que ninguna fuente anota fechas.

El corpus de entrenamiento consta de 65.114 documentos: prosa de Wikipedia en seis idiomas, registros sinteticos y portadores de credenciales generados, mas un 20% mostrado una segunda vez en mayusculas y un 20% en minusculas (aumentacion de Mayhew et al. 2019). Se realizaron 3 epocas, 21.195 pasos, learning rate 5e-5, batch de 16 y ventanas de 256 tokens con stride 48. La concordancia final con el profesor en ventanas reservadas es de 0,957 F1.

## Capacidades

- Reconocimiento de entidades nombradas en seis idiomas europeos: personas (PER), organizaciones (ORG), localizaciones (LOC) y fechas (DATE).
- Clasificacion a nivel de token con esquema BIO, compatible con el pipeline `token-classification` de transformers.
- Ejecucion en CPU sin conexion, disenado para entornos de escritorio y proxies locales.
- Inferencia en formato ONNX int8 con latencia reducida (32,4 ms para 419 caracteres en M1).
- Drop-in replacement del profesor Davlan: mismo `id2label` y mismo pipeline, sin cambios en el codigo de integracion.
- Capacidad multilingue limitada a escritura latina; no cubre chino, arabe, cirilico, japones, coreano, hebreo, bengali ni otros sistemas de escritura no latinos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un modelo discriminativo de etiquetado, no generativo.

## Casos de uso

- Redaccion de datos personales en aplicaciones de escritorio: el modelo detecta PER, ORG, LOC y DATE en prompts antes de que se envien a un servicio en la nube, ejecutandose en CPU y sin conexion dentro de la propia aplicacion. Es exactamente el escenario para el que fue entrenado (OpenMasq).
- Proxy local de privacidad: integrado en un proxy HTTP que intercepta peticiones a APIs de LLM y sustituye entidades por marcadores antes de reenviarlas, con latencia de 32,4 ms por cada 419 caracteres que no anade friccion perceptible al usuario.
- Anonimizacion de documentos legales multilingues: procesa sentencias y expedientes en ingles, frances, aleman, espanol, italiano y neerlandes, con un F1 a nivel de caracter de 0,861 en el corpus TAB (Tribunal Europeo de Derechos Humanos) y 0,682 en UNER English-EWT, ambos texto real reservado.
- Preprocesamiento de datasets para entrenamiento: etiqueta corpus de prosa en seis idiomas para construir conjuntos de datos anonimizados antes de usarlos en fine-tuning de otros modelos, con la ventaja de que el modelo corre en CPU y no requiere GPU dedicada.
- Cumplimiento de RGPD en pipelines de datos: deteccion y enmascaramiento de datos personales en registros, correos y documentos antes de almacenarlos o compartirlos, con un rendimiento de 0,938 F1 en el corpus Nemotron y 0,925 F1 en el conjunto interno de OpenMasq.
- Filtrado de PII en registros de aplicaciones (logs): el modelo puede procesar flujos de logs en tiempo real en CPU, identificando nombres, organizaciones y localizaciones para su redaccion antes de la persistencia o el envio a sistemas de observabilidad.
- Etiquetado de entidades en contenidos web multilingues: procesa resenas, correos y publicaciones de foros (como en UNER) para extraer entidades, aunque con limitaciones en el reconocimiento de marcas corporativas no vistas durante el entrenamiento.

## Benchmarks y rendimiento

Resultados de F1 a nivel de caracter en las categorias que expone el producto (reglas + modelo), sobre corpus reales reservados y benchmarks publicos de PII:

| Corpus | Documentos | Modelo anterior (Davlan) | Este modelo |
|---|---:|---:|---:|
| ai4privacy | 2.000 | 0,827 | 0,825 |
| Gretel | 2.000 | 0,646 | 0,646 |
| Nemotron | 2.000 | 0,928 | 0,938 |
| TAB (real, reservado) | 127 | 0,862 | 0,861 |
| OpenMasq interno | 907 | 0,923 | 0,925 |
| UNER English-EWT (real, reservado) | 634 | 0,674 | 0,682 |

Comparativa directa con el profesor:

| Metrica | Davlan (profesor) | Este modelo |
|---|---:|---:|
| Bloques del encoder | 12 | 6 |
| Vocabulario (wordpieces) | 119.547 | 70.606 |
| Parametros | 177,3 M | 97,2 M |
| ONNX int8 | 178 MB | 94 MB |
| Latencia CPU, 419 caracteres (M1, int8) | 59,5 ms | 32,4 ms |
| Pesos derivados del profesor | — | ninguno |
| Concordancia con el profesor (F1, ventanas reservadas) | — | 0,957 |

En los corpus donde se midio precision por separado (TAB, interno, UNER), esta se situa entre 0,001 y 0,017 por encima de la del profesor; las ganancias son de precision mas que de recall.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta disenado para ejecucion en CPU. En formato int8 ONNX ocupa 94 MB; los pesos en safetensors ocupan aproximadamente 0,1 GB.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU consumer puede ejecutarlo si se desea, pero no es necesario.
- Cabe en cualquier GPU consumer y en CPU de escritorio o portatil; el modelo completo ocupa menos de 100 MB en int8.
- Opciones de despliegue: ONNX Runtime (formato nativo int8), transformers con pipeline `token-classification`, y potencialmente llama.cpp u Ollama no aplican (no es un modelo generativo); vLLM y TGI no estan orientados a este tipo de modelo discriminativo.
- Latencia y throughput: 32,4 ms para 419 caracteres en CPU M1 con int8; el profesor tarda 59,5 ms en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|---|
| techies-ai/ner-multilingual (este) | 97,2 M | No disponible | 6 (solo latin) | Apache-2.0 | safetensors, ONNX int8 | Estudiante destilado, 94 MB int8, 32,4 ms CPU |
| Davlan/bert-base-multilingual-cased-ner-hrl (profesor) | 177,3 M | No disponible | 10 (incluye chino y arabe) | Apache-2.0 | safetensors | 178 MB int8, 59,5 ms CPU, mayor cobertura de idiomas y mejor conocimiento de marcas |
| google-bert/bert-base-multilingual-cased (base) | 177,3 M | No disponible | 104 | Apache-2.0 | safetensors | Modelo base sin cabeza NER; requiere fine-tuning para la tarea |

## Limitaciones y advertencias

- Los sistemas de escritura no latinos han sido eliminados del vocabulario: chino, arabe, cirilico, japones, coreano, hebreo, bengali y cualquier otro sistema no latino se convierten en `[UNK]` y las entidades en ellos no se detectan en absoluto. El profesor cubria diez idiomas, incluidos chino y arabe. Es una decision deliberada para un producto que sirve a seis idiomas europeos, pero descalifica el modelo para cualquier otro uso.
- El conocimiento de marcas es mas debil que el del profesor: nombres de empresas bien formados no vistos durante el entrenamiento (Royal Caribbean, Hobby Lobby, Travelocity, BBC) se reconocen con menos frecuencia; el 70% de caracteres de organizacion en UNER frente al 74% del profesor. Tres ejecuciones de entrenamiento con cinco veces mas organizaciones supervisadas no movieron esa cifra, lo que sugiere que es una propiedad del preentrenamiento de 2018 y no del corpus. Para entity linking sobre texto web, este modelo no es la eleccion adecuada.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede producir falsos positivos y falsos negativos en la deteccion de entidades; la precision es ligeramente superior a la del profesor, pero el recall no mejora.
- Limitaciones de contexto: las ventanas de entrenamiento son de 256 tokens con stride 48; no se especifica la longitud maxima de contexto soportada en inferencia.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; los pesos son un espejo byte a byte de openmasq/ner-multilingual y el credito y los terminos de licencia corresponden a los autores originales.
- Es un modelo discriminativo de etiquetado, no generativo: no soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision ni audio.
- Para produccion: verificar el comportamiento sobre el dominio concreto, especialmente en textos con marcas corporativas o en idiomas fuera de los seis soportados; el rendimiento en Gretel (0,646 F1) es notablemente inferior al de otros corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/techies-ai/ner-multilingual
- Modelo original (openmasq): https://huggingface.co/openmasq/ner-multilingual
- Modelo profesor (Davlan): https://huggingface.co/Davlan/bert-base-multilingual-cased-ner-hrl
- Modelo base (mBERT): https://huggingface.co/google-bert/bert-base-multilingual-cased
- OpenMasq (producto): https://openmasq.com
- Papel de Udagawa et al. 2023 sobre transferencia de estados ocultos: no disponible como enlace directo en la informacion proporcionada
- Papel de Mayhew et al. 2019 sobre aumentacion de datos: no disponible como enlace directo en la informacion proporcionada
