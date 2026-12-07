# rubandev/voltlife-fl-model

## Resumen

VoltLife-FL es un modelo de series temporales de tipo Tiny Time-Series Transformer orientado a la prediccion de vida util remanente (RUL, *Remaining Useful Life*) de semiconductores de potencia, concretamente IGBT y MOSFET de SiC. Lo desarrolla el usuario rubandev como resultado de un proyecto de investigacion homonimo y se publica bajo licencia MIT. Resuelve un problema clasico de mantenimiento predictivo en electronica de potencia: estimar cuanto tiempo de operacion le queda a un dispositivo antes de fallar, a partir de senales de telemetria (tension colector-emisor, corriente, temperatura de carcasa y de union).

La propuesta tecnica combina tres ideas: un transformer enano (d_model=64, 4 cabecas, 2 capas) pensado para despliegue en el borde, entrenamiento federado con FedAvg sobre tres clientes simulados no-IID, y una funcion de perdida informada por fisica que incorpora la ley de Arrhenius de envejecimiento termico junto con restricciones de monotonicidad. El punto relevante es que, segun la model card, la perdida fisica elimina la degradacion por *client drift* que sufren los transformers estandar en entornos federados no-IID, manteniendo el 100 % del rendimiento centralizado.

El modelo se entrena y evalua sobre el NASA IGBT Accelerated Aging Dataset y su interes practico esta en flotas de OEM que no pueden compartir telemetria cruda entre fabricantes. La calidad predictiva absoluta es modesta (R²=0,549), pero el valor diferencial esta en la robustez federada y en el caracter fisicamente fundamentado de la perdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tiny Time-Series Transformer (d_model=64, nhead=4, num_layers=2) |
| Parametros totales | no disponible (arquitectura enana; tamano del repo 0,0 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 pasos temporales (secuencia de entrada segun el ejemplo de inferencia) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en coma flotante) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pth`), con `config.py` y `models.py` para reconstruir la arquitectura |

## Arquitectura y entrenamiento

El modelo es un transformer de series temporales de tamano reducido con cuatro caracteristicas de entrada por paso: V_ce(on), I_c, T_c y T_j. La cabeza de salida produce un valor escalar de RUL normalizado. La eleccion de un transformer enano frente a alternativas como LSTM o GRU responde a la necesidad de despliegue en microcontroladores de borde (la model card menciona Infineon AURIX y PSoC Edge como objetivos).

El entrenamiento sigue un esquema federado con FedAvg sobre tres clientes simulados, separados por regimenes termicos de operacion, lo que introduce heterogeneidad no-IID. La perdida combina MSE con dos terminos adicionales: una restriccion de monotonicidad sobre la curva de degradacion y un proxy de dano acumulado basado en la ley de Arrhenius. Segun el autor, esta componente fisica actua como regularizador universal y compensa la deriva de clientes, mientras que un transformer estandar sin ella pierde aproximadamente un 53 % de rendimiento en el mismo escenario. No se especifica el numero de tokens ni el volumen exacto del dataset de entrenamiento mas alla de la referencia al NASA IGBT Accelerated Aging Dataset.

## Capacidades

- Prediccion de vida util remanente (RUL) normalizada para IGBT y MOSFET de SiC a partir de series de 30 pasos con 4 caracteristicas.
- Modelado de envejecimiento termico gobernado por la ley de Arrhenius, incorporada en la funcion de perdida.
- Entrenamiento federado con agregacion FedAvg, disenado para escenarios multi-cliente con datos no-IID.
- Robustez frente a *client drift*: mantiene el rendimiento centralizado en el split federado evaluado.
- Inferencia ligera apta para despliegue en el borde (arquitectura enana, sin dependencias de gran calado).
- No soporta tool calling, agentes, vision ni capacidades multilingues: es un regresor numerico de series temporales, no un modelo de lenguaje.

## Casos de uso

- Mantenimiento predictivo en inversores fotovoltaicos: el modelo estima la RUL de los IGBT del puente de potencia a partir de telemetria de tension, corriente y temperaturas, permitiendo programar sustituciones antes de fallos catastroficos.
- Gestion de flotas de vehiculos electricos: cada OEM entrena localmente sobre su propia telemetria y comparte solo actualizaciones de pesos, preservando la confidencialidad de los datos de campo, mientras el modelo agregado se beneficia de la experiencia de toda la flota.
- Monitorizacion en traccion ferroviaria: los modulos de potencia de los convertidores de traccion operan en regimenes termicos muy distintos; el modelo federado por regimenes encaja con esa heterogeneidad.
- Despliegue en el borde en sistemas embebidos de potencia: la arquitectura enana permite ejecutar la inferencia en microcontroladores de seguridad funcional (AURIX, PSoC Edge) sin depender de la nube.
- Investigacion en aprendizaje federado con restricciones fisicas: sirve como referencia reproducible para estudiar como una perdida informada por fisica mitiga el client drift en transformers pequenos.
- Estimacion de vida en laboratorio de cualificacion: para ensayos acelerados de envejecimiento termico, el modelo puede usarse como estimador de referencia y compararse con metodos clasicos de extrapolacion.
- Sistemas de alerta temprana en centros de datos o estaciones de recarga: integrado en un pipeline de monitorizacion, dispara avisos cuando la RUL estimada cae por debajo de un umbral operativo.

## Benchmarks y rendimiento

Evaluacion sobre el NASA IGBT Accelerated Aging Dataset con split federado no-IID por regimenes:

| Metrica | Valor |
|---|---|
| R² | 0,549 |
| RMSE | 0,193 |
| MAE | 0,141 |
| SMAPE | 39,37 % |
| Accuracy @ 10 % | 31,7 % |

El autor senala que el modelo conserva el 100 % de su rendimiento centralizado en el escenario federado, mientras que un transformer estandar pierde aproximadamente un 53 % en las mismas condiciones. No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros modelos de RUL (LSTM, GRU, CNN u otros transformers) mas alla de esa referencia cualitativa.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con d_model=64 y 2 capas, el modelo cabe holgadamente en cualquier GPU consumer. No se publica una cifra exacta, pero el tamano del repo (0,0 GB) sugiere decenas de miles de parametros como maximo.
- GPU recomendadas: cualquier GPU moderna funciona; para entrenamiento federado simulado con tres clientes, una RTX 3090 o RTX 4090 es mas que suficiente. Para produccion en el borde, el objetivo declarado son microcontroladores (AURIX, PSoC Edge) sin GPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con CUDA, e incluso en CPU para inferencia individual.
- Opciones de despliegue: PyTorch nativo (`torch.load` + `get_model('transformer')`), exportacion a TorchScript u ONNX no documentada pero factible; no hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la arquitectura, la inferencia sobre una secuencia de 30 pasos deberia ser sub-milisegundo en GPU y del orden de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² (NASA IGBT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VoltLife-FL | Tiny Transformer federado + fisica | no disponible (enano) | 30 pasos | 0,549 | MIT | Hugging Face |
| Transformer estandar (mismo split) | Transformer sin perdida fisica | no disponible | 30 pasos | no disponible (cae ~53 % en federado) | no aplica | Referencia interna del paper |
| Modelos clasicos de RUL (LSTM/GRU) | RNN | no disponible | variable | no disponible | no aplica | Multiples implementaciones |

No se dispone de una comparativa cuantitativa publica frente a alternativas concretas con nombres y versiones en la informacion proporcionada. La unica comparacion explicita es cualitativa, frente a un transformer estandar sin perdida fisica en el mismo escenario federado.

## Limitaciones y advertencias

- Especificidad del modo de fallo: entrenado sobre sobreesfuerzo termico y latch-up; puede no generalizar a sobreesfuerzo electrico (EOS) ni a ruptura dielectrica dependiente del tiempo (TDDB) sin reentrenamiento.
- Ausencia de caracteristicas transitorias: solo usa regimen permanente (V_ce(on), I_c, T_c); el propio paper de NASA sugiere que el pico transitorio de tension en el apagado mejoraria sustancialmente la precision prognosticica.
- Escala de datos: entrenado con datos de laboratorio acelerados; el despliegue real en flota probablemente requiere adaptacion de dominio o ajuste fino.
- Calidad predictiva modesta: R²=0,549 y SMAPE del 39,37 % implican un error relativo alto para decisiones de mantenimiento criticas; conviene usar el modelo como una senal mas dentro de un sistema de decision, no como unico criterio.
- Accuracy @ 10 % de solo el 31,7 %: la probabilidad de acertar la RUL dentro de un margen del 10 % es baja, lo que limita su uso para planificacion fina de sustituciones.
- Sesgos: no documentados; al ser un modelo numerico sobre un dataset fisico concreto, el sesgo relevante es el de dominio (regimenes termicos del dataset NASA frente a condiciones reales).
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- Sin soporte multilingue ni de texto: no debe presentarse como un modelo de lenguaje ni usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubandev/voltlife-fl-model
- Dataset de referencia (NASA IGBT Accelerated Aging Dataset, Sonnenfeld, Goebel, Celaya, 2008): no se proporciona enlace directo en la model card; disponible a traves del repositorio de datos prognosticos de NASA PCoE.
- Repositorio de codigo del proyecto VoltLife-FL: no disponible en la informacion proporcionada.
- Paper o blog del proyecto: no disponible en la informacion proporcionada.
