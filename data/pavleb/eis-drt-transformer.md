# pavleb/eis-drt-transformer

## Resumen

El modelo `eis-drt-transformer` es un transformer encoder de dominio especifico desarrollado por Pavle Boskoski y colaboradores (Jozef Stefan Institute) para estimar la distribucion de tiempos de relajacion (DRT, distribution of relaxation times) a partir de espectros de impedancia electroquimica (EIS). A diferencia de los metodos clasicos de deconvolucion, que requieren ajustar un parametro de regularizacion por espectro, este modelo realiza la deconvolucion en un solo paso hacia adelante, sin ajuste por espectro y sin fine-tuning sobre datos medidos.

Se trata de un modelo muy compacto, con 1.965.531 parametros (aproximadamente 2,0 M), lo que lo situa en la categoria de modelos ligeros de proposito especifico. La arquitectura es un transformer encoder que procesa los puntos de frecuencia medidos con una codificacion aprendida de log f en lugar de posiciones de token, seguido de un mecanismo de lectura tipo consulta tau: cada una de las 343 cajas de tiempo de relajacion (de 1e-8 a 1e4 s) consulta al encoder para producir la DRT correspondiente.

El modelo es relevante porque aborda un cuello de botella clasico en la caracterizacion de celdas de combustible, electrolizadores y baterias: la DRT es una herramienta interpretativa potente, pero su calculo mediante inversion regularizada es sensible a la eleccion del parametro de regularizacion y costoso de validar. Este modelo, entrenado exclusivamente con unos 17 millones de espectros sinteticos con DRT analitica conocida, ofrece una alternativa determinista y rapida que se aplica directamente a espectros medidos de cualquier longitud y rejilla de frecuencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con codificacion aprendida de log f y lectura tipo consulta tau (343 bins) |
| Parametros totales | 1.965.531 (aproximadamente 2,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa espectros de cualquier longitud y rejilla de frecuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio numerico, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y config.json |

## Arquitectura y entrenamiento

El modelo es un transformer encoder que opera sobre los puntos de frecuencia de un espectro de impedancia. En lugar de posiciones de token, utiliza una codificacion aprendida de log f, lo que permite procesar espectros con rejillas de frecuencia arbitrarias y longitudes variables. Sobre la representacion del encoder se aplica un mecanismo de lectura tipo consulta tau: cada una de las 343 cajas de tiempo de relajacion (rango de 1e-8 a 1e4 s) actua como consulta sobre la salida del encoder para producir el valor de la DRT en esa caja. El preprocesado normaliza el espectro como (Z - Rs)/Rpol, con Rs y Rpol estimados a partir del propio espectro, y la salida se devuelve en unidades fisicas. Posteriormente se reajustan por minimos cuadrados el area de la DRT, la inductancia y un termino capacitivo en serie para la forma predicha.

El entrenamiento se realizo exclusivamente con datos sinteticos: aproximadamente 17 millones de espectros con DRT analitica conocida, generados a partir de elementos ZARC, Havriliak-Negami, Gerischer, Warburg finito transmisivo y reflectivo, y un condensador en serie. Se incorporaron ruido proporcional y absoluto, valores atipicos y deriva a baja frecuencia. No se utilizaron espectros medidos en el entrenamiento, lo que convierte la evaluacion sobre datos reales en una prueba zero-shot. El checkpoint de origen indicado en la configuracion es `zero_shot_v4_noheads_seed2_e4.pt`, en el paso 481.000.

## Capacidades

- Estimacion de la DRT a partir de espectros de impedancia electroquimica de cualquier longitud y rejilla de frecuencia.
- Deconvolucion sin ajuste de parametro de regularizacion por espectro.
- Aplicacion directa a espectros medidos sin fine-tuning (zero-shot).
- Reconstruccion de la impedancia a partir de la DRT estimada.
- Reajuste por minimos cuadrados de area, inductancia y termino capacitivo en serie.
- Procesamiento de espectros con ruido proporcional y absoluto, valores atipicos y deriva a baja frecuencia.
- No soporta tool calling, function calling, agentes ni capacidades linguisticas o multimodales: es un modelo numerico de dominio especifico.

## Casos de uso

- Monitorizacion de pilas SOFC: el modelo estima la DRT de espectros medidos en pilas de oxido solido en operacion, permitiendo seguir la evolucion de procesos electroquimicos sin recalibrar la regularizacion en cada medida. La validacion reportada sobre 602 espectros de monitorizacion de pila SOFC alcanza un error de reconstruccion R-RMSE del 0,156 %.
- Caracterizacion de electrolizadores SOEC: en condiciones de operacion y en estudios de degradacion multirregimen (70 y 1.248 espectros respectivamente), el modelo permite obtener la DRT de forma consistente para analizar la contribucion de cada proceso a la degradacion.
- Analisis de humedad en pilas PEM: sobre 28 espectros de un estudio de humedad en pila PEM, el modelo proporciona la DRT sin ajuste previo, util para correlacionar el contenido de agua con los procesos de transporte.
- Diagnostico de paquetes de baterias 18650: con 100 espectros de un paquete de celdas 18650, el modelo estima la DRT para evaluar el estado de las celdas y la contribucion de procesos internos.
- Integracion en pipelines de adquisicion EIS: al ser un modelo de 2,0 M de parametros con pesos safetensors, puede ejecutarse en el mismo equipo que adquiere los espectros, habilitando analisis en tiempo casi real sin infraestructura GPU dedicada.
- Comparacion con metodos clasicos de Tikhonov: el modelo sirve como referencia determinista en estudios metodologicos, ya que en espectros sinteticos su error de DRT es inferior al de una DRT de Tikhonov no negativa con su mejor regularizacion fija para cualquier numero de elementos entre uno y nueve.
- Analisis de espectros con deriva a baja frecuencia: el entrenamiento incluye deriva de baja frecuencia y valores atipicos, lo que permite aplicar el modelo a medidas de campo con artefactos sin depuracion manual exhaustiva.

## Benchmarks y rendimiento

Resultados zero-shot reportados en la model card sobre espectros medidos (error de reconstruccion normalizado por rango, R-RMSE):

| Dataset | Espectros | R-RMSE |
|---|---|---|
| Monitorizacion de pila SOFC | 602 | 0,156 % |
| Condiciones de operacion SOEC | 70 | 0,556 % |
| Degradacion multirregimen SOEC | 1.248 | 0,434 % |
| Estudio de humedad en pila PEM | 28 | 0,486 % |
| Paquete de baterias (celdas 18650) | 100 | 0,200 % |

En espectros sinteticos, el error de DRT del modelo es inferior al de una DRT de Tikhonov no negativa con su mejor regularizacion fija, para cualquier numero de elementos entre uno y nueve. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1.965.531 parametros en precision completa (FP32) los pesos ocupan aproximadamente 7,9 MB, y en FP16 unos 3,9 MB. La memoria adicional depende del tamano del espectro de entrada y del lote.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar el modelo.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: el paquete oficial `eis_drt` (instalable desde `repo.ijs.si/pboskoski/eis-drt-transformer`) con soporte de PyTorch y funcion `from_pretrained` para cargar desde Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| eis-drt-transformer | 1,97 M | Espectros de longitud arbitraria | R-RMSE 0,156-0,556 % en datos medidos | Apache 2.0 | Hugging Face |
| DRT de Tikhonov no negativa (metodo clasico) | no aplica | no aplica | Peor que el modelo en espectros sinteticos (segun la model card) | no aplica | Implementaciones abiertas |
| Otros modelos de DRT con redes neuronales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos transformer especificos para DRT en la informacion proporcionada.

## Limitaciones y advertencias

- Procesos cercanos: dos elementos ZARC iguales con alpha mayor o igual que 0,9 se resuelven a partir de una separacion de aproximadamente 0,4 a 0,5 decadas. Un proceso pequeno junto a uno dominante requiere una separacion mayor.
- Numero de elementos: el modelo no devuelve el numero de elementos como salida; solo la forma de la DRT.
- Ausencia de verdad de referencia en datos medidos: la DRT real de un espectro medido no se conoce. En datos medidos, el error de reconstruccion muestra consistencia con el espectro, no correccion de la DRT.
- Vector latente: sigue la forma del espectro normalizado, no Rs ni Rpol.
- Sesgos: no se documentan sesgos en el sentido estadistico habitual; el modelo esta entrenado solo con datos sinteticos, por lo que su comportamiento fuera de la distribucion de los generadores (elementos ZARC, Havriliak-Negami, Gerischer, Warburg finito y condensador en serie) no esta garantizado.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede producir una DRT plausible aunque incorrecta en espectros que no se ajusten a los modelos de elemento asumidos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveat para produccion: el modelo se distribuye como modelo de paper; la validacion reportada es limitada (5 conjuntos de datos, entre 28 y 1.248 espectros) y no se documentan pruebas de robustez fuera de esos conjuntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavleb/eis-drt-transformer
- Repositorio de codigo, generador y entrenamiento: https://repo.ijs.si/pboskoski/eis-drt-transformer
- Paper: *Large DRT Model: Brute-Force Deconvolution of Impedance Spectra* (Boskoski et al., arXiv, identificador pendiente)
