# ngtongsheng/riff-stem-models

## Resumen

`ngtongsheng/riff-stem-models` es un repositorio de pesos en formato ONNX destinados a *riff-stem*, una herramienta de línea de comandos que separa una canción en voz e instrumental. No es un modelo de lenguaje ni un modelo fundacional generativo: contiene dos redes neuronales de separación de fuentes musicales (music source separation), una Mel-Band Roformer y una KUIELab-MDX-Net, cada una en precisión fp32 y fp16.

El repositorio actúa como espejo curado y conversión a ONNX de pesos entrenados por terceros: la Mel-Band Roformer procede de Kimberley Jensen y la MDX-Net de Minseok Kim, Woosung Choi, Jaehwa Chung, Daewon Lee y Soonyoung Jung. Los grafos ONNX reciben y devuelven espectrogramas, de modo que la STFT y la iSTFT se calculan fuera del grafo, en el propio *riff-stem*, y cada descarga se verifica contra un tamaño y un SHA-256 fijados en el registro de modelos de la herramienta.

Su relevancia es práctica: permite ejecutar separación de voz/instrumental en local con runtime ONNX sin dependencias de PyTorch, con dos presets (`best` para máxima calidad y `fast` para menor coste), y con las licencias MIT de los pesos originales documentadas y reproducidas. El repositorio ocupa 1,4 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos independientes: Mel-Band Roformer (separador en dominio tiempo-frecuencia basado en Transformer con bandas mel) y KUIELab-MDX-Net (red de dos flujos, leaderboard A) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible (modelos de audio; operan sobre espectrogramas, no sobre tokens) |
| Tipos de cuantizacion | fp32 y fp16 (precisión de pesos; fp16 con entradas y salidas float32 en el caso de MDX-Net) |
| Idiomas soportados | no disponible (no aplica: separación de audio, independiente del idioma) |
| Licencia | MIT (ambos modelos) |
| Formato de pesos | ONNX (`mel-roformer-vocals.fp32.onnx`, `mel-roformer-vocals.fp16.onnx`, `mdx-kuielab-a-vocals.fp32.onnx`, `mdx-kuielab-a-vocals.fp16.onnx`) |

## Arquitectura y entrenamiento

Los dos modelos están orientados a separación de fuentes musicales en el dominio de la frecuencia y comparten la misma interfaz de inferencia: reciben un espectrograma y devuelven el espectrograma de la fuente estimada (la voz), mientras que la STFT y la iSTFT se ejecutan fuera del grafo ONNX. Esto los hace portables entre runtimes ONNX sin reimplementar el preprocesado en cada backend.

- **mel-roformer-vocals** (preset `best`): Mel-Band Roformer de Kimberley Jensen, convertida a ONNX por *riff-stem* a partir del checkpoint original `MelBandRoformer.ckpt` en PyTorch; la STFT queda fuera del grafo y la variante fp16 usa pesos a media precisión.
- **mdx-kuielab-a-vocals** (preset `fast`): KUIELab-MDX-Net (líder en la categoría A de la competición), tomada del archivo `onnx_A/vocals.onnx` del repositorio de los autores. El archivo fp32 es el ONNX original sin modificar salvo el nombre; el fp16 lo convirtió *riff-stem* a pesos de media precisión manteniendo entradas y salidas en float32.

No se dispone de información sobre el número de parcelas de entrenamiento, la composición del dataset, el número de tokens (no aplica) ni sobre si se empleó RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa.

## Capacidades

- Separación de voz e instrumental en pistas de audio musical (vocal separation / music source separation).
- Inferencia en ONNX Runtime, sin necesidad de PyTorch en tiempo de ejecución.
- Dos niveles de coste/calidad: `best` (Mel-Band Roformer) y `fast` (KUIELab-MDX-Net).
- Ejecución con STFT e iSTFT gestionadas por la herramienta *riff-stem*, lo que permite procesar audio de longitud variable por ventanas.
- Verificación de integridad de las descargas mediante tamaño y SHA-256 fijados en el registro de modelos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo, ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- **Extracción de voz para limpieza de grabaciones:** aislar la voz de una mezcla para eliminar ruido instrumental o reverberación antes de un proceso de transcripción o reconocimiento de voz.
- **Generación de pistas de acompañamiento (karaoke):** eliminar la voz principal para obtener el instrumental, usando el preset `fast` cuando la latencia importa y el preset `best` cuando se prioriza la calidad.
- **Producción musical y remezclas:** obtener pistas separadas como punto de partida para remix, DJ sets o rearmonización.
- **Datasets de audio:** preprocesar grandes catálogos de canciones con inferencia ONNX local, sin depender de servicios en la nube.
- **Detección de contenido musical:** como paso previo en pipelines de moderación o clasificación de audio que necesitan distinguir voz de acompañamiento.
- **Herramientas de escritorio y automatización local:** integrar el binario de *riff-stem* en scripts de línea de comandos que procesan bibliotecas de audio en lote.
- **Investigación en separación de fuentes:** como referencia reproducible en ONNX de dos arquitecturas populares (Mel-Band Roformer y MDX-Net) para comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas como SDR, SI-SDR, BSS-Eval ni comparativas numéricas con otros modelos; únicamente cita que la MDX-Net corresponde al "leaderboard A" de la competición de KUIELab.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB en total (cuatro archivos ONNX, dos en fp32 y dos en fp16); la huella por modelo no está desglosada en la información disponible.
- GPU recomendadas: no disponible. Al tratarse de modelos ONNX, pueden ejecutarse en CPU y en GPU con backend ONNX Runtime; la propia model card no fija GPU objetivo.
- Ejecución en GPU de consumo: plausible por el tamaño del repositorio (1,4 GB) y el soporte de fp16, aunque la model card no confirma la ejecución en GPU concretas.
- Opciones de despliegue: *riff-stem* (herramienta de línea de comandos diseñada para estos pesos) sobre ONNX Runtime; también es posible cargar los grafos directamente desde cualquier runtime ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no son modelos de lenguaje.
- Latencia y throughput: no disponibles; dependen del preset (`fast` o `best`), de la duración de la pista y del hardware.

## Comparativa con modelos similares

| Modelo / repositorio | Uso | Formato | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ngtongsheng/riff-stem-models (este repo) | Separación voz/instrumental | ONNX (fp32 y fp16) | No aplica (audio por ventanas) | MIT | Hugging Face, 1,4 GB, 0 descargas |
| KimberleyJSN/melbandroformer | Separación voz/instrumental | PyTorch (`MelBandRoformer.ckpt`) | No aplica | MIT declarada en la model card | Hugging Face |
| kuielab/mdx-net-submission | Separación voz/instrumental | ONNX (`onnx_A/vocals.onnx`) | No aplica | MIT en el repo; CC-BY-4.0 en Zenodo | GitHub y Zenodo |
| MDX-Net / Mel-Band Roformer (implementaciones de terceros) | Separación voz/instrumental | PyTorch | No aplica | Variable según proyecto | Comunidad |

## Limitaciones y advertencias

- **No es un modelo de lenguaje:** no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K ni usarse para generación de texto.
- **Preprocesado obligatorio:** los grafos ONNX no incluyen STFT/iSTFT; usar los pesos fuera de *riff-stem* exige reproducir exactamente el preprocesado que espera la herramienta para no degradar la calidad.
- **Sesgo y dominio:** el rendimiento depende del tipo de música frente al que se entrenaron los modelos; no hay datos, pero la separación de fuentes es sensible al dominio (género musical, instrumentación, calidad de grabación).
- **Alucinación / artefactos:** en separación de fuentes aparecen artefactos espectrales y sangrado de la fuente no objetivo (instrumental residual en la voz, por ejemplo); la model card no cuantifica este efecto.
- **Licencias de los pesos:** la Mel-Band Roformer se publica con `license: mit` en su model card, pero el repositorio original no tiene archivo LICENSE ni línea de copyright explícita; para uso comercial conviene conservar el texto MIT reproducido en este repo. La MDX-Net se distribuye bajo MIT en el repositorio de los autores y también bajo CC-BY-4.0 en Zenodo, con atribución requerida a "KUIELab-MDX-Net: A Two-Stream Neural Network for Music Demixing".
- **Verificación de integridad:** las descargas se validan contra tamaño y SHA-256 del registro de *riff-stem*; si se descargan los archivos manualmente conviene comprobar esos hashes.
- **Sin métricas publicadas:** no hay benchmarks de calidad ni de latencia, por lo que la elección entre `fast` y `best` requiere evaluación empírica propia.
- **Autoría y soporte:** el repositorio es un conversor/distribuidor, no el autor de los modelos; los autores originales no respaldan *riff-stem*.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ngtongsheng/riff-stem-models
- Modelo original Mel-Band Roformer: https://huggingface.co/KimberleyJSN/melbandroformer
- Model card del modelo original (licencia MIT declarada): https://huggingface.co/KimberleyJSN/melbandroformer/blob/main/README.md
- Repositorio KUIELab MDX-Net: https://github.com/kuielab/mdx-net-submission
- Licencia del repositorio MDX-Net: https://github.com/kuielab/mdx-net-submission/blob/master/LICENSE
- Publicación CC-BY-4.0 de los pesos MDX-Net: https://zenodo.org/records/5717356
- DOI de la publicación: https://doi.org/10.5281/zenodo.5717356
- Licencia Creative Commons Attribution 4.0 International: https://creativecommons.org/licenses/by/4.0/
