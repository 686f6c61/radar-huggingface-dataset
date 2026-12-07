# Sumeetgpt/indian-transaction-categorizer

## Resumen

Indian Bank Transaction Categorizer es un clasificador de texto basado en SetFit desarrollado por el usuario Sumeetgpt, cuyo objetivo es asignar una categoria de gasto personal a narraciones de transacciones bancarias indias (UPI, NEFT, IMPS, ACH, POS). El modelo parte del sentence transformer `sentence-transformers/all-MiniLM-L6-v2` como cuerpo de embeddings y anade una cabeza de clasificacion entrenada con la metodologia SetFit, que combina fine-tuning contrastivo con pocos ejemplos y un clasificador logistico final. Cuenta con 22.713.216 parametros totales y un repositorio de 0,3 GB.

El problema que resuelve es concreto: no existia un dataset publico que emparejara formatos reales de narracion bancaria india con etiquetas de categoria. Los datasets disponibles o bien contenian texto bancario indio sin etiquetas (orientados a OCR y document AI) o bien etiquetas sobre comercios genericos occidentales con una etiqueta "India" poco representativa. Este modelo cubre ese hueco usando datos de entrenamiento enteramente sinteticos y privacy-safe.

La version v3 amplia el conjunto original de 18 categorias a 21, anadiendo `Salary`, `Internal Transfer` y `Loan Payment`, a partir de carencias detectadas en produccion. Es relevante para desarrolladores que construyan gestores financieros personales, agregadores de cuentas o herramientas de presupuesto orientadas al mercado indio, donde los formatos de narracion UPI/NEFT/IMPS son muy especificos y dificiles de parsear con heuristicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SetFit (sentence transformer all-MiniLM-L6-v2 + cabeza de clasificacion logistica) |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por all-MiniLM-L6-v2, tipicamente 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Numero de categorias | 21 |
| Tamano del repositorio | 0,3 GB |
| Libreria | setfit |
| Pipeline | text-classification |
| Modelo base | sentence-transformers/all-MiniLM-L6-v2 |
| Descargas | 64 |
| Compatibilidad | text-embeddings-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo sigue la receta SetFit: se parte de un sentence transformer preentrenado (`all-MiniLM-L6-v2`, un MiniLM de 6 capas y 384 dimensiones de embedding) y se realiza un fine-tuning contrastivo sobre pares de frases de la misma clase, seguido del entrenamiento de un clasificador logistico sobre los embeddings resultantes. Esta aproximacion permite obtener buenos resultados de clasificacion con muy pocos ejemplos por clase y produce un modelo final muy ligero (22,7 millones de parametros), adecuado para inferencia en CPU o entornos con recursos limitados.

Los datos de entrenamiento son 970 filas completamente sinteticas, generadas con plantillas que replican las formas de narracion de extractos de ICICI, HDFC, Axis y Scapia, asi como de parsers de alertas bancarias por correo. Se usan nombres de marcas publicas reales (Swiggy, Zomato, BigBasket, PharmEasy, Netflix, Zerodha, IRCTC) y nombres de empresas empleadoras (Infosys, TCS, Wipro) solo como ejemplos factuales, mientras que numeros de referencia, VPAs de UPI y nombres de personas se generan aleatoriamente. El autor declara explicitamente que no se uso ningun dato real de transacciones de usuarios. El script generador esta incluido en el dataset complementario y en el repositorio Budgeter (`synthetic_indian_generator.py`).

Una innovacion destacable es el tratamiento de la ambiguedad entre un EMI de prestamo (narraciones con solo referencia numerica como `ECS EMI 100826`) y una compra minorista pagada mediante EMI sin coste (por ejemplo `EMI Uniqlo`), que debe seguir clasificandose como la compra real. Asimismo, la separacion de `Salary` frente a `Income & Deposits` y de `Internal Transfer` frente a gasto o inversion permite calcular correctamente totales de gasto sin inflarlos con movimientos entre cuentas propias.

## Capacidades

- Clasificacion de narraciones bancarias indias en 21 categorias de finanzas personales.
- Procesamiento de dos estilos de entrada: formatos de narracion bancaria (`UPI/Swiggy Instamart/swiggy123@ybl/Payment/HDFC`, `NEFT Dr-HDFC0000953-SURESH VERMA-Blinkit`) y descripciones en lenguaje natural (`"paid electricity bill BESCOM online"`, `"SIP auto debit HDFC Flexicap fund"`).
- Categorias disponibles: Groceries, Eating Out, Kids Activities, Shopping & Clothing, Medicine & Pharmacy, Hospital & Medical, Utilities, Rent & Mortgage, Loan Payment, Transportation & Gas, Entertainment & Subscriptions, Travel, Insurance, Education, Personal Care, Investments & Savings Transfer, ATM & Cash, Fees & Interest, Salary, Income & Deposits, Internal Transfer.
- Salida de probabilidades por clase mediante `predict_proba`, utilizable como puntuacion de confianza para derivar predicciones a revision humana.
- Distincion entre EMI de prestamo y compra financiada con EMI sin coste.
- Distincion entre ingresos recurrentes (nomina) y creditos puntuales (reembolsos, intereses, cashback).
- Deteccion de transferencias internas entre cuentas de la misma persona o hogar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue limitada al ingles; no se declara soporte de hindi ni de otras lenguas indias.

## Casos de uso

- Categorizacion automatica en gestores financieros personales: el modelo recibe la narracion cruda del extracto y devuelve una categoria, permitiendo construir presupuestos mensuales sin intervencion manual en la mayoria de transacciones. Su tamano reducido permite ejecutarlo localmente en el dispositivo.
- Agregadores de cuentas y open banking en India: integrado en el pipeline de ingesta tras el parseo del extracto, asigna categoria a cada transaccion UPI, NEFT, IMPS o POS antes de persistirla, con la posibilidad de marcar para revision las predicciones de baja confianza.
- Aplicaciones de finanzas locales con enfoque privacy-first: al ser un modelo de 22,7 millones de parametros y licencia MIT, puede desplegarse en el propio dispositivo o en un servidor modesto, sin enviar datos financieros a terceros.
- Deteccion de nomina y separacion de ingresos recurrentes: la categoria `Salary` permite identificar cobros periodicos de empleador y distinguirlos de reembolsos o intereses, habilitando funcionalidades de proyeccion de flujo de caja.
- Conciliacion de transferencias internas: la categoria `Internal Transfer` evita que movimientos entre cuentas propias (por ejemplo `MOB/SELFFT/...` o `SELF FUND TRANSFER`) inflen las cifras de gasto o de inversion en los informes.
- Seguimiento de prestamos y EMI: la categoria `Loan Payment` permite agrupar las cuotas de prestamos hipotecarios o personales, mientras que las compras con EMI sin coste se mantienen en su categoria de consumo original, mejorando la exactitud del analisis de deuda.
- Alertas y notificaciones en tiempo real: integrado en un parser de correos de alerta bancaria, el modelo puede categorizar la transaccion en el momento de la notificacion y disparar avisos de presupuesto excedido por categoria.
- Etiquetado asistido de datasets financieros: util para preetiquetar grandes volumenes de narraciones sinteticas o anonimizadas antes de una revision humana, reduciendo el coste de anotacion.

## Benchmarks y rendimiento

| Conjunto de prueba | Precision | Errores con alta confianza (≥0,6) |
|---|---|---|
| Sintetico reservado (semilla no vista, 370 filas) | 95,9% | 0 |
| Lenguaje natural artesanal, fuera de las plantillas del generador (30 filas) | 93,3% | 1 |

Los fallos del conjunto reservado se concentran casi por completo en una frontera genuinamente ambigua: "Interest Credit" / "Dividend Credit" / "Cashback Credit" frente a `Investments & Savings Transfer`, y se producen con baja confianza, por lo que en la aplicacion de origen se derivan a revision humana en lugar de archivarse silenciosamente. El autor senala como limitacion honesta que el modelo se entrena integramente con datos sinteticos y no se ha evaluado contra extractos bancarios reales, por lo que las cifras deben tratarse como un proxy razonable y no como una garantia.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un clasificador de texto especializado y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 millones de parametros, aproximadamente 91 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. Funciona bien en RTX 3060, RTX 4090, T4 o incluso en Apple Silicon mediante MPS.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y dispositivos moviles con suficiente memoria.
- Opciones de despliegue: la libreria `setfit` para uso directo en Python, `sentence-transformers` para el cuerpo de embeddings, y `text-embeddings-inference` segun los tags del repositorio. Tambien es viable exportar a ONNX para inferencia optimizada en CPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada, aunque por el tamano del modelo se espera un throughput alto y latencias de milisegundos en CPU y de decimas de milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sumeetgpt/indian-transaction-categorizer | 22,7 M | no disponible (limitado por MiniLM) | SetFit sobre all-MiniLM-L6-v2, 21 categorias | MIT | Hugging Face |
| all-MiniLM-L6-v2 (modelo base) | 22,7 M | 256 tokens | Sentence transformer generico de embeddings | Apache 2.0 | Hugging Face |
| Clasificadores BERT financieros genericos | variable (tipicamente 110 M) | 512 tokens | Fine-tuning supervisado de BERT | variable | Hugging Face |

La comparativa con alternativas especificas para narraciones bancarias indias no esta disponible, ya que el autor declara no haber encontrado datasets publicos equivalentes ni modelos comparables en el mismo nicho. Frente al modelo base, la diferencia clave es la cabeza de clasificacion entrenada para las 21 categorias y el manejo de formatos UPI/NEFT/IMPS; frente a un BERT financiero generico, la ventaja es el menor tamano y la especializacion en el dominio, a costa de una ventana de contexto mas corta y de un unico idioma.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: no se ha evaluado contra extractos bancarios reales, por lo que la precision en produccion puede diferir de las cifras reportadas. El autor recomienda validar con datos propios antes de confiar en el modelo.
- Cambio incompatible en la version v3: `model.predict(...)` puede devolver tres etiquetas nuevas (`Salary`, `Internal Transfer`, `Loan Payment`) que antes no existian. Cualquier codigo que mapee predicciones mediante un diccionario o switch fijo sobre las 18 categorias antiguas debe actualizarse.
- Ambiguedad residual entre creditos por intereses, dividendos o cashback y la categoria `Investments & Savings Transfer`, que genera la mayoria de los errores; conviene usar `predict_proba` y derivar a revision humana las predicciones de baja confianza.
- Cobertura limitada al idioma ingles: no se declara soporte de hindi ni de otras lenguas indias, lo que puede limitar su uso con narraciones en escritura devanagari o transliteradas.
- Ventana de contexto corta heredada de all-MiniLM-L6-v2 (tipicamente 256 tokens), suficiente para narraciones de transaccion pero no para documentos completos.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificacion erronea con alta confianza en dominios alejados de la distribucion de entrenamiento (por ejemplo, narraciones de bancos no contemplados o formatos muy distintos).
- Sesgos potenciales derivados de la seleccion de marcas y empleadores en los datos sinteticos: el modelo puede reconocer mejor comercios y empresas populares incluidas en el generador y peor otras menos representadas.
- Licencia MIT: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- No es un modelo generativo: no debe esperarse razonamiento, resumen ni generacion de texto; su unica salida es una etiqueta de categoria con probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sumeetgpt/indian-transaction-categorizer
- Dataset de entrenamiento sintetico: https://huggingface.co/datasets/Sumeetgpt/indian-transaction-categorization-synthetic
- Repositorio SetFit: https://github.com/huggingface/setfit
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Script generador (`synthetic_indian_generator.py`) en el repositorio Budgeter: no disponible como enlace directo en la informacion proporcionada
