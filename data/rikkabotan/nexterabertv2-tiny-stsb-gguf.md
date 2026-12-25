# RikkaBotan/NexteraBERTv2-tiny-stsb-gguf

## Resumen

NexteraBERTv2-tiny-stsb-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-tiny-stsb, un encoder derivado de la familia NexteraBERTv2 y ajustado con el dataset STS-B (Semantic Textual Similarity Benchmark). Lo publica RikkaBotan, investigador independiente japones, y su proposito es ofrecer un encoder de clasificacion de texto muy pequeno (34,19 millones de parametros) ejecutable en CPU sin dependencias de PyTorch.

La relevancia de esta publicacion es doble. Por un lado, empaqueta pesos, hiperparametros, tokenizador y cabeza de clasificacion en un unico archivo autocontenido, con seis niveles de cuantizacion que van de F32 (133,9 MiB) a Q4_K_M (28,8 MiB). Por otro, estos archivos no se cargan en llama.cpp ni en `llama-server` porque la arquitectura no es la de un modelo generativo: se ejecutan con el runtime C++ de NexteraBERTv2.cpp o con su binding de Python. El modelo esta pensado para tareas de similitud semantica y ranking de pares de frases en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de la familia NexteraBERTv2 (según el autor, del tipo encoder; arquitectura interna detallada no disponible) |
| Parametros totales | 34.190.739 (según metadatos del Hub) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor de ggml) |

## Arquitectura y entrenamiento

El modelo base RikkaBotan/NexteraBERTv2-tiny-stsb es un encoder ajustado para clasificacion de secuencias, con el dataset STS-B como referencia en el nombre. De la ficha del autor no se desprenden detalles del numero de capas, dimensiones ocultas, regimen de preentrenamiento, volumen de tokens ni uso de RLHF o DPO: esa informacion no esta disponible en el material proporcionado.

La innovacion practica de esta variante es el pipeline de cuantizacion. Solo se cuantizan las matriz de pesos bidimensionales de las capas lineales y la matriz de embeddings; las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos se mantienen en float de 32 bits. Las K-type exigen filas con un multiplo de 256 pesos y, en caso contrario, el autor aplica la regla de llama.cpp de usar el tipo uniforme mas cercano. El runtime C++ cuantiza ademas las activaciones de los tipos cuantizados a 8 bits, lo que explica que todos los tipos cuantizados se ejecuten a la misma velocidad y solo cambien el tamano en disco y la fidelidad.

## Capacidades

- Clasificacion de secuencias y puntuacion de similitud semantica entre pares de frases en ingles.
- Uso como encoder de texto: el ejemplo de la model card llama a `model.logits` con una o dos frases, con la segunda opcional.
- Inferencia en CPU sin PyTorch mediante el runtime C++ `nexterabertv2-cli` o su binding de Python.
- Carga en el modelo PyTorch original a traves del script `python/nexterabert_v2_gguf.py`, que deserializa el archivo y lo descomprime.
- No dispone de generacion de texto autoregresiva, tool calling, razonamiento multi-paso ni agentes.
- No soporta vision, audio ni modo de razonamiento explicito.
- No es multiinglue: solo esta declarado el ingles.

## Casos de uso

- Deduplicacion y agrupacion de titulares o preguntas: pasando pares de frases al modelo se obtiene una puntuacion de similitud que permite construir clusters por umbral, ahorrando revision manual en corpus de noticias o tickets.
- Ranking de resultados de busqueda semantica: el encoder puntua pares consulta-documento y sirve como etapa de re-ranking ligera en pipelines existentes, ejecutable en CPU.
- Sistemas de puntuacion de respuestas en FAQ: el modelo compara la pregunta entrante con las preguntas frecuentes almacenadas y selecciona la mas cercana antes de recuperar la respuesta predefinida.
- Deteccion de duplicados en formularios y bases de clientes: similitud entre nombres de empresa o direcciones normalizadas, con el coste de un encoder pequeno de 34 millones de parametros.
- Clasificacion de pares en CI/CD o procesado batch: al ser un archivo GGUF autocontenido de 28,8 MiB en Q4_K_M y ejecutarse sin PyTorch, se puede desplegar en contenedores ligeros o entornos edge.
- Filtrado de pares de traduccion o parafraseo en corpus de entrenamiento: detection de pares demasiado parecidos o demasiado distintos para ajustar un dataset.
- Tareas docentes e investigacion sobre cuantizacion: compara la fidelidad de los seis formatos frente a fp32 con una evaluacion reproducible de Spearman y similitud coseno.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados por el autor miden la fidelidad de la cuantizacion frente al modelo PyTorch fp32. La metrica es la correlacion de Spearman sobre 500 ejemplos de validacion (multiplicada por 100) y la similitud coseno con las salidas de fp32.

| Tipo de archivo | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 93,14 | - |
| F32 | 93,14 | 1,0000 |
| F16 | 93,14 | 1,0000 |
| Q8_0 | 93,13 | 1,0000 |
| Q6_K | 93,13 | 1,0000 |
| Q5_K_M | 93,14 | 0,9999 |
| Q4_K_M | 93,11 | 0,9998 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

En rendimiento, la model card indica que Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 en latencia de una secuencia, y entre 2,0 y 3,5 veces en lotes de 8, medidos en CPU Core Ultra 7 265K con 18 hilos sobre los encoders English extratiny, small y base.

## Requisitos de hardware

- Inferencia en CPU: es el modo de despliegue previsto por el autor; los archivos se ejecutan con el runtime C++ de NexteraBERTv2.cpp.
- Huella en disco: 133,9 MiB en F32, 69,0 MiB en F16, 38,6 MiB en Q8_0 y Q6_K, 30,5 MiB en Q5_K_M y 28,8 MiB en Q4_K_M.
- VRAM: no aplica en el modo CPU; no se ha publicado una estimacion de VRAM para despliegue en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible; las pruebas publicadas son de CPU.
- Opciones de despliegue: `nexterabertv2-cli` y su binding de Python; los archivos no cargan en `llama-server` ni en `llama-embedding`. Para cargar en PyTorch se ofrece `python/nexterabert_v2_gguf.py`.
- Latencia y throughput: hasta 5,0 veces mas rapido que PyTorch fp32 en Q4_K_M en el equipo de referencia, sin valores absolutos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NexteraBERTv2-tiny-stsb-gguf | 34.190.739 | Clasificacion de secuencias / similitud semantica (STS-B) | GGUF | MIT | Hugging Face |
| NexteraBERTv2-tiny-stsb | No disponible | Clasificacion de secuencias / similitud semantica | Safetensors (no confirmado en el material) | MIT | Hugging Face |
| Modelos tipo BERT tiny (por ejemplo DistilBERT-base o MiniLM-L6) | No disponible en el material | Clasificacion, embeddings, similitud semantica | PyTorch y ONNX | MIT, Apache 2.0 (según el modelo) | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparativa numerica seria.

## Limitaciones y advertencias

- Solo ingles: el material declara exclusivamente el idioma en, sin garantias de calidad en otros idiomas.
- No es un modelo generativo: no produce texto, no admite tool calling ni razonamiento multi-paso; su salida son logits de clasificacion.
- Riesgo de alucinacion: al ser un encoder de clasificacion, el riesgo se traduce en asignaciones incorrectas de similitud o categoria, especialmente en pares ambiguos o con negaciones.
- Sesgos: no se documentan analisis de sesgos, datos de entrenamiento ni procedencia del corpus en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero el autor remite a la model card del modelo base para la justificacion de los terminos.
- Incompatibilidad de despliegue: los archivos GGUF no se cargan en llama.cpp, llama-server ni llama-embedding; cualquier pipeline que los asuma no funcionara.
- Efecto de las activaciones: el runtime cuantiza las activaciones a 8 bits en los tipos cuantizados, por lo que la diferencia frente a fp32 no depende solo de los pesos.
- Longitud de contexto no documentada: no conviene desplegar con secuencias largas sin verificar el comportamiento del tokenizador y del modelo.
- El autor es un investigador independiente: no hay soporte de una organizacion ni garantias de mantenimiento del runtime C++.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-stsb-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-tiny-stsb
- Runtime C++: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafico de latencia: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X: https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
