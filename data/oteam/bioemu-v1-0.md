# oteam/bioemu-v1.0

## Resumen

BioEmu v1.0 es un modelo de difusión para la generación de ensamblados conformacionales de equilibrio de proteínas. Lo publica el equipo OFoldX (`oteam`) en el Hub como implementación no oficial del BioEmu descrito por Microsoft Research en el artículo "Scalable emulation of protein equilibrium ensembles with generative deep learning" (Science, 2025). No es un modelo de lenguaje: su tarea es muestrear estructuras de backbone de proteínas que aproximan la distribución de Boltzmann a partir de una secuencia y unos embeddings precomputados.

El modelo opera sobre marcos de residuos del backbone (`N`, `CA`, `C`, `CB` y `O`) mediante una red de puntuación de atención por puntos invariante al estilo DiG, condicionada con embeddings de pares y simples compatibles con Evoformer. La difusión inversa, con desruidores DPM-Solver o Heun estocástico, devuelve un conjunto de conformaciones muestreadas de la distribución de equilibrio aprendida.

Con 31,28 millones de parámetros y un repositorio de 0,1 GB, es un modelo pequeño comparado con los grandes modelos biológicos actuales, pensado para ejecutarse en GPU de consumo. Esta versión v1.0 corresponde al checkpoint del preprint, entrenado con 161 mil estructuras del AFDB, 216 ms de dinámica molecular y 19 mil medidas de energía libre de plegado, por detrás de las variantes v1.1 y v1.2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión sobre marcos de backbone de residuos; red de puntuación de atención por puntos invariante al estilo DiG, condicionada por embeddings simples y de pares compatibles con Evoformer |
| Parámetros totales | 31.284.486 (31,284 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada por secuencia de proteína) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

Datos arquitectónicos adicionales de la model card: 8 capas de atención, 32 cabezas, anchura de modelo 512, anchura de pares 256, anchura feed-forward 1024, 64 buckets de posición relativa y sin embeddings extra de residuo. Coste computacional estimado por forward: 1,553 GFLOPs y 0,775 GMACs sobre una entrada sintética pequeña.

## Arquitectura y entrenamiento

BioEmu es un modelo de difusión sobre frames de residuos del backbone proteico. El score network de atención por puntos invariante al estilo DiG predice campos de puntuación para traslaciones en coordenadas cartesianas y rotaciones en SO(3), condicionado por embeddings simples (384 dimensiones en el ejemplo de uso) y de pares (128 dimensiones) compatibles con Evoformer. La difusión inversa emplea por defecto el desruidor DPM-Solver con 50 pasos, con opción de Heun estocástico de 100 pasos, y devuelve un `BioEmuFoldResult` con átomos `N`, `CA`, `C`, `CB` y `O`. El postprocesado filtra por defecto muestras no físicas (`filter_samples=False` para conservarlas).

La versión v1.0 se entrenó con un snapshot curado y estructuralmente diverso del AlphaFold Database de julio de 2024, agrupado por secuencia y estructura, junto con 161 mil estructuras del AFDB, 216 ms de simulaciones de dinámica molecular (MD) y 19 mil medidas de energía libre de plegado. Las variantes posteriores aumentan la cobertura: v1.1 usa el mismo AFDB y MD con 502 mil medidas de energía libre, y v1.2 incorpora 145,4 ms de MD, 1,3 millones de medidas y embeddings aprendidos de tipo de residuo y par de residuos (53,108 M de parámetros). No consta información sobre RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Generación de ensamblados conformacionales de equilibrio proteico: muestreo de conjuntos de conformaciones de backbone (`N`, `CA`, `C`, `CB`, `O`) mediante difusión en SO(3).
- Muestreo configurable: número de muestras por secuencia, semilla, y desruidores DPM-Solver (50 pasos, por defecto) o Heun estocástico (100 pasos).
- Condicionamiento con embeddings simples y de pares compatibles con Evoformer, ya sea pasados explícitamente o leídos de caché (`<sha256(sequence)>_single.npy` y `<sha256(sequence)>_pair.npy`).
- Filtrado de muestras no físicas (puntuación `physical_valid`) en el postprocesado.
- No dispone de herramientas de lenguaje natural, tool calling, agentes, capacidades multilingües ni visión: su dominio es exclusivamente estructural y biológico.

## Casos de uso

- Exploración de paisajes conformacionales de proteínas: muestrear decenas de conformaciones por secuencia para identificar estados alternativos o desplegados parcialmente, con un coste de 50 pasos DPM-Solver por muestra.
- Priorización de mutaciones en ingeniería de proteínas: generar ensamblados de la proteína silvestre y de variantes para comparar la diversidad conformacional y detectar desestabilización sin ejecutar dinámica molecular de nanosegundos a microsegundos.
- Precribado en descubrimiento de fármacos: generar conformaciones representativas de la diana antes de acoplamiento molecular, reduciendo la dependencia de estructuras cristalográficas únicas.
- Generación sintética para entrenamiento de modelos estructurales: crear conjuntos ampliados de conformaciones etiquetadas por `physical_valid` para aumentar el dataset de modelos predictivos aguas abajo.
- Complemento a la dinámica molecular: usar el ensamblado como punto de partida o para recalcular funciones de distribución radial y contactos de forma rápida (216 ms de MD emulados con un modelo de 31 M de parámetros).
- Integración en pipelines estructurales de OFoldX: el modelo se invoca mediante `ofoldx.pipeline("fold", model="oteam/bioemu")` y puede encadenarse directamente con otras herramientas de plegado de la biblioteca.
- Validación de calidad de secuencia: comparar la dispersión conformacional esperada frente a la observada en modelos predictivos para detectar regiones intrínsecamente desordenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona únicamente el coste computacional del forward (1,553 GFLOPs y 0,775 GMACs sobre una entrada sintética pequeña) y las cifras de entrenamiento por variante. Las métricas de calidad de ensamblados (por ejemplo, energía libre de plegado o cobertura de estados) constan en el artículo de Science, pero no se reportan numéricamente en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada; con 31,28 M de parámetros en safetensors y un repo de 0,1 GB, el peso del modelo en fp32 ronda los 125 MB y en fp16 los 63 MB, por lo que la memoria dominante será la de embeddings y del muestreo (N muestras simultáneas).
- GPU recomendadas: no se indican en la información disponible. Por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería poder ejecutar el modelo; se recomienda verificar con la documentación de OFoldX.
- Cuantizaciones: no se documentan (no hay GGUF ni formatos alternativos listados).
- Opciones de despliegue: únicamente a través de la biblioteca `ofoldx` (`pip install ofoldx`), con `ofoldx.pipeline("fold", model="oteam/bioemu")`. No consta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles numéricamente. El muestreo por defecto ejecuta 50 pasos DPM-Solver por muestra; con Heun estocástico son 100 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|
| bioemu-v1.0 (este) | 31,284 M | 161k AFDB, 216 ms MD, 19k energías libres de plegado | AGPL-3.0 | Hugging Face (oteam/bioemu-v1.0) |
| bioemu-v1.1 | 31,284 M | 161k AFDB, 216 ms MD, 502k energías libres | no disponible | Hugging Face (oteam/bioemu-v1.1) |
| bioemu-v1.2 | 53,108 M | 145,4 ms MD, 1,3M energías libres, embeddings extra de residuo y par | no disponible | Hugging Face (oteam/bioemu-v1.2) |
| Microsooft BioEmu oficial | no disponible | no disponible en esta ficha | no disponible | GitHub (microsoft/bioemu) |

La comparativa disponible se limita a las propias variantes de BioEmu publicadas por OFoldX y a la implementación oficial de Microsoft, cuyo repositorio se referencia en la model card. No se ha proporcionado información sobre modelos alternativos equivalentes (predictores de ensamblados conformacionales o modelos de difusión sobre estructuras proteicas) en la búsqueda realizada.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que BioEmu v1.0 es una implementación no oficial del modelo descrito en Science y que el equipo original no escribió esta model card. Los resultados pueden diferir de los publicados por Microsoft.
- Variante desactualizada: v1.0 es el checkpoint del preprint, entrenado con 19 mil medidas de energía libre de plegado, frente a las 502 mil de v1.1 y 1,3 millones de v1.2. Para producción debería evaluarse migrar a una variante más reciente.
- Licencia AGPL-3.0: licencia copyleft fuerte; el uso comercial en servicios de red puede obligar a publicar el código fuente de la obra derivada. Revisar con asesoría legal antes de integrarlo en un producto propietario.
- Estado del modelo: solo 0 descargas y 0 likes en el repositorio en el momento de la ficha; la validación por la comunidad es inexistente.
- Formatos de cuantización: no se documentan, lo que limita opciones de despliegue en entornos con restricciones de memoria o sin GPU.
- Idiomas: el campo "idiomas" no está disponible en el Hub porque no aplica; la entrada es una secuencia de aminoácidos, no texto.
- Sesgos y alucinación: no hay información sobre sesgos del dataset (AFDB y MD), ni sobre el riesgo de generar conformaciones no físicas más allá del filtro `physical_valid` disponible en el postprocesado.
- Sin benchmarks publicados en la información disponible: no es posible comparar calidad frente a alternativas.
- Dependencia de la biblioteca `ofoldx` y de embeddings compatibles con Evoformer: el uso directo requiere generar o pasar embeddings simples y de pares, o tener la caché precomputada con los nombres `sha256(sequence)_single.npy` y `sha256(sequence)_pair.npy`.
- Las restricciones sobre longitud de secuencia máxima, composición de residuos soportados y validación experimental no están documentadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/bioemu-v1.0
- Variante por defecto: https://huggingface.co/oteam/bioemu
- Variante v1.1: https://huggingface.co/oteam/bioemu-v1.1
- Variante v1.2: https://huggingface.co/oteam/bioemu-v1.2
- Artículo en Science: https://www.science.org/doi/10.1126/science.adv9817
- Repositorio oficial de Microsoft: https://github.com/microsoft/bioemu
- Código de la implementación OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/bioemu
- Página de la biblioteca OFoldX: https://ofoldx.valtech.ai/
