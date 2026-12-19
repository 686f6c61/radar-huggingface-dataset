# vaibhaviitb1999/HELIOS-checkpoints

## Resumen

HELIOS (Hyperbolic Generalized Category Discovery for Remote Sensing) es un método de investigación para descubrimiento generalizado de categorías en imágenes de teledetección, desarrollado por Sadia Hussain, Vaibhav Rathore, Divyam Gupta, Saurabh Prasad, Aleksandra Pizurica y Biplab Banerjee, aceptado en WACV 2027. El repositorio `vaibhaviitb1999/HELIOS-checkpoints` publica cuatro checkpoints de backbone (solo backbone, sin cabezales de proyección ni prototipos) entrenados sobre los conjuntos AID, NWPU-RESISC45 y RSSDIVCS.

No es un modelo de lenguaje ni un modelo generativo: es un conjunto de pesos PyTorch para extracción de características visuales en el dominio de la teledetección, orientado a la evaluación mediante K-Means en el flujo de descubrimiento de categorías. Cada checkpoint ocupa 343.248.980 bytes (unos 343 MB), lo que da un total de repositorio de 1,4 GB.

Su relevancia es estrictamente académica y experimental: los propios autores advierten de que estos checkpoints son artefactos heredados («legacy») que no reproducen por sí solos los resultados del paper, ya que carecen de los metadatos de proyección y prototipos necesarios para la inferencia con la distancia de Busemann de la implementación actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de visión (no se detalla en la información disponible); el método HELIOS emplea aprendizaje hiperbólico |
| Parametros totales | No disponible (cada checkpoint pesa 343.248.980 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

La información disponible indica que HELIOS se basa en HypCD (trabajo de Yuanpei Liu, Zhenqi He y Kai Han, CVPR 2025) y aplica aprendizaje hiperbólico al problema de descubrimiento generalizado de categorías en teledetección. El repositorio contiene únicamente los backbones, sin las proyecciones ni los prototipos que la implementación actual requiere para la inferencia basada en la distancia de Busemann.

Los cuatro checkpoints corresponden a los conjuntos AID (dos semillas/versiones con fecha 2026-06-11 y 2026-06-08), NWPU-RESISC45 y RSSDIVCS, todos con semilla 1 y etiquetados como `legacy_kmeans_best`. No se dispone de datos sobre el número de tokens, la composición del dataset de entrenamiento, el uso de RLHF/DPO (no aplica a un modelo de visión) ni innovaciones técnicas adicionales más allá de la formulación hiperbólica del método.

## Capacidades

- Extracción de características visuales sobre imágenes de teledetección (AID, NWPU-RESISC45, RSSDIVCS).
- Evaluación de descubrimiento de categorías mediante K-Means sobre el espacio de características del backbone.
- Soporte de dos particiones de evaluación: `--eval_split test` (conjunto de test reservado) y el pool de entrenamiento no etiquetado.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, agentes, capacidades multilingües ni modo de pensamiento.
- No incluye cabezales de proyección ni prototipos para la inferencia con distancia de Busemann.

## Casos de uso

- Evaluación académica de descubrimiento de categorías en teledetección: cargar el checkpoint correspondiente al dataset y ejecutar `bash scripts/eval.sh aid /path/to/checkpoint.pt --eval_method kmeans --eval_split test` para reproducir la ruta de evaluación K-Means descrita por los autores.
- Línea base para comparativas de métodos de Generalized Category Discovery (GCD): usar los backbones como referencia en experimentos que comparen enfoques hiperbólicos frente a euclídeos sobre AID, NWPU-RESISC45 o RSSDIVCS.
- Extracción de características para clustering no supervisado de escenas aéreas: emplear el backbone como extractor congelado y aplicar K-Means para agrupar imágenes por categoría latente.
- Estudio de representaciones hiperbólicas: analizar la geometría del espacio de características producido por los checkpoints para investigar propiedades de jerarquía y agrupamiento.
- Reproducción parcial de experimentos del paper: utilizar los checkpoints legacy para validar la ruta K-Means mientras se accede a la implementación completa para la inferencia con Busemann.
- Docencia e investigación en visión por computador: material de partida para prácticas sobre descubrimiento de categorías y aprendizaje hiperbólico en dominios de teledetección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los autores indican explícitamente que estos checkpoints no reproducen por sí solos los resultados reportados en el paper.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint pesa unos 343 MB, por lo que la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, dependiendo del tamaño de lote y de la resolución de entrada.
- GPU recomendadas: no disponible; al tratarse de un backbone de visión de tamaño moderado, es plausible su ejecución en GPU consumer, aunque no se confirma en la información proporcionada.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: PyTorch (formato `.pt`); el flujo de evaluación se ejecuta mediante el script `scripts/eval.sh` del repositorio fuente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (descubrimiento generalizado de categorías en teledetección) con datos de parámetros, contexto, rendimiento o licencia. El único antecedente mencionado es HypCD (CVPR 2025), del que HELIOS toma base, pero no se aportan cifras comparativas.

## Limitaciones y advertencias

- Los checkpoints son artefactos de investigación heredados («legacy») y no reproducen los resultados del paper por sí solos.
- No incluyen la proyección ni los prototipos necesarios para la inferencia con distancia de Busemann de la implementación actual; solo soportan la ruta de evaluación K-Means.
- Es obligatorio usar el dataset y el orden de clases correspondiente a cada checkpoint; un emparejamiento incorrecto invalida la evaluación.
- No son modelos de lenguaje: no tienen capacidades de generación de texto, razonamiento, código ni multilingüismo.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda citar el paper de HELIOS y el paper de HypCD (CVPR 2025) al reutilizar el código.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe el riesgo de interpretar erróneamente las métricas si se evalúa con un split o un orden de clases incorrectos.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no aplica (modelo de visión).

## Enlaces

- Hugging Face: https://huggingface.co/vaibhaviitb1999/HELIOS-checkpoints
- Paper (arXiv): https://arxiv.org/abs/2612.00689
- Página del proyecto: https://vaibhavrathore1999.github.io/HELIOS/
- Código fuente: https://github.com/Vaibhavrathore1999/HELIOS
- Repositorio base HypCD: https://github.com/Visual-AI/HypCD
