# oteam/proteinmpnn-noise010

## Resumen

ProteinMPNN (variante `noise010`) es un modelo de diseño inverso de proteínas, es decir, genera secuencias de aminoácidos condicionadas a una estructura de backbone fija. Lo desarrolla el equipo OFoldX de OTeam como implementación no oficial del ProteinMPNN original de Dauparas et al. (Universidad de Washington, laboratorio de David Baker), publicado en *Science* en 2022. Esta variante concreta se entrenó con ruido de coordenadas de 0,10 Å para mejorar la robustez frente a backbones imperfectos, algo habitual en estructuras predichas por AlphaFold o modelos de difusión.

El modelo tiene 1,67 millones de parámetros, una arquitectura de red neuronal de paso de mensajes sobre grafo de vecinos espaciales con codificador y decodificador autorregresivo de 3 bloques cada uno y tamaño oculto de 128. No es un transformer de lenguaje: trabaja sobre residuos y geometría 3D, con decodificación en orden causal muestreado. Resuelve el problema clásico de inverse folding: dada una estructura proteica, proponer secuencias que la adopten de forma estable.

Su relevancia radica en que permite reescribir secuencias de proteínas naturales o diseñadas *de novo* para mejorar solubilidad, estabilidad o expresión, manteniendo el pliegue. La variante `noise010` es especialmente útil cuando el backbone de entrada procede de predicciones estructurales con ruido, donde los modelos entrenados con coordenadas "limpias" ven degradado su rendimiento. La licencia AGPL-3.0 impone obligaciones copyleft relevantes para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autorregresiva sobre grafo de vecinos espaciales de residuos |
| Parametros totales | 1.673.592 (1,674 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa grafos de residuos; radio de vecinos k=48) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con precisión estándar de PyTorch) |
| Idiomas soportados | No aplica (modelo biológico sobre secuencias de aminoácidos; el campo de idiomas del Hub no está informado) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |
| Libreria | ofoldx |
| Pipeline | other (diseño inverso y puntuación de secuencias) |
| Atomo de backbone | N, CA, C, O (modelo full-backbone) |
| Bloques codificador / decodificador | 3 / 3 |
| Tamaño oculto | 128 |
| Vecinos (k) | 48 |
| Ruido de entrenamiento | 0,10 Å en coordenadas |
| FLOPs / MACs (estimación forward) | 0,168 G / 0,084 G (entrada sintética pequeña de la API) |

## Arquitectura y entrenamiento

ProteinMPNN representa cada residuo como un nodo de un grafo de vecinos espaciales (k=48 vecinos por residuo) y codifica la geometría del backbone (átomos N, CA, C y O) mediante bloques de paso de mensajes. Un codificador de 3 bloques agrega contexto estructural global y un decodificador autorregresivo de 3 bloques genera la secuencia residuo a residuo en un orden causal muestreado, lo que permite condicionar cada posición en las anteriores. El tamaño oculto es 128, lo que da los 1,67 M de parámetros.

Respecto al entrenamiento, la model card indica que esta variante se entrenó con ruido gaussiano de 0,10 Å sobre las coordenadas de entrada, dentro de la familia `noise002`, `noise010`, `noise020` y `noise030`. No se detalla en la información disponible el número de estructuras, la composición del dataset (típicamente PDB con cadenas individuales y multímeros en el trabajo original), ni si se aplicó RLHF o DPO (no es habitual en este tipo de modelo biológico). Tampoco se especifican detalles de la función de pérdida ni del proceso de muestreo de órdenes causales en esta variante concreta.

La biblioteca `ofoldx` expone un "pipeline" de diseño (`design`) y de puntuación (`score`) con parámetros como `num_decoding_orders` y `seed`. Es relevante señalar que esta es una implementación no oficial: el equipo OFoldX escribió la model card y el código, no los autores del paper original.

## Capacidades

- Generación de secuencias de aminoácidos condicionadas a un backbone proteico fijo (inverse folding), tanto en modo diseño como en modo puntuación (NLL por residuo y global).
- Puntuación de secuencias existentes sobre un backbone, con múltiples órdenes de decodificación (`num_decoding_orders`) para estimar la probabilidad de la secuencia.
- Soporte de posiciones fijas (restos que conservan su identidad).
- Identidades ligadas (restos acoplados que deben compartir aminoácido).
- Restricciones de aminoácidos por posición.
- Perfiles de secuencia como entrada.
- Generación muestreada con orden causal configurable y semilla (`seed`) para reproducibilidad.
- Backbone completo con átomos N, CA, C y O.
- Modelo compacto (1,67 M de parámetros) con FLOPs muy bajos, adecuado para ejecución rápida en CPU y GPU.

No dispone de capacidades de texto, visión, tool calling, agentes, matemáticas, razonamiento simbólico ni generación en lenguaje natural: es un modelo específicamente biológico.

## Casos de uso

- **Rediseño de secuencias sobre estructuras predichas (AlphaFold, ESMFold, modelos de difusión)**: este es el caso de uso natural de la variante `noise010`. Al haberse entrenado con ruido de 0,10 Å en las coordenadas, puntúa y rediseña de forma robusta backbones que arrastran ese nivel de error de predicción, cuando un modelo entrenado con coordenadas limpias pierde rendimiento.
- **Diseño de librerías de proteínas *de novo* para cribado experimental**: combinado con generación de backbone por difusión, se usa en un pipeline de dos pasos para producir secuencias candidatas. El modelo admite orden de decodificación muestreado, lo que permite generar varias secuencias por backbone sin necesidad de ensamblaje posterior complejo.
- **Estabilización de proteínas terapéuticas**: fijando las posiciones del sitio activo o de la interfaz de unión (posiciones fijas y restricciones por posición), el modelo propone mutaciones en el resto del esqueleto para mejorar estabilidad térmica o expresión, manteniendo el pliegue.
- **Evaluación computacional de variantes**: modo `score` con NLL global y por residuo. Permite priorizar variantes de una librería experimental antes de sintetizarlas, usando la log-verosimilitud condicional al backbone.
- **Diseño de enzimas con perfiles de secuencia**: el soporte de perfiles permite restringir el espacio de búsqueda a conservadurismo evolutivo en regiones críticas, combinando la información de familias homólogas con la geometría del backbone.
- **Destoxificación o humanización conservando estructura**: en anticuerpos y fragmentos Fc, fijar las regiones determinantes de complementariedad (CDR) o las interfaces de unión y rediseñar el resto del esqueleto para reducir inmunogenicidad, con las restricciones por posición recogidas en la model card.
- **Prototipado y docencia en bioinformática estructural**: por su tamaño (1,67 M de parámetros, 0,17 GFLOPs por forward) se puede ejecutar sin GPU dedicada, lo que permite experimentar con inverse folding en portátiles y aulas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de perplejidad, exactitud de secuencia (*sequence recovery*) ni comparaciones frente al ProteinMPNN original o a SolubleMPNN. Los únicos datos de "rendimiento" son las estimaciones de cómputo (0,168 GFLOPs y 0,084 GMACs por forward sobre una entrada sintética pequeña) medidas con las utilidades de `multimolecule.utils`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita, pero con 1,67 M de parámetros los pesos en fp32 ocupan aproximadamente 6,7 MB y en fp16 unos 3,3 MB. Incluso cargando el grafo de vecinos y los tensores intermedios, la inferencia cabe holgadamente en cualquier GPU actual.
- GPU recomendadas: no es necesario un acelerador dedicado. Cualaquier GPU con CUDA (RTX 3060, 4090, A100, H100) ejecuta el modelo sin cuello de botella. También funciona en CPU para estructuras pequeñas o medianas, aunque la generación de grafos k-NN y el paso de mensajes escalan con el número de residuos.
- Cabe en GPU de consumo: sí, en cualquier tarjeta consumer, y también en CPU. La restricción real viene del tamaño de la estructura (número de residuos), no del modelo.
- Opciones de despliegue: el paquete `ofoldx` es la vía documentada (`pip install ofoldx`, pipelines `design` y `score`). No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, porque no es un modelo de lenguaje. Los pesos en safetensors se pueden cargar con PyTorch en cualquier stack.
- Latencia y throughput: no disponibles. Los FLOPs/MACs reportados (0,168 G / 0,084 G por forward en entrada sintética pequeña) sugieren latencias del orden de milisegundos en GPU moderna para estructuras pequeñas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento (Å) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oteam/proteinmpnn-noise010 (este) | 1,674 M | N, CA, C, O | 0,10 | AGPL-3.0 | Hub OFoldX (`ofoldx`) |
| oteam/proteinmpnn | 1,674 M | N, CA, C, O | 0,00 | AGPL-3.0 | Hub OFoldX (`ofoldx`) |
| oteam/solublempnn | 1,674 M | N, CA, C, O | 0,00 | AGPL-3.0 | Hub OFoldX (`ofoldx`) |
| oteam/proteinmpnn-noise002 | 1,674 M | N, CA, C, O | 0,02 | AGPL-3.0 | Hub OFoldX (`ofoldx`) |
| oteam/proteinmpnn-noise020 | 1,674 M | N, CA, C, O | 0,20 | AGPL-3.0 | Hub OFoldX (`ofoldx`) |
| oteam/proteinmpnn-ca-only-noise010 | 1,642 M | CA | 0,10 | AGPL-3.0 | Hub OFoldX (`ofoldx`) |
| ProteinMPNN oficial (dauparas/ProteinMPNN) | ~1,7 M | N, CA, C, O | 0,00 (versión estándar) | MIT (repo oficial) | Repositorio GitHub, sin pesos en safetensors oficiales del Hub |

La comparativa con modelos externos (ESM-IF1, PiFold, GraDE-IF) no está disponible en la información proporcionada: no hay métricas publicadas para esta variante que permitan comparar rendimiento. Las alternativas listadas son las variantes del propio autor en el Hub de OFoldX. Conviene reseñar que el modelo original de ProteinMPNN tiene licencia MIT en su repositorio oficial, mientras que esta reimplementación del equipo OFoldX se distribuye bajo AGPL-3.0, con las diferencias legales que ello implica.

## Limitaciones y advertencias

- **Implementación no oficial**: la model card indica explícitamente que el equipo que desarrolló ProteinMPNN originalmente no escribió esta model card. La fidelidad frente al modelo de referencia no está verificada en la información disponible.
- **Licencia AGPL-3.0**: si se integra este modelo en un servicio o producto, la AGPL exige liberar el código fuente del servicio que lo utilice. Para uso comercial cerrado es un obstáculo importante; la versión original de los autores tenía licencia MIT. Consultar con asesoría legal antes de producción.
- **Sin benchmarks publicados**: no hay métricas de *sequence recovery*, perplejidad ni comparaciones con ProteinMPNN oficial en la información proporcionada. No es posible afirmar objetivamente que `noise010` supere a la versión sin ruido, aunque por diseño está pensada para backbones ruidosos.
- **Riesgo de alucinación estructural**: como todo modelo de inverse folding, puede proponer secuencias que no pliegan al backbone de forma estable. Se requiere validación posterior con predictores de estructura (AlphaFold2/3, ESMFold) o cribado experimental. La model card no documenta tasas de fallo.
- **Dominio restringido a proteínas**: no es un modelo de lenguaje ni tiene capacidades generales; carece de idiomas o texto. Los campos de idiomas del Hub no están informados porque no aplican.
- **Ruido de entrenamiento fijo (0,10 Å)**: si el backbone de entrada tiene un nivel de error muy distinto (por ejemplo, 0,2 Å), puede ser más adecuado usar `noise020`; el usuario debe elegir la variante en función del error esperado del backbone.
- **Dependencia de la librería `ofoldx`**: el código de ejemplo usa `ofoldx.pipeline("design", ...)` y `read_structure`; es necesario instalar `ofoldx` (`pip install ofoldx`) y adaptarse a su API. La comunidad y ecosistema pueden ser reducidos.
- **Sesgos en datos de entrenamiento**: no se documenta la composición del dataset, por lo que se desconocen sesgos hacia PDB (sobrerrepresentación de proteínas cristalizadas, solubles, de dominio bacteriano/eucariota específico) que podrían reducir el rendimiento en proteínas de membrana o regiones intrínsecamente desordenadas.
- **Modelo pequeño y específico**: 1,67 M de parámetros implica capacidades limitadas en comparación con modelos más grandes de inverse folding; no se debe esperar rendimiento de modelos de última generación sin validación empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oteam/proteinmpnn-noise010
- Variante sin ruido: https://huggingface.co/oteam/proteinmpnn
- Variante SolubleMPNN: https://huggingface.co/oteam/solublempnn
- Variante noise002: https://huggingface.co/oteam/proteinmpnn-noise002
- Variante noise020: https://huggingface.co/oteam/proteinmpnn-noise020
- Variante noise030: https://huggingface.co/oteam/proteinmpnn-noise030
- Variante CA-only: https://huggingface.co/oteam/proteinmpnn-ca-only
- Variante CA-only-noise010: https://huggingface.co/oteam/proteinmpnn-ca-only-noise010
- Código OFoldX (ProteinMPNN): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Librería `ofoldx`: https://ofoldx.valtech.ai/
