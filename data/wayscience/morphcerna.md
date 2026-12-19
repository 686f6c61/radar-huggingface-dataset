# WayScience/morphcerna

## Resumen

morphcerna es una colección de modelos de decisión de pequeño tamaño desarrollados por WayScience para el análisis de imágenes de microscopía de fluorescencia. El repositorio agrupa una docena de aproximaciones distintas (reglas fijas, gradient boosting, modelos tabulares de aprendizaje en contexto como TabPFN v2, TabDPT o TabICL v2, y adaptadores LoRA sobre modelos de lenguaje como Kev-0.8B y Nimble-9B) que resuelven tres decisiones concretas a partir de 11 medidas extraídas de una imagen: si el campo está enfocado, qué algoritmo de segmentación de núcleos aplicar (Otsu con componentes conexas u Otsu con watershed) y qué configuración de parámetros usar para ese algoritmo.

El proyecto no es un modelo generativo ni un modelo de visión: es un banco comparativo de clasificadores tabulares y adaptadores sobre LLM que operan sobre vectores de 11 características. Su relevancia radica en que documenta de forma reproducible cómo distintas familias de modelos tabulares modernos (GBDT, TabPFN, TabICL, TabM, RealMLP, TabDPT) y adaptadores LoRA sobre LLM rinden en una tarea científica acotada, con pesos publicados en safetensors y sin pickles por motivos de seguridad.

El repositorio ocupa 1,5 GB en total, aunque la mayor parte corresponde a los checkpoints de TabICL v2 (3 × 331 MB) y a los adaptadores LoRA de Nimble (2 × 166 MB). Los modelos base de TabPFN v2, TabDPT 1.3 y Mitra-v2 no se incluyen: solo se distribuyen las filas de entrenamiento o los resultados. El autor lo describe explícitamente como prototipos de investigación cuyos resultados deben tratarse como evidencia, no como decisiones de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Colección heterogénea: reglas fijas, GBDT (LightGBM, CatBoost), modelos tabulares en contexto (TabPFN v2, TabDPT 1.3, TabICL v2), MLP tabulares (RealMLP TD, TabM) y adaptadores LoRA sobre LLM (Kev-0.8B sobre Qwen3.5-0.8B-Base; Nimble-9B sobre Bespoke-Nimble-9B-v3) |
| Parametros totales | No disponible como cifra única; por componente: `fixed` 8 KB, `lightgbm` 150 KB, `catboost` 46 KB, `tabpfn-context` 24 KB (solo filas de contexto), `kev-fine-tuned` 1,7 MB, `kev-frozen-backbone` 66 KB, `kev-pointer` 2,1 MB, `kev-residual` 16 KB, `realmlp` 1,8 MB, `tabm` 8,6 MB, `tabdpt` 42 KB (solo filas), `tabicl-fine-tuned` 3 × 331 MB, `nimble-fine-tuned-adapter` 2 × 166 MB |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje de propósito general; las entradas son vectores de 11 características) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` con licencia por carpeta (`per-folder`), enlazada en LICENSES.md; el adaptador Nimble es solo no comercial |
| Formato de pesos | `.safetensors` y `.json` para RealMLP, TabM y TabDPT; `.pt` y `.ckpt` solo con tensores (cargables con `torch.load(..., weights_only=True)`) para los componentes Kev y TabICL; sin pickles |

## Arquitectura y entrenamiento

morphcerna no es un único modelo sino un banco de comparación. La tarea común es triple: clasificación binaria de enfoque (in focus / out of focus), selección de algoritmo de segmentación de núcleos (Otsu + componentes conexas frente a Otsu + watershed) y selección de configuración de parámetros para el algoritmo elegido. La entrada en todos los casos son 11 medidas calculadas a partir de la imagen de microscopía, no la imagen en bruto.

Las familias representadas cubren el espectro tabular actual. Por un lado, baselines clásicos: una receta fija con una regla manual por tarea (`fixed`, 8 KB) y gradient boosting con LightGBM (150 KB) y CatBoost (46 KB), uno por tarea. Por otro, modelos tabulares de aprendizaje en contexto: TabPFN v2 (se distribuyen solo las filas de contexto y etiquetas, 24 KB, sin pesos), TabDPT 1.3 (filas de entrenamiento, 42 KB, sin pesos) y TabICL v2 ajustado (tres checkpoints de 331 MB, cada uno con estado de entrenamiento). También se incluyen MLP tabulares modernos: RealMLP TD (1,8 MB, ejecutable solo con NumPy) y TabM (8,6 MB, ejecutable con NumPy y SciPy). Además se evalúa Mitra-v2 (autogluon), del que solo se publican puntuaciones y comprobación de refit, sin pesos, porque Mitra ajusta dentro de cada predicción.

La rama basada en LLM usa Kev-0.8B (construido sobre Qwen3.5-0.8B-Base) con tres cabezas de decisión: una versión fine-tuned completa (1,7 MB), una con backbone congelado (66 KB), un puntero que elige entre las opciones permitidas (2,1 MB) y capas residuales de corrección más un control lineal (16 KB). La rama Nimble usa dos adaptadores LoRA (`algorithm/` y `focus/`) de 166 MB cada uno sobre Bespoke-Nimble-9B-v3, cuyo adaptador Nimble ya está fusionado en Qwen3.5-9B. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el autor indica que son modelos de investigación y que los resultados deben tratarse como evidencia.

## Capacidades

- Clasificación binaria de enfoque de una imagen de microscopía de fluorescencia a partir de 11 medidas tabulares.
- Selección entre dos algoritmos de segmentación de núcleos (Otsu con componentes conexas u Otsu con watershed).
- Selección de la configuración de parámetros óptima para el algoritmo escogido.
- Ejecución ligera sin GPU para RealMLP y TabM (solo NumPy y SciPy).
- Ejecución con pesos en safetensors y JSON, sin pickles, mediante el cargador `code/safe_weights.py`.
- Aprendizaje en contexto con TabPFN v2 y TabDPT 1.3 (el usuario aporta las filas de entrenamiento en tiempo de predicción).
- Ajuste fino por tarea con TabICL v2 (un checkpoint por tarea).
- Adaptadores LoRA sobre LLM (Kev-0.8B y Nimble-9B) para las decisiones de algoritmo y enfoque.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Control de calidad de adquisición en microscopía: el modelo de enfoque permite descartar automáticamente campos desenfocados antes de pasar a la segmentación, evitando gastar cómputo en imágenes inservibles. Es adecuado porque la decisión es binaria y se toma sobre 11 medidas baratas de calcular.
- Selección automática del algoritmo de segmentación de núcleos: en un pipeline de análisis de fluorescencia, el modelo decide entre Otsu con componentes conexas y Otsu con watershed según las características del campo, lo que evita que un operador humano pruebe ambos en cada imagen.
- Ajuste de parámetros de segmentación por campo: el modelo elige la configuración de parámetros del algoritmo seleccionado, reduciendo el barrido manual de hiperparámetros en experimentos de alto rendimiento.
- Benchmark reproducible de modelos tabulares: el repositorio permite comparar GBDT, TabPFN, TabICL, TabM, RealMLP, TabDPT, Mitra y adaptadores LoRA sobre una misma tarea científica con datos y pesos publicados, útil para investigadores que quieran evaluar familias tabulares modernas.
- Integración en pipelines ligeros sin GPU: RealMLP y TabM se ejecutan solo con NumPy y SciPy, lo que permite desplegarlos en entornos de laboratorio con recursos limitados o en servidores sin acelerador.
- Evaluación de adaptadores LoRA sobre LLM pequeños para tareas tabulares: los adaptadores de Kev-0.8B y Nimble-9B sirven para estudiar si un LLM de 0,8B o 9B con LoRA compite con GBDT en decisiones tabulares acotadas.
- Auditoría de seguridad de artefactos de modelo: el repositorio documenta la sustitución de pickles por safetensors y JSON con verificación de diferencias máximas (9e-7) y hashes de los pickles originales, útil como referencia para equipos que quieran eliminar pickles de sus propios repositorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye puntuaciones de Mitra-v2 y comprobaciones de refit, así como recibos de verificación de la migración de pickles a safetensors, pero no se proporcionan tablas comparativas de métricas (exactitud, F1, IoU) entre los distintos modelos de la colección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada. Los componentes ligeros (`fixed`, `lightgbm`, `catboost`, `realmlp`, `tabm`, `kev-frozen-backbone`, `kev-residual`) ocupan entre 8 KB y 8,6 MB y pueden ejecutarse en CPU.
- Los componentes mayores (`tabicl-fine-tuned` con 3 × 331 MB y `nimble-fine-tuned-adapter` con 2 × 166 MB) requieren cargar checkpoints de cientos de MB; no se documenta VRAM mínima.
- GPU recomendadas: no disponibles. No se especifican modelos de GPU soportados ni requisitos de acelerador.
- Cabe en GPU de consumo: no disponible como afirmación explícita; por tamaño de pesos, los componentes de menos de 10 MB son viables en CPU y los de cientos de MB caben en GPUs de consumo, pero el autor no lo documenta.
- Opciones de despliegue: carga mediante `code/safe_weights.py` para RealMLP, TabM y TabDPT; `torch.load(path, weights_only=True)` para los `.pt` y `.ckpt`; ejecución de RealMLP solo con NumPy y de TabM con NumPy y SciPy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| morphcerna (`fixed`) | 8 KB | No aplica (11 características) | No disponible | per-folder | Pesos incluidos |
| morphcerna (`lightgbm`) | 150 KB | No aplica | No disponible | per-folder | Pesos incluidos |
| morphcerna (`catboost`) | 46 KB | No aplica | No disponible | per-folder | Pesos incluidos |
| morphcerna (`tabpfn-context`) | 24 KB (solo filas) | No aplica | No disponible | per-folder | Pesos de TabPFN v2 no incluidos |
| morphcerna (`tabdpt`) | 42 KB (solo filas) | No aplica | No disponible | per-folder | Pesos de TabDPT 1.3 no incluidos |
| morphcerna (`tabicl-fine-tuned`) | 3 × 331 MB | No aplica | No disponible | per-folder | Checkpoints incluidos |
| morphcerna (`realmlp`) | 1,8 MB | No aplica | No disponible | per-folder | Pesos incluidos |
| morphcerna (`tabm`) | 8,6 MB | No aplica | No disponible | per-folder | Pesos incluidos |
| morphcerna (`kev-fine-tuned`) | 1,7 MB | No aplica | No disponible | per-folder | Pesos incluidos |
| morphcerna (`nimble-fine-tuned-adapter`) | 2 × 166 MB | No aplica | No disponible | No comercial | Adaptadores incluidos |

No se dispone de resultados de rendimiento publicados que permitan comparar numéricamente estos componentes entre sí ni frente a alternativas externas. La comparativa se limita a tamaño, licencia y disponibilidad de pesos.

## Limitaciones y advertencias

- El autor describe explícitamente los modelos como prototipos de investigación y recomienda tratar sus salidas como evidencia, no como decisiones de producción.
- Cada carpeta tiene su propia licencia; es obligatorio leer LICENSES.md antes de usar cualquier componente. El adaptador Nimble es solo no comercial.
- Los modelos de TabPFN v2, TabDPT 1.3 y Mitra-v2 no incluyen pesos: solo se distribuyen filas de contexto o resultados, por lo que no son autónomos sin la dependencia upstream correspondiente.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación de robustez fuera de los paneles de prueba mencionados (Kromp, BBBC038v1, HeLaCytoNuc y un barrido z de light-sheet).
- Las entradas son vectores de 11 medidas; el modelo no procesa imágenes en bruto, por lo que la calidad de la decisión depende de la extracción previa de esas medidas.
- No se documentan idiomas soportados ni capacidades multilingües.
- La licencia `per-folder` implica que los términos pueden variar entre componentes; no se garantiza uso comercial uniforme en todo el repositorio.
- Los checkpoints `.pt` y `.ckpt` solo contienen tensores y deben cargarse con `torch.load(..., weights_only=True)`; no se recomienda su carga sin esa restricción.
- No hay información sobre latencia, throughput ni requisitos mínimos de hardware, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WayScience/morphcerna
- Licencias por carpeta: https://huggingface.co/d33bs/morphcerna/blob/main/LICENSES.md
- Cargador de pesos seguros: `code/safe_weights.py` dentro del repositorio
- Recibos de verificación: `safe-weights/verify-receipt.json` y `safe-weights/export-receipt.json` dentro del repositorio
