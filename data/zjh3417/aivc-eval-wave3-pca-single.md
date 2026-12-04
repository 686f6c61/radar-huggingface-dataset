# zjh3417/aivc-eval-wave3-pca-single

## Resumen

`zjh3417/aivc-eval-wave3-pca-single` no es un modelo de lenguaje ni una red neuronal entrenada de extremo a extremo, sino un repositorio de artefactos de evaluación del benchmark AIVC-Eval (tercera oleada, variante "pca-single"). Contiene ficheros numéricos `.npy` con representaciones PCA (matrices `X_pca.npy`, `test_pca.npy`, vectores `mean.npy` y `components.npy`) y pequeños clasificadores de tarea serializados como `classifier_state.pt`, derivados de cohortes de datos de célula única (COVID-19, PBMC10K, Zheng68K, Lung, Liver, Heart, MS, Mye, Pancrm, hPancreas, Perirhinal Cortex).

El propósito del repositorio es servir como material reproducible para recetas de evaluación sobre datos de transcriptómica de célula única, apoyándose en flujos de referencia como scBERT (Zheng et al.) y scGPT (Bo Wang Lab), además de los conjuntos de datos CellFM publicados en 2025. Cada fichero se identifica por su ruta, cohorte de origen, licencia y hash SHA-256, y el autor indica que debe usarse la revisión del repositorio y el SHA-256 correspondientes a la receta del catálogo AIVC-Eval.

Por tanto, no se trata de un modelo generativo con arquitectura transformer, pesos en safetensors o GGUF, ni con ventana de contexto lingüística. Es un paquete de evaluación bioinformática de uso académico, con licencia CC-BY-NC-4.0 para la contribución del proyecto y obligación de conservar los avisos de las fuentes originales. Su relevancia radica en la reproducibilidad de pipelines de evaluación en biología computacional, no en capacidades de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal de lenguaje; artefactos PCA (representaciones numéricas) y clasificadores de tarea serializados en PyTorch (`classifier_state.pt`) |
| Parametros totales | No disponible (los clasificadores ocupan entre ~14 KB y ~16 KB por fichero; no se especifica el número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico; los datos son matrices numéricas) |
| Licencia | `other`; contribución del proyecto bajo CC-BY-NC-4.0 (uso académico), con conservación de avisos de las fuentes upstream |
| Formato de pesos | `.npy` (NumPy) para PCA y `.pt` (PyTorch) para los clasificadores |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Los artefactos consisten en representaciones PCA ajustadas por proyecto sobre datos de expresión de célula única: matrices de componentes (`components.npy` de ~1,2 MB), medias (`mean.npy` de ~24 KB), matrices de entrenamiento y test proyectadas (`X_pca.npy`, `test_pca.npy`) y clasificadores lineales o poco profundos guardados como `state_dict` de PyTorch (`classifier_state.pt`, entre 14 y 16 KB). El nombre "pca-single" sugiere una variante de representación PCA única por cohorte, en contraposición a configuraciones múltiples.

Las cohortes cubiertas incluyen COVID-19, PBMC10K, Zheng68K, Lung, Liver, Heart, MS, Mye, Pancrm, hPancreas y Perirhinal Cortex. Las fuentes upstream citadas son el flujo de referencia scBERT de Tencent AI Lab Healthcare, la colección de datos de scGPT del Bo Wang Lab y los conjuntos CellFM (2025). No se documentan detalles sobre número de tokens, composición del dataset, ni procesos de RLHF/DPO, ya que no aplican a este tipo de artefacto. La innovación técnica es la trazabilidad mediante hashes SHA-256 por fichero y la separación explícita entre contribución del proyecto y materiales upstream.

## Capacidades

- Almacenamiento y distribución de representaciones PCA reproducibles para cohortes de célula única.
- Clasificación de tareas sobre datos transcriptómicos mediante clasificadores serializados.
- Verificación de integridad de ficheros mediante SHA-256.
- Soporte de recetas de evaluación del catálogo AIVC-Eval.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no es un modelo lingüístico).
- No dispone de modo thinking ni capacidades especiales de inferencia generativa.

## Casos de uso

- Reproducción de experimentos de evaluación en transcriptómica de célula única: usar los ficheros `X_pca.npy` y `test_pca.npy` junto con el SHA-256 indicado para replicar exactamente la partición de entrenamiento y test de una cohorte concreta (por ejemplo, PBMC10K o Zheng68K).
- Comparación de clasificadores de tarea: cargar `classifier_state.pt` en PyTorch y evaluar métricas sobre la representación PCA de la cohorte correspondiente, sirviendo como baseline frente a modelos como scBERT o scGPT.
- Auditoría de integridad de datasets: verificar que los artefactos descargados coinciden con los hashes publicados antes de incorporarlos a un pipeline de investigación.
- Integración en pipelines bioinformáticos: incorporar las matrices PCA como entrada a modelos posteriores (por ejemplo, transformers de célula única) en lugar de recalcular la proyección, ahorrando tiempo de preprocesado.
- Docencia y formación: utilizar las cohortes incluidas (COVID-19, Lung, Liver, Heart, MS) como ejemplos didácticos de reducción de dimensionalidad y clasificación en datos biológicos.
- Validación cruzada de cohortes: emplear los pares `mean.npy`/`components.npy` para proyectar nuevos datos de la misma cohorte y comprobar la coherencia de la representación con la publicada.
- Referencia para benchmarking metodológico: comparar nuevas técnicas de representación (autoencoders, modelos fundacionales) contra la línea base PCA incluida en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: mínima; los ficheros son de tamaño reducido (el repositorio completo ocupa 0,0 GB según Hugging Face, con ficheros individuales de entre ~14 KB y ~5,5 MB).
- GPU recomendadas: no se requiere GPU; la carga de matrices NumPy y clasificadores pequeños puede hacerse en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: NumPy y PyTorch en Python; no aplican vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen del tamaño de las matrices y del hardware, pero serán del orden de milisegundos para los clasificadores incluidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zjh3417/aivc-eval-wave3-pca-single` | Artefactos PCA + clasificadores de tarea | No disponible (clasificadores de ~14-16 KB) | No aplica | CC-BY-NC-4.0 (contribución) | Hugging Face |
| scBERT (Tencent AI Lab Healthcare) | Modelo transformer para célula única | No disponible en la información | No disponible | Ver repositorio upstream | GitHub |
| scGPT (Bo Wang Lab) | Modelo fundacional para célula única | No disponible en la información | No disponible | Ver repositorio upstream | GitHub |
| CellFM (2025) | Modelo fundacional para célula única | No disponible en la información | No disponible | CC BY 4.0 (datasets) | Zenodo |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generación de texto, código, razonamiento ni tareas lingüísticas.
- La licencia CC-BY-NC-4.0 restringe el uso a fines no comerciales; el uso comercial requiere autorización expresa.
- Obligación de conservar los avisos y atribuciones de las fuentes upstream (scBERT, scGPT, CellFM) al redistribuir o derivar.
- Riesgo de desalineación si se usan ficheros con hashes distintos a los indicados en la receta del catálogo AIVC-Eval.
- Las representaciones PCA están ajustadas por proyecto y cohorte; no son transferibles directamente a otras cohortes sin recalcular la proyección.
- No se documentan sesgos, métricas de rendimiento ni validaciones externas en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que limita la evidencia de uso comunitario.
- La fecha de creación indicada (2026-12-01) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zjh3417/aivc-eval-wave3-pca-single
- scBERT (upstream): https://github.com/TencentAILabHealthcare/scBERT
- scGPT datos (upstream): https://github.com/bowang-lab/scGPT/blob/main/data/README.md
- CellFM datasets (Zenodo): https://zenodo.org/records/15138665
- Licencia CC-BY-NC-4.0: https://creativecommons.org/licenses/by-nc/4.0/
