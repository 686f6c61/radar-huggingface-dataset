# oteam/solublempnn-noise030

## Resumen

`solublempnn-noise030` es un modelo de diseño inverso de proteínas (inverse folding) desarrollado por el equipo OFoldX de OTeam. Toma como entrada una estructura proteica de backbone fija (átomos N, CA, C y O) y genera secuencias de aminoácidos compatibles con esa geometría, además de puntuar secuencias existentes mediante log-verosimilitud negativa. Es una implementación no oficial de ProteinMPNN, el modelo descrito por Dauparas et al. en *Science* (2022), adaptada a la librería `ofoldx`.

La variante `solublempnn-noise030` se corresponde con la versión "Soluble" de la familia, entrenada específicamente para favorecer la solubilidad de las proteínas diseñadas, e incorpora ruido gaussiano de 0,30 Å en las coordenadas de entrenamiento, lo que la hace más robusta frente a backbones imperfectos o predichos computacionalmente (por ejemplo, salidas de AlphaFold o ESMFold). Con 1,674 millones de parámetros y un coste computacional muy bajo (0,168 GFLOPs y 0,084 GMACs por forward en la variante estándar), es un modelo ligero que puede ejecutarse en CPU o en GPU de consumo.

Su relevancia actual radica en que el diseño computacional de proteínas requiere herramientas rápidas y fiables para proponer secuencias a partir de esqueletos generados por modelos de difusión estructural; la familia ProteinMPNN/SolubleMPNN se ha convertido en el estándar de facto para esta tarea en pipelines de diseño de proteínas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de paso de mensajes (message-passing neural network) autorregresiva sobre grafo espacial de residuos |
| Parametros totales | 1.674.000 (1,674 M según model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del número de residuos de la estructura de entrada; no hay ventana fija declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo biológico, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de ProteinMPNN: representa los residuos de la proteína como un grafo de vecinos espaciales (48 vecinos por defecto), codifica la geometría del backbone con bloques de message-passing (encoder de 3 bloques, hidden size 128) y decodifica los residuos en un orden causal muestreado (decoder de 3 bloques). La generación admite posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.

La variante `solublempnn-noise030` se entrenó sobre el conjunto de datos de proteínas solubles (en lugar del conjunto completo de ProteinMPNN) y con ruido de coordenadas de 0,30 Å aplicado al backbone durante el entrenamiento. Este ruido actúa como regularización y mejora el rendimiento cuando la estructura de entrada contiene imprecisiones, algo habitual en backbones generados por modelos predictivos. No se dispone de información detallada sobre el número exacto de tokens/estructuras de entrenamiento ni sobre el uso de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Diseño inverso de proteínas: genera secuencias de aminoácidos condicionadas a un backbone fijo.
- Puntuación de secuencias: calcula log-verosimilitud negativa global y por posición para evaluar compatibilidad secuencia-estructura.
- Soporte de restricciones: posiciones fijas, identidades ligadas, restricciones de aminoácidos por posición y perfiles de secuencia.
- Muestreo de órdenes de decodificación: permite promediar sobre varios órdenes causales (`num_decoding_orders`) para mejorar la estimación.
- Diseño orientado a solubilidad: la variante "Soluble" favorece secuencias con mayor probabilidad de expresión soluble.
- Robustez frente a ruido estructural: el entrenamiento con 0,30 Å de ruido mejora el comportamiento sobre backbones imperfectos.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Diseño de proteínas a partir de esqueletos generados por difusión: tras obtener un backbone con un modelo como RFdiffusion, `solublempnn-noise030` propone secuencias solubles compatibles con esa geometría, aprovechando su robustez al ruido para tolerar imprecisiones del backbone generado.
- Rediseño de proteínas naturales para mejorar solubilidad: dada la estructura cristalográfica de una proteína poco soluble, el modelo genera variantes de secuencia que preservan el pliegue pero aumentan la probabilidad de expresión soluble.
- Puntuación y filtrado de bibliotecas de secuencias: usar el pipeline `score` con `num_decoding_orders=8` para calcular log-verosimilitud negativa de candidatos y descartar secuencias incompatibles con el backbone antes de síntesis experimental.
- Diseño con restricciones funcionales: fijar residuos del sitio activo o de un epítopo y rediseñar el resto de la secuencia, útil en ingeniería de enzimas y anticuerpos.
- Integración en pipelines de diseño de proteínas de novo: combinado con modelos de plegamiento (AlphaFold, ESMFold) en un bucle de diseño-generación-validación, gracias a su bajo coste computacional (0,168 GFLOPs por forward).
- Evaluación comparativa de modelos de inverse folding: servir como baseline ligero (1,674 M parámetros) frente a modelos más grandes en estudios de benchmarking de diseño de secuencias.
- Prototipado en entornos sin GPU: al ser un modelo de 1,674 M de parámetros, puede ejecutarse en CPU para pruebas rápidas de pipeline antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de coste computacional (0,168 GFLOPs y 0,084 GMACs por forward en la variante estándar, medidos con `multimolecule.utils` sobre una entrada sintética pequeña), no métricas de calidad de diseño como recovery de secuencia o perplexidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (1,674 M de parámetros ≈ 6,7 MB en fp32), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo no requiere A100, H100 ni RTX 4090. Una GPU de consumo básica o incluso CPU es viable.
- Cabe en consumer GPU: sí, en cualquier GPU de consumo, e incluso en CPU.
- Opciones de despliegue: la librería `ofoldx` (instalable vía `pip install ofoldx`) con sus pipelines `design` y `score`. No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el coste por forward (0,168 GFLOPs) sugiere latencias de milisegundos en GPU y de décimas de segundo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Ruido de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oteam/solublempnn-noise030` | 1,674 M | N, CA, C, O | 0,30 Å | AGPL-3.0 | Hugging Face (oteam) |
| `oteam/proteinmpnn` | 1,674 M | N, CA, C, O | Sin ruido | AGPL-3.0 | Hugging Face (oteam) |
| `oteam/proteinmpnn-noise030` | 1,674 M | N, CA, C, O | 0,30 Å | AGPL-3.0 | Hugging Face (oteam) |
| `oteam/proteinmpnn-ca-only` | 1,642 M | Solo CA | 0,20 Å | AGPL-3.0 | Hugging Face (oteam) |
| ProteinMPNN original (dauparas) | ~1,7 M | N, CA, C, O | Sin ruido | MIT (repo original) | GitHub |

La diferencia principal entre `solublempnn-noise030` y `proteinmpnn-noise030` es el conjunto de entrenamiento (proteínas solubles frente a conjunto completo), lo que orienta el diseño hacia secuencias más solubles. Frente al ProteinMPNN original, esta implementación de OFoldX añade variantes con ruido de coordenadas y un formato de pesos safetensors integrado en la librería `ofoldx`. No se dispone de datos de rendimiento comparativo entre variantes en la información proporcionada.

## Limitaciones y advertencias

- Implementación no oficial: la model card advierte explícitamente de que no fue escrita por el equipo original de ProteinMPNN, sino por el equipo OFoldX.
- Sesgo hacia solubilidad: al entrenarse sobre proteínas solubles, puede penalizar secuencias de proteínas de membrana o proteínas intrínsecamente desordenadas.
- Riesgo de alucinación estructural: como todo modelo de inverse folding, puede proponer secuencias que no plieguen correctamente; se recomienda validación con modelos de plegamiento.
- Longitud de contexto no declarada: el rendimiento puede degradarse en proteínas muy largas; no hay datos publicados sobre el límite práctico.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos distribuidos o servicios en red puede obligar a liberar el código fuente. Verificar implicaciones legales antes de uso en producción.
- Sin benchmarks publicados: no hay métricas de calidad (recovery, perplexidad) en la información disponible, lo que dificulta evaluar su rendimiento frente a alternativas.
- Dependencia de la librería `ofoldx`: el modelo requiere esta librería para su uso, lo que limita la portabilidad a otros frameworks.
- Idiomas no aplicables: no es un modelo lingüístico; las etiquetas de idioma del Hub no son relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/oteam/solublempnn-noise030
- Repositorio de código OFoldX (ProteinMPNN): https://github.com/OTeam-AI4S/OFoldX/tree/main/ofoldx/models/proteinmpnn
- Paper original: https://doi.org/10.1126/science.add2187
- Repositorio oficial de ProteinMPNN: https://github.com/dauparas/ProteinMPNN
- Librería ofoldx: https://ofoldx.valtech.ai/
- Variantes relacionadas: https://huggingface.co/oteam/proteinmpnn, https://huggingface.co/oteam/solublempnn, https://huggingface.co/oteam/proteinmpnn-noise030, https://huggingface.co/oteam/proteinmpnn-ca-only
