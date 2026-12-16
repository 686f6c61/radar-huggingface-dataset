# SadraCoding/swin-fft-ai-image-detector

## Resumen

Swin-FFT AI Image Detector es un clasificador binario de imagenes que estima si una imagen ha sido generada por IA o es real. Lo desarrolla el usuario SadraCoding y se publica en Hugging Face con el identificador `SadraCoding/swin-fft-ai-image-detector`. El modelo parte de un backbone Swin preentrenado y afinado desde `umm-maybe/AI-image-detector`, al que se le anade una rama de dominio frecuencial basada en la transformada rapida de Fourier (FFT) y una pequena CNN que procesa el espectro de magnitud.

La propuesta tecnica es un hibrido: las caracteristicas visuales del backbone Swin (1024 dimensiones) se concatenan con las 128 dimensiones extraidas por la rama FFT, y esa representacion conjunta alimenta una cabeza de dos clases (indice 0 para imagen generada por IA, indice 1 para imagen real). El modelo no es compatible con las APIs estandar `pipeline()` o `from_pretrained()` de Transformers para construir la rama FFT; requiere el codigo del repositorio GitHub del autor.

Es relevante porque combina dos senales complementarias (dominio espacial y dominio frecuencial) en un clasificador ligero de ~241K parametros adicionales sobre el backbone, y porque la deteccion de imagenes sinteticas es un problema activo para plataformas de contenido, medios y verificacion. No obstante, el propio autor advierte que la prediccion debe tratarse como una senal, no como prueba de autenticidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: backbone Swin (vision transformer jerarquico) + rama CNN sobre espectro FFT 2D |
| Parametros totales | No disponible (el backbone Swin no se detalla; la rama FFT tiene ~241K parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada 224 x 224) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (clasificacion de imagen) |
| Licencia | CC BY-NC 4.0 (uso no comercial) |
| Formato de pesos | PyTorch / safetensors (repo de 1.4 GB) |

## Arquitectura y entrenamiento

El modelo es un clasificador binario de imagenes. La entrada RGB pasa por un backbone Swin afinado que produce un vector de 1024 caracteristicas. En paralelo, la imagen se redimensiona a 224 x 224, se convierte a escala de grises en rango [0, 1], se le resta la media para suprimir la componente continua (DC), se aplica una ventana de Hann para reducir el leakage espectral en los bordes, se calcula la FFT 2D centrada con `fftshift`, se toma el logaritmo de la magnitud `log(1 + |F|)` descartando la fase, se estandariza el espectro por imagen y se procesa con cuatro bloques convolucionales (32, 64, 128 y 128 canales) seguidos de global average pooling, produciendo un vector de 128 dimensiones. La rama FFT tiene aproximadamente 241K parametros.

Las dos representaciones se concatenan y pasan por dropout hasta una cabeza de dos logits: indice 0 para imagen generada por IA, indice 1 para imagen real. El clasificador original del modelo base `umm-maybe/AI-image-detector` fue reemplazado. El autor no reporta una comparacion aislada del backbone Swin sin la rama FFT, por lo que no se reclama una mejora de exactitud atribuible a la rama frecuencial. El dataset de entrenamiento referenciado es ArtiFact (disponible en Kaggle). No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se uso RLHF o DPO (no aplica en clasificacion).

## Capacidades

- Clasificacion binaria de imagenes: distingue imagen generada por IA (indice 0) de imagen real (indice 1).
- Analisis en dominio espacial mediante backbone Swin y en dominio frecuencial mediante FFT 2D con magnitud logaritmica estandarizada.
- Procesamiento por lotes: la CLI permite pasar un directorio de imagenes con `--limit` y guardar resultados en CSV o JSON.
- Salida tecnica opcional con puntuaciones y umbrales (`--technical`), y generacion de figura explicativa.
- Calibracion: el repositorio incluye un archivo `calibration.json` junto a los checkpoints `best/` y `last/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un clasificador de vision, no un modelo generativo).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Moderacion de contenido en plataformas: el modelo puede puntuar imagenes subidas por usuarios para marcar posibles imagenes sinteticas antes de revision humana, usando la salida tecnica con umbrales calibrados.
- Verificacion periodistica: como senal preliminar en redacciones para priorizar que imagenes requieren verificacion manual, dado que el autor insiste en tratar la prediccion como senal y no como prueba.
- Filtrado en pipelines de datos: descartar o etiquetar imagenes generadas por IA en conjuntos de datos de entrenamiento para reducir contaminacion sintetica.
- Analisis forense de imagenes: la rama FFT aporta una vista del espectro de magnitud que puede complementar analisis manuales de artefactos frecuenciales.
- Investigacion en deteccion de deepfakes: punto de partida reproducible (codigo en GitHub, checkpoint en Hugging Face) para comparar enfoques espaciales frente a hibridos con FFT.
- Procesamiento por lotes en CI o scripts: la CLI acepta directorios completos y exporta CSV/JSON, lo que facilita integrarlo en tareas de auditoria de colecciones de imagenes.
- Demostraciones y prototipos: al ser un modelo pequeno en la rama FFT y con inferencia en PyTorch, sirve para prototipar flujos de deteccion en entornos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no reporta una comparacion aislada del backbone Swin sin la rama FFT, por lo que no se reclama mejora de exactitud atribuible a dicha rama.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo pesa 1.4 GB e incluye checkpoints `best/` y `last/`; el backbone Swin tipico de este tipo de tareas suele requerir entre 1 y 2 GB en FP32 y menos en FP16, pero no se documenta.
- GPU recomendadas: no disponible. Al ser un clasificador de vision de tamano moderado, es probable que funcione en GPU consumer (por ejemplo, RTX 3060 o superiores), pero no hay datos del autor.
- Cabe en GPU consumer: probablemente si, aunque no confirmado en la informacion disponible.
- Opciones de despliegue: requiere el codigo del repositorio GitHub (`src/detect.py`) y el checkpoint descargado con `huggingface_hub.snapshot_download` en `outputs/full/`. No es compatible con `pipeline()` ni `from_pretrained()` de Transformers para construir la rama FFT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SadraCoding/swin-fft-ai-image-detector | Hibrido Swin + FFT, clasificacion binaria | No disponible (rama FFT ~241K) | Imagen 224 x 224 | CC BY-NC 4.0 | Hugging Face + GitHub |
| umm-maybe/AI-image-detector | Clasificador de imagen (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| Otros detectores de imagen IA | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La prediccion es una senal, no una prueba de autenticidad; el propio autor lo advierte.
- Licencia CC BY-NC 4.0: prohibido el uso comercial sin autorizacion.
- No es compatible con las APIs estandar de Transformers (`pipeline()`, `from_pretrained()`) para construir la rama FFT; hay que usar el codigo del repositorio GitHub.
- No se reporta comparacion aislada del backbone Swin sin la rama FFT, por lo que la contribucion de la rama frecuencial no esta cuantificada.
- No se documentan sesgos conocidos, tasas de alucinacion (no aplica a clasificacion) ni evaluacion por subconjuntos del dataset ArtiFact.
- El modelo puede degradarse frente a generadores de imagen no representados en el dataset de entrenamiento; no se documenta la cobertura de generadores.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validacion externa muy limitada.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SadraCoding/swin-fft-ai-image-detector
- GitHub (codigo fuente): https://github.com/SadraCoding/swin-fft-ai-image-detector
- Modelo base: https://huggingface.co/umm-maybe/AI-image-detector
- Dataset ArtiFact (Kaggle): https://www.kaggle.com/datasets/awsaf49/artifact-dataset
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
