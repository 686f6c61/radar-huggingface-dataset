# shiwano/matanyone2-gguf

## Resumen

MatAnyone2 GGUF es una conversión al formato GGUF del modelo MatAnyone 2, un sistema de *video matting* (segmentación de primer plano en vídeo) de sujeto único desarrollado por Peiqing Yang, Shangchen Zhou, Kai Hao, Qingyi Tao y Chen Change Loy, presentado en el artículo "MatAnyone 2: Scaling Video Matting via a Learned Quality Evaluator" (arXiv:2512.11782, CVPR 2026). La conversión la publica el usuario `shiwano` para su uso desde [imaging.cpp](https://github.com/shiwano/imaging.cpp), una implementación en C++ basada en ggml que permite ejecutar el modelo sin dependencias de PyTorch.

El modelo recibe un vídeo RGB y una máscara binaria en escala de grises del primer fotograma (255 para el sujeto, 0 para el fondo) y devuelve, para cada fotograma, un mapa alfa en coma flotante en el rango [0, 1] a la resolución original. Su relevancia radica en que lleva el matting de vídeo a un formato GGUF portable de 140.688.160 bytes (aproximadamente 140 MB en precisión f32), ejecutable en CPU mediante una CLI, lo que facilita integrar la extracción de alfa en flujos de posproducción sin GPU ni frameworks de aprendizaje profundo.

El repositorio tiene 35.165.112 parámetros de pesos completos según los metadatos del Hub y ocupa 0,1 GB. La licencia S-Lab 1.0 restringe el uso a fines no comerciales, por lo que cualquier despliegue en producción comercial requiere permiso explícito de los autores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de video matting para sujeto único (detalles de capas no disponibles; la conversión elimina las cabezas no usadas y pliega batch normalization) |
| Parametros totales | 35.165.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de lenguaje; procesa un fotograma por paso condicionado por el estado temporal) |
| Tipos de cuantizacion | f32 (único archivo publicado: `matanyone2-f32.gguf`) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | S-Lab 1.0 (uso y redistribución solo no comercial) |
| Formato de pesos | GGUF (generado desde `model.safetensors` de PeiqingYang/MatAnyone2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna completa del modelo. Se sabe que la conversión a GGUF pliega las capas de batch normalization, separa las proyecciones de atención, reformatea los filtros de canal, acorta los nombres de las capas y omite las cabezas no utilizadas y las frecuencias generadas. El artículo asociado, "MatAnyone 2: Scaling Video Matting via a Learned Quality Evaluator", indica que el método escala el matting de vídeo mediante un evaluador de calidad aprendido.

No se dispone de datos sobre el número de tokens o fotogramas de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (conceptos propios de modelos de lenguaje que no aplican directamente aquí). Tampoco hay información sobre innovaciones técnicas concretas más allá del evaluador de calidad mencionado en el título del paper.

## Capacidades

- *Video matting* de sujeto único sobre secuencias RGB.
- Generación de mapas alfa en coma flotante en el rango [0, 1] a la resolución original de cada fotograma.
- Condicionamiento mediante una máscara binaria del primer fotograma (255 sujeto, 0 fondo) que debe coincidir con las dimensiones decodificadas.
- Salida por fotograma en archivos `.npy` (`matte/alpha_0.npy`, etc.).
- Ejecución en CPU mediante la CLI `imaging-cli` de imaging.cpp.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Rotoscopia automatizada en posproducción: se proporciona una máscara inicial del sujeto en el primer fotograma y el modelo propaga el alfa por toda la toma, reduciendo el trabajo manual de recorte por fotograma.
- Sustitución de fondos en vídeo corporativo o educativo: el alfa generado permite componer al sujeto sobre fondos virtuales o plantillas sin croma.
- Efectos especiales en cortometrajes y proyectos independientes: al ejecutarse en CPU con una CLI ligera, se integra en estaciones de trabajo sin GPU dedicada.
- Prototipado rápido de pipelines de visión: los mapas `.npy` se cargan directamente en NumPy para análisis, entrenamiento de modelos derivados o validación de calidad.
- Investigación en matting de vídeo: el formato GGUF y el código de conversión permiten reproducir y comparar el modelo en entornos C++ sin PyTorch.
- Archivado y edición de material histórico: la inferencia en CPU facilita procesar grabaciones en servidores sin aceleradores.
- Integración en herramientas de edición propias: imaging.cpp expone el modelo como CLI, de modo que un script puede lanzar el matting por tomas y consumir los alfa resultantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en la configuración publicada, que se ejecuta en CPU (`build/cpu/imaging-cli`). El archivo f32 pesa 140.688.160 bytes (unos 134 MiB), por lo que la memoria necesaria es moderada.
- GPU recomendadas: no disponible; la model card solo documenta la ruta de ejecución en CPU.
- Cabe en GPU consumer: no disponible (no se documenta backend GPU).
- Opciones de despliegue: imaging.cpp (CLI `imaging-cli`), con dependencias de ffmpeg y ffprobe para decodificar el vídeo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada; los datos de parámetros, contexto y rendimiento de alternativas de video matting no están incluidos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MatAnyone2 GGUF (shiwano) | 35.165.112 | no disponible | no disponible | S-Lab 1.0 | Hugging Face, GGUF |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia S-Lab 1.0: uso y redistribución únicamente no comercial. Cualquier uso comercial o redistribución requiere permiso separado de los autores.
- Al redistribuir los pesos o versiones modificadas debe incluirse el archivo LICENSE completo con el aviso de copyright, condiciones y descargo de responsabilidad.
- No se permite usar los nombres de los titulares de derechos o contribuyentes como respaldo sin permiso previo por escrito.
- El modelo está limitado a matting de sujeto único; no se documenta soporte para múltiples sujetos.
- Requiere una máscara del primer fotograma alineada con las dimensiones decodificadas; una máscara incorrecta degrada el resultado.
- Al cambiar de plano (corte) hay que iniciar una nueva petición; el modelo no gestiona cortes automáticamente.
- Riesgo de errores de segmentación en oclusiones, movimiento rápido o fondos complejos: no se documentan métricas de calidad ni umbrales de confianza.
- Solo se publica una cuantización f32; no hay versiones cuantizadas de menor precisión.
- No hay información sobre sesgos, idiomas ni evaluación cualitativa en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/shiwano/matanyone2-gguf
- Modelo base: https://huggingface.co/PeiqingYang/MatAnyone2
- Revisión del modelo base: https://huggingface.co/PeiqingYang/MatAnyone2/tree/40c894a6f68d1f55c86ab0de838d89dc61587930
- Repositorio imaging.cpp: https://github.com/shiwano/imaging.cpp
- Artículo: https://arxiv.org/abs/2512.11782
- Repositorio upstream: https://github.com/pq-yang/MatAnyone2
- Licencia upstream: https://github.com/pq-yang/MatAnyone2/blob/0079197acd6d16a741f71558809c06c586c579e0/LICENSE.txt
- Guía de los autores sobre conversiones: https://github.com/pq-yang/MatAnyone2/issues/21#issuecomment-4724425986
- Licencia local: ./LICENSE
