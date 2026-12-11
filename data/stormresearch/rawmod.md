# STORMResearch/RawMod

## Resumen

RawMod es un conjunto de modelos preentrenados para la detección de modificaciones de bases del ADN directamente a partir de la señal cruda de secuenciación por nanoporos. Lo desarrolla el grupo STORM (STORMResearch/STORMgroup) y se distribuye como pesos de PyTorch para su uso con el código del repositorio oficial en GitHub. A diferencia de las herramientas convencionales, un único modelo detecta cinco tipos de modificación (5mC, 5hmC, 6mA, 4mC y 5hmU) y no requiere una muestra control sin modificar, lo que elimina la necesidad de secuenciar un genoma de referencia pareado.

El modelo es extremadamente compacto: 230.697 parámetros en una única arquitectura compartida por todos los ficheros publicados. Trabaja sobre "signal pileups" (apilamientos de señal) en lugar de sobre secuencias, de modo que captura la huella iónica que cada base modificada deja en la corriente del nanoporo. Es relevante porque aborda el problema de la detección "agnóstica a la modificación": un solo detector entrenado de forma conjunta para varias marcas epigenéticas, en lugar de un clasificador binario por tipo de modificación.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face; los detalles de entrenamiento, benchmarks y requisitos de hardware no están publicados en la información disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en PyTorch; opera sobre signal pileups de nanoporos) |
| Parametros totales | 230.697 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | GPL-3.0 |
| Formato de pesos | state dictionaries de PyTorch (`.pt`); checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

La model card indica que todos los ficheros publicados comparten una única arquitectura de 230.697 parámetros, pero no detalla la topología interna (capas, tipos de bloque, mecanismo de agregación de la señal). El modelo consume apilamientos de señal de nanoporos y produce puntuaciones de modificación de bases; el repositorio de GitHub contiene el código de inferencia y preprocesado necesario para transformar lecturas crudas en las entradas que espera la red.

El entrenamiento se organiza en varios conjuntos de pesos: `rawmod.pt` es el modelo liberado para puntuar datos nuevos; `region_holdout/` contiene modelos entrenados excluyendo una región de cada genoma (con variantes `loco_<mod>.pt` que además retienen un tipo de modificación, y `seeds/` con dos semillas adicionales) y se usan para las cifras de precisión del artículo; `leaveout/` contiene modelos entrenados sin un organismo o librería, para el benchmark suplementario de leave-out. No se especifican en la información disponible el número de tokens, la composición del dataset ni si se emplearon técnicas de ajuste tipo RLHF/DPO (no aplicables en este dominio). La innovación declarada es la detección agnóstica a la modificación sin control no modificado.

## Capacidades

- Detección de 5-metilcitosina (5mC) directamente desde señal cruda de nanoporos.
- Detección de 5-hidroximetilcitosina (5hmC).
- Detección de N6-metiladenina (6mA).
- Detección de 4-metilcitosina (4mC).
- Detección de 5-hidroximetiluracilo (5hmU).
- Funcionamiento sin muestra control sin modificar (no requiere genoma de referencia pareado).
- Puntuación de datos nuevos mediante el checkpoint `rawmod.pt`.
- Evaluación de generalización mediante los conjuntos `region_holdout/` y `leaveout/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de biología computacional, no un modelo de lenguaje.

## Casos de uso

- Epigenética del ADN en genomas complejos: puntuar lecturas de nanoporos con `rawmod.pt` para localizar 5mC sin necesidad de una muestra control pareada, lo que simplifica el diseño experimental en organismos no modelo.
- Análisis de metilación en muestras clínicas limitadas: al no requerir control sin modificar, permite estudiar modificaciones en muestras donde no es viable secuenciar un genoma de referencia adicional.
- Detección multiplexada de marcas: un único modelo evalúa 5mC, 5hmC, 6mA, 4mC y 5hmU, útil en estudios que comparan varias marcas epigenéticas en el mismo experimento.
- Validación de generalización entre regiones genómicas: usar los modelos de `region_holdout/` para estimar el rendimiento esperado en regiones no vistas durante el entrenamiento.
- Evaluación de transferencia entre organismos y librerías: emplear `leaveout/` para medir el comportamiento en organismos o protocolos de librería no representados en el entrenamiento.
- Integración en pipelines bioinformáticos: cargar los state dictionaries de PyTorch en el código del repositorio de GitHub para incorporar la puntuación de modificaciones a flujos de análisis de secuenciación de nanoporos.
- Reproducibilidad de resultados: verificar la integridad de los pesos descargados mediante `SHA256SUMS` antes de ejecutar análisis en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las cifras de precisión del artículo (bioRxiv) y a los conjuntos `region_holdout/` y `leaveout/` para su reproducción, pero no incluye tablas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 230.697 parámetros el modelo es muy pequeño y previsiblemente cabe en cualquier GPU, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por tamaño, es plausible que funcione en GPU de consumo, aunque no se confirma.
- Opciones de despliegue: PyTorch con el código del repositorio de GitHub (`STORMgroup/RawMod`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras herramientas de detección de modificaciones en nanoporos (por ejemplo, guppy, megalodon o remora) ni con modelos de la misma categoría.

## Limitaciones y advertencias

- La información publicada es escasa: no hay detalles de arquitectura interna, datos de entrenamiento ni benchmarks numéricos en la model card.
- El modelo está diseñado exclusivamente para señal de nanoporos; no es un modelo de lenguaje y no debe emplearse fuera de ese dominio.
- La detección se limita a las cinco modificaciones declaradas (5mC, 5hmC, 6mA, 4mC, 5hmU); otras marcas no están cubiertas.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y redistribución; conviene revisar su compatibilidad con el producto o pipeline donde se integre.
- El rendimiento fuera de las condiciones de entrenamiento (organismos o librerías no vistos) debe validarse con los conjuntos `leaveout/`; no se garantiza generalización universal.
- La fecha de creación del repositorio (2026-11-05) y el tamaño de 0.0 GB sugieren que los pesos pueden no estar aún completamente disponibles en Hugging Face; verificar la descarga antes de usarlo en producción.
- Riesgo de alucinación y sesgos lingüísticos: no aplica; el riesgo relevante es el de falsos positivos/negativos en la llamada de modificaciones, no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/STORMResearch/RawMod
- Repositorio de código y documentación: https://github.com/STORMgroup/RawMod
- Preprint (bioRxiv): https://www.biorxiv.org/content/10.64898/2026.11.10.765445v1
- DOI: https://doi.org/10.64898/2026.11.10.765445
- Página del proyecto: https://bds062.github.io/projects/rawmod/
