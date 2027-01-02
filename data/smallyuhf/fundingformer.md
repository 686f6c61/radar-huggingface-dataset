# smallyuhf/FundingFormer

## Resumen

FundingFormer 0.1.0-rc1 es un sistema de forecasting de series temporales financieras publicado por el usuario smallyuhf en Hugging Face. Su tarea concreta es predecir la financiacion acumulada (funding rates) de las siguientes 24 horas para 48 tickers base en contratos perpetuos USDT de Binance y Bybit, a partir de siete dias consecutivos de liquidaciones. El paquete combina pequenos Transformers en PyTorch con modelos LightGBM emparejados, formando un ensamblado con distintas cabezas de prediccion.

El modelo es deliberadamente diminuto: cada Transformer tiene 17.766 parametros, dos capas, cuatro cabezas y anchura 32. La propuesta no es competir en capacidad generalista, sino servir como ejemplo reproducible de investigacion en forecasting financiero de alta frecuencia con series muy cortas (7 dias de contexto). Es relevante ahora porque llega acompanado de un working paper (Yu Wang, enero de 2027), un paquete de replicacion y un ejemplo de inferencia en CPU sin dependencias de red ni claves de exchange.

La release es candidata (rc1) y el propio autor advierte de que las metricas publicadas provienen de refits historicos y de que no existe una prueba prospectiva completa de precision con los checkpoints fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeno (PyTorch) + LightGBM en ensamblado |
| Parametros totales | 17.766 parametros por Transformer (tres semillas: net17, net29, net43) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7 dias consecutivos de liquidaciones UTC como entrada |
| Tipos de cuantizacion | no disponible (checkpoints NPZ en coma flotante; boosters de texto LightGBM) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NPZ (Transformers), boosters de texto LightGBM, manifiesto JSON con SHA-256 |

## Arquitectura y entrenamiento

Cada ajuste por grupo y venue contiene cinco ficheros: tres semillas de un Transformer de 17.766 parametros (dos capas, cuatro cabezas, anchura 32), un LightGBM conjunto (`joint`) con cinco logits de peso y una salida residual, un LightGBM de regresion L1 directa (`direct`) como control, y una referencia ingenua `last` (total observado del dia anterior). El modelo `blend17` es la media aritmetica de `net17` y `joint`. La red embebe cada dia como un token y ambas cabezas adaptativas combinan el ultimo dia, la mediana de siete dias, la media de siete dias, tres veces el ultimo total de ocho horas y cero, anadiendo una correccion aprendida.

El entrenamiento uso objetivos del 1 de septiembre al 31 de diciembre de 2026 con siete dias previos por ejemplo. El emparejamiento de fechas y familias entre venues produjo 2.928 filas para el grupo A y 2.900 para el grupo B. Los tickers se enrutan al grupo de entrenamiento opuesto: los del grupo A (BTC, ETH, SOL, XRP, DOGE, LTC, BNB, ADA, LINK, AVAX, SUI, OP, ARB, UNI, AAVE, FIL, ETC, ATOM, NEAR, INJ, STX, ALGO, APT, HBAR) se sirven con pesos del grupo B y viceversa (DOT, BCH, TRX, ICP, CRV, COMP, AXS, ENS, SAND, GALA, LDO, SNX, IMX, DYDX, ZEC, XLM, RUNE, KAVA, IOTA, ZIL, AR, JUP, TIA, SEI). Hay 12 checkpoints NPZ y ocho boosters de texto en total. Los digests SHA-256 del panel original y de cada fichero estan en el manifiesto publicado.

## Capacidades

- Prediccion de la financiacion acumulada de las siguientes 24 horas (en puntos basicos, bp) para 48 tickers base en perpetuos USDT de Binance y Bybit.
- Entrada estructurada de siete dias UTC completos con campos `venue`, `id`, `fam`, `date`, `bp`, `r0`, `r1`, `r2`, `n0`, `n1`, `n2`; las tres sumas horarias deben sumar `bp`.
- Enrutado automatico de ticker a grupo de pesos opuesto; los tickers desconocidos se rechazan.
- Inferencia local en CPU sin red, sin cuenta y sin claves de exchange, mediante `example.py` y la funcion `forecast`.
- Salidas multiples por contrato: `net17`, `net29`, `net43`, `joint`, `direct`, `last` y `blend17`.
- No soporta generacion de texto, codigo, vision, tool calling ni agentes: es un modelo puramente numerico de series temporales.
- Multilingue: no aplica.

## Casos de uso

- Monitorizacion de costes de financiacion en cartera: estimar el funding acumulado de las proximas 24 horas para decidir si conviene mantener o cerrar posiciones en perpetuos, usando la ventana de siete dias como entrada.
- Gestion de riesgo en estrategias de carry o basis trading: el ensamblado `blend17` aporta una estimacion puntual en bp que puede alimentar reglas de exposicion maxima por contrato.
- Alerta temprana de regimenes anomales: comparar la prediccion con la referencia `last` del dia anterior permite detectar desviaciones grandes y revisar manualmente el contrato.
- Backtesting reproducible de senales de funding: el paquete incluye codigo de entrenamiento y evaluacion en GitHub y un manifiesto con SHA-256 para verificar la integridad de los datos y los pesos.
- Docencia e investigacion en forecasting financiero: con 17.766 parametros y una entrada de siete dias, sirve como caso de estudio minimo para comparar cabezas adaptativas, residual learning y modelos de arboles.
- Integracion en pipelines de datos internos: la funcion `forecast` se ejecuta en CPU y sin acceso a red, por lo que puede encajarse en un job diario que lea CSV historicos y genere predicciones para varios contratos.
- Validacion de contratos y calidad de datos: la validacion de entrada (sumas horarias coherentes con `bp`, tickers conocidos) actua como control basico sobre los ficheros de liquidaciones antes de usarlos en otros modelos.

## Benchmarks y rendimiento

El ejemplo sintetico de BTC para el 1 de enero de 2027 reporta, en la CPU de referencia, `S.net17` = 1,91256 bp y `S.joint` = 1,47120 bp, con media aritmetica `S.blend17` = 1,69188 bp (aproximadamente 0,01692 % para el dia). El ejemplo muestra la interfaz y no tiene objetivo realizado ni retorno medido. Para la entrada Bybit del ejemplo, `S` = 1,69188 bp y `X` = 1,97206 bp.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible: no aplican a un modelo de forecasting de series temporales. Las puntuaciones citadas provienen de refits historicos y el autor indica que los checkpoints fijos de RC1 no tienen una prueba prospectiva de precision completada, ya que el registro se detuvo tras un piloto de ingenieria excluido.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo corre en CPU. Los Transformers suman 17.766 parametros cada uno y los boosters LightGBM son ficheros de texto pequenos.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. No hay datos de aceleracion GPU en la documentacion.
- Cabe en consumer GPU: si, aunque no es necesario; el ejemplo oficial esta pensado para CPU.
- Opciones de despliegue: script `example.py` con entorno virtual Python 3.10 o 3.11 y `release-requirements.txt`. En Apple Silicon se fijan PyTorch 2.0.1 y LightGBM 4.6.0 para evitar dos runtimes OpenMP en el mismo proceso; en macOS puede hacer falta `brew install libomp`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma sistematica; el ejemplo se ejecuta en CPU de referencia sin cifras publicadas de tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FundingFormer 0.1.0-rc1 | Transformer + LightGBM para funding de perpetuos | 17.766 por Transformer | 7 dias UTC | no disponible | Hugging Face (release candidata) |
| Modelos de referencia internos (`last`, `direct`) | Baseline ingenuo y regresion L1 | no aplica | 7 dias | no disponible | Incluidos en el paquete |
| Alternativas publicas de forecasting financiero | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables publicados en la informacion disponible con la misma tarea especifica (funding acumulado a 24 horas en Binance y Bybit).

## Limitaciones y advertencias

- Release candidata (0.1.0-rc1): la API y los pesos pueden cambiar; no hay prueba prospectiva completada con los checkpoints fijos.
- Las puntuaciones publicadas proceden de refits historicos; los modelos residuales son comparaciones de investigacion y quedan fuera del alcance de la evidencia principal.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Validacion de entrada limitada: no detecta un mapeo incorrecto de contrato ni una liquidacion publicada tarde; nunca hay que rellenar un pago ausente con cero.
- Cobertura restringida a 48 tickers base y dos venues; los tickers desconocidos se rechazan y la disponibilidad actual de contratos debe comprobarse aparte.
- El ejemplo incluido es sintetico y no tiene objetivo realizado ni retorno medido; no debe interpretarse como evidencia de rentabilidad.
- Riesgo de sobreajuste por volumen de datos: entre 2.900 y 2.928 filas por venue y grupo, con solo cuatro meses de objetivos (septiembre a diciembre de 2026).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes y no tiene capacidades multilingues.
- La documentacion advierte de problemas de OpenMP en macOS y Apple Silicon; hay que respetar las versiones fijadas de PyTorch y LightGBM.

## Enlaces

- Hugging Face: https://huggingface.co/smallyuhf/FundingFormer
- Paquete completo (ZIP): https://huggingface.co/smallyuhf/FundingFormer/resolve/main/FundingFormer-0.1.0-rc1.zip
- Arbol de ficheros: https://huggingface.co/smallyuhf/FundingFormer/tree/main
- Ejemplo de entrada CSV: https://huggingface.co/smallyuhf/FundingFormer/resolve/main/example.csv
- Manifiesto con digests SHA-256: https://huggingface.co/smallyuhf/FundingFormer/resolve/main/manifest.json
- Codigo de entrenamiento y evaluacion: https://github.com/smallyunet/FundingFormer
- Working paper (PDF): https://research.smallyu.net/pdf/fundingformer.pdf
- Paquete de replicacion: https://research.smallyu.net/source/fundingformer.zip
- BibTeX: https://research.smallyu.net/cite/fundingformer.bib
