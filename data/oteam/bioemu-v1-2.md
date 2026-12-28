# oteam/bioemu-v1.2

## Resumen

BioEmu v1.2 es un modelo generativo de difusión para la generación de ensamblados conformacionales de equilibrio de proteínas, es decir, predice un conjunto de conformaciones 3D plausibles (caja de backbone con átomos N, CA, C, CB y O) que una cadena proteica puede adoptar en equilibrio. Está desarrollado por un equipo de Microsoft Research y otros colaboradores (Sarah Lewis, Tim Hempel, José Jiménez-Luna, Michael Gastegger y Frank Noé, entre otros), y la versión publicada en este repositorio es una implementación no oficial mantenida por el equipo de OFoldX.

El modelo resuelve un problema crítico en biología estructural: predecir no solo una única estructura estática, sino la distribución de conformaciones que una proteína explora en solución, algo de gran valor para el diseño de fármacos, la comprensión de mecanismos alostéricos y la interpretación de datos de dinámica molecular. Su relevancia radica en que emula de forma escalable (hasta 1,3 millones de medidas de energía libre de plegamiento y 145,4 ms de dinámica molecular) lo que tradicionalmente requeriría simulaciones costosas.

Técnicamente es un modelo de difusión con red de puntuación basada en atención invariante a puntos (estilo DiG), condicionado por embeddings de pares y residuos compatibles con Evoformer. La arquitectura tiene 8 capas de atención, 32 cabezas, anchura de modelo 512, anchura de pares 256 y anchura feed-forward 1024, con 53,108 millones de parámetros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión con red de puntuación de atención invariante a puntos (estilo DiG); 8 capas de atención, 32 cabezas, anchura de modelo 512, anchura de pares 256, anchura FF 1024, 64 buckets de posición relativa |
| Parametros totales | 53.107.974 (53,108 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de estructura de proteínas, no de texto; la longitud es la de la secuencia proteica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; opera sobre secuencias de aminoácidos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; dependencia de la librería `ofoldx` |

## Arquitectura y entrenamiento

BioEmu es un modelo de difusión sobre frames de residuos de backbone proteico. La red de puntuación, de estilo DiG (invariant point-attention), está condicionada por embeddings single y pair compatibles con Evoformer y predice campos de puntuación para traslaciones cartesianas de frames y rotaciones SO(3). A partir de ahí, la difusión inversa con un denoiser DPM-Solver (50 pasos por defecto) o un Heun estocástico (100 pasos) muestrea un ensamblado de conformaciones de backbone (átomos N, CA, C, CB y O) desde la distribución de equilibrio aprendida. Comparado con v1.0 y v1.1, la versión 1.2 añade embeddings aprendidos de tipo de residuo y de pares de residuos, lo que eleva el parámetro total de 31,284 M a 53,108 M sin cambiar FLOPs ni MACs (1,553 G y 0,775 G por forward single, medidos con `multimolecule.utils` sobre la entrada sintética de ejemplo).

El entrenamiento se realizó sobre una instantánea curada de AlphaFold Database (julio de 2024) con estructuras predichas heterogéneas y diversas, agrupadas por secuencia y estructura, combinada con simulaciones de dinámica molecular all-atom y medidas de energía libre de plegamiento. Concretamente, v1.2 se entrenó con 145,4 ms de MD y 1,3 millones de medidas de energía libre de plegamiento, frente a las 161k estructuras AFDB y 216 ms de MD de v1.0 y al mismo conjunto AFDB y MD con 502k medidas de v1.1. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación, lo cual es esperable en un modelo de biología estructural.

## Capacidades

- Generación de ensamblados conformacionales de proteínas en equilibrio mediante muestreo por difusión inversa.
- Predicción de estructuras de backbone con átomos N, CA, C, CB y O.
- Control del número de muestras (`num_samples`) y de la semilla (`seed`) para reproducibilidad.
- Dos denoisers seleccionables: `dpm` (50 pasos, por defecto) y `heun` (100 pasos).
- Filtrado automático de muestras no físicas en postprocesado (`filter_samples`, activado por defecto) con puntuación `physical_valid`.
- Uso de embeddings single y pair compatibles con Evoformer; permite bien pasar embeddings explícitos (que evitan la caché precomputada) o bien poblar `embedding.cache_dir` con ficheros `<sha256(sequence)>_single.npy` y `<sha256(sequence)>_pair.npy`.
- API Python mediante pipeline `ofoldx.pipeline("fold", model="oteam/bioemu")`.
- No es un modelo de texto: no tiene capacidades de generación de lenguaje, tool calling, agentes, visión, audio ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Análisis de plasticidad estructural en proteínas de un solo dominio: el modelo muestrea decenas de conformaciones de una secuencia y permite medir desviaciones por residuo y detectar regiones flexibles o bucles expuestos, sin recurrir a MD explícita.
- Diseño racional de fármacos y ajuste de docking: generar un ensamblado de conformaciones del receptor antes de acoplar ligandos permite evaluar sitios de unión alternativos (cripto-bolsillos) que no aparecen en una estructura estática única.
- Interpretación de mecanismos alostéricos: comparar subpoblaciones del ensamblado para identificar estados abiertos/cerrados o intercambios conformacionales que correlacionan con la actividad de la proteína.
- Priorización de variantes en proyectos de genética: someter variantes puntuales a muestreo de ensamblado y analizar cuánto se desvía la distribución de equilibrio respecto a la secuencia wild-type para priorizar experimentos.
- Validación cruzada con datos experimentales (crio-EM, SAXS, NMR): usar el ensamblado generado como modelo estructural de partida para ajustar curvas de SAXS o mapas de densidad de baja resolución.
- Integración en pipelines de drug discovery con `ofoldx`: el pipeline devuelve objetos `BioEmuFoldResult` con puntuaciones de validez física y estructuras, lo que permite filtrar estructuras no realistas antes de pasarlas a etapas de docking o cribado virtual.
- Estudio de estabilidad de proteínas diseñadas de novo: generar ensamblados para candidatos generados y descartar diseños que muestren una distribución conformacional excesivamente dispersa o con regiones desordenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente proporciona el cómputo por forward (FLOPs 1,553 G y MACs 0,775 G por paso) y las cifras comparativas de parámetros entre variantes (31,284 M en v1.0 y v1.1 frente a 53,108 M en v1.2).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 53,1 M de parámetros en safetensors y un repo de 0,2 GB, la huella en memoria es pequeña (del orden de centenares de MB) y el cuello de botella real es el muestreo de difusión (decenas de pasos por muestra), no el tamaño del modelo.
- GPU recomendadas: no disponible más allá del criterio general para esta familia de modelos; no se especifica en la model card.
- ¿Cabe en GPU de consumo? No se indica en la información; por el tamaño de pesos (0,2 GB en repo) es plausible que sí, pero la model card no lo confirma.
- Opciones de despliegue: la única vía documentada es la librería `ofoldx` (`pip install ofoldx`) con el pipeline `ofoldx.pipeline("fold", model="oteam/bioemu")`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión estructural).
- Latencia y throughput: no disponibles. La model card indica que hay denoisers con 50 pasos (DPM) y 100 pasos (Heun) por muestra, lo que da una idea del orden, pero no publica tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros (M) | Embeddings extra de residuo | Datos de entrenamiento (MD / energía libre) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/bioemu-v1.2 | 53,108 | Sí (tipo de residuo y pares) | 145,4 ms MD / 1,3 M medidas | AGPL-3.0 | Hugging Face |
| oteam/bioemu-v1.1 | 31,284 | No | AFDB + MD / 502k medidas | AGPL-3.0 | Hugging Face |
| oteam/bioemu-v1.0 | 31,284 | No | 161k AFDB + 216 ms MD / 19k medidas | AGPL-3.0 | Hugging Face |
| microsoft/bioemu (oficial) | no disponible en la información | no disponible | no disponible | no disponible | GitHub (microsoft/bioemu) |

Las tres variantes son del mismo equipo y arquitectura, con diferencias en los datos de entrenamiento y en la incorporación de embeddings aprendidos. La comparativa frente a alternativas externas (otros emuladores de ensamblados conformacionales) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una implementación NO oficial de BioEmu: la model card del repositorio la ha escrito el equipo de OFoldX y no el equipo original del modelo, por lo que la fidelidad frente al modelo oficial no está garantizada.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes sobre el uso y la redistribución, incluyendo la disponibilidad de código fuente modificado; conviene revisarla antes de integrarla en productos comerciales.
- Riesgo de alucinación estructural: al ser un modelo generativo de difusión, puede producir conformaciones no físicas; existe un filtro `physical_valid` activado por defecto, pero se recomienda revisar el ensamblado con herramientas de validación estereoquímica.
- Dependencia de la librería `ofoldx`: el modelo no se puede cargar con frameworks estándar (transformers, llama.cpp, etc.) y requiere el pipeline específico descrito en la model card.
- Los embeddings single y pair son de dimensiones específicas (384 y 128 en el ejemplo) y compatibles con Evoformer; si no se facilitan explícitos, deben poblar la caché con los ficheros correctamente nombrados.
- No hay información publicada sobre sesgos (por ejemplo, sesgo hacia proteínas del AFDB, hacia proteínas solubles o de organismos modelo), ni sobre el comportamiento en proteínas intrínsecamente desordenadas, ni sobre el rendimiento en secuencias largas.
- No hay datos de benchmarks independientes ni de evaluación en el conjunto de la publicación en esta model card, por lo que las afirmaciones de calidad del modelo se apoyan exclusivamente en el paper referenciado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de validación práctica.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/bioemu-v1.2
- Variante v1.1: https://huggingface.co/oteam/bioemu-v1.1
- Variante v1.0: https://huggingface.co/oteam/bioemu-v1.0
- Modelo por defecto: https://huggingface.co/oteam/bioemu
- Paper: https://www.science.org/doi/10.1126/science.adv9817
- Repositorio oficial: https://github.com/microsoft/bioemu
- Código de la implementación OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/bioemu
- Librería ofoldx: https://ofoldx.valtech.ai/
