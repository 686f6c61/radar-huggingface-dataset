# TheStinger/Ilaria_RVC

## Resumen

Ilaria RVC es una interfaz web de escritorio para conversion de voz y entrenamiento de modelos de voz, construida sobre Mainline RVC (Retrieval-based Voice Conversion). El repositorio lo mantiene el usuario TheStinger y no contiene un modelo de lenguaje ni pesos de un transformer generativo: es un paquete de software que empaqueta el runtime de inferencia y entrenamiento de RVC junto con utilidades de gestion de modelos. El pipeline declarado en Hugging Face es audio-to-audio y el tag principal es voice-conversion.

El proyecto resuelve el problema de orquestar el flujo completo de RVC sin necesidad de montar manualmente el entorno: importacion de modelos de voz (`.pth` mas `.index`), conversion por lotes, entrenamiento con checkpoints reanudables, descarga de pares generador/discriminador preentrenados, analisis de audio y sintesis de voz con conversion RVC opcional. La version documentada es la 2.3.0, distribuida como ZIP para Windows de aproximadamente 5,03 GB con runtime PyTorch 2.10.0 y CUDA 12.8, y tambien como notebook de Kaggle para entornos Linux.

Es relevante ahora por dos motivos: incorpora el generador MRF HiFi-GAN para entrenamiento e inferencia, amplia el catalogo de preentrenados a 15 pares generador/discriminador en frecuencias de 32, 40 y 48 kHz, y anade soporte de embedders alternativos (HuBERT Base en portugues, subida de HuBERT personalizado). No obstante, conviene subrayar que el repositorio ocupa 80,8 GB y que no se trata de un modelo con parametros, contexto ni benchmark publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC (Retrieval-based Voice Conversion) sobre Mainline RVC; vocoder HiFi-GAN y variante MRF HiFi-GAN; embedders ContentVec y HuBERT; extractor de pitch RMVPE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (declarado en la model card); embedder HuBERT Base en portugues como opcion de inferencia |
| Licencia | MIT |
| Formato de pesos | `.pth` (modelo de voz) y `.index` (indice de retrieval); paquete de distribucion en ZIP; runtime PyTorch |

## Arquitectura y entrenamiento

Ilaria RVC no define una arquitectura propia: es una capa de interfaz y orquestacion sobre Mainline RVC, el proyecto de conversion de voz basado en retrieval. El pipeline tipico combina un embedder de representaciones (ContentVec por defecto, con HuBERT Base y HuBERT personalizado como alternativas), un extractor de pitch (RMVPE, con controles de registro alto para notas agudas de canto en la version 2.3.0) y un vocoder generativo. En 2.3.0 se incorpora MRF HiFi-GAN para entrenamiento e inferencia, ademas de HiFi-GAN clasico, con pares generador/discriminador preentrenados a 32, 40 y 48 kHz.

El entrenamiento se gestiona desde la propia interfaz: importacion y comprobacion de datasets, cola de entrenamiento, previsualizacion de audio, checkpoints reanudables, progreso en vivo con ETA y TensorBoard embebido. Para RVC v2 se permite subir y guardar un HuBERT personalizado, que se selecciona automaticamente y se arrastra al modelo de voz exportado. No se especifican en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable al no tratarse de un modelo de lenguaje.

## Capacidades

- Conversion de voz audio-audio con un modelo de voz existente, en modo individual y por lotes.
- Entrenamiento de modelos de voz propios a partir de un dataset, con checkpoints reanudables y monitorizacion en TensorBoard.
- Gestion de modelos: descarga e importacion de modelos, inspeccion de `.pth` e `.index`, fusion de modelos de voz compatibles y exportacion en ZIP.
- Descarga de pares generador/discriminador preentrenados (15 pares en 2.3.0) y de embedders opcionales.
- Sintesis de voz (text-to-speech) con conversion RVC opcional en la misma interfaz; integracion con ElevenLabs mediante clave de API y seleccion de voz.
- Control de pitch, efectos de audio y controles RMVPE de registro alto con modos de pitch, limites de deteccion y previsualizacion.
- Herramientas de analisis de audio: forma de onda, espectrograma, pitch, niveles y silencios.
- Ejecucion en Windows con runtime CUDA empaquetado y en Kaggle mediante notebook Linux.

## Casos de uso

- Doblaje y localizacion de contenido: convertir la voz de un actor o narrador a una voz objetivo manteniendo prosodia y tono, usando el modo por lotes para procesar episodios completos de una sola pasada.
- Produccion musical y covers: aplicar un modelo de voz entrenado sobre pistas vocales, con controles RMVPE de registro alto para notas agudas de canto y previsualizacion antes de exportar.
- Creacion de voces sinteticas personalizadas: entrenar un modelo RVC v2 con un dataset propio, exportarlo en ZIP y reutilizarlo en inferencia o compartirlo con el equipo.
- Prototipado de asistentes de voz: combinar el TTS integrado (o ElevenLabs) con la conversion RVC para generar locuciones con una identidad vocal concreta en una sola interfaz.
- Postproduccion de podcast y audiolibros: normalizar y analizar niveles, silencios y pitch con el Audio Analyzer y despues aplicar conversion de voz para unificar la timbrica entre episodios.
- Investigacion en conversion de voz: comparar embedders (ContentVec, HuBERT Base en portugues, HuBERT personalizado) y vocoders (HiFi-GAN, MRF HiFi-GAN) sobre el mismo dataset sin reconfigurar el entorno.
- Formacion y demostraciones: desplegar el entorno en Kaggle con GPU NVIDIA para talleres, ya que el notebook instala PyTorch 2.10.0 con CUDA 12.8 en su propio entorno Linux.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (MOS, similitud de hablante, error de pitch) ni comparaciones cuantitativas con otros sistemas de conversion de voz.

## Requisitos de hardware

- GPU NVIDIA obligatoria en Windows; el paquete completo 2.3.0 ocupa aproximadamente 5,03 GB y requiere un driver compatible.
- Runtime empaquetado PyTorch 2.10.0 + CUDA 12.8 para RTX 50, GTX 16 y RTX 20, 30 y 40.
- En GPUs Maxwell, Pascal o Volta el lanzador descarga y verifica en el primer uso el runtime PyTorch 2.10.0 + CUDA 12.6 (registro en `cu126-runtime-install.log`).
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; la documentacion solo exige NVIDIA compatible, sin modelos concretos.
- Despliegue: aplicacion de escritorio en Windows mediante `ILARIA_RVC.bat` (o `ILARIA_RVC_LOGS.bat` para consola) y notebook de Kaggle con acelerador NVIDIA; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Licencia | Idiomas | Formatos | Notas |
|---|---|---|---|---|---|
| Ilaria RVC 2.3.0 | Interfaz + runtime RVC sobre Mainline RVC | MIT | en (declarado); embedder pt opcional | `.pth` + `.index`, ZIP | Incluye entrenamiento, TTS y analisis de audio en una sola app |
| Mainline RVC (RVC-Project) | Framework de conversion de voz | no disponible en la informacion | no disponible | `.pth` + `.index` | Base tecnica sobre la que se construye Ilaria; interfaz web Gradio |
| RVC variantes comunitarias | Interfaces sobre RVC | variable | variable | `.pth` + `.index` | No se dispone de datos verificables para comparar parametros ni rendimiento |

No se dispone de datos de parametros, contexto ni rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de contexto, tool calling o agentes no aplica.
- El repositorio pesa 80,8 GB, muy por encima del ZIP de 5,03 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- Dependencia de GPU NVIDIA: no se documenta soporte de inferencia en CPU ni en aceleradores AMD o Apple.
- El idioma declarado es unicamente `en`; el soporte de portugues se limita al embedder HuBERT Base opcional, no a un multilinguismo general del sistema.
- Riesgo de uso indebido: la conversion de voz permite suplantacion de identidad; es responsabilidad del usuario obtener consentimiento y cumplir la normativa aplicable sobre datos biometricos y derechos de imagen.
- La licencia MIT cubre el software, pero los modelos de voz de terceros descargados o entrenados pueden tener sus propias restricciones; conviene revisarlas antes de uso comercial.
- No hay benchmarks publicados que permitan estimar calidad, latencia o robustez en produccion.
- La informacion sobre sesgos del modelo es no disponible; al trabajar con voces de referencia, los resultados heredan las caracteristicas del dataset de entrenamiento.
- Las fechas de creacion y actualizacion del repositorio (2026) no son verificables de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TheStinger/Ilaria_RVC
- Descarga Windows 2.3.0: https://huggingface.co/TheStinger/Ilaria_RVC/resolve/main/releases/2.3.0/ILARIA_RVC-2.3.0.zip?download=true
- Parche manual 2.3.0: https://huggingface.co/TheStinger/Ilaria_RVC/resolve/main/releases/2.3.0/ILARIA_RVC-2.3.0-manual.zip?download=true
- Archivo de releases: https://huggingface.co/TheStinger/Ilaria_RVC/tree/main/releases
- Codigo fuente: https://github.com/TheStingerX/Ilaria-RVC
- Notebook de Kaggle: https://github.com/TheStingerX/Ilaria-RVC/blob/main/Ilaria-RVC-Kaggle.ipynb
- Changelog: https://github.com/TheStingerX/Ilaria-RVC/blob/main/CHANGELOG.md
- Creditos y licencias: https://github.com/TheStingerX/Ilaria-RVC#credits-and-license
- Documentacion: https://docs.ilariarvc.shop/
- Sitio web: https://ilariarvc.shop/
- Ko-fi: https://ko-fi.com/ilariaowo
- Mainline RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
