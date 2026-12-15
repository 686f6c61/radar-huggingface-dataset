# yevheniikhapilin/mert-gtzan-genre

## Resumen

MERT GTZAN genre classifier es un clasificador de generos musicales publicado por el usuario yevheniikhapilin en Hugging Face. El modelo combina el encoder congelado MERT-v1-95M (desarrollado por m-a-p) con una SVM de kernel RBF estandarizada y normalizada L2, entrenada para distinguir diez generos musicales sobre el dataset GTZAN (marsyas/gtzan). No se trata de un modelo generativo, sino de un pipeline de clasificacion de audio: el encoder extrae representaciones de la senal y la SVM realiza la prediccion final.

El autor declara una precision del 92 % sobre un conjunto de prueba de 100 pistas extraidas de las 1.000 de GTZAN (999 legibles), con particion a nivel de pista en orden de archivo usando `default_rng` con semilla 42. El proyecto se desarrollo con asistencia de OpenAI Codex en Google Colab como parte del Hugging Face Audio Course, por lo que los numeros reportados son mediciones de cuaderno y no un benchmark independiente.

Su relevancia es limitada pero ilustrativa: sirve como ejemplo minimo y reproducible de fine-tuning ligero sobre un encoder de audio preentrenado, y como referencia para tareas de clasificacion musical en diez clases. El repositorio tiene 0 descargas y 0 likes, y el tamano del repo es de 0.0 GB, lo que sugiere que los pesos del encoder no se redistribuyen y solo se almacena el clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder MERT-v1-95M congelado + SVM RBF (L2-normalizada) |
| Parametros totales | 95M en el encoder base; parametros de la SVM no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de hasta 30 s, tres segmentos de 10 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (modelo de audio, no de texto) |
| Licencia | No disponible para el clasificador; el encoder base es CC BY-NC 4.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; el encoder se descarga por separado) |

## Arquitectura y entrenamiento

El modelo emplea el encoder MERT-v1-95M, un transformer preentrenado para representaciones de audio musical, en modo congelado: sus pesos no se actualizan ni se redistribuyen en este repositorio. Sobre las representaciones extraidas se entrena una SVM de kernel RBF estandarizada y normalizada L2 para diez generos musicales. La extraccion de caracteristicas utiliza la media y la desviacion estandar de los estados ocultos en seis capas, calculadas sobre tres segmentos de 10 segundos de audio mono remuestreado a 24 kHz, con relleno de ceros para clips mas cortos.

El entrenamiento se realizo sobre GTZAN: de 1.000 pistas, 999 fueron legibles y se dividieron a nivel de pista en 899 de entrenamiento y 100 de prueba, en orden de archivo y con `default_rng` semilla 42. Todos los segmentos de cada pista se agruparon. El autor advierte que puede haber solapamiento de artistas y grabaciones entre pistas, por lo que la evaluacion no mide generalizacion a artistas completamente nuevos. El desarrollo se llevo a cabo con asistencia de OpenAI Codex en Google Colab para el Hugging Face Audio Course.

## Capacidades

- Clasificacion de audio musical en diez generos (GTZAN).
- Extraccion de embeddings de audio mediante el encoder MERT-v1-95M congelado.
- Procesamiento de clips de hasta 30 segundos en mono a 24 kHz, con relleno de ceros para clips mas cortos.
- Agregacion de caracteristicas por media y desviacion estandar en seis capas y tres segmentos de 10 s.
- Inferencia con PyTorch, Transformers, NumPy y librosa sobre CUDA.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Clasificacion automatica de generos en catalogos musicales: el pipeline permite etiquetar pistas de hasta 30 segundos con una de diez categorias GTZAN, util para prototipos de organizacion de bibliotecas.
- Filtrado previo en pipelines de recomendacion: las etiquetas de genero generadas pueden alimentar un sistema de recuperacion o segmentacion por estilo antes de un modelo de ranking mas costoso.
- Analisis exploratorio de datasets de audio: el modelo sirve para auditar la distribucion de generos en un corpus y detectar etiquetas anomalas.
- Docencia y replicacion de experimentos: es un ejemplo minimo de fine-tuning ligero sobre un encoder congelado, adecuado para cursos de audio y Hugging Face Audio Course.
- Prototipado de clasificadores de audio en entornos con GPU modesta: al congelar el encoder y usar una SVM, el coste de entrenamiento es bajo frente a un fine-tuning completo.
- Validacion de pipelines de extraccion de caracteristicas: la combinacion de seis capas y tres segmentos sirve como referencia para comparar otras estrategias de pooling en tareas de musica.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| audio-classification | GTZAN (marsyas/gtzan) | accuracy | 0.92 |

El autor indica que el clasificador predijo correctamente 92 de 100 etiquetas en el conjunto de prueba. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el encoder MERT-v1-95M tiene 95M de parametros, lo que en precision completa supone del orden de unos pocos cientos de MB de pesos, mas activaciones y el coste de librosa y PyTorch.
- GPU recomendadas: no disponible; el autor indica ejecucion con CUDA, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible; por tamano del encoder es plausible en GPUs de consumo, pero no hay dato confirmado en la informacion proporcionada.
- Opciones de despliegue: inferencia via PyTorch, Transformers, NumPy y librosa ejecutando los scripts `features.py` y `predict.py` del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MERT GTZAN genre classifier (este) | 95M (encoder congelado) + SVM | Hasta 30 s de audio mono a 24 kHz | 0.92 accuracy en GTZAN (autor, no verificado) | Clasificador no disponible; encoder CC BY-NC 4.0 | Hugging Face, repo de 0.0 GB |
| MERT-v1-95M (m-a-p) | 95M | Audio musical | No disponible en esta ficha | CC BY-NC 4.0 | Hugging Face |
| Otros clasificadores GTZAN | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El resultado de 0.92 de accuracy es una medicion de cuaderno de Colab, no un benchmark independiente ni una certificacion.
- La particion de GTZAN puede contener solapamiento de artistas y grabaciones entre pistas; el test no mide generalizacion a artistas nuevos.
- El encoder base MERT-v1-95M tiene licencia CC BY-NC 4.0, lo que restringe el uso comercial del pipeline resultante.
- La licencia del clasificador no esta disponible en la informacion proporcionada.
- Los pesos del encoder no se redistribuyen en el repositorio; es necesario descargarlos por separado.
- El repositorio tiene 0 descargas y 0 likes, y el tamano es de 0.0 GB, lo que indica que los artefactos de pesos del clasificador podrian no estar incluidos o no ser verificables.
- El modelo solo cubre diez generos de GTZAN y entradas de hasta 30 segundos; no es adecuado para generos fuera de ese conjunto ni para clips mas largos sin troceado.
- No hay informacion sobre sesgos, alucinacion (no aplica a un clasificador) ni comportamiento multilingue.

## Enlaces

- Hugging Face: https://huggingface.co/yevheniikhapilin/mert-gtzan-genre
- Encoder base MERT-v1-95M: https://huggingface.co/m-a-p/MERT-v1-95M
- Dataset GTZAN: https://huggingface.co/datasets/marsyas/gtzan
