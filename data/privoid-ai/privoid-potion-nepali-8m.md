# Privoid-ai/Privoid-Potion-Nepali-8M

## Resumen

Privoid-Potion-Nepali-8M es un modelo de embeddings estaticos (static embeddings) desarrollado por Privoid-ai, especializado en recuperacion semantica y similitud de frases para nepalí e ingles. Se construye mediante la destilacion del modelo maestro intfloat/multilingual-e5-small a una representacion de bolsa de tokens (bag of tokens) con 8,19 millones de parametros: un vocabulario de 32.000 tokens proyectado a vectores de 256 dimensiones. No ejecuta ningun transformer en inferencia, lo que permite generar embeddings en CPU a velocidades muy superiores a las de un modelo denso equivalente.

El modelo ocupa apenas 7,81 MB en cuantizacion int8 ONNX y 15,63 MB en fp16, lo que lo hace adecuado para entornos de borde (edge AI), navegador via transformers.js y pipelines de RAG con requisitos de latencia y memoria muy estrictos. Su relevancia actual radica en cubrir el hueco de embeddings rapidos y ligeros para nepalí, un idioma con escasa representacion en modelos de recuperacion, manteniendo compatibilidad con el ecosistema sentence-transformers, LangChain, LlamaIndex, Chroma y Qdrant.

La licencia es Apache-2.0, lo que permite uso comercial sin restricciones significativas, y el repositorio incluye formatos safetensors, ONNX y cuantizaciones int8 y fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Static embeddings (model2vec, bolsa de tokens sin transformer en inferencia) |
| Parametros totales | 8.192.000 (8,19 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo estatico sin ventana de atencion; la longitud efectiva depende del tokenizador) |
| Tipos de cuantizacion | int8 ONNX (7,81 MB), fp16 (15,63 MB) |
| Idiomas soportados | en, ne |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, model2vec |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura model2vec: una tabla de embeddings estatica de 32.000 tokens por 256 dimensiones que se consulta directamente y se agrega (pooling) para producir el vector de la frase. No hay capas de atencion ni transformer en tiempo de inferencia, por lo que el coste computacional es proporcional al numero de tokens de la entrada y no al cuadrado de la longitud. El modelo se deriva del maestro intfloat/multilingual-e5-small mediante destilacion, transfiriendo su espacio de representacion a la tabla estatica.

El entrenamiento se realizo sobre pares de traduccion nepalí-ingles procedentes de OPUS-100 y SIB-200, con un protocolo de limpieza que elimino 1.927 pares de entrenamiento cuya texto aparecia en los conjuntos de test o en SIB-200. Los conjuntos de test se separaron por hash antes del entrenamiento y OPUS-100 utiliza su split oficial de test. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (pipeline sentence-similarity).
- Recuperacion bilingue nepalí-ingles: una consulta en ingles puede recuperar documentos en nepalí y viceversa.
- Extraccion de caracteristicas (feature-extraction) para clasificacion, clustering y busqueda semantica.
- Compatibilidad con sentence-transformers, LangChain, LlamaIndex, Chroma y Qdrant como drop-in.
- Ejecucion en navegador via transformers.js y en entornos de borde con ONNX Runtime sin PyTorch.
- Clasificacion de topicos mediante sondas lineales (regresion logistica) sobre los embeddings.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo exclusivamente de representacion.

## Casos de uso

- Busqueda semantica bilingue en atencion al cliente: el modelo permite que una consulta en ingles recupere respuestas en nepalí (y viceversa) con una ventana de contexto efectiva limitada solo por el tokenizador, lo que lo hace adecuado para bases de conocimiento de preguntas frecuentes en centros de soporte con usuarios nepalíes.
- RAG en dispositivos de borde: con 7,81 MB en int8 ONNX y 14.281 frases por segundo en CPU, puede integrarse en aplicaciones moviles o de escritorio que necesiten indexar y recuperar documentos localmente sin conexion a GPU.
- Clasificacion de topicos en corpus nepalíes: los embeddings sirven como caracteristicas para un clasificador logistico (0,765 de accuracy en SIB-200), util para enrutar tickets, moderar contenido o etiquetar noticias en nepalí.
- Deduplicacion y clustering de documentos multilingues: la similitud coseno entre embeddings permite agrupar articulos o registros duplicados en nepalí e ingles con un coste de memoria minimo.
- Indexacion en navegador con transformers.js: el formato ONNX y el tamano reducido permiten ejecutar la busqueda semantica directamente en el cliente, sin enviar datos a un servidor, lo que encaja en aplicaciones con requisitos de privacidad.
- Generacion de candidatos en pipelines de recuperacion de dos etapas: por su velocidad, puede actuar como primera fase de recuperacion (candidate generation) antes de un reranker mas pesado, reduciendo el coste computacional total.
- Filtrado de traducciones en memorias de traduccion: la alta puntuacion en recuperacion nepalí-ingles (MRR@10 de 0,836 en OPUS-100) permite emparejar segmentos de origen y destino en herramientas de gestion terminologica.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index y en la model card son los siguientes (todos marcados como no verificados):

| Tarea | Potion-Nepali fp16 | Potion-Nepali int8 ONNX | intfloat/multilingual-e5-small | minishlab/potion-multilingual-128M |
|---|---:|---:|---:|---:|
| ne-en retrieval (opus-100), MRR@10 (n=1471) | 0,837 | 0,836 | 0,674 | 0,516 |
| SIB-200 npi_Deva -> eng_Latn retrieval, MRR@10 (n=204) | 0,978 | 0,973 | 1,000 | 0,940 |
| SIB-200 topic classification, accuracy (n=204) | 0,760 | 0,765 | 0,819 | 0,740 |

Rendimiento en CPU (frases por segundo, codificacion por lotes de frases de Wikipedia):

| Modelo | Tamano | Frases/s en CPU |
|---|---:|---:|
| Potion-Nepali int8 ONNX | 7,82 MB | 14.281 |
| Potion-Nepali fp16 (model2vec) | 15,63 MB | 38.421 |
| intfloat/multilingual-e5-small (maestro) | no disponible | 226 |

La similitud coseno media entre formatos es de 0,9995 (int8 frente a fp16) y 0,9996 (int8 ONNX frente a fp16), lo que indica una perdida de calidad despreciable por cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo cabe en RAM de cualquier dispositivo (7,81 MB en int8, 15,63 MB en fp16).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Cualquier GPU puede ejecutarlo, pero no aporta ventaja significativa.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU (moviles, Raspberry Pi, navegador).
- Opciones de despliegue: model2vec (StaticModel), sentence-transformers, ONNX Runtime, transformers.js; integrable en LangChain, LlamaIndex, Chroma y Qdrant.
- Latencia y throughput estimados: 14.281 frases/s en int8 ONNX y 38.421 frases/s en fp16 sobre la CPU de referencia del autor; el maestro multilingual-e5-small alcanza 226 frases/s en la misma maquina.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@10 opus-100 (ne-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid-Potion-Nepali-8M | 8,19 M | no disponible | 0,836 (int8) | Apache-2.0 | Hugging Face |
| intfloat/multilingual-e5-small | no disponible | no disponible | 0,674 | MIT (segun el modelo base) | Hugging Face |
| minishlab/potion-multilingual-128M | 128 M | no disponible | 0,516 | no disponible | Hugging Face |

El modelo supera al maestro multilingual-e5-small en recuperacion nepalí-ingles (0,836 frente a 0,674) con un coste computacional tres ordenes de magnitud menor, aunque queda por debajo en clasificacion de topicos (0,765 frente a 0,819) y en recuperacion SIB-200 (0,973 frente a 1,000). Frente a potion-multilingual-128M, el modelo de Privoid es 15 veces mas pequeno y obtiene mejores resultados en las tres tareas evaluadas.

## Limitaciones y advertencias

- Modelo de bolsa de tokens: ignora el orden de las palabras, por lo que "dog bites man" y "man bites dog" producen el mismo vector. No es adecuado para tareas que dependan del orden sintactico.
- Solo soporta nepalí e ingles; otros idiomas caen a piezas de subpalabras y funcionan mal.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver documentos semanticamente proximos pero incorrectos; conviene validar en produccion.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no hay evaluacion independiente.
- La longitud de contexto efectiva no esta documentada; depende de la agregacion de tokens y del tokenizador.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y el aviso de cambios.
- El modelo base intfloat/multilingual-e5-small tiene su propia licencia; verificar compatibilidad en despliegues comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Potion-Nepali-8M
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Perfil del autor: https://huggingface.co/Privoid-ai
- Libreria model2vec: https://github.com/MinishLab/model2vec
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100
- Dataset SIB-200: https://huggingface.co/datasets/Davlan/sib200
- Modelo comparable potion-multilingual-128M: https://huggingface.co/minishlab/potion-multilingual-128M
