# ramgpt/TorontoHousingPredictor

## Resumen

TorontoHousingPredictor es un modelo estadistico publicado por RAMGPT (usuario `ramgpt` en Hugging Face) que estima la probabilidad de recuperacion del mercado de la vivienda del area metropolitana de Toronto (GTA) en 2028. No es un modelo de lenguaje: se trata de una regresion logistica regularizada con pesos en JSON, entrenada con datos economicos e inmobiliarios historicos de veinte areas metropolitanas canadienses, dejando Toronto como conjunto de evaluacion.

El modelo responde a una pregunta concreta: si el indice de precios medios de 2028 sera superior al de 2027. Produce tres puntuaciones brutas (75,07% para el GTA segun CREA, 73,11% para Toronto segun Teranet y 28,67% para apartamentos en condominio del GTA) junto con un calculador interactivo en HTML que funciona en el navegador, sin instalacion ni GPU, en ingles y chino.

Su relevancia es metodologica y de transparencia: el autor publica los pesos congelados (20 conjuntos), el manifiesto de fuentes, los resultados negativos de sus backtests y un informe tecnico que advierte explicitamente de que los resultados son exploratorios y de que los tests recientes rinden peor que una linea base del 50%. Para desarrolladores e investigadores es un ejemplo de pipeline de forecasting economico reproducible, no una herramienta de valoracion inmobiliaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica regularizada (no es un LLM ni una red neuronal profunda) |
| Parametros totales | No aplica; 20 conjuntos de pesos congelados en JSON (recuento de parametros por conjunto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular de entrada fija) |
| Tipos de cuantizacion | No aplica; pesos en JSON de precision completa |
| Idiomas soportados | Ingles y chino (interfaz del calculador y documentacion) |
| Licencia | No disponible |
| Formato de pesos | JSON (`weights/`), mas archivos `frozen_inputs.json` y calculador `predictor.html` |
| Entradas | Tipo hipotecario publicado, crecimiento de finalizaciones de apartamentos, variables proxy de renovacion de hipotecas y de accesibilidad |
| Salidas | Puntuacion bruta 0-100% de "recuperacion" (indice 2028 > indice 2027) |
| Dependencias de inferencia | Python 3.10+ sin dependencias de terceros; o navegador con JavaScript |

## Arquitectura y entrenamiento

El modelo es una regresion logistica regularizada entrenada sobre diez areas metropolitanas canadienses distintas de Toronto, con Toronto retenida para evaluacion. Cada uno de los veinte conjuntos de pesos corresponde a una combinacion de mercado objetivo (GTA CREA, Toronto Teranet, apartamentos en condominio CREA) y ventana de entrenamiento. Las variables de entrada son proxies numericas de tres mecanismos economicos: accesibilidad de las familias, presion de las renovaciones hipotecarias y oferta de vivienda nueva (finalizaciones de apartamentos). El autor advierte de que las variables de renovacion son proxies y no cohortes observadas de prestatarios.

La construccion de hipotesis se apoyo en destilacion de conocimiento experto: se indexaron y cribaron automaticamente 205 articulos del intermediario hipotecario canadiense Hongyu Wang (王红雨), de los que se extrajeron 14 familias de mecanismos y 23 hipotesis candidatas. Esos articulos sirvieron para generar hipotesis, no como etiquetas de entrenamiento. El entrenamiento final se reprodujo de forma independiente a partir de caracteristicas congeladas y ficheros de precios originales, con cero diferencias numericas en los veinte conjuntos de pesos; la regeneracion completa de los datos de origen no se ha reproducido de forma independiente. El estudio es iterativo y no preregistrado.

## Capacidades

- Estimacion de senal de recuperacion (indice de precios 2028 mayor que 2027) para tres mercados: GTA (CREA), Toronto (Teranet) y apartamentos en condominio del GTA (CREA).
- Analisis de sensibilidad a escenarios: permite variar el tipo hipotecario publicado y el crecimiento de finalizaciones de apartamentos y observar el cambio en la puntuacion compuesta.
- Inferencia local: el calculador HTML se ejecuta integramente en el dispositivo del usuario, incluso sin conexion, sin cuenta ni GPU.
- Interfaz bilingue en ingles y chino, tanto en el calculador como en la documentacion.
- Ejecucion por linea de comandos (`infer.py`) con seleccion de modelo mediante `--model` y sobreescritura de escenarios con `--posted-rate` y `--completion-growth`.
- Sin soporte de tool calling, agentes, generacion de texto, vision, audio ni razonamiento multi-paso: no es un LLM.
- No hay modo de razonamiento ni etiquetas think, porque no es un modelo generativo.

## Casos de uso

- Analisis de sensibilidad macroeconomica: ejecutar `infer.py` con distintos tipos hipotecarios y tasas de finalizacion de apartamentos para construir una curva de respuesta del mercado del GTA antes de publicar un informe de coyuntura.
- Investigacion academica sobre forecasting inmobiliario: usar el repositorio como referencia metodologica con pesos congelados, manifiesto de fuentes y resultados negativos documentados, apropiado para estudiar calibracion y sobreajuste en series cortas.
- Comparacion con proyecciones oficiales: contrastar las puntuaciones del modelo con las previsiones de CMHC (recuperacion gradual hasta 2028) y del Ministerio de Hacienda de Ontario (+4,2% en el precio medio de reventa en 2028) para discutir divergencias de definicion de objetivo.
- Cuadro de mando interno para equipos de estrategia inmobiliaria: integrar la puntuacion compuesta como indicador adelantado exploratorio en un panel de seguimiento, siempre etiquetado como no calibrado y no causal.
- Docencia y divulgacion sobre riesgo de sobreajuste: el propio autor documenta que los tests de 2021-2023 empeoran la linea base del 50% (Brier 0,460-0,671 frente a 0,250), lo que convierte al modelo en material didactico sobre validacion temporal.
- Auditoria reproducible de pipelines de datos: el repositorio incluye codigo de entrenamiento, pesos, entradas congeladas y un fichero de reproduccion con cero diferencias numericas, util como plantilla de trazabilidad en proyectos de datos economicos.
- Prototipo de herramienta ciudadana sin infraestructura: el HTML autocontenido permite distribuir el calculador a periodistas o analistas no tecnicos que quieran explorar escenarios en local.

## Benchmarks y rendimiento

El autor no publica MMLU, HumanEval ni GSM8K, porque el modelo no es un LLM. La evaluacion disponible es el Brier score (menor es mejor) en ventanas anuales de Toronto:

| Modelo | Brier 2014-2023 | Brier 2021-2023 |
|---|---:|---:|
| CREA composite | 0,208 | 0,460 |
| Teranet composite | 0,172 | 0,545 |
| CREA condo apartments | 0,305 | 0,671 |
| Linea base constante 50% | 0,250 | 0,250 |

Cada modelo principal dispone de diez ventanas anuales de test en Toronto, con solo tres en el periodo reciente. Los tres modelos empeoran la linea base del 50% en 2021-2023. Un diagnostico de condominios en propiedad dio un resultado contradictorio y fallo su backtest; un modelo separado de inventario tambien fallo su referencia. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB. No requiere GPU; la inferencia es aritmetica de regresion logistica sobre un punado de variables.
- CPU: cualquier procesador moderno; Python 3.10+ sin dependencias de terceros o un navegador con JavaScript.
- GPU recomendadas: ninguna. El calculador HTML se ejecuta en portatiles y telefonos.
- Opciones de despliegue: abrir `predictor.html` en el navegador, o ejecutar `python infer.py --model crea_composite` (y variantes `--posted-rate`, `--completion-growth`) desde la carpeta extraida.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del modelo, la inferencia es sub-milisegundo en CPU y la restriccion real es la lectura de ficheros JSON.
- Almacenamiento: repositorio ligero con pesos JSON, entradas congeladas, calculador HTML e informe tecnico en PDF. No se distribuyen los datos de entrenamiento originales, las exportaciones historicas de caracteristicas ni los backtests a nivel de fila.

## Comparativa con modelos similares

| Modelo | Tipo | Objetivo | Contexto / entradas | Evaluacion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TorontoHousingPredictor (RAMGPT) | Regresion logistica regularizada | Recuperacion del mercado de vivienda del GTA en 2028 | Variables economicas tabulares; 20 conjuntos de pesos | Brier 0,172-0,305 (2014-2023); empeora la linea base en 2021-2023 | No disponible | Hugging Face, pesos JSON y HTML local |
| Prevision CMHC (2026 housing outlook) | Modelo institucional (metodologia no publicada) | Evolucion del mercado de vivienda canadiense | No disponible | No disponible | No aplica (informe publico) | Web de CMHC |
| Ontario Ministry of Finance (2026 outlook) | Prevision fiscal oficial | Precio medio de reventa en Ontario en 2028 (+4,2%) | No disponible | No disponible | No aplica (informe publico) | Web del presupuesto de Ontario |

No se han identificado en la informacion disponible otros modelos abiertos directamente comparables de forecasting inmobiliario para el GTA con pesos publicados. La comparacion con CMHC y con el Ministerio de Hacienda de Ontario es de caracter direccional: el autor senala que sus puntuaciones son coherentes en direccion con esas previsiones, pero que su objetivo basado en indices no equivale a una prevision de precios.

## Limitaciones y advertencias

- Las puntuaciones (75,07%, 73,11%, 28,67%) son puntuaciones brutas del modelo, no probabilidades calibradas ni incrementos de precio esperados. El propio autor lo advierte de forma explicita.
- Los tests historicos recientes rinden mal: en 2021-2023 los tres modelos principales tienen Brier superior a la linea base del 50% (0,460, 0,545 y 0,671 frente a 0,250), con solo tres ventanas en ese periodo.
- Resultados negativos documentados: un diagnostico de condominios en propiedad y un modelo de inventario fallaron sus backtests; no deben usarse como evidencia de senal.
- Estudio iterativo y no preregistrado; no es un instrumento de valoracion de propiedades individuales ni de decision financiera, y no predice cuando los precios recuperaran el maximo de 2022.
- Las variables de renovacion hipotecaria son proxies, no cohortes observadas de prestatarios, lo que introduce sesgo de medicion en uno de los tres mecanismos economicos.
- La destilacion de conocimiento experto se basa en articulos de un profesional del sector; las senales de cribado automatico de 205 articulos son exploratorias y no constituyen evidencia causal ni observaciones validadas de forma independiente. El modelo es investigacion independiente de RAMGPT y no implica el aval del autor citado.
- El snapshot de diciembre de 2026 contiene 20 conjuntos de pesos congelados: no se actualiza automaticamente y no predice otros anos distintos de 2028.
- No se distribuyen los datos de entrenamiento originales, las exportaciones de caracteristicas ni los backtests a nivel de fila, por lo que la regeneracion completa desde fuentes upstream no se ha reproducido de forma independiente (solo la reproduccion desde caracteristicas congeladas, con cero diferencias numericas).
- La licencia no esta declarada: antes de cualquier uso comercial o de redistribucion hay que contactar con el autor para conocer los terminos.
- No hay validacion por pares del informe tecnico.
- Exclusion de responsabilidad: no debe usarse para decisiones de inversion, concesion de creditos hipotecarios ni politicas publicas sin validacion adicional.
- Solo hay interfaz y documentacion en ingles y chino; el contenido no es un modelo de lenguaje y no admite consultas en lenguaje natural fuera de los parametros del calculador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramgpt/TorontoHousingPredictor
- Calculador interactivo: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/predictor.html
- Guia rapida (ingles y chino): https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/QUICKSTART.md
- Articulo de investigacion de RAMGPT: https://ramgpt.org/articles/toronto-housing-prediction-2028/
- Informe tecnico (PDF): https://ramgpt.org/downloads/toronto-housing-predictor.pdf
- Informe tecnico en el repositorio (PDF): https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/TorontoHousingPredictor_Technical_Report.pdf
- Resultados negativos: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/NEGATIVE_RESULTS.md
- Manifiesto de fuentes: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/SOURCE_MANIFEST.md
- Resultados de reproduccion: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/REPRODUCTION_RESULT.json
- Fuentes de datos y nota de redistribucion: https://huggingface.co/ramgpt/TorontoHousingPredictor/blob/main/docs/DATA_SOURCES.md
- Directorio de pesos: https://huggingface.co/ramgpt/TorontoHousingPredictor/tree/main/weights
- Codigo de entrenamiento: https://huggingface.co/ramgpt/TorontoHousingPredictor/tree/main/training
- Prevision de vivienda de CMHC (actualizacion de verano de 2026): https://www.cmhc-schl.gc.ca/observer/2026/summer-update-2026-housing-market-outlook
- Perspectivas del Ministerio de Hacienda de Ontario (2026): https://budget.ontario.ca/2026/fallstatement/chapter-2.html
- Articulo del profesional citado sobre el punto de inflexion del mercado de Toronto: https://www.wanghongyu.ca/articles/toronto-housing-market-turning-point-three-leading-signals
