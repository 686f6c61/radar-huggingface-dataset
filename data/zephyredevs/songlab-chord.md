# zephyredevs/songlab-chord

## Resumen

songlab-chord es un modelo de reconocimiento automático de acordes musicales en formato ONNX, publicado por el usuario zephyredevs como copia byte a byte del modelo ChordMini ChordNet (variante 2E1D) exportado previamente a ONNX por musetric. No es un modelo original: todo el crédito corresponde a los autores de ChordMini, y el repositorio se limita a redistribuir los pesos con nombres de fichero normalizados y versionados (r1).

El modelo resuelve la tarea de estimación de acordes a partir de audio monofónico. Recibe características CQT (Constant-Q Transform) de 144 bins y 108 frames por ventana, y produce logits sobre un vocabulario de 170 clases (12 raíces por 14 tipos de acorde, más X y N). Está pensado para inferencia on-device en la aplicación Song Lab, con un grafo estático que exige exactamente 16 ventanas por llamada.

Su relevancia es acotada: se trata de un artefacto de despliegue (exportación ONNX) más que de un modelo nuevo, útil para quien necesite integrar reconocimiento de acordes en pipelines locales sin depender de PyTorch. El artículo asociado (Phan et al., 2026) describe la metodología de pseudo-etiquetado y destilación de conocimiento empleada para entrenar el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ChordNet 2E1D (red neuronal para reconocimiento de acordes; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio; ventana fija de 16 × 108 frames CQT) |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en ONNX) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32, grafo estático) |

## Arquitectura y entrenamiento

La arquitectura corresponde a ChordNet en su variante 2E1D, según se indica en la model card. No se proporcionan detalles sobre el número de capas, dimensiones internas, mecanismos de atención ni tipo de bloques (convolucionales, recurrentes o transformer). El modelo original fue entrenado por los autores de ChordMini y descrito en el artículo de Phan et al. (2026), titulado "Enhancing Automatic Chord Recognition via Pseudo-Labeling and Knowledge Distillation", que sugiere el uso de pseudo-etiquetado y destilación de conocimiento como técnicas principales de entrenamiento. No se dispone de información sobre volumen de datos, composición del dataset ni si se aplicó RLHF o DPO (en un modelo discriminativo de audio estos mecanismos no son aplicables de forma estándar).

La innovación destacable de esta publicación concreta es de despliegue: el grafo ONNX es estático y fija la entrada en exactamente 16 ventanas de 108 frames con 144 bins CQT, con la normalización (media y desviación típica) integrada dentro del grafo. El preprocesado CQT debe coincidir con el de librosa 0.11.0, y el plan exacto se distribuye en el fichero `cqt-plan-r1.bin`. La salida son logits de forma [16, 108, 170], seguidos de un suavizado de 9 frames y argmax para obtener la secuencia de acordes.

## Capacidades

- Reconocimiento automático de acordes a partir de audio monofónico a 22 050 Hz.
- Clasificación en 170 clases: 12 raíces × 14 tipos de acorde, más las clases X y N.
- Inferencia on-device mediante ONNX Runtime, sin dependencia de PyTorch en tiempo de ejecución.
- Preprocesado CQT reproducible con librosa 0.11.0 y plan CQT incluido.
- Normalización integrada en el grafo, lo que simplifica la integración.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No es un modelo multimodal ni generativo: es un clasificador de audio.
- No hay capacidades multilingües (no aplica).

## Casos de uso

- Análisis armónico en aplicaciones de música: integrar el modelo en una app de práctica instrumental para mostrar los acordes detectados en tiempo real o sobre grabaciones, aprovechando el formato ONNX para ejecución local sin servidor.
- Transcripción de acordes para archivado musical: procesar grabaciones monofónicas de guitarra o piano y generar una línea temporal de acordes con marcas de tiempo derivadas de los frames CQT.
- Herramientas de aprendizaje musical: alimentar ejercicios interactivos que comparen los acordes interpretados por el usuario con los detectados por el modelo, usando la ventana fija de 16 × 108 frames como unidad de análisis.
- Sistemas de recomendación basados en armonía: extraer la progresión de acordes de un catálogo de canciones para indexar por tonalidad, modo o similitud armónica.
- Investigación en MIR (Music Information Retrieval): usar el modelo como baseline reproducible en experimentos de reconocimiento de acordes, con pesos versionados y hashes SHA-256 verificables.
- Integración en pipelines de audio en el navegador o en dispositivos móviles: el grafo estático y el tamaño reducido del fichero principal (unos 17 MB) permiten ejecución en entornos con recursos limitados mediante ONNX Runtime Web o móvil.
- Sincronización con letras o partituras: combinar la salida de acordes por frame con alineación temporal para generar tablaturas o cifrados automáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero ONNX principal ocupa 17 080 550 bytes (aproximadamente 17 MB) en FP32, lo que sugiere un modelo pequeño que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con soporte ONNX Runtime (incluidas integradas) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del grafo.
- Opciones de despliegue: ONNX Runtime (principal), con posibilidad de ejecución en CPU, GPU o entornos web/móviles. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| songlab-chord (ChordNet 2E1D) | Reconocimiento de acordes | ONNX FP32 | MIT | Hugging Face (zephyredevs/songlab-chord) |
| musetric/chordmini-onnx | Reconocimiento de acordes | ONNX FP32 | MIT (según modelo original) | Hugging Face (musetric/chordmini-onnx) |
| ChordMini (original, checkpoints/2e1d_model_best.pth) | Reconocimiento de acordes | PyTorch (.pth) | MIT | GitHub (ptnghia-j/ChordMini) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. songlab-chord es, en la práctica, una copia byte a byte de musetric/chordmini-onnx con nombres de fichero versionados.

## Limitaciones y advertencias

- El modelo no es original de zephyredevs: es una redistribución de ChordMini ChordNet exportado por musetric. Cualquier incidencia debe reportarse a los autores originales.
- Entrada estricta: el grafo ONNX exige exactamente 16 ventanas de 108 frames; audio más corto debe rellenarse con ventanas de ceros y descartar sus salidas.
- El preprocesado CQT debe coincidir con librosa 0.11.0; discrepancias en la implementación degradarán la precisión.
- Audio de entrada limitado a mono a 22 050 Hz, con downmix (L+R)/2; no se documenta comportamiento con audio estéreo sin remuestreo.
- El vocabulario de 170 clases cubre 14 tipos de acorde; acordes fuera de ese conjunto se mapearán a clases desconocidas o erróneas.
- No hay información sobre sesgos del modelo, rendimiento por género musical ni robustez ante ruido.
- Licencia MIT: permite uso comercial, pero se recomienda conservar la atribución a los autores originales de ChordMini.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es 0.0 GB pese a contener ficheros de ~17 MB; posible inconsistencia de metadatos de Hugging Face.
- No se proporcionan métricas de precisión ni benchmarks; no debe asumirse calidad sin validación propia.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zephyredevs/songlab-chord
- Repositorio original de ChordMini: https://github.com/ptnghia-j/ChordMini
- Exportación ONNX de referencia: https://huggingface.co/musetric/chordmini-onnx
- Revisión concreta copiada: https://huggingface.co/musetric/chordmini-onnx/tree/8ab85fc0f61439900cd07ac21257a43eac57075c
- Artículo: Phan et al., 2026, "Enhancing Automatic Chord Recognition via Pseudo-Labeling and Knowledge Distillation", arXiv:2602.19778
