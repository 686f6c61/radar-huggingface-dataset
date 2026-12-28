# tysirai/RadImageNet-ResNet50-Figshare-fold5

## Resumen

`tysirai/RadImageNet-ResNet50-Figshare-fold5` es un modelo de clasificación multiclase de imágenes médicas cerebrales publicado por TysirAI dentro de su formato de repositorios `rebuild`. Se construye sobre un encoder ResNet50 preentrenado con RadImageNet (Mei et al., 2022) que se mantiene congelado, y sobre el que se añade una cabeza logística lineal entrenada para distinguir tres tipos de tumor: meningioma, glioma y tumor pituitario. El proyecto indica que se trata de la «fold 5» de una validación cruzada de cinco particiones, entrenada sin los datos de esa fold y destinada a evaluarse únicamente sobre ella.

La relevancia de este modelo está en su rol metodológico más que en su rendimiento: es un ejemplo reproducible de transfer learning desde un corpus radiológico grande (RadImageNet) hacia una tarea clínica concreta de clasificación de tumores cerebrales sobre imágenes de Figshare. La cabeza es una regresión logística de scikit-learn con estandarización integrada y `C = 1`, ajustada sobre 2421 filas de las folds 1 a 4 con el encoder totalmente congelado, por lo que el modelo es ligero en parámetros entrenables aunque hereda el coste de inferencia de ResNet50.

El repositorio no contiene los pesos del encoder: en la primera carga se descargan desde `tysirai/RadImageNet-ResNet50` a un commit fijado, se verifica su SHA-256 y se materializa `model.safetensors`; la cabeza se guarda en `head.safetensors`. La librería declarada es `tysirai` y requiere la versión v0.1.7 o posterior. Está marcado explícitamente como uso de investigación y no para diagnóstico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet50 (encoder congelado) con cabeza de regresión logística lineal |
| Parametros totales | No disponible (ResNet50 estándar, ~25,6 M en el encoder; la cifra exacta no se declara en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada de imagen); no disponible |
| Licencia | MIT (código y pesos); datos de entrenamiento: RadImageNet (disponible bajo solicitud, términos no indicados) y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`model.safetensors` descargado en la primera carga y `head.safetensors` en el repositorio) |

Otros datos de la ficha:

| Campo | Valor |
|---|---|
| Tarea | medical/classification/multiclass |
| Etiquetas de salida | meningioma, glioma, tumor pituitario |
| Entrada | `images` (imagen) |
| Salidas | `cls:logits` `Tensor(B, C)`, `cls:probs` (opcional), `cls:label` `Tensor(B) int64` (opcional) |
| Librería | tysirai (>= 0.1.7) |
| Dataset de entrenamiento | `tysirai/Figshare-Brain-Tumor-Cls@v1` (2421 filas de las folds 1-4) |
| Pretrain | RadImageNet |
| Versión | v1 |

## Arquitectura y entrenamiento

El modelo es una CNN ResNet50 estándar empleada como extractor de características. El encoder procede de RadImageNet (`RadImageNet_pytorch/ResNet50.pt`, liberado en el repositorio GitHub de BMEII-AI) y se mantiene congelado durante todo el proceso de ajuste. Sobre las características que produce el encoder se aplica una cabeza de clasificación de tres clases implementada como regresión logística lineal de scikit-learn, con la estandarización de las características plegada dentro de la propia cabeza y regularización `C = 1`. La selección de `C` se hizo maximizando la precisión balanceada sobre 256 filas correspondientes al 10 % de los pacientes de las folds 1 a 4 (semilla 0), y a continuación la cabeza se reentrenó sobre las 2421 filas completas de esas cuatro folds. No se emplea entrenamiento de extremo a extremo ni modificación de los pesos del encoder.

La validación es de tipo k-fold (5 particiones) con el protocolo `brain/figshare-fold5@v1`. Este repositorio corresponde exclusivamente a la fold 5, por lo que se entrenó con las folds 1 a 4 y debe evaluarse solo sobre la fold 5; el modelo `tysirai/RadImageNet-ResNet50-Figshare` es la variante de la fold 1. El proceso incluye descarga remota del encoder desde un commit fijado en la primera carga, con comprobación de integridad SHA-256. La ficha declara un conjunto de fidelidad (`fidelity`) con tolerancias concretas para verificar la reproducibilidad numérica de las salidas.

## Capacidades

- Clasificación de imágenes cerebrales en tres categorías: meningioma, glioma y tumor pituitario.
- Salida de logits, probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`) por lote de imágenes.
- Extracción de características visuales mediante ResNet50 preentrenado en un corpus radiológico amplio (RadImageNet).
- Procesamiento por lotes (`Tensor(B, C)`), con lo que admite inferencia sobre conjuntos de imágenes.
- Integración con el runtime específico de TysirAI (`tysirai.load("hf://tysirai/RadImageNet-ResNet50-Figshare-fold5@v1")`).
- No soporta generación de texto, razonamiento, tool calling, agentes ni capacidades multimodales más allá de la clasificación de imagen.
- Verificación de fidelidad numérica declarada para las tres salidas.

## Casos de uso

- Investigación en clasificación de tumores cerebrales: el modelo actúa como baseline reproducible para comparar estrategias de transfer learning desde RadImageNet; resulta adecuado porque expone de forma separada el encoder congelado y la cabeza lineal, con tolerancias de fidelidad documentadas.
- Validación de pipelines de IA médica en entornos académicos: sirve para comprobar que el pipeline de descarga del encoder, la verificación SHA-256 y la ejecución del runtime `tysirai` funcionan correctamente antes de lanzar experimentos más costosos.
- Análisis retrospectivo de cohortes Figshare: la salida por lotes `cls:probs` permite obtener distribuciones de probabilidad para las tres clases sobre conjuntos de imágenes y estudiar casos ambiguos.
- Selección y comparación de arquitecturas backbone: al fijar la cabeza como regresión logística y congelar el encoder, permite aislar el efecto del pretraining RadImageNet frente a otras fuentes de pretraining en la misma tarea.
- Docencia y formación en transfer learning: su combinación de encoder congelado y cabeza lineal es un ejemplo directo de protocolo probe/1 con una partición de validación claramente definida.
- Reproducibilidad de resultados en salud: los umbrales de fidelidad numérica (`atol`/`rtol` sobre `cls:probs`, `cls:logits` y `cls:label`) permiten alinear en CI que una réplica del experimento produce valores prácticamente idénticos.
- Exploración de sesgos y robustez por fold: al ser un modelo entrenado específicamente para la fold 5, facilita el análisis de la variabilidad entre particiones al combinarlo con las otras folds del mismo protocolo.

## Benchmarks y rendimiento

Resultados declarados por el autor para la fold 5 sobre el protocolo `brain/figshare-fold5@v1`:

| Metrica | Valor |
|---|---|
| Precision balanceada | 0,828 (IC 95 %: 0,800 a 0,857, remuestreando cortes) |
| Precision (accuracy) | 0,844 |
| Macro F1 | 0,824 |

Notas del autor sobre la métrica: el intervalo se obtiene remuestreando cortes individuales; si se remuestrean pacientes completos el intervalo es más ancho. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El modelo hereda el coste de inferencia de ResNet50 (~25,6 M de parámetros en el encoder) más un clasificador lineal trivial, por lo que cabe holgadamente en memoria de cualquier GPU moderna.
- Se ejecuta en GPUs de consumo (por ejemplo, cualquier NVIDIA RTX reciente o incluso CPU), dado que la carga de memoria del modelo es del orden de una fracción de gigabyte en float32; los valores exactos de VRAM por cuantización no están disponibles en la información proporcionada.
- No hay datos publicados de latencia ni de throughput. Como referencia estructural, una ResNet50 estándar en FP32 suele alcanzar decenas de milisegundos por imagen en GPU consumer modernas, pero no se facilitan cifras propias.
- Las opciones de despliegue a través de vLLM, llama.cpp, Ollama o TGI no se aplican a este modelo, que es un clasificador de imagen dependiente del runtime `tysirai`; la inferencia se realiza mediante `tysirai.load` y la llamada `model(images=...)`.
- La primera carga requiere acceso de red para descargar el encoder desde `huggingface.co/tysirai/RadImageNet-ResNet50`; a partir de ahí se puede operar en local si se cachean los pesos descargados.
- Aunque el modelo cabe en hardware modesto, la advertencia de uso del autor limita su uso a investigación y no a diagnóstico clínico en producción.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RadImageNet-ResNet50-Figshare-fold5 | Encoder ResNet50 (~25,6 M) + cabeza lineal (no declarado) | No aplica | Precisión balanceada 0,828 en fold 5 | MIT (código y pesos); datos RadImageNet bajo solicitud | Hugging Face (repo de 0,0 GB; encoder descargado de otro repo) |
| tysirai/RadImageNet-ResNet50-Figshare (fold 1) | Encoder ResNet50 + cabeza lineal | No aplica | No disponible en la información proporcionada | MIT | Hugging Face |
| Modelos genéricos ResNet50 preentrenados en ImageNet adaptados a clasificación de tumores cerebrales | ~25,6 M + cabeza | No aplica | No disponible | Variable | Disponible (torchvision y similares) |
| RadImageNet-ResNet50 original (BMEII-AI) | ResNet50 (~25,6 M) | No aplica | No disponible en la información proporcionada | Según el repositorio BMEII-AI | GitHub (release PyTorch) |

La comparativa más estricta es con las otras folds del mismo protocolo y con el encoder original, ya que comparten arquitectura y pretraining.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para investigación y no para diagnóstico clínico.
- Este modelo corresponde exclusivamente a la fold 5: fue entrenado con las folds 1 a 4, y puntuarlo sobre otra fold invalidaría la evaluación. Para las demás folds deben usarse los modelos correspondientes de la misma familia.
- Los intervalos de confianza dependen de la unidad de remuestreo: el autor advierte de que el intervalo sobre cortes es más estrecho que el que se obtendría remuestreando pacientes completos.
- El repositorio no contiene los pesos del encoder; la primera ejecución depende de la disponibilidad de `huggingface.co/tysirai/RadImageNet-ResNet50` en un commit fijado y de la verificación SHA-256, por lo que cambios o indisponibilidad en ese repositorio romperían la carga.
- Requiere `tysirai` >= 0.1.7; el formato y la API de la librería no son estándar y limitan la portabilidad frente a `transformers` o `timm`.
- Los datos de entrenamiento tienen términos no homogéneos: RadImageNet está disponible bajo solicitud con condiciones no especificadas en el repositorio, mientras que la parte de Figshare es CC-BY-4.0. Aunque el código y los pesos se liberan bajo MIT, la redistribución y el uso comercial sobre los datos originales requieren revisar las condiciones de RadImageNet.
- La head es un modelo lineal sobre características congeladas; es probable que su capacidad de generalización a centros, escáneres o protocolos de adquisición distintos sea más frágil que la de un modelo ajustado de extremo a extremo o con mayor capacidad.
- No hay información sobre sesgos por subpoblación (edad, sexo, tipo de escáner) ni evaluación externa; dado el tamaño moderado de la cohorte (2421 filas en cuatro folds) conviene validar antes de cualquier uso aplicado.
- Los datos de cuantización y de latencia no están disponibles, por lo que no se puede planificar un despliegue en producción con cifras fiables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare-fold5
- Encoder referenciado: https://huggingface.co/tysirai/RadImageNet-ResNet50
- Variante de la fold 1: https://huggingface.co/tysirai/RadImageNet-ResNet50-Figshare
- Dataset de entrenamiento: https://huggingface.co/tysirai/Figshare-Brain-Tumor-Cls (referencia `tysirai/Figshare-Brain-Tumor-Cls@v1`)
- Paper RadImageNet: Mei et al., Radiology: Artificial Intelligence 4(5): e210315, 2022 — https://doi.org/10.1148/ryai.210315
- Código original y pesos ResNet50: https://github.com/BMEII-AI/RadImageNet
