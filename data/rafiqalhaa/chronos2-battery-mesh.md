# rafiqalhaa/chronos2-battery-mesh

## Resumen

Chronos2 Battery Mesh es un ajuste fino del modelo de series temporales `amazon/chronos-2` (~119,5 millones de parametros), desarrollado por el usuario rafiqalhaa y publicado en Hugging Face bajo licencia Apache 2.0. Su proposito es la prediccion probabilistica del estado de carga (State-of-Charge, SoC) de la bateria de un telefono movil en escenarios de excursionismo con conectividad de malla (mesh), emitiendo cuantiles `p10`, `p50` y `p90` del SoC y una estimacion del tiempo hasta el agotamiento (Time-to-Empty, TTE) cuando el SoC cae por debajo del 5%.

El modelo parte de la familia Chronos, que trata el pronostico de series temporales como una tarea de generacion sobre tokens, y esta especializado en un dominio muy concreto: la gestion energetica de dispositivos en redes de malla con esquemas de ciclo de trabajo (duty-cycle) planificados. Incorpora covariables pasadas (`temp_c`, `rssi_dbm`) y covariables futuras conocidas (`power_tier`, `radio_duty`, `gps_active`), lo que permite condicionar la prediccion a la planificacion de modos de radio prevista.

La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino verticalizado sobre Chronos-2 con metricas de evaluacion publicadas; por otro, ilustra un patron de uso poco comun pero muy practico de los modelos de series temporales, como es la prevision de autonomia energetica condicionada a politicas operativas. El repositorio ocupa 0,5 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (familia Chronos-2, segun tags del repositorio) |
| Parametros totales | 119.477.664 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible; ventana de prediccion de 48 pasos a resolucion de 15 minutos (12 horas) |
| Tipos de cuantizacion | no disponible (benchmark publicado en `torch.float32`) |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `amazon/chronos-2`, etiquetada como T5 en los metadatos del repositorio. Chronos-2 es un modelo de pronostico de series temporales que tokeniza los valores numericos y los procesa con un transformer encoder-decoder, emitiendo distribuciones de prediccion (cuantiles) en lugar de un unico valor puntual. El ajuste fino conserva esa cabeza probabilistica y la especializa para el dominio de consumo energetico de baterias.

El entrenamiento se realizo mediante ajuste fino supervisado sobre `amazon/chronos-2` con un conjunto de sesiones de excursionismo (el conjunto de test no visto tiene n=400 sesiones). El modelo condiciona la prediccion sobre tres covariables futuras conocidas (`power_tier`, `radio_duty`, `gps_active`) y dos covariables pasadas (`temp_c`, `rssi_dbm`), con una resolucion de 15 minutos y un horizonte de 48 pasos (12 horas). No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en este tipo de modelos).

## Capacidades

- Pronostico probabilistico de SoC con cuantiles `p10`, `p50` y `p90` a horizonte de 12 horas y resolucion de 15 minutos.
- Estimacion de Time-to-Empty (TTE) con cuantiles `p10`, `p50` y `p90` en minutos, definido como el instante en que el SoC cae por debajo del 5%.
- Condicionamiento sobre covariables futuras conocidas: `power_tier`, `radio_duty`, `gps_active`.
- Condicionamiento sobre covariables pasadas: `temp_c`, `rssi_dbm`.
- Soporte de esquemas de ciclo de trabajo de malla predefinidos: `Cadangan`, `Camp`, `Siaga`, `Trek`, `Gateway`, `Burst`.
- Inferencia en CPU con latencias publicadas (batch 1: 126,2 ms; batch 16: 713,4 ms).
- No dispone de capacidades de generacion de texto, codigo, vision, audio ni tool calling; es un modelo puramente de series temporales.

## Casos de uso

- Planificacion de autonomia en rutas de excursionismo: dado el historial de SoC, temperatura y RSSI, el modelo estima la distribucion del SoC a 12 horas vista para decidir si es seguro activar GPS o modo gateway en el siguiente tramo.
- Gestion de redes de malla con nodos alimentados por bateria: el modelo permite simular el impacto de distintos `radio_duty` y `power_tier` sobre la autonomia de cada nodo antes de desplegar una politica de enrutamiento.
- Alertas tempranas de bateria critica: la estimacion de TTE con cuantiles permite disparar avisos cuando el `p10` del TTE cae por debajo de un umbral operativo, reduciendo falsos positivos frente a una prediccion puntual.
- Optimizacion de ciclos de trabajo en dispositivos de campo: comparar modos `Siaga`, `Camp` o `Burst` en terminos de consumo esperado para elegir el esquema mas adecuado segun la fase de la expedicion.
- Simulacion what-if de condiciones ambientales: variando `temp_c` y `rssi_dbm` se puede estudiar como afectan el frio o una senal debil al consumo energetico previsto.
- Investigacion sobre pronostico de series temporales con covariables: sirve como caso de referencia de ajuste fino de Chronos-2 en un dominio vertical, con metricas WQL, MAE y cobertura de intervalos publicadas.
- Integracion en firmware o backend de planificacion: la latencia en CPU (44,6 ms por excursionista en batch 16) permite su uso en servicios ligeros sin GPU.

## Benchmarks y rendimiento

Evaluacion sobre conjunto de test no visto (n=400 sesiones), comparando el modelo ajustado con `amazon/chronos-2` en zero-shot:

| Metrica | Zero-shot `amazon/chronos-2` | Ajustado |
|---|---|---|
| WQL | 0,3578 | 0,049 |
| MAE `p50` SoC (%) | 8,673 | 1,17 |
| Cobertura intervalo 80% (%) | 72,61 | 87,98 |
| Violacion `p10` de trayectoria (%) | 24,28 | 7,84 |
| TTE MAE `p50` (min) | 155,2 | 45,6 |

Benchmark de inferencia en CPU (`torch.float32`, 6 hilos):

| Batch | Latencia total | Latencia por muestra |
|---|---|---|
| 1 | 126,2 ms | 126,2 ms |
| 16 | 713,4 ms | 44,6 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en `float32` para 119,5 M de parametros (aproximadamente 0,48 GB solo de pesos, mas activaciones y buffers).
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es suficiente y sobra. En entornos de servidor, A100 o H100 no aportan ventaja significativa dada la carga.
- Cabe en cualquier GPU consumer e incluso en CPU. El benchmark publicado se ejecuta en CPU con 6 hilos.
- Opciones de despliegue: la libreria `chronos-forecasting` con el wrapper `BatteryForecaster` documentado en la model card; integracion directa con PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 126,2 ms por prediccion en batch 1 y 44,6 ms por muestra en batch 16, en CPU con `float32` y 6 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chronos2 Battery Mesh (este) | 119,5 M | 48 pasos (12 h a 15 min) | Apache 2.0 | Hugging Face |
| `amazon/chronos-2` (base) | no disponible en la informacion | no disponible | Apache 2.0 (heredada) | Hugging Face |
| Chronos (familia original) | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la familia Chronos.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: entrenado para SoC de bateria de telefono en excursionismo con malla; su uso fuera de ese contexto (otros dispositivos, otras resoluciones temporales, otras covariables) no esta validado.
- Dependencia fuerte de las covariables: si `power_tier`, `radio_duty` o `gps_active` futuras no se conocen con precision, la calidad de la prediccion se degrada.
- Resolucion fija de 15 minutos y horizonte fijo de 48 pasos; no se documenta soporte para otras resoluciones u horizontes.
- Cobertura del intervalo del 80% del 87,98%: los intervalos son algo conservadores (sobre-cubren) en el conjunto de test, lo que puede traducirse en bandas mas anchas de lo necesario.
- Violacion del `p10` del 7,84%: en aproximadamente 1 de cada 13 trayectorias el SoC real cae por debajo del cuantil `p10` predicho, relevante para decisiones de seguridad energetica.
- Sin datos publicados sobre sesgos, robustez a dominios fuera de distribucion ni comportamiento con series muy cortas o con huecos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria.
- No se han publicado resultados de benchmarks frente a alternativas de la misma categoria distintas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rafiqalhaa/chronos2-battery-mesh
- Modelo base: https://huggingface.co/amazon/chronos-2
- Libreria `chronos-forecasting`: no disponible en la informacion proporcionada
- Paper de Chronos: no disponible en la informacion proporcionada
- Repositorio del wrapper `BatteryForecaster`: no disponible en la informacion proporcionada
