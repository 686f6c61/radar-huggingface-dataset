# yidirk/yarez-xl

## Resumen
Yarez-xl es un modelo de pronostico probabilistico de series temporales especializado en el mantenimiento predictivo de motores de induccion. Lo desarrolla el usuario yidirk y se distribuye bajo licencia MIT en el Hub de Hugging Face, con 32,3 millones de parametros y pesos en formato safetensors. El modelo predice 9 cuantiles (q05 a q95) de cuatro variables objetivo (corriente eficaz, temperatura de devanado, vibracion eficaz y nivel de bandas laterales) y ademas estima el riesgo de fallo dentro de un horizonte configurable.

Su relevancia radica en que combina pronostico cuantilico con una salida de probabilidad de fallo, pensada para monitorizacion de condicion en plantas industriales. Entrena unicamente con datos generados por un simulador fisico, no con datos reales de planta, lo que lo convierte en un punto de partida reproducible y verificable pero que exige validacion y calibracion antes de cualquier uso decisorio. El modelo trabaja con pasos de 15 minutos, una ventana de contexto de 512 pasos y un horizonte de prediccion de 64 pasos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no se detalla en la model card) |
| Parametros totales | 32.300.049 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 pasos (pasos de 15 minutos), con parches de 16 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de series temporales) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria yarez 0.5.0) |

## Arquitectura y entrenamiento
La model card no explicita el tipo de arquitectura; tan solo indica que se procesa la serie en parches de 16 pasos, con una ventana de contexto de 512 pasos y un horizonte de 64 pasos. El modelo dispone de cuatro canales objetivo (`i_rms`, `t_wind`, `vib_rms`, `sideband_db`), covariables conocidas en el futuro (`load`, `t_amb`) y una covariable pasada (`v_supply`). La salida es probabilistica: 9 cuantiles (q05 a q95) por canal, mas una estimacion de riesgo y de probabilidad de fallo dentro de un horizonte dado.

El entrenamiento se realizo exclusivamente sobre datos de un simulador fisico, con 6000 pasos de entrenamiento. No se documenta el uso de RLHF, DPO ni datos procedentes de maquinas reales. La model card advierte explicitamente de que no se ha aplicado calibracion conformal en la version publicada y que los umbrales criticos del simulador son valores plausibles pero no calibrados. Las metricas de validacion sobre simulador son: pinball 0,1205, cobertura al 90 % (cov90) 0,8639, cobertura al 50 % (cov50) 0,4437, Brier 0,0368 y errores pinball por canal (pb_i_rms 0,0716, pb_t_wind 0,0698, pb_vib_rms 0,1141, pb_sideband_db 0,2659).

## Capacidades
- Pronostico probabilistico multivariante con 9 cuantiles (q05 a q95) por canal objetivo.
- Estimacion de riesgo por canal (por ejemplo, riesgo de que `vib_rms` supere un umbral dado) y probabilidad de fallo dentro de un horizonte en pasos.
- Manejo de covariables conocidas en el futuro (`load`, `t_amb`) y de covariables pasadas (`v_supply`).
- Pronostico a 64 pasos con resolución de 15 minutos (16 horas de horizonte) a partir de un historial de al menos 512 puntos recomendados.
- Funciones auxiliares de validacion y calibracion (`yarez backtest`, `YarezForecaster.calibrate`).
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling.

## Casos de uso
- Monitorizacion de condicion en motores de induccion: el modelo genera cuantiles de vibracion y temperatura sobre una ventana de 16 horas, de modo que el operador puede activar alertas tempranas cuando la banda q95 supera un umbral definido por su estandar de mantenimiento.
- Orientacion para planificacion de mantenimiento: la funcion `failure_probability_within(8)` permite priorizar inspecciones del motor con mayor probabilidad de alcanzar severidad critica en las proximas dos horas.
- Prototipado de pipelines de mantenimiento predictivo: al instalar la libreria `yarez` y cargar `YarezForecaster.from_pretrained`, se obtiene un pronostico probabilistico completo sin depender de infraestructura de datos reales.
- Investigacion y reproduccion: al entrenarse sobre simulador fisico, sirve como referencia reproducible en estudios de pronostico probabilistico aplicados a maquinaria rotativa.
- Validacion de metodologias de calibracion: las utilidades `backtest` y `calibrate` permiten evaluar la brecha entre datos sinteticos y mediciones reales antes de aprobar un modelo.
- Formacion interna: el modelo ejemplifica como separar cantidades observadas, covariables futuras conocidas y variables de control en un pipeline de series temporales, util para formar equipos de fiabilidad industrial.

## Benchmarks y rendimiento
| Metrica | Valor (sobre simulador) |
|---|---|
| Pinball (global) | 0,1205 |
| Cobertura al 90 % (cov90) | 0,8639 |
| Cobertura al 50 % (cov50) | 0,4437 |
| Pinball i_rms | 0,0716 |
| Pinball t_wind | 0,0698 |
| Pinball vib_rms | 0,1141 |
| Pinball sideband_db | 0,2659 |
| Brier | 0,0368 |

No se han publicado resultados de benchmarks en la informacion disponible comparando con modelos similares. Todos los valores anteriores proceden de la validacion del autor sobre datos del simulador, no sobre datos reales de planta.

## Requisitos de hardware
- VRAM estimada para inferencia: con 32,3 millones de parametros en precision completa, los pesos ocupan aproximadamente 129 MB; en fp16 o bf16, unos 65 MB. Con una ventana de 512 pasos y parches de 16 pulseanin de otros cientos de milisegundos, pero como el modelo es pequeno, el coste de memoria del estado de atencion y de los baches es reducido. No se dispone de una estimacion medida por el autor.
- GPU recomendadas: es viable en GPU consumer de gama media o superior (por ejemplo, RTX 3060 de 8 GB o superiores) con amplio margen. En GPU de datacenter como A100 o H100 funcionaria, pero resulta sobredimensionado para este proposito.
- Cabe en consumer GPU: si, con facilidad, en cualquier GPU consumer con al menos 2-4 GB de VRAM, ademas de ejecucion en CPU.
- Opciones de despliegue: la model card documenta unicamente la libreria `yarez` (version 0.5.0) mediante `YarezForecaster.from_pretrained`. No se han documentado exportaciones a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No disponible: la informacion proporcionada no incluye referencias a modelos comparables de la misma categoria ni a resultados de benchmarks frente a terceros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yarez-xl | 32,3 M | 512 pasos (15 min) | MIT | Hub de Hugging Face |
| Alternativa 1 | no disponible | no disponible | no disponible | no disponible |
| Alternativa 2 | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Entrenamiento y evaluacion exclusivamente sobre datos sinteticos generados por simulador: no hay garantia de transferencia a una maquina real.
- Los umbrales criticos del simulador son valores plausibles pero no calibrados; el evento "fallo" aprendido se corresponde con severidad critica simulada, no con fallos observados en planta.
- Calibracion conformal no aplicada en esta version; las coberturas obtenidas (cov90 = 0,8639, cov50 = 0,4437) se alejan de las nominales sobre datos de validacion del simulador.
- Antes de cualquier uso decisorio, el autor recomienda validar con datos reales (`yarez backtest`) y recalibrar (`YarezForecaster.calibrate`).
- No sustituye una monitorizacion conforme a normas ni el juicio experto en mantenimiento.
- No existe informacion sobre sesgos; por la naturaleza sintetica de los datos, no se pueden documentar sesgos derivados de poblaciones reales de motores.
- Licencia MIT: permite uso comercial, pero tampoco impone garantias; conviene revisar la version de la libreria `yarez` (0.5.0) y documentar el origen sintetico de las predicciones en cualquier sistema productivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yidirk/yarez-xl
- No se proporcionan enlaces adicionales (paper, blog, repositorio de la libreria `yarez` ni demostraciones).
