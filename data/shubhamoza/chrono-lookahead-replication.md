# ShubhamOza/chrono-lookahead-replication

## Resumen

`ShubhamOza/chrono-lookahead-replication` no es un modelo de lenguaje entrenado, sino un repositorio de replicación científica que reproduce y amplía el trabajo de He, Lv, Manela y Wu (2025), "Chronologically Consistent Large Language Models" (SSRN 5159615, arXiv 2502.21206). El artefacto principal es un cuaderno de Jupyter (`Chrono_Lookahead_Replication.ipynb`) que evalúa si la señal de rentabilidad extraída de noticias financieras mediante modelos BERT depende de que el modelo haya visto el futuro (look-ahead bias) o si es una señal genuina. Para ello utiliza la familia ChronoBERT, una serie de modelos BERT anuales entrenados únicamente con texto hasta el cierre de cada año.

El autor reconstruye el test sobre 596.908 días-empresa de 3.461 acciones estadounidenses (diciembre de 2009 a junio de 2020, retornos CRSP) y añade cuatro comprobaciones propias: fijar ChronoBERT en vintages que han leído el futuro, enmascarar nombres de empresa, una sonda de memorización de rellenar huecos y un placebo de ranking aleatorio. El resultado central es que la señal de noticias es real, pero su Sharpe es entre un tercio y un cuarto del reportado en el paper original, en gran medida porque el 98% de los titulares gratuitos carecen de hora del día y deben negociarse con un día de retraso.

Es relevante ahora porque cuantifica de forma reproducible un riesgo metodológico central en la aplicación de LLM a finanzas: distinguir alpha genuino de memorización del futuro. El repositorio incluye código modular (`src/news.py`, `src/crsp.py`, `src/build.py`, `src/backtest.py`, `src/probe.py`) y documentación de investigación en `HISTORY.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único; repositorio de replicación que orquesta varios modelos BERT (ChronoBERT, BERT base, StoriesLM, FinBERT, ModernBERT) |
| Parametros totales | No disponible (depende de cada modelo evaluado; BERT base y ModernBERT base son ~110M y ~149M respectivamente, dato no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No aplica al repositorio; los modelos evaluados se cargan desde Hugging Face (formatos propios de cada uno, no especificados) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: implementa un pipeline de evaluación que embebe cada día-empresa con cinco modelos distintos y ajusta previsiones ridge mensuales para construir carteras de deciles. Los modelos evaluados son `manelalab/chrono-bert-v1-YYYY1231` (ChronoBERT, una serie de vintages anuales entrenados solo con texto hasta el 31 de diciembre de cada año), `bert-base-uncased`, `StoriesLM/StoriesLM-v1-1963`, `ProsusAI/finbert` y `answerdotai/ModernBERT-base`. La arquitectura subyacente de todos ellos es transformer encoder tipo BERT; el interés del trabajo no está en la arquitectura sino en el protocolo experimental.

El pipeline consta de cuatro etapas: extracción de titulares de una sola empresa desde el fichero Benzinga de FNSPID, unión con retornos diarios CRSP vía WRDS aplicando la regla de las 16:00, construcción de días-empresa con enmascarado opcional de nombres de compañía, y un trabajo GPU en Kaggle (`kaggle/embed_kernel.py`) que genera embeddings de 874 MB por modelo. Sobre ellos se ajustan previsiones ridge y se ejecutan backtests con tests de Sharpe, placebo, costes y alfas de factores. La innovación metodológica es la sonda de memorización de rellenar huecos y el placebo de ranking aleatorio (banda del 95% de -0,63 a 0,62).

## Capacidades

- Replicación completa del experimento de look-ahead bias de ChronoBERT sobre datos CRSP y FNSPID.
- Evaluación comparativa de cinco modelos de embeddings financieros bajo un mismo protocolo de backtest.
- Construcción de carteras H-L de deciles con retornos diarios igualmente ponderados.
- Cálculo de Sharpe, alfas de factores (Ken French, cinco factores más momentum) y costes de transacción.
- Sonda de memorización de rellenar huecos para detectar si el modelo recuerda movimientos de precio.
- Test de enmascarado de nombres de empresa (p = 0,79, sin efecto).
- Placebo de ranking aleatorio como control de significación.
- Verificación libre de modelo mediante el diccionario de tono Loughran y McDonald.
- Soporte de tool calling / function calling: no aplica (no es un modelo conversacional).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Auditoría de sesgo temporal en modelos financieros: un equipo de research puede reutilizar el pipeline para comprobar si su propio modelo ha memorizado retornos futuros antes de desplegarlo en producción.
- Validación de estrategias basadas en noticias: el backtest de deciles con costes y alfas de factores sirve como plantilla para evaluar señales NLP con retrasos realistas de ejecución.
- Reproducción académica: investigadores que quieran verificar los resultados del paper de He et al. (2025) disponen del cuaderno y de la documentación de discrepancias en la sección 13.
- Docencia en NLP financiero: el repositorio está diseñado como trabajo de curso y separa claramente datos, código y resultados, lo que facilita su uso como material didáctico.
- Diseño de experimentos de memorización: la sonda de rellenar huecos y el placebo de ranking son componentes reutilizables para cualquier evaluación de leakage en modelos de lenguaje.
- Benchmarking de embeddings financieros: permite comparar FinBERT, ModernBERT, StoriesLM y ChronoBERT bajo idéntico protocolo y misma muestra de días-empresa.
- Construcción de datasets día-empresa: los módulos `src/news.py`, `src/crsp.py` y `src/build.py` pueden adaptarse para generar datasets propios con control de look-ahead.

## Benchmarks y rendimiento

Carteras H-L de deciles diarios igualmente ponderados, diciembre de 2010 a junio de 2020 (2.398 días). La banda del 95% para un ranking aleatorio es de -0,63 a 0,62.

| Modelo | Sharpe H-L (réplica) | Sharpe H-L (paper, 2008-2023) |
|---|---|---|
| ChronoBERT, vintages en tiempo real | 1,29 | 4,80 |
| BERT | 1,25 | 4,18 |
| StoriesLM | 1,41 | 3,42 |
| FinBERT | 1,59 | 3,86 |
| ModernBERT | 1,16 | no reportado |
| ChronoBERT 2024 (ha leído el futuro) | 0,79 | no reportado |

Resultados de las comprobaciones adicionales: enmascarar nombres de empresa no cambia el resultado (p = 0,79); la sonda de memorización no encuentra movimientos de precio memorizados; los vintages que han leído el futuro no superan a los cronológicos.

## Requisitos de hardware

- GPU para el trabajo de embeddings: el autor ejecutó `kaggle/embed_kernel.py` en una GPU de Kaggle (modelo no especificado); los embeddings resultantes ocupan 874 MB por modelo.
- Almacenamiento: el repositorio pesa 0,1 GB, pero los embeddings completos, retornos y previsiones cacheadas no se incluyen (CRSP no es distribuible).
- CPU: el ajuste de previsiones ridge tarda unos 15 minutos por modelo en un portátil según el autor.
- VRAM estimada: no disponible; depende del modelo BERT concreto y del tamaño de lote, no especificado.
- Cabe en GPU de consumo: probablemente sí para los modelos BERT base (dato no confirmado en la información proporcionada).
- Opciones de despliegue: no aplica como modelo servible; el pipeline se ejecuta vía Python, Jupyter y Kaggle.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se trata de un modelo comparable a otros LLM, sino de un artefacto de replicación. La comparación relevante es con el paper original:

| Aspecto | Réplica (ShubhamOza) | Paper original (He et al., 2025) |
|---|---|---|
| Periodo | Dic 2009 - Jun 2020 | 2008 - 2023 |
| Muestra | 596.908 días-empresa, 3.461 acciones | No disponible en la información proporcionada |
| Sharpe ChronoBERT | 1,29 | 4,80 |
| Sharpe BERT | 1,25 | 4,18 |
| Conclusión sobre look-ahead | Sin evidencia de mejora por leer el futuro | Igual |
| Comprobaciones extra | Enmascarado, sonda, placebo | No disponibles |
| Licencia | MIT | No disponible |

## Limitaciones y advertencias

- No es un modelo desplegable: es un repositorio de investigación sin pipeline de inferencia ni pesos propios.
- Los datos CRSP no se distribuyen; sin acceso a WRDS no se pueden reproducir los retornos ni los backtests.
- Los embeddings (874 MB por modelo), las previsiones cacheadas y el fichero de días-empresa unido tampoco están en el repositorio.
- El Sharpe replicado es entre un tercio y un cuarto del original, en parte por el retraso de un día en el 98% de los titulares sin hora.
- Solo cubre acciones estadounidenses (NYSE, AMEX, Nasdaq, share codes 10 y 11) y noticias en inglés.
- El periodo termina en junio de 2020; no hay validación fuera de muestra posterior.
- El autor declara el uso de Claude como asistente de código y redacción, lo que conviene tener en cuenta al auditar el código.
- Licencia MIT permite uso comercial del código, pero las dependencias de datos (CRSP, FNSPID, Ken French, Loughran-McDonald) tienen sus propias restricciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ShubhamOza/chrono-lookahead-replication
- Paper replicado (SSRN): https://papers.ssrn.com/sol3/papers.cfm?abstract_id=5159615
- Paper replicado (arXiv): https://arxiv.org/abs/2502.21206
- ChronoBERT (manelalab): https://huggingface.co/manelalab/chrono-bert-v1-20241231
- BERT base: https://huggingface.co/bert-base-uncased
- StoriesLM: https://huggingface.co/StoriesLM/StoriesLM-v1-1963
- FinBERT: https://huggingface.co/ProsusAI/finbert
- ModernBERT: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset FNSPID: https://huggingface.co/datasets/Zihan1004/FNSPID
- Ken French Data Library: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
- Diccionario Loughran-McDonald: https://sraf.nd.edu/loughranmcdonald-master-dictionary/
