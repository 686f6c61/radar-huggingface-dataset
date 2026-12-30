# SZLHOLDINGS/Moons-Nano

## Resumen

Moons-Nano es un artefacto de referencia publicado por SZLHOLDINGS que consiste en un clasificador MLP de juguete (2→8→2) escrito en NumPy puro, pensado para estudiar la frontera de decisión del problema sintético "two-moons". No es un modelo de lenguaje ni una foundation model: el propio autor lo etiqueta explícitamente como "software / reference / test fixture" y advierte que no debe tratarse como un modelo de producción. El repositorio de Hugging Face pesa 0,0 GB y el archivo de pesos `moons.npz` ocupa 1.302 bytes.

El entrenamiento se realizó en CPU con NumPy y descenso de gradiente estocástico (SGD), con una capa oculta de anchura 8, activación tanh y softmax sobre 2 clases. El autor reporta una accuracy de 0,93 y una pérdida de 0,1297 sobre los datos de entrenamiento sintéticos (semilla 20260721, 400 pasos), pero insiste en que estas cifras no constituyen una evaluación de generalización ni un benchmark publicado. CUDA y las mediciones de energía se declaran "UNAVAILABLE".

Su relevancia es metodológica más que funcional: sirve como fixture de trazabilidad y como ejemplo mínimo de un MLP entrenado que realmente se ejecutó, con recibos de entrenamiento y hashes SHA-256 documentados, dentro de la doctrina de "governed AI" del proyecto SZL-Khipu. Para desarrolladores e investigadores, el interés está en el patrón de verificación y en la honestidad declarativa de las métricas, no en el rendimiento del clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP 2→8→2 (tanh + softmax), NumPy puro |
| Parametros totales | 42 floats (W1 [8,2], b1 [8], W2 [2,8], b2 [2]); "unos pocos cientos de floats" según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificador de vectores de 2 dimensiones) |
| Tipos de cuantizacion | No disponible (pesos en `float64` sin cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (`moons.npz`, 1.302 bytes, arrays `float64`, carga con `numpy.load(..., allow_pickle=False)`) |

## Arquitectura y entrenamiento

Red neuronal de dos capas totalmente conectadas con anchura oculta 8 y salida de 2 clases. Las matrices de pesos son `W1` de forma `[8, 2]`, `b1` de forma `[8]`, `W2` de forma `[2, 8]` y `b2` de forma `[2]`, todas en `float64`. La función de activación oculta es tanh y la salida usa softmax. El entrenamiento se hizo con SGD sobre el conjunto sintético two-moons generado por el paquete `szl_khipu.train.moons` (semilla 20260721, 400 pasos), en CPU y sin aceleración CUDA.

No hay datos de corpus, número de tokens, RLHF ni DPO porque no hay un modelo de lenguaje detrás. El autor documenta que las cifras de accuracy 0,93 y pérdida 0,12973121797997034 provienen de un recibo de entrenamiento firmado como "REPORTED" sobre los datos de entrenamiento, no sobre un conjunto de validación. El SHA-256 reportado del archivo es `dda50e3b293534de3f5aec01ebf9f8d6688e06069931618dfd35f01369904104`, no rehasheado en la revisión de la model card. La carga y la pasada forward viven en el paquete `szl_khipu`; el repositorio de Hugging Face no incluye `config.json` ni loader empaquetado.

## Capacidades

- Clasificación binaria de puntos 2D en el problema sintético two-moons.
- No genera texto, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- Capacidad especial: ninguna más allá de servir como fixture de referencia con trazabilidad documentada (recibo de entrenamiento, hashes y esquema de arrays).

## Casos de uso

- Docencia de fundamentos de redes neuronales: el modelo permite ilustrar a mano el cálculo forward (dos capas, tanh, softmax) y comprobar empíricamente cómo un MLP de 42 parámetros separa dos lunas sintéticas sin dependencias de frameworks.
- Pruebas unitarias de loaders NumPy: el archivo `moons.npz` sirve como fixture para validar funciones que cargan arrays con `numpy.load(..., allow_pickle=False)` y verifican formas y tipos `float64`.
- Verificación de integridad de artefactos en pipelines de CI: el SHA-256 reportado y el recibo `TRAINING_RECEIPT.json` permiten comprobar que una descarga coincide con lo documentado, como prueba de concepto de gobernanza de artefactos.
- Reproducibilidad mínima en investigación de metodologías: con semilla fija (20260721) y 400 pasos se puede reproducir el entrenamiento en cualquier CPU y comparar accuracy y pérdida con las cifras reportadas.
- Prototipado de la frontera de decisión two-moons antes de escalar a un modelo mayor: sirve como línea base trivial para contrastar implementaciones propias de MLP o de librerías como scikit-learn.
- Validación de entornos de ejecución NumPy en entornos aislados sin GPU: al ser CPU-only y no declarar CUDA, se usa para comprobar que un entorno Python+NumPy funciona correctamente antes de ejecutar cargas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente métricas de entrenamiento sobre el conjunto sintético: accuracy 0,93 y pérdida 0,12973121797997034 (semilla 20260721, 400 pasos), declaradas explícitamente como "REPORTED" y no válidas como evaluación de generalización.

## Requisitos de hardware

- VRAM: no aplica; ejecución en CPU con NumPy (`float64`).
- GPU recomendadas: no aplica; la model card declara CUDA "UNAVAILABLE" y no documenta aceleración por GPU.
- Consumer GPU: no es necesaria; el tamaño del artefacto (1.302 bytes) hace trivial la ejecución en cualquier máquina.
- Opciones de despliegue: carga directa con `numpy.load` o a través del paquete `szl_khipu` (repositorio GitHub). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, y no se declara ningún endpoint servido ni revisión desplegada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moons-Nano (SZLHOLDINGS) | 42 floats (MLP 2→8→2) | No aplica | Accuracy 0,93 (entrenamiento, REPORTED) | Apache-2.0 | Hugging Face, repo NumPy |
| MLP equivalente en scikit-learn (`MLPClassifier`) | Configurable (p. ej. 2→8→2) | No aplica | Depende del diseño del experimento | BSD-3-Clause | Paquete `scikit-learn` |
| MLP mínimo en PyTorch | Configurable (p. ej. 2→8→2) | No aplica | Depende del diseño del experimento | BSD-3-Clause | Paquete `torch` |

No disponible información de comparativas contrastadas del autor frente a terceros. La model card advierte explícitamente que este fixture no cualifica a ningún modelo mayor y que no es "SZL-Khipu-1.5B", QLoRA ni un modelo de chat.

## Limitaciones y advertencias

- Estado declarado: "SOFTWARE / REFERENCE / TEST FIXTURE". No es un modelo de producción.
- Las métricas (accuracy 0,93, pérdida 0,1297) son de entrenamiento y etiquetadas "REPORTED"; no establecen generalización ni held-out performance.
- El ejemplo de la model card entrena un fixture nuevo y no carga el archivo publicado; hay que igualar el esquema de arrays y el loader antes de usarlo.
- No se incluye `config.json` ni loader empaquetado en el repositorio de Hugging Face; la implementación forward está en `szl_khipu`.
- Los pesos no se rehashearon en la revisión de la model card; el SHA-256 es "receipt-reported".
- CUDA y medición de energía están marcadas como "UNAVAILABLE"; el documento advierte explícitamente contra cifras energéticas fabricadas.
- La "Λ uniqueness" se clasifica como "Conjecture 1 OPEN" y "ADVISORY"; no debe interpretarse como teorema.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías de soporte, despliegue ni servicio.
- No apto para tareas de NLP, visión, agentes ni generación de texto.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/Moons-Nano
- Snapshot revisado: https://huggingface.co/SZLHOLDINGS/Moons-Nano/blob/77d002f9314dc0c86cd0f14e63fff60364929652/README.md
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/Moons-Nano/blob/77d002f9314dc0c86cd0f14e63fff60364929652/TRAINING_RECEIPT.json
- Fuente canónica (GitHub `szl-khipu`): https://github.com/szl-holdings/szl-khipu
- README fuente en GitHub: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/Moons-Nano/README.md
- Revisión de publisher source: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/Moons-Nano/README.md
- Space relacionado (Command Lab): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Hermano en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-khipu
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
