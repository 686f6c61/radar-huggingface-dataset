# oteam/bioemu-v1.1

## Resumen
BioEmu es un modelo de difusión para la generación de ensamblados conformacionales de equilibrio de proteínas (protein equilibrium conformational ensembles). Se trata de una implementación no oficial de oteam (OFoldX) del modelo descrito en el artículo de Science "Scalable emulation of protein equilibrium ensembles with generative deep learning", cuyo repositorio oficial es microsoft/bioemu. El modelo no es un modelo de lenguaje: no procesa texto ni idiomas, sino que opera sobre representaciones estructurales de proteínas y genera conformaciones del esqueleto (backbone).

Técnicamente es una red de puntuación (score network) de atención de puntos invariante al estilo DiG (DiG-style invariant point-attention), condicionada por embeddings de residuos simples y pares compatibles con Evoformer. Predice campos de puntuación para traslaciones cartesianas de marcos y rotaciones SO(3), y mediante difusión inversa (denoisers DPM-Solver o Heun estocástico) muestrea ensamblados de conformaciones de los átomos N, CA, C, CB y O.

La versión bioemu-v1.1, publicada por OFoldX el 28 de diciembre de 2026, es el checkpoint correspondiente al artículo de Science: unos 31,3 millones de parámetros, pesos en safetensors, licencia AGPL-3.0 y una única dependencia de la librería ofoldx. Su relevancia radica en emular ensamblados de equilibrio proteico a bajo coste computacional, sustituyendo simulaciones de dinámica molecular (MD) de gran alcance por muestreo generativo rápido.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red de puntuación de difusión con atención de puntos invariante (DiG-style invariant point-attention) condicionada por embeddings simples y pares compatibles con Evoformer |
| Parametros totales | 31.284.486 (31,284 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo sobre estructuras de proteínas; no es un LLM con ventana de contexto) |
| Tipos de cuantizacion | No disponible (la model card no documenta cuantizaciones; pesos en safetensors) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (librería ofoldx) |

Detalles de arquitectura de la variante v1.1 (según la model card): 8 capas de atención, 32 cabezas de atención, anchura de modelo 512, anchura de par (pair width) 256, anchura feed-forward 1024, 64 cubetas de posición relativa y sin embeddings adicionales de residuo o par (esos se añaden en v1.2). FLOPs: 1.553 G; MACs: 0.775 G, medidos como estimación de una sola pasada hacia delante con `count_parameters`, `calculate_flops` y `calculate_macs` de `multimolecule.utils` sobre la entrada sintética pequeña del ejemplo de la API.

## Arquitectura y entrenamiento
BioEmu es un modelo de difusión sobre marcos (frames) de residuos del esqueleto proteico. Una red de puntuación de atención de puntos invariante al estilo DiG, condicionada por embeddings simples y de pares compatibles con Evoformer, predice los campos de puntuación para traslaciones cartesianas de los marcos y para rotaciones en SO(3). La difusión inversa, con un denoiser DPM-Solver (por defecto, 50 pasos) o Heun estocástico (100 pasos), muestrea un ensamblado de conformaciones de los átomos N, CA, C, CB y O a partir de la distribución de equilibrio aprendida.

Sobre los datos de entrenamiento, la model card indica que las variantes de BioEmu se entrenaron con una instantánea curada y estructuralmente diversa de AlphaFold Database (AFDB, julio de 2024) con estructuras predichas heterogéneas agrupadas por secuencia y estructura, simulaciones de dinámica molecular de todos los átomos (all-atom MD) y medidas de energía libre de plegamiento. La variante v1.1 corresponde al checkpoint publicado en Science y emplea los mismos datos de AFDB y MD que v1.0 pero con 502.000 medidas de energía libre de plegamiento (frente a las 19.000 de v1.0, que además usó 161.000 estructuras AFDB y 216 ms de MD). La variante v1.2 amplía a 145,4 ms de MD y 1,3 M de medidas de energía libre y añade embeddings aprendidos de tipo de residuo y de par de residuos. La model card no documenta el número total de tokens ni la composición detallada del dataset, ni si se usó RLHF/DPO (no aplica a este dominio).

## Capacidades
- Generación de ensamblados conformacionales de equilibrio de proteínas mediante muestreo generativo (difusión inversa) sobre marcos del esqueleto.
- Predicción de estructuras del backbone con los átomos N, CA, C, CB y O.
- Muestreo con control de semilla (`seed`) y número de muestras (`num_samples`), lo que permite reproducibilidad y generación de conjuntos de conformaciones.
- Dos denoisers disponibles: DPM-Solver (`dpm`, 50 pasos, por defecto) y Heun estocástico (`heun`, 100 pasos).
- Filtrado opcional de muestras no físicas en posprocesado (`filter_samples=False` permite conservar todas); la salida incluye la puntuación `physical_valid`.
- Condicionamiento por embeddings simples y pares compatibles con Evoformer, que pueden pasarse explícitamente o cargarse desde caché precomputada (`<sha256(secuencia)>_single.npy` y `<sha256(secuencia)>_pair.npy`).
- Integración directa en la librería ofoldx mediante el pipeline `ofoldx.pipeline("fold", model="oteam/bioemu")`.
- No dispone de tool calling, agentes, razonamiento multi-paso, capacidades multilingües, visión ni audio: es un modelo especializado en biología estructural.

## Casos de uso
- Generación de ensamblados conformacionales para estudios de flexibilidad proteica: dado un polímero (por ejemplo, la secuencia del ejemplo "GYDPETGTWG"), el modelo muestrea N conformaciones del backbone que representan la distribución de equilibrio, evitando simulaciones de MD extensas.
- Reproducción y emulación de resultados de dinámica molecular: investigadores que necesiten muestrear estados conformacionales de equilibrio a un coste computacional mucho menor que una MD de cientos de milisegundos o microsegundos pueden usar el modelo como emulador generativo, tal como propone el artículo de Science.
- Filtrado de conformaciones no físicas en pipelines de biología estructural: el posprocesado por defecto descarta muestras no físicas (`physical_valid`) y la opción `filter_samples=False` permite inspeccionar el conjunto completo para análisis de sensibilidad.
- Estudio de energías libres de plegamiento: las variantes están entrenadas con medidas de energía libre de plegamiento (502.000 en v1.1), lo que las hace adecuadas para tareas relacionadas con la caracterización de paisajes de plegamiento, aunque la model card no detalla métricas de rendimiento en esa tarea.
- Integración en proyectos de investigación basados en ofoldx: el pipeline `fold` y los tipos `BioEmuFoldResult` permiten incorporar el muestreo de ensamblados en flujos de trabajo existentes con una instalación `pip install ofoldx`.
- Evaluación comparativa de variantes (v1.0, v1.1, v1.2): mismo código y arquitectura base, con diferencias en coste y datos de entrenamiento, lo que permite estudiar el efecto de añadir datos de MD y de energía libre sobre las muestras generadas.
- Docencia y prototipado en aprendizaje generativo para biología: el ejemplo de la API con embeddings sintéticos de ceros y secuencia corta sirve para validar instalación, formato de salida y reproducibilidad con semilla sin necesidad de embeddings precomputados reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta estimaciones de coste (FLOPs 1,553 G y MACs 0,775 G por pasada hacia delante en una entrada sintética pequeña) y la tabla de especificaciones por variante (parámetros, anchuras, cabezas y capas), sin tablas comparativas de métricas biológicas como RMSD, cobertura conformacional o energía libre. No se inventan números.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Como referencia dimensional, un checkpoint de 31,28 M de parámetros ocupa unos 125 MB en fp32 (62,5 MB en fp16/bf16); el tamaño del repositorio es de 0,1 GB. Los requisitos reales dependen del número de muestras (`num_samples`), la longitud de la proteína y los pasos de difusión (50 por defecto en `dpm`, 100 en `heun`).
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible (no se especifican requisitos en la model card; el tamaño de los pesos es reducido, pero no se confirma soporte oficial).
- Opciones de despliegue: librería ofoldx (`pip install ofoldx`) con el pipeline `ofoldx.pipeline("fold", model="oteam/bioemu")`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parámetros (M) | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/bioemu-v1.1 (este) | 31,284 | No aplica | AFDB julio 2024 + MD (mismos datos que v1.0) + 502k medidas de energía libre | AGPL-3.0 | Hugging Face |
| oteam/bioemu-v1.0 | 31,284 | No aplica | 161k estructuras AFDB, 216 ms de MD, 19k medidas de energía libre | AGPL-3.0 | Hugging Face |
| oteam/bioemu-v1.2 | 53,108 | No aplica | 145,4 ms de MD y 1,3 M de medidas de energía libre; añade embeddings de residuo y de par | AGPL-3.0 | Hugging Face |

La model card referencia también el repositorio oficial microsoft/bioemu y el artículo de Science; no proporciona datos de modelos comparables externos (por ejemplo, emuladores alternativos de ensamblados proteicos), por lo que no se dispone de comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias
- Implementación no oficial: la model card fue escrita por el equipo OFoldX, no por los autores originales de BioEmu; el repositorio oficial es microsoft/bioemu. Para producción conviene contrastar el comportamiento con la implementación oficial.
- Licencia AGPL-3.0: licencia copyleft con obligaciones de liberación de código derivado si se ofrece como servicio en red; revisar compatibilidad antes de uso comercial.
- Ámbito restringido: el modelo solo predice conformaciones del esqueleto (N, CA, C, CB y O), no cadenas laterales completas ni ligamentos; no es un modelo de lenguaje ni de propósito general.
- Dependencia de embeddings: el pipeline requiere embeddings simples y pares compatibles con Evoformer; si no se proporcionan explícitamente, deben existir en la caché con el nombre `<sha256(secuencia)>_single.npy` y `<sha256(secuencia)>_pair.npy`. No se documenta cómo generarlos.
- Posible sesgo de los datos: entrenado con una instantánea de AFDB de julio de 2024 (estructuras predichas, no experimentales) y simulaciones de MD; la model card no analiza sesgos ni sesgos por familia proteica.
- Filtrado de muestras no físicas activado por defecto: puede descartar conformaciones raras o extremas útiles en estudios de estados poco poblados; usar `filter_samples=False` si se necesita el conjunto completo.
- No se han publicado benchmarks en la información disponible; no hay evidencia pública en la ficha de precisión frente a MD, RMSD ni energía libre, por lo que cualquier aplicación científica requiere validación propia.
- La model card está incompleta en la sección de datos de entrenamiento (el texto citado se corta en la descripción del snapshot AFDB), por lo que faltan detalles sobre composición del dataset y proceso de entrenamiento.
- Número de descargas y likes en cero en el momento de la consulta: modelo recién publicado (28 de diciembre de 2026), sin comunidad ni soporte documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/oteam/bioemu-v1.1
- Variante por defecto: https://huggingface.co/oteam/bioemu
- Variante v1.0: https://huggingface.co/oteam/bioemu-v1.0
- Variante v1.2: https://huggingface.co/oteam/bioemu-v1.2
- Paper: https://www.science.org/doi/10.1126/science.adv9817
- Repositorio oficial: https://github.com/microsoft/bioemu
- Código OFoldX: https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/bioemu
- Librería ofoldx: https://ofoldx.valtech.ai/
