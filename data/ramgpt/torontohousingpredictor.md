# ramgpt/TorontoHousingPredictor

## Resumen

TorontoHousingPredictor es un modelo estadístico de regresión logística regularizada desarrollado por RAMGPT Research que estima la probabilidad de recuperación del mercado inmobiliario del área metropolitana de Toronto (GTA) en 2028. No es un modelo de lenguaje: se trata de un clasificador binario cuyos pesos se distribuyen en ficheros JSON y que se ejecuta íntegramente en el navegador mediante un HTML autocontenido o en Python sin dependencias externas. La variable objetivo es si el índice de precios medios de 2028 superará al de 2027, no una predicción cuantitativa de precios.

El modelo se apoya en tres mecanismos económicos (asequibilidad, renovaciones hipotecarias y oferta de vivienda) y se entrena con diez áreas metropolitanas canadienses dejando Toronto como conjunto de exclusión. La instantánea publicada en diciembre de 2026 contiene 20 conjuntos de pesos congelados y cubre únicamente el horizonte 2028. Su relevancia radica en que ofrece una evaluación independiente y reproducible de las previsiones oficiales de CMHC y del Ministerio de Finanzas de Ontario, aunque el propio autor la califica de estudio exploratorio con resultados históricos recientes peores que una línea base trivial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica regularizada (clasificador binario, no es un LLM) |
| Parametros totales | No disponible (20 conjuntos de pesos congelados en JSON; numero de coeficientes no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (pesos en JSON de precision nativa) |
| Idiomas soportados | Ingles y chino (interfaz del predictor HTML) |
| Licencia | No disponible; el autor indica explicitamente que no se afirma una licencia open source global |
| Formato de pesos | JSON (carpeta `weights/`), mas `frozen_inputs.json` y ficheros HTML/Python de inferencia |

## Arquitectura y entrenamiento

El modelo emplea regresión logística regularizada sobre un conjunto reducido de variables económicas derivadas de fuentes oficiales: Statistics Canada, CMHC, Bank of Canada, CREA y Teranet–National Bank. Los modelos principales (denominados *headline*) se entrenan con diez áreas metropolitanas canadienses distintas de Toronto, manteniendo Toronto fuera del ajuste para evaluar generalización. Las variables de renovación hipotecaria son proxies, no cohortes observadas de prestatarios, lo que introduce un sesgo estructural en esa dimensión del modelo.

La instantánea de diciembre de 2026 (versión `0.17.0-rc2`) contiene 20 conjuntos de pesos congelados y no se actualiza automáticamente ni predice otros años distintos de 2028. El entrenamiento final se reprodujo de forma independiente a partir de características congeladas y ficheros de precios originales con cero diferencias numéricas en los 20 conjuntos de pesos, aunque la regeneración completa de datos upstream no se ha reproducido de forma independiente. El estudio es iterativo y no preregistrado, y el autor declara uso extensivo de IA generativa en diseño, código, análisis y redacción.

## Capacidades

- Clasificación binaria de recuperación de mercado (índice de precios 2028 superior al de 2027) para tres objetivos: GTA housing (CREA), Toronto housing (Teranet) y GTA condo apartments (CREA).
- Análisis de sensibilidad a variables de escenario: tipo hipotecario publicado (*posted mortgage rate*) y crecimiento de finalizaciones de apartamentos.
- Ejecución 100% local en navegador mediante `predictor.html`, sin instalación, cuenta ni GPU, con soporte offline.
- Inferencia en Python 3.10+ sin dependencias de terceros mediante `infer.py`.
- Interfaz bilingüe inglés/chino.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto libre.

## Casos de uso

- Evaluación independiente de previsiones oficiales: comparar la señal del modelo (75,07% en CREA composite) con las proyecciones de CMHC y del Ministerio de Finanzas de Ontario para contrastar direccionalidad, no magnitudes de precio.
- Análisis de sensibilidad macroeconómica: ejecutar `infer.py --model crea_composite --posted-rate 5.09 --completion-growth -10` para observar cómo varía el score compuesto (aprox. 85,07% en ese escenario) ante cambios en tipos hipotecarios y oferta de apartamentos.
- Docencia y divulgación económica: usar el predictor HTML en el aula para ilustrar cómo variables de asequibilidad y oferta afectan a una señal de recuperación, sin necesidad de infraestructura.
- Investigación reproducible en vivienda: inspeccionar el código de entrenamiento (`training/`), los pesos (`weights/`) y `frozen_inputs.json` para auditar la metodología y reproducir el ajuste desde características congeladas.
- Segmentación de mercado residencial vs. condominios: emplear la diferencia entre el score de GTA housing (75,07%) y el de condo apartments (28,67%) para argumentar que la recuperación esperada es heterogénea por tipo de vivienda.
- Comunicación de riesgo en informes sectoriales: citar explícitamente los resultados negativos documentados en `docs/NEGATIVE_RESULTS.md` para advertir sobre la fragilidad de las señales en ventanas recientes.

## Benchmarks y rendimiento

| Prueba historica Toronto | Brier 2014–2023 | Brier 2021–2023 |
|---|---:|---:|
| CREA composite | 0,208 | 0,460 |
| Teranet composite | 0,172 | 0,545 |
| CREA condo apartments | 0,305 | 0,671 |
| Linea base constante 50% | 0,250 | 0,250 |

Menor es mejor. Cada modelo principal dispone de diez ventanas anuales de prueba en Toronto, de las cuales solo tres corresponden al periodo reciente (2021–2023). Los tres modelos empeoran la línea base en el periodo reciente. El diagnóstico de condominios en propiedad presentó un resultado contradictorio y falló su backtest; un modelo de inventario separado también falló su benchmark.

## Requisitos de hardware

- Inferencia en navegador: cualquier dispositivo con un navegador moderno; no requiere GPU ni instalación.
- Inferencia en Python: Python 3.10+ sin dependencias de terceros; consumo de memoria despreciable (ficheros JSON de pesos y características congeladas).
- No aplica VRAM, GPU recomendadas (A100, H100, RTX 4090) ni despliegue con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el cálculo es una evaluación de regresión logística sobre un número reducido de variables, por lo que la latencia es del orden de milisegundos en cualquier plataforma.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TorontoHousingPredictor | Regresion logistica regularizada | No disponible | No aplica | Brier 0,208 (CREA, 2014–2023); 0,460 en 2021–2023 | No disponible (sin licencia open source afirmada) | Hugging Face, HTML y Python |
| Previsiones CMHC 2026 | Outlook institucional | No aplica | No aplica | No disponible | Documento publico | Web CMHC |
| Previsiones Ministerio de Finanzas de Ontario 2026 | Outlook institucional | No aplica | No aplica | No disponible (+4,2% en precio medio de reventa en 2028) | Documento publico | Web del Gobierno de Ontario |

No se han identificado modelos comparables de código abierto con la misma tarea y formato en la informacion disponible.

## Limitaciones y advertencias

- Los scores son puntuaciones brutas del modelo, no probabilidades calibradas ni incrementos de precio previstos.
- Los tests históricos recientes (2021–2023) empeoran la línea base del 50% en los tres modelos principales; el autor califica los resultados de exploratorios.
- El estudio es iterativo y no preregistrado; no debe usarse para valoración de propiedades individuales ni para decisiones financieras.
- No predice cuándo los precios recuperarán el máximo de 2022.
- Las variables de renovación hipotecaria son proxies, no cohortes observadas a nivel de prestatario.
- La instantánea está congelada en diciembre de 2026, no se actualiza automáticamente y solo cubre el horizonte 2028.
- La licencia no está disponible y el autor no afirma una licencia open source global; los derechos de fuentes de terceros no se han aclarado de forma independiente. La descarga gratuita no implica uso comercial sin restricciones.
- Los datos de entrenamiento originales, las exportaciones históricas de características y los backtests a nivel de fila no se distribuyen; la reconstrucción completa desde fuentes crudas no se ha reproducido de forma independiente.
- Sesgos conocidos: no documentados explícitamente en la información disponible, más allá del uso de proxies y de la cobertura limitada a mercados canadienses.
- Riesgo de alucinación: no aplica en el sentido habitual al no ser un modelo generativo; el riesgo relevante es de sobreinterpretación de scores no calibrados.

## Enlaces

- Hugging Face: https://huggingface.co/ramgpt/TorontoHousingPredictor
- Predictor HTML: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/predictor.html
- Guía rápida: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/QUICKSTART.md
- Artículo de investigación RAMGPT: https://ramgpt.org/articles/toronto-housing-prediction-2028/
- Informe técnico (PDF): https://ramgpt.org/downloads/toronto-housing-predictor.pdf
- Informe técnico en el repositorio: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/TorontoHousingPredictor_Technical_Report.pdf
- Resultados negativos: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/NEGATIVE_RESULTS.md
- Manifiesto de fuentes: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/SOURCE_MANIFEST.md
- Resultado de reproducción: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/REPRODUCTION_RESULT.json
- Fuentes de datos y redistribución: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/DATA_SOURCES.md
- CMHC 2026 housing outlook: https://www.cmhc-schl.gc.ca/observer/2026/summer-update-2026-housing-market-outlook
- Ontario Ministry of Finance 2026 outlook: https://budget.ontario.ca/2026/fallstatement/chapter-2.html
