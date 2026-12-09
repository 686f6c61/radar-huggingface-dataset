# pavleb/eis-drt-transformer

## Resumen

eis-drt-transformer es un modelo de aprendizaje profundo desarrollado por Pavle Boškoski y colaboradores (Institut Jožef Stefan, Liubliana) para resolver un problema inverso clasico en electroquimica: la deconvolucion de espectros de impedancia (EIS) en su distribucion de tiempos de relajacion (DRT). Tradicionalmente, obtener la DRT requiere ajustar un parametro de regularizacion por espectro, lo que introduce subjetividad y fragilidad en el proceso. Este modelo elimina ese paso: estima la DRT directamente a partir de espectros de cualquier longitud y sobre cualquier rejilla de frecuencias, sin ajuste por espectro y sin fine-tuning sobre datos medidos.

El modelo forma parte del trabajo *Large DRT Model: Brute-Force Deconvolution of Impedance Spectra* (arXiv:2612.07162) y se publica como el checkpoint de referencia del articulo. Su arquitectura es un transformer encoder compacto de aproximadamente 2,0 M de parametros que opera sobre los puntos de frecuencia medidos, con una codificacion aprendida de log f en lugar de posiciones de token, seguida de un readout por consulta τ que produce las 343 componentes de la DRT sobre una rejilla fija de 1e-8 a 1e4 s.

La relevancia actual del modelo radica en su enfoque de entrenamiento puramente sintetico (unos 17 millones de espectros generados a partir de elementos electroquimicos analiticos) y en su capacidad de generalizacion zero-shot a espectros reales de pilas de combustible SOFC/SOEC, electrolizadores y baterias, con errores de reconstruccion por debajo del 0,6 % en los conjuntos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con codificacion aprendida de log f y readout por consulta τ |
| Parametros totales | 1.965.531 (aprox. 2,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre un numero variable de puntos de frecuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors), con config.json asociado |

## Arquitectura y entrenamiento

El modelo es un transformer encoder que procesa los puntos medidos de un espectro de impedancia. En lugar de posiciones de token, utiliza una codificacion aprendida de log f, lo que permite manejar espectros de longitud arbitraria y sobre cualquier rejilla de frecuencias. Sobre la salida del encoder se aplica un readout por consulta τ: cada una de las 343 celdas de tiempo de relajacion (de 1e-8 a 1e4 s) consulta al encoder para producir su componente de la DRT. El espectro se normaliza como (Z − Rs)/Rpol, con Rs y Rpol estimados a partir del propio espectro, y la salida se devuelve en unidades fisicas. Posteriormente se reajustan por minimos cuadrados el area de la DRT, la inductancia y un termino capacitivo en serie para la forma predicha.

El entrenamiento se realizo exclusivamente con datos sinteticos: aproximadamente 17 millones de espectros generados con objetivos DRT analiticos. Los elementos generadores incluyen ZARC, Havriliak-Negami, Gerischer, Warburg finito transmisivo y reflectivo, y un condensador en serie. Se incorporaron ruido proporcional y absoluto, valores atipicos y deriva de baja frecuencia. No se utilizaron espectros medidos durante el entrenamiento, lo que convierte al modelo en un caso de generalizacion zero-shot sobre datos reales. El checkpoint publicado corresponde al paso 481.000 de entrenamiento (zero_shot_v4_noheads_seed2_e4.pt).

## Capacidades

- Estimacion de la DRT a partir de espectros de impedancia electroquimica de longitud arbitraria y sobre cualquier rejilla de frecuencias.
- Funcionamiento zero-shot sobre espectros medidos, sin fine-tuning ni ajuste de parametro de regularizacion por espectro.
- Reconstruccion del espectro de impedancia a partir de la DRT estimada (Z_rec).
- Manejo de ruido proporcional y absoluto, valores atipicos y deriva de baja frecuencia, gracias a la composicion del entrenamiento.
- Modelado de procesos electroquimicos representados por ZARC, Havriliak-Negami, Gerischer y Warburg finito.
- Reajuste posterior por minimos cuadrados del area de la DRT, inductancia y termino capacitivo en serie.
- No soporta tool calling, agentes, capacidades multilingues ni modos de razonamiento: es un modelo numerico especializado, no un modelo de lenguaje.

## Casos de uso

- Monitorizacion de pilas SOFC: el modelo estima la DRT de espectros de stack en operacion (602 espectros evaluados con R-RMSE del 0,156 %) para seguir la evolucion de procesos electroquimicos sin ajuste manual de regularizacion.
- Diagnostico de electrolizadores SOEC: permite analizar espectros bajo distintas condiciones de operacion (70 espectros, R-RMSE del 0,556 %) y en estudios de degradacion multirregimen (1.248 espectros, R-RMSE del 0,434 %), donde la DRT separa contribuciones de procesos lentos y rapidos.
- Caracterizacion de pilas de combustible PEM: en estudios de humedad (28 espectros, R-RMSE del 0,486 %) el modelo obtiene la DRT de forma directa, util para correlacionar el contenido de agua con procesos de transporte.
- Analisis de baterias de litio: sobre un paquete de celdas 18650 (100 espectros, R-RMSE del 0,200 %) el modelo permite extraer la DRT para evaluar envejecimiento y estado de salud sin reentrenamiento.
- Integracion en pipelines de adquisicion EIS: al no requerir ajuste por espectro ni fine-tuning, puede desplegarse como etapa fija de procesamiento en sistemas de medida automatizados o en laboratorio.
- Investigacion en electroquimica: sirve como referencia o baseline frente a metodos clasicos de Tikhonov no negativo, ya que en espectros sinteticos el error de DRT del modelo es menor en todos los casos de uno a nueve elementos evaluados.
- Analisis de espectros con rejillas de frecuencia no estandar: la codificacion de log f permite procesar espectros de cualquier longitud y rejilla, util cuando los equipos de medida producen barridos heterogeneos.

## Benchmarks y rendimiento

Resultados zero-shot sobre espectros medidos (error de reconstruccion normalizado por rango, R-RMSE):

| Conjunto de datos | Espectros | R-RMSE |
|---|---|---|
| Monitorizacion de stack SOFC | 602 | 0,156 % |
| Condiciones de operacion SOEC | 70 | 0,556 % |
| Degradacion multirregimen SOEC | 1.248 | 0,434 % |
| Estudio de humedad en pila PEM | 28 | 0,486 % |
| Paquete de baterias (celdas 18650) | 100 | 0,200 % |

En espectros sinteticos, el error de DRT del modelo es inferior al de una DRT de Tikhonov no negativa con su mejor regularizacion fija, para todos los numeros de elementos entre uno y nueve. No se han publicado en la informacion disponible resultados de benchmarks estandar de modelos de lenguaje (MMLU, HumanEval, GSM8K), que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en precision completa (1,97 M de parametros, aproximadamente 8 MB en fp32); el consumo real dependera del tamano del lote y de la longitud del espectro.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el modelo cabe en GPUs de consumo muy basicas y en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (por ejemplo, GTX 1650, RTX 3050 o superiores) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el paquete oficial eis_drt (instalable desde el repositorio GitLab del autor) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto / rejilla | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eis-drt-transformer | 1,97 M | Transformer encoder con readout τ, entrenamiento sintetico | Cualquier longitud y rejilla de frecuencias | Apache 2.0 | Hugging Face y GitLab del autor |
| DRT de Tikhonov no negativa (metodo clasico) | No aplica | Regularizacion con parametro fijo por espectro | Depende de la implementacion | No aplica | Implementaciones multiples |
| Otros modelos de DRT basados en redes neuronales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con alternativas neuronales no esta disponible en la informacion proporcionada; el unico contraste documentado es frente a la DRT de Tikhonov no negativa, sobre la que el modelo mejora en error de DRT en espectros sinteticos.

## Limitaciones y advertencias

- Procesos cercanos: dos elementos ZARC iguales con α ≥ 0,9 solo se resuelven a partir de una separacion de aproximadamente 0,4 a 0,5 decadas; un proceso pequeno junto a uno dominante necesita una separacion mayor.
- El numero de elementos no es una salida del modelo: la DRT se estima como una distribucion continua sobre 343 bins, sin conteo explicito de procesos.
- En datos medidos no existe DRT de referencia: el error de reconstruccion demuestra consistencia con el espectro, no correccion de la DRT estimada.
- El vector latente sigue la forma del espectro normalizado, no Rs ni Rpol, lo que limita su interpretacion directa.
- Entrenamiento exclusivamente sintetico: aunque los resultados zero-shot son buenos en los conjuntos evaluados, puede haber regimenes fisicos no representados en el generador.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribucion y aviso de licencia; no se documentan restricciones adicionales.
- No es un modelo de lenguaje: no dispone de capacidades de texto, codigo, vision ni tool calling, y no debe evaluarse con benchmarks de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavleb/eis-drt-transformer
- Repositorio de codigo, generador y entrenamiento: https://repo.ijs.si/pboskoski/eis-drt-transformer
- Paper: https://arxiv.org/abs/2612.07162
- DOI: https://doi.org/10.48550/arXiv.2612.07162
