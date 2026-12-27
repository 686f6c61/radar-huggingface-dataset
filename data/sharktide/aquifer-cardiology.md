# sharktide/aquifer-cardiology

## Resumen

Aquifer Cardiology V2 (identificador `sharktide/aquifer-cardiology`) es un modelo de series temporales para prediccion de agua subterranea en el acuifero de Biscayne, publicado por el usuario `sharktide` el 27 de diciembre de 2026. Estima probabilidades de superacion de un umbral de cloruro (proxy de intrusion salina) a 30, 60 y 90 dias en cuatro pozos monitorizados del condado de Miami-Dade, con banderas de revision asociadas. El problema que aborda es la vigilancia anticipada de la calidad del agua en un acuifero costero, donde la intrusion salina es un riesgo operativo para la gestion hidrica.

Tecnicamente se presenta como un sustituto fisico-informado (physics-informed surrogate) con calibracion estadistica congelada, entrenado sobre un archivo de 2.500 simulaciones SEAWAT de tres anos. La model card lo declara de forma explicita como un modelo de investigacion en modo offline y solo lectura, sin interfaz de control y sin capacidad para establecer la operacion segura de bombas municipales o el cierre de pozos. El repositorio de Hugging Face ocupa 0,0 GB y el paquete distribuible se ofrece como un ZIP con codigo, pesos, model card JSON y datos de ejemplo.

Su relevancia actual es limitada pero concreta: ilustra un caso de modelado cientifico pequeno, reproducible y con evaluacion documentada, pero tambien expone los limites de una validacion escasa. En el conjunto de prueba de 2026 no hubo ningun cruce nuevo de umbral en 695 ventanas elegibles de 90 dias, por lo que la sensibilidad de alerta y el tiempo de antelacion quedan sin medir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | sustituto fisico-informado sobre simulaciones SEAWAT; arquitectura de red no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; inferencia en BF16 con CUDA |
| Idiomas soportados | no disponibles (modelo numerico de series temporales, sin interfaz de texto) |
| Licencia | no disponible |
| Formato de pesos | checkpoint PyTorch cargado con `weights_only`; distribuido dentro del archivo `aquifer-monitor-v2.zip` junto a una model card JSON |

## Arquitectura y entrenamiento

La model card describe un sustituto fisico-informado entrenado sobre un archivo de simulacion hidrogeologica: 2.500 ejecuciones de SEAWAT de tres anos de duracion, todas ellas incluidas en el proceso original. El monitor revisado se ajusto con particiones de calendario expansivas y se congelo antes de examinar los resultados de 2026. El modelo combina esa componente fisica con una calibracion estadistica congelada, y la libreria declarada es PyTorch; la version validada emplea Python 3.12 y PyTorch 2.15.0+cu132 con soporte CUDA BF16.

El objetivo de prediccion son probabilidades de superacion de un umbral de cloruro a 30, 60 y 90 dias en cuatro pozos monitorizados de Miami-Dade. El cloruro se estima a partir de conductividad especifica. La evaluacion principal se realizo sobre 2.086 ventanas emparejadas de 2023-2025 por debajo del umbral: el Brier score a 90 dias mejoro de 0,0761 a 0,0360. El periodo mas antiguo sirvio para informar el rediseno del monitor. No se documentan datos sobre RLHF, DPO ni numero total de tokens equivalentes de entrenamiento, dado que el entrenamiento se basa en simulaciones y no en texto.

## Capacidades

- Prediccion probabilistica de superacion de umbral de cloruro a 30, 60 y 90 dias en cuatro pozos del acuifero de Biscayne.
- Emision de banderas de revision (review flags) junto a las predicciones, orientadas a revision de observaciones.
- Integracion de informacion fisica mediante el sustituto entrenado sobre simulaciones SEAWAT.
- Ejecucion offline y en modo de solo lectura, sin interfaz de control.
- Estimacion de cloruro a partir de conductividad especifica como variable proxy.
- Evaluacion de transferencia a un entorno distinto (Everglades), con cuatro sensores en dos ubicaciones de humedal.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni comportamiento de agente.

## Casos de uso

- Revision de alertas tempranas en pozos costeros: el modelo produce probabilidades de cruce de umbral a 30, 60 y 90 dias, utiles como senal complementaria para que un hidrologo priorice la revision manual de series observadas.
- Analisis retrospectivo de rendimiento del monitor: con las particiones expansivas y el Brier score documentado (0,0761 a 0,0360 en ventanas de 90 dias) se puede auditar la calibracion antes de considerar cualquier uso operativo.
- Investigacion hidrogeologica reproducible: el paquete ZIP incluye codigo, pesos, model card JSON y el ejemplo historico, lo que permite replicar exactamente el forecast de referencia en una estacion Windows con CUDA BF16.
- Validacion de pipelines de sustitutos fisicos: sirve como ejemplo documentado de entrenamiento de un surrogate sobre un archivo SEAWAT y de congelacion de la calibracion antes de observar el periodo de prueba.
- Estudio de transferencia entre entornos: el test independiente sobre humedales de Everglades, con 10.646 estimaciones diarias validas ya por encima de 250 mg/L, permite analizar el comportamiento del modelo y del baseline de persistencia fuera de su dominio de entrenamiento.
- Formacion y prototipado metodologico: util para docencia o prototipos sobre forecasting probabilistico con datos de simulacion, siempre que se respete la advertencia de no derivar de el decisiones de operacion de bombas o cierres de pozos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Brier score a 90 dias, ventanas 2023-2025 bajo umbral (2.086 ventanas emparejadas) | 0,0360, frente a 0,0761 de la version anterior |
| Test 2026, ventanas elegibles de 90 dias | 695 ventanas sin ningun cruce nuevo; sensibilidad de alerta y tiempo de antelacion sin medir |
| Test de transferencia en Everglades (4 sensores, 2 ubicaciones) | 10.646 estimaciones diarias validas, todas ya por encima de 250 mg/L; baseline de persistencia con Brier error cero en ventanas completas de 90 dias |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje.

## Requisitos de hardware

- Inferencia en BF16 con CUDA; la build validada uso PyTorch 2.15.0+cu132 sobre una estacion Windows con GPU CUDA.
- El tamano del repositorio en Hugging Face es de 0,0 GB y no se publica el numero de parametros, por lo que no es posible estimar VRAM de forma fiable; el checkpoint se distribuye dentro de un ZIP con el codigo.
- No se especifican GPU recomendadas (A100, H100, RTX 4090 u otras) ni el perfil minimo de memoria.
- No se indica compatibilidad con GPU de consumo; el unico entorno verificado es una estacion Windows con CUDA y soporte BF16.
- Opciones de despliegue documentadas: carga directa del checkpoint con el codigo empaquetado y el model card JSON incluidos en `aquifer-monitor-v2.zip`, usando `torch.load` en modo `weights_only`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Aquifer Cardiology V2 (`sharktide/aquifer-cardiology`) | sustituto fisico-informado para forecasting de cloruro | no disponible | no disponible | Brier a 90 dias 0,0360 en 2.086 ventanas 2023-2025 | no disponible | ZIP en Hugging Face y repositorio GitHub |
| Baseline de persistencia (empleado en el propio informe) | regla estadistica | no aplica | no aplica | Brier error cero en ventanas completas de 90 dias en el test de Everglades | no disponible | incluido en la evaluacion del autor |
| Otros modelos de forecasting de agua subterranea | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible no identifica alternativas comparables de la misma categoria con datos publicados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- La model card declara explicitamente que las predicciones y banderas de revision son solo para investigacion y revision de observaciones.
- No existe interfaz de control y el modelo no establece la operacion segura de bombas municipales ni el cierre de pozos.
- El test de 2026 no contiene ningun cruce nuevo de umbral en 695 ventanas elegibles de 90 dias, por lo que la sensibilidad de alerta y el tiempo de antelacion no estan medidos.
- El test de transferencia a Everglades tuvo todas las estimaciones diarias ya por encima de 250 mg/L, de modo que no constituye una validacion de deteccion de eventos en ese dominio.
- El cloruro se estima a partir de conductividad especifica, con observaciones provisionales y forzamiento proxy, lo que introduce incertidumbre en la variable objetivo.
- El modelo es offline y de solo lectura, concebido para cuatro pozos concretos del acuifero de Biscayne; no hay evidencia de generalizacion a otras redes de pozos.
- No se publican licencia, idiomas soportados, numero de parametros ni detalles de arquitectura, lo que dificulta la evaluacion de uso comercial y de reproducibilidad fuera del entorno verificado.
- Repositorio de Hugging Face de 0,0 GB y sin descargas ni likes en el momento de la consulta: ecosistema de uso practicamente inexistente y sin senales de mantenimiento comunitario.
- Riesgo de alucinacion no aplicable en el sentido de generacion de texto, pero si existe riesgo de falsas alertas o falsos negativos derivado de una calibracion congelada y de datos provisionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sharktide/aquifer-cardiology
- Repositorio y pipeline reproducible: https://github.com/sharktide/AC
- Informe de evaluacion: https://github.com/sharktide/AC/blob/main/forward_report.md
- Handoff de subida rapida: https://github.com/sharktide/AC/blob/main/HANDOFF.md
- Benchmark original: https://github.com/sharktide/AC/blob/main/metrics_report.md
- Comprobacion de transferencia en Everglades: https://github.com/sharktide/AC/blob/main/everglades_report.md
