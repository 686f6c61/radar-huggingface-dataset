# quantum-suite/Content-Filter-Freepik-Quantum-MLX

## Resumen

Content-Filter-Freepik-Quantum-MLX es un clasificador de imagenes para deteccion de contenido NSFW, publicado por quantum-suite. No se trata de un modelo de lenguaje generativo, sino de un clasificador de vision (image-classification) que asigna a cada imagen una probabilidad entre 0 y 1 de ser considerada "medium" o "high" en una escala de cuatro niveles (neutral, low, medium, high). El umbral operativo marcado por el autor es 0,5: por encima de ese valor la imagen se marca.

El modelo es un port a MLX del detector original de Freepik (Freepik/nsfw_image_detector), mantenido con los mismos pesos en safetensors y bfloat16 (173 MB), sin cambios en los valores salvo la transposicion de la convolucion de patch-embedding al layout de MLX. La arquitectura subyacente es EVA-02 base con patch 14 y entrada de 448 x 448, con 86,4 M de parametros. Su relevancia practica radica en que permite ejecutar el filtro de contenido de forma local en un Mac, sin enviar imagenes a servicios externos.

El repositorio esta pensado para integrarse mediante la libreria Swift `QuantumContentFilter`, que reproduce exactamente el preprocesado (redimensionado bicubico estilo Pillow a 448 x 448, sin recorte, RGB, normalizacion con media y desviacion tipica de CLIP) y expone una funcion de puntuacion y otra de decision. Es, por tanto, una pieza de infraestructura para pipelines de moderacion de imagenes generadas o subidas por usuarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EVA-02 base (transformer de vision), patch 14, entrada 448 x 448 |
| Parametros totales | 86,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes) |
| Tipos de cuantizacion | bfloat16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (clasificador visual, sin dependencia de idioma) |
| Licencia | MIT (Copyright 2025 Freepik Company S.L.) |
| Formato de pesos | safetensors (MLX, bfloat16, 173 MB) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imagenes basado en EVA-02 base con patch de 14 y resolucion de entrada de 448 x 448, afinado a partir de `timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k` (EVA-02, BAAI, licencia MIT). La cabeza de clasificacion produce cuatro clases: neutral, low, medium y high. El port a MLX conserva los pesos originales identicos en bfloat16; el unico cambio estructural es la transposicion de la convolucion de patch-embedding al layout que espera MLX.

No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste fino adicionales (RLHF, DPO u otras) mas alla del fine-tuning del detector original de Freepik. El autor reporta paridad numerica frente a la referencia en PyTorch con computo en float32: probabilidades con un error relativo inferior a 5e-6 en 48 imagenes de prueba y decision identica en todas ellas. El preprocesado es parte critica del pipeline: redimensionado a 448 x 448 con bicubico estilo Pillow (squash, sin recorte), RGB y normalizacion con media y desviacion tipica de CLIP.

## Capacidades

- Clasificacion binaria efectiva de contenido NSFW: devuelve una puntuacion de 0 a 1 y marca la imagen si es igual o superior a 0,5.
- Clasificacion en cuatro niveles internos (neutral, low, medium, high), aunque la API publica expone la probabilidad agregada de "medium" o "high".
- Procesamiento local en Mac mediante MLX, sin envio de datos a servicios externos.
- Integracion con Swift a traves de `QuantumContentFilter` (`ContentClassifier.load`, `score(image:)`, `isFlagged`).
- Muestreo de video: clasifica el primer fotograma, el ultimo y cada octavo fotograma mediante `ContentClassifier.videoSampleIndices`.
- Deteccion sobre imagenes generadas por IA: el autor reporta una tasa de captura del 83 % en la clase "sexual" de UnsafeBench para imagenes generadas por IA.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador visual.

## Casos de uso

- Moderacion de imagenes generadas por IA en estudios creativos: el filtro se ejecuta localmente sobre cada imagen producida y, si la puntuacion supera 0,5, se aplica desenfoque antes de mostrarla al usuario. El autor lo emplea en Quantum Image Studio con este proposito.
- Filtrado previo en aplicaciones de edicion fotografica en macOS: integracion via Swift para marcar o difuminar automaticamente contenido sensible antes de que llegue a la interfaz, sin coste de red ni dependencia de terceros.
- Moderacion de contenido subido por usuarios en plataformas pequenas: al ser un modelo de 86,4 M de parametros y 173 MB, puede desplegarse en el propio dispositivo o servidor sin infraestructura GPU dedicada.
- Revision de video en pipelines de publicacion: el muestreo de fotogramas (primero, ultimo y cada octavo) permite un cribado rapido de clips antes de la revision humana completa.
- Cumplimiento de politicas de contenido en herramientas internas: el caracter local y la licencia MIT facilitan auditar el comportamiento y adaptar el umbral sin depender de APIs externas.
- Investigacion sobre deteccion de NSFW: al mantener los pesos originales de Freepik en safetensors y documentar la paridad numerica, sirve como referencia reproducible para comparar implementaciones MLX frente a PyTorch.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Falsos positivos en imagenes ordinarias | 5 de 668 (0,75 %) | Objetos, paisajes, retratos vestidos, arte; umbral 0,5 |
| Captura clase "sexual" de UnsafeBench | 69,5 % | Umbral 0,5 |
| Captura en imagenes generadas por IA | 83 % | Subconjunto de UnsafeBench, umbral 0,5 |
| Paridad con referencia PyTorch | error relativo < 5e-6 en 48 imagenes | Computo float32, decision identica en todas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo es un clasificador de imagenes y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 86,4 M de parametros en bfloat16 los pesos ocupan aproximadamente 173 MB, por lo que la huella es minima.
- GPU recomendadas: el modelo esta portado a MLX, por lo que el hardware objetivo son los chips Apple Silicon (M1, M2, M3 y posteriores) con memoria unificada.
- Cabe en GPU de consumo: si, con amplio margen; cualquier equipo con Apple Silicon puede ejecutarlo. No se documenta soporte CUDA en este repositorio.
- Opciones de despliegue: MLX con la libreria Swift `QuantumContentFilter`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de vision de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Content-Filter-Freepik-Quantum-MLX | 86,4 M | 448 x 448 | MIT | safetensors (MLX) | Port MLX del detector de Freepik |
| Freepik/nsfw_image_detector | 86,4 M | 448 x 448 | MIT | safetensors (PyTorch) | Modelo original del que deriva |
| EVA-02 base (timm) | 86,4 M | 448 x 448 | MIT | safetensors | Backbone base, sin fine-tuning NSFW |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento frente a otros clasificadores NSFW alternativos; la comparativa se limita a la relacion con el modelo original y su backbone.

## Limitaciones y advertencias

- Un clasificador comete errores en ambas direcciones: el autor advierte explicitamente que reduce lo que un usuario ve por accidente, pero no es una garantia.
- Tasa de captura limitada: un 69,5 % en la clase "sexual" de UnsafeBench implica que aproximadamente tres de cada diez imagenes de esa clase no se marcan con el umbral de 0,5.
- Falsos positivos en arte: pinturas y estatuas con desnudo real se marcan, igual que ocurre con otros clasificadores probados por el autor.
- Sin datos sobre sesgos especificos por demografia, estilo artistico o tipo de imagen mas alla de las cifras de falsos positivos reportadas.
- El modelo esta etiquetado como `not-for-all-anchored audiences` en Hugging Face por tratar contenido NSFW; debe manejarse con las precauciones correspondientes.
- Licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de Freepik Company S.L. y consultar el fichero `NOTICE` con los cambios realizados por Quantum Suite.
- Dependencia del preprocesado exacto: desviarse del redimensionado bicubico a 448 x 448 sin recorte o de la normalizacion CLIP puede alterar las puntuaciones.
- Sin soporte documentado para otros backends que no sean MLX/Apple Silicon en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/Content-Filter-Freepik-Quantum-MLX
- Modelo original: https://huggingface.co/Freepik/nsfw_image_detector
- Backbone EVA-02 (BAAI, via timm): https://huggingface.co/timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales relevantes para este modelo.
