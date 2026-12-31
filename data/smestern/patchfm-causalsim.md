# Smestern/patchfm-causalsim

## Resumen

patchfm CausalSim es un simulador causal de neuronas individuales entrenado con registros de patch-clamp. Desarrollado por Smestern, el modelo recibe como entrada un estimulo de corriente (en pA) junto con unos pocos barridos grabados de la misma celda como "soporte", y predice la evolucion del potencial de membrana (en mV) en ventanas de 1,28 ms. Su objetivo es sustituir a los modelos de neuronas basados en ecuaciones diferenciales ordinarias, como Hodgkin-Huxley o AdEx, leyendo la identidad de la celda directamente de sus grabaciones en lugar de ajustar parametros manualmente.

La arquitectura combina un transformer causal de 8 capas con anchura 384 y posiciones rotatorias, que ademas realiza atencion cruzada sobre los barridos de soporte de la celda, con una cabeza de flow matching que muestrea cada parche de 32 muestras a partir de ruido. El modelo tiene 25 millones de parametros, ventana de contexto de 1024 tokens (aproximadamente 1,3 segundos a 25 kHz) y se entrena y distribuye en fp32 safetensors. Es relevante porque demuestra que un modelo generativo de tamano reducido, entrenado en una unica GPU domestica, puede reproducir la dinamica de disparo de neuronas reales con una correlacion de r = 0,96 en el conteo de spikes sobre celdas no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (8 capas, anchura 384, posiciones rotatorias) con atencion cruzada sobre barridos de soporte y cabeza de flow matching |
| Parametros totales | 25 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (aproximadamente 1,3 s a 25 kHz), en ventana deslizante |
| Tipos de cuantizacion | no disponible (checkpoints en fp32) |
| Idiomas soportados | no disponible (modelo de senal, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

Cada token del modelo recibe el estimulo del parche t y el voltaje del parche t-1. Un transformer causal de 8 capas y anchura 384, con posiciones rotatorias, mezcla los tokens; cada capa tambien realiza atencion cruzada sobre los demas barridos de la celda (el "soporte"), que es como el modelo identifica que neurona esta simulando. Una cabeza de flow matching muestrea cada parche de 32 muestras a partir de ruido, de modo que el modelo genera spikes en lugar de promediarlos en trazas suavizadas. Durante la simulacion, cada parche generado se realimenta como voltaje del token siguiente.

El entrenamiento se realizo sobre datos abiertos del archivo DANDI: 8 dandisets, 8.055 celdas y aproximadamente 450.000 barridos de current clamp (365 horas de grabacion en total). Las celdas se dividieron por sujeto, de forma que las celdas de validacion y test provienen de animales no vistos durante el entrenamiento. El modelo se entreno en una unica GPU domestica. El repositorio contiene dos checkpoints: `cs_v3g` (predeterminado), que es `cs_v3e` entrenado 80.000 pasos adicionales a un quinto de la tasa de aprendizaje, y `cs_v3e`, entrenado 80.000 pasos sobre los ocho dandisets. Ambos comparten configuracion y son fp32 safetensors.

## Capacidades

- Simulacion causal de potencial de membrana de neuronas individuales ante estimulos de corriente en pA, con resolucion de 25 kHz y parches de 1,28 ms.
- Generacion realista de spikes mediante flow matching, en lugar de medias deterministas.
- Condicionamiento por identidad celular a partir de aproximadamente 8 barridos de soporte de la misma celda (8192 muestras cada uno).
- Simulacion en red: las celdas se agrupan en lote en GPU, con un coste de tiempo de ejecucion que apenas crece con el numero de celdas.
- Respuesta a cambios de corriente a mitad de estimulo (escalones hacia arriba y hacia abajo), con aceleracion o ralentizacion del disparo en 17 de 18 celdas respectivamente.
- Soporte de ventana deslizante de 1024 tokens durante simulaciones largas.
- No dispone de tool calling, capacidades de lenguaje, vision ni audio.

## Casos de uso

- Sustitucion de modelos Hodgkin-Huxley o AdEx en simulaciones de una sola neurona: se introduce un estimulo de corriente y los barridos de la celda en lugar de ajustar parametros de membrana manualmente, lo que acelera la calibracion de modelos biologica y computacionalmente.
- Simulacion de redes neuronales a gran escala en GPU: al agruparse en lote, una red de estas celdas tarda entorno a 21 s de tiempo real por cada 1 s simulado, con un coste casi independiente del numero de celdas.
- Generacion de datos sinteticos de patch-clamp para aumento de datasets de electrofisiologia, util cuando faltan registros de un tipo celular concreto pero se dispone de algunos barridos de referencia.
- Validacion de protocolos experimentales antes de grabar: simular escalones, rampas o trenes de pulsos para estimar el rango de corrientes y patrones de disparo esperados en una celda antes de disenar la sesion de patch-clamp.
- Investigacion comparativa de fenotipos electrofisiologicos: simular el mismo estimulo sobre el soporte de distintas celulas para comparar respuestas de disparo entre tipos celulares sin volver a experimentar.
- Docencia y divulgacion interactiva: la demo web permite dibujar un estimulo y observar la respuesta simulada de una celda, lo que sirve para ilustrar propiedades como umbral, adaptacion y bloqueo despolarizante.
- Exploracion preliminar de modelos de membrana en pipelines de investigacion: cargar los safetensors directamente y ejecutar simulaciones por lotes en entornos de analisis con PyTorch.

## Benchmarks y rendimiento

Los siguientes resultados corresponden a `cs_v3e`, simulando desde el reposo con ruido de historial de 0,1:

| Metrica | Valor |
|---|---|
| Correlacion del conteo de spikes con grabaciones (18 celdas de validacion fuera del conjunto de comparacion) | r = 0,96 (tres semillas) |
| Correlacion del conteo de spikes en 18 celdas adicionales no usadas para comparar modelos | r = 0,87 (probablemente mas optimista) |
| Error medio en conteo de spikes por barrido | aproximadamente 4 spikes |
| Desviacion estandar de la altura de spikes simulada | 3,6 a 4,0 mV (frente a 2,3 mV grabados) |
| Respuesta a escalones hacia arriba (aceleracion del disparo) | 17 de 18 celdas |
| Respuesta a escalones hacia abajo (ralentizacion del disparo) | 17 de 18 celdas |
| Correlacion de la caida de voltaje en escalones hiperpolarizantes en celulas humanas | r = 0,98 |

## Requisitos de hardware

- Con 25 millones de parametros en fp32 (aproximadamente 100 MB de pesos), la inferencia cabe en cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU con latencia mayor.
- GPU recomendadas: cualquier GPU moderna NVIDIA (RTX 4090, A100, H100) para simulaciones por lotes; tambien funciona en GPUs domesticas de gamas medias y bajas.
- Cabe en GPUs de consumo: si, practicamente en cualquier tarjeta con soporte CUDA reciente y al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo a traves del paquete `patchfm` (instalado desde GitHub) o carga directa de `model.safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 21 s de tiempo real por cada 1 s simulado en red, con coste casi constante respecto al numero de celdas gracias al batching en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| patchfm CausalSim (Smestern) | 25 M | 1024 tokens (aproximadamente 1,3 s a 25 kHz) | Transformer causal + flow matching sobre patch-clamp | MIT | Hugging Face y GitHub |
| Modelo Hodgkin-Huxley | Parametros biofisicos ajustados por celda | Simulacion continua | EDO biofisica determinista | Variable | Implementaciones abiertas multiples |
| Modelo AdEx | Parametros ajustados por celda | Simulacion continua | EDO adaptativa con trasfondo | Variable | Implementaciones abiertas multiples |
| Modelo LIF | Parametros ajustados por celda | Simulacion continua | Integrador de fuga discreto | Variable | Implementaciones abiertas multiples |

Los modelos basados en EDO (Hodgkin-Huxley, AdEx, LIF) requieren ajuste de parametros por celda y no aprenden la identidad celular de las grabaciones; patchfm lo sustituye por condicionamiento en contexto, a cambio de una velocidad de simulacion muy inferior.

## Limitaciones y advertencias

- Solo current clamp a 25 kHz; nunca ha visto voltage clamp.
- Requiere que el soporte sean barridos de la misma celda, alrededor de 8, de 8192 muestras cada uno.
- Es lento comparado con LIF o AdEx: aproximadamente 21 s de tiempo real por 1 s simulado.
- Se muestra reticente cerca del umbral, tiene problemas con rampas y en redes tiende a permanecer en silencio bajo estimulo de Poisson moderado; a la inversa, sobre-dispara con estimulos de ruido.
- Reproduce mal la caida (sag): en celulas humanas acierta la caida de voltaje (r = 0,98), pero a las celulas con sag alto les da aproximadamente la mitad de la respuesta natural (sag ratio mediano de 0,16 frente a 0,37 grabado).
- Algunas celdas que en la grabacion entran en bloqueo despolarizante siguen disparando en la simulacion.
- No esta probado con estimulos extremos (por ejemplo, escalones de 3 nA) ni verificada la coincidencia de la distribucion de tiempos de spike con la celda.
- Advertencia de la model card: `cs_v3g` sub-dispara con una ventana de 512 tokens; se debe mantener el contexto de 1024 tokens con el que fue entrenado.
- La correlacion de r = 0,96 puede ser optimista, pues las celdas se reutilizaron en la comparativa; en un conjunto independiente baja a r = 0,87.
- Licencia MIT, sin restricciones documentadas para uso comercial; el modelo no es un dispositivo clinico ni sustituye una validacion experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smestern/patchfm-causalsim
- Codigo fuente: https://github.com/smestern/patchfm
- Demo interactiva: https://patchfm.smestern.com/
- Archivo DANDI: https://dandiarchive.org/
- Dandiset 000008: https://dandiarchive.org/dandiset/000008
- Dandiset 000020: https://dandiarchive.org/dandiset/000020
- Dandiset 000636: https://dandiarchive.org/dandiset/000636
- Dandiset 001065: https://dandiarchive.org/dandiset/001065
- Dandiset 001281: https://dandiarchive.org/dandiset/001281
- Dandiset 001746: https://dandiarchive.org/dandiset/001746
- Configuracion de dandisets: https://github.com/smestern/patchfm/blob/model/configs/dandisets.yaml
- Blog post: no disponible en la informacion proporcionada
