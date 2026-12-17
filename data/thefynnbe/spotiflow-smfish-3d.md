# thefynnbe/spotiflow-smfish-3d

## Resumen

Spotiflow smFISH 3D es un modelo de deteccion de puntos (spot detection) en volumenes de microscopia de fluorescencia 3D, concretamente para datos de smFISH (single-molecule FISH) en el organismo *Platynereis dumerilii*. Lo desarrollan los autores originales de Spotiflow (Dominguez Mantes, Weigert y colaboradores) y esta ficha empaqueta los pesos oficiales de la release 0.6.0 para su uso con bioimage.io. La arquitectura es una U-Net que predice un mapa de calor de probabilidad de puntos y offsets sub-pixel, en lugar de una clasificacion binaria directa.

El modelo es un finetune de `thefynnbe/spotiflow-synth-3d` sobre datos reales de smFISH de Platynereis, y su objetivo es resolver la deteccion precisa de moleculas individuales en volumenes 3D con puntos limitados por difraccion, donde los metodos clasicos de umbralizado fallan por solapamiento y ruido. Es relevante porque sustituye heuristicas de procesado de imagen por una regresion aprendida de flujo estereografico, y porque se distribuye en un formato estandarizado (bioimage.io) con inferencia reproducible via `bioimageio.core` y pesos exportados a ONNX y PyTorch.

El paquete fue generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales del modelo, un caveat importante para su uso en produccion cientifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (regresion de flujo estereografico para deteccion de puntos) |
| Parametros totales | no disponible (tamano del modelo: 113,76 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 3D con ejes `batch, channel, z, y, x`, minimo 32 x 96 x 96 y pasos de 32) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; exportacion ONNX y PyTorch state dict) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch state dict y ONNX, empaquetado con bioimageio.spec >= 0.5.12.0 |

## Arquitectura y entrenamiento

El modelo sigue la formulacion de Spotiflow: una U-Net que, en lugar de predecir directamente la presencia de puntos, regresa un campo de flujo estereografico que converge hacia el centro de cada punto, lo que permite localizacion sub-pixel incluso con puntos solapados o de baja relacion senal-ruido. La salida principal es un mapa de calor de probabilidad (sigmoid del mapa de mayor resolucion) con un halo menor que el contexto de tile de Spotiflow, junto con los desplazamientos sub-pixel de cada punto detectado. La entrada es un volumen 3D de un solo canal de fluorescencia con puntos limitados por difraccion, en `float32` y unidades arbitrarias.

El entrenamiento parte del modelo sintetico `thefynnbe/spotiflow-synth-3d` y se afina sobre datos de smFISH de *Platynereis dumerilii*. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El framework declarado es PyTorch (state dict). La documentacion de entrenamiento y fine-tuning esta en el repositorio de Spotiflow.

## Capacidades

- Deteccion de puntos en volumenes 3D de microscopia de fluorescencia con precision sub-pixel.
- Prediccion de mapa de calor de probabilidad de punto (salida `heatmap`) con halo acotado al contexto de tile.
- Regresion de offsets sub-pixel para cada punto detectado.
- Procesamiento de volumenes 3D de un canal con ejes `batch, channel, z, y, x` y dimensiones minimas de 32 x 96 x 96.
- Inferencia en Python via `bioimageio.core` (version >= 0.11.0) y via CLI de `bioimageio`.
- Exportacion a ONNX y a state dict de PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision cientifica.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cuantificacion de transcripcion en embriones de Platynereis: el modelo detecta moleculas individuales de ARN marcadas con smFISH en volumenes 3D, permitiendo contar transcritos por celula con precision sub-pixel en experimentos de expresion genica.
- Analisis de imagenes de microscopia confocal o light-sheet: se usa como paso de preprocesado para extraer coordenadas de puntos antes de segmentacion celular o analisis de colocalizacion, gracias a que la U-Net maneja puntos solapados donde el umbralizado clasico falla.
- Pipelines reproducibles de bioimage.io: al estar empaquetado con bioimageio.spec, se integra en flujos de analisis con trazabilidad de versiones y parametros, adecuado para estudios con requisitos de reproducibilidad.
- Despliegue en servidores de analisis de imagen: la exportacion ONNX permite ejecutar la inferencia en entornos sin PyTorch o con aceleracion por ONNX Runtime, reduciendo dependencias en clusters de analisis.
- Deteccion de puntos en datos de alto contenido (high-content screening): el modelo procesa lotes de volumenes 3D con dimensiones por encima del minimo, lo que permite automatizar el conteo en placas de microscopia.
- Validacion y comparacion de metodos de deteccion: al ser un finetune de un modelo sintetico, sirve como referencia para medir la mejora de deteccion al pasar de datos sinteticos a datos reales de smFISH.
- Analisis de imagenes de peces u otros organismos con puntos de fluorescencia: aunque entrenado en Platynereis, puede evaluarse en otros organismos tras validacion, segun advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas (por ejemplo, F1, precision o recall de deteccion) para este finetune concreto; el articulo de Spotiflow (Nature Methods, 2025) contiene los benchmarks del metodo original, pero no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa 113,76 MB en precision completa, por lo que la huella de memoria es baja y el cuello de botella sera el tamano de los volumenes 3D de entrada (minimo 32 x 96 x 96 por muestra).
- GPU recomendadas: no se especifican en la informacion disponible; al tratarse de una U-Net 3D de ~114 MB, es viable en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 para lotes grandes.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con varios GB de VRAM; no se da una cifra exacta.
- Opciones de despliegue: `bioimageio.core` (Python >= 0.11.0), CLI de `bioimageio`, y ONNX Runtime para los pesos ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spotiflow smFISH 3D (este) | U-Net 3D, deteccion de puntos | no disponible (113,76 MB) | Volumen 3D, min. 32 x 96 x 96 | BSD 3-Clause | Hugging Face (bioimage.io) |
| Spotiflow synth 3D (`thefynnbe/spotiflow-synth-3d`) | U-Net 3D, deteccion de puntos | no disponible | Volumen 3D | no disponible | Hugging Face |
| Spotiflow original `smfish_3d` (release 0.6.0) | U-Net 3D, deteccion de puntos | no disponible | Volumen 3D | BSD 3-Clause (segun el proyecto) | GitHub weigertlab/spotiflow-models |

La comparativa se limita a variantes del mismo metodo, ya que no se dispone de datos de modelos alternativos de deteccion de puntos 3D en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete fue generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales del modelo; conviene verificar la integridad de los pesos y la configuracion antes de usarlo en produccion.
- Sesgos por dependencia del protocolo de imagen: el modelo se entreno con datos de smFISH de Platynereis y puede degradarse con otras modalidades de microscopia, tipos celulares o especies.
- Riesgo de generalizacion erronea a condiciones experimentales no vistas; la model card recomienda validacion en los datos propios del usuario.
- Riesgo de confianza excesiva en las salidas del modelo sin validacion independiente, y de mala interpretacion de los resultados.
- No apto para propositos diagnosticos.
- La documentacion de datos de entrenamiento esta marcada como "missing" en la model card, lo que dificulta auditar la composicion del dataset.
- La licencia BSD 3-Clause permite uso comercial con atribucion y sin endoso; no obstante, las limitaciones cientificas anteriores siguen aplicando.
- El modelo solo procesa imagenes; no tiene capacidades de texto, codigo ni razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thefynnbe/spotiflow-smfish-3d
- Modelo base: https://huggingface.co/thefynnbe/spotiflow-synth-3d
- Repositorio Spotiflow: https://github.com/weigertlab/spotiflow
- Release de modelos Spotiflow 0.6.0: https://github.com/weigertlab/spotiflow-models/releases/tag/0.6.0
- Articulo (Nature Methods, 2025): https://www.doi.org/10.1038/s41592-025-02662-x
- Datos de entrenamiento y benchmark (Zenodo): https://www.doi.org/10.5281/zenodo.14914082
- Documentacion de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource
- Licencia BSD 3-Clause: https://spdx.org/licenses/BSD-3-Clause.html
