# zymogen/sface-onnx

## Resumen

SFace ONNX es una exportación a formato ONNX del modelo SFace de reconocimiento facial, desarrollado originalmente por Yaoyao Zhong y convertido a ONNX por Chengrui Wang para el OpenCV Zoo. Este repositorio, mantenido por zymogen, redistribuye el modelo con un script de exportación reproducible (`export_faces.py`) que documenta las entradas y salidas de los grafos y verifica cada grafo frente a su fuente antes de escribirlo.

El modelo resuelve la tarea de extracción de características (feature extraction) sobre rostros: dado un recorte facial, devuelve un vector de embedding que puede compararse por similitud coseno para verificación e identificación facial. El archivo `sface.onnx` ocupa 38.688.851 bytes (aproximadamente 36,9 MiB), lo que facilita su despliegue en entornos con recursos limitados.

Es relevante porque permite usar SFace en pipelines basados en ONNX Runtime o en el ecosistema OpenCV sin depender del formato original, con una licencia permisiva (Apache 2.0) y un proceso de exportación auditable. El modelo está etiquetado como `feature-extraction` y `face-recognition`, aunque la model card no detalla arquitectura, parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de extraccion de caracteristicas faciales exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX sin cuantizar) |
| Idiomas soportados | no disponible (modelo de vision, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`sface.onnx`, 38.688.851 bytes, SHA-256 `48f14099abdad6150dbe7377c8d22c6fd054d55b5b1affa7342e20f37b091470`) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna del modelo ni sobre los datos de entrenamiento. Se indica únicamente que se trata del modelo SFace de Yaoyao Zhong, convertido a ONNX por Chengrui Wang para el OpenCV Zoo, y que esta exportación se realizó a partir de `opencv/face_recognition_sface` en el commit `3d7082438a6e4551e840c9b2bb60b71e8da4b524`.

La innovación técnica documentada en este repositorio es el propio proceso de exportación: el script `export_faces.py` declara las entradas y salidas de los grafos y comprueba cada grafo contra su fuente antes de escribir el archivo, lo que aporta trazabilidad a la conversión. No se dispone de información sobre número de tokens, composición del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a un modelo de visión de este tipo).

## Capacidades

- Extracción de embeddings faciales a partir de imágenes de rostros (tarea `feature-extraction`).
- Reconocimiento facial mediante comparación de embeddings (verificación e identificación), según la etiqueta `face-recognition`.
- Inferencia en formato ONNX, compatible con ONNX Runtime y con el ecosistema OpenCV.
- Exportación reproducida por lotes (batched), según el título de la model card.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingües.

## Casos de uso

- Verificación de identidad en aplicaciones de control de acceso: el modelo genera un embedding del rostro capturado y se compara por similitud coseno con el embedding registrado del usuario; su tamaño (36,9 MiB) permite ejecutarlo en dispositivos con recursos limitados.
- Asistencia en el registro de asistencia en entornos corporativos o educativos: se extraen embeddings de los rostros de los asistentes y se comparan contra una base de referencias, ejecutando la inferencia con ONNX Runtime.
- Detección de duplicados en bases de datos de fotografías de personas: procesando por lotes (batched) las imágenes de un corpus, se agrupan embeddings próximos para identificar posibles duplicados.
- Integración en pipelines de procesamiento de imagen con OpenCV: al estar exportado para el OpenCV Zoo, se puede encadenar con los detectores de rostro de OpenCV (por ejemplo, YuNet) para construir un flujo completo de detección y reconocimiento.
- Privacidad y moderación de contenido: comparación de rostros en imágenes enviadas a una plataforma contra listas internas de referencia, con un modelo ligero y de licencia permisiva.
- Prototipado en investigación sobre reconocimiento facial: al disponer de un script de exportación verificable y de ONNX estándar, sirve como base reproducible para experimentos de extracción de características faciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el archivo ONNX ocupa 36,9 MiB, por lo que el peso en memoria de los parámetros es reducido.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no se especifica, pero el tamaño del grafo (38,7 MB) es compatible con tarjetas consumer y con ejecución en CPU.
- Opciones de despliegue: ONNX Runtime, OpenCV DNN/OpenCV Zoo; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| zymogen/sface-onnx (este repo) | ONNX | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| opencv/face_recognition_sface (fuente) | formato original del OpenCV Zoo | no disponible | Apache 2.0 (según se indica, igual que upstream) | Hugging Face, OpenCV Zoo |
| SFace de Yaoyao Zhong (repositorio del autor) | no disponible | no disponible | no disponible | GitHub (zhongyy/SFace) |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos del modelo ni el conjunto de datos con el que fue entrenado.
- La model card no incluye información sobre precisión, tasas de error ni robustness frente a variaciones de iluminación, pose u oclusión.
- Al ser un modelo de visión, no tiene capacidades de lenguaje, contexto textual ni multilingües.
- La licencia Apache 2.0 permite uso comercial, siempre que se cumplan sus condiciones de atribución y aviso; la card pide citar el trabajo de los autores originales en lugar de este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento consultado y fue creado el 2027-01-02, por lo que no hay validación comunitaria disponible.
- El reconocimiento facial está sujeto a normativa de protección de datos (por ejemplo, RGPD en la UE) y a restricciones sobre biometría; su uso en producción debe evaluarse legalmente.
- No se documenta si el archivo ONNX fue validado en una variedad amplia de versiones de ONNX Runtime u opSet.

## Enlaces

- Hugging Face: https://huggingface.co/zymogen/sface-onnx
- Modelo fuente en Hugging Face: https://huggingface.co/opencv/face_recognition_sface
- Repositorio del autor original SFace: https://github.com/zhongyy/SFace
- OpenCV Zoo: https://huggingface.co/opencv
