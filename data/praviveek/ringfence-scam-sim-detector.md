# praviveek/ringfence-scam-sim-detector

## Resumen

RingFence es un conjunto de clasificadores tabulares basados en LightGBM para detectar tarjetas SIM implicadas en fraudes telefonicos (estafas, llamadas fraudulentas, granjas de SIM) y alertar en tiempo real de victimas potenciales, a partir de metadatos de llamadas (CDR). Lo desarrolla el usuario de Hugging Face praviveek y se distribuye bajo licencia MIT junto con el dataset sintetico RingFence-CDR-IN.

El paquete incluye tres modelos (riesgo de SIM estafadora, tipo de estafa y alerta de victima) mas una capa de calibracion por conformal prediction que fija umbrales por grupo (segmento x perfil de llamada) para tres niveles de accion: suspender y reverificar, reverificar y lista de vigilancia. La innovacion principal es el entrenamiento con aumento consciente de evasion (evasion-aware augmentation) para que el modelo generalice a anillos fraudulentos nunca vistos en entrenamiento, algo que se mide explicitamente en la evaluacion.

Es relevante porque combina un modelo ligero y desplegable (LightGBM, sin GPU) con garantias estadisticas de tasa de falsos positivos por grupo, algo poco habitual en deteccion de fraude en telecomunicaciones, y porque publica una evaluacion por anillos no vistos en lugar de metricas agregadas sobre el mismo reparto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles (LightGBM), varios modelos: riesgo de SIM, tipo de estafa y alerta de victima |
| Parametros totales | no disponible (modelos de arboles; no se publica numero de arboles ni de hojas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion tabular sobre 55 caracteristicas agregadas) |
| Tipos de cuantizacion | no disponible (modelos de arboles en texto plano de LightGBM) |
| Idiomas soportados | no disponible (no procesa texto libre; trabaja con metadatos de CDR) |
| Licencia | MIT |
| Formato de pesos | ficheros de texto de LightGBM (`risk_model.txt`, `type_model.txt`, `victim_model.txt`) y JSON de umbrales (`conformal_thresholds.json`, `victim_threshold.json`) |

## Arquitectura y entrenamiento

El modelo de riesgo de SIM usa 55 caracteristicas de comportamiento, procedencia y grafo de llamadas, y se entrena con aumento consciente de evasion: por cada SIM fraudulenta de entrenamiento se generan dos copias adicionales en las que las caracteristicas de vendedor, bloque de numeracion, terminal y antiguedad de la SIM se sustituyen por las de una SIM legitima aleatoria, cada copia con peso 0,5. El reparto se hace por anillo fraudulento (aproximadamente 60% de anillos estandar y 30% de SIM legitimas para entrenamiento; otro 30% de legitimas solo para calibracion; test con 40% de legitimas, 40% de anillos estandar y todos los anillos evasivos).

La capa de calibracion usa conformal prediction de tipo Mondrian (split-conformal por grupos segmento x perfil de llamada): el umbral de cada grupo es el estadistico de orden ceil((n+1)(1-alpha)) de las puntuaciones de calibracion, con alpha de 0,2% para suspender y reverificar, 1% para reverificar y 5% para lista de vigilancia. Si el grupo tiene pocas muestras para el alpha pedido, el nivel se desactiva en ese grupo. El modelo de victima usa puntuaciones de riesgo de la contraparte obtenidas fuera de pliegue (agrupadas por anillo) para evitar fuga de informacion, y su umbral se fija a una alerta por cada 1.000 dias-suscriptor.

## Capacidades

- Clasificacion tabular de riesgo de SIM fraudulenta a partir de metadatos de CDR (sin inspeccionar el contenido de las llamadas).
- Clasificacion del tipo probable de estafa para SIM marcadas: arresto digital, inversion o tareas, robocall de KYC y SIM-box.
- Asignacion de nivel de accion y codigos de motivo en lenguaje natural derivados de contribuciones TreeSHAP (por ejemplo, "su terminal ha portado 9 SIM distintas", "solo el 4% de los numeros a los que llama devuelven la llamada").
- Descubrimiento de anillos: agrupacion de SIM marcadas en granjas o clusters y construccion del grafo de aristas entre ellas.
- Alertas de victima en sesion sobre dias-suscriptor candidatos, con presupuesto de una alerta por cada 1.000 dias-suscriptor.
- Garantia conformal de tasa de falsos positivos por grupo (segmento x perfil de llamada), con niveles desactivados automaticamente cuando el grupo no tiene calibracion suficiente.
- API de inferencia en Python (`ringfence.inference.RingFence`) y pipeline de caracteristicas (`ringfence.features`).
- No incluye tool calling, capacidades de agente, vision, audio ni generacion de texto: es un clasificador tabular.

## Casos de uso

- Triaje de SIM sospechosas en un operador movil: el modelo puntua cada SIM con `score_sims` y asigna nivel de accion; el 100% de las SIM fraudulentas del test alcanzan el nivel de reverificar con solo un 1,00% de usuarios legitimos afectados, lo que permite priorizar revisiones manuales sin saturar al equipo.
- Revision con garantia de tasa de error: los umbrales conformales por grupo permiten fijar contractualmente un maximo de falsos positivos (por ejemplo 1% en el nivel de reverificar) y desactivar el nivel en segmentos con pocas muestras, util para cumplir requisitos regulatorios o de experiencia de cliente.
- Deteccion de granjas de SIM: `rf.rings` agrupa las SIM marcadas en clusters y aristas, lo que permite desmantelar conjuntos de tarjetas que operan desde el mismo terminal o bloque de numeracion en lugar de actuar SIM a SIM.
- Alerta de victima en curso: `rf.victim_alerts` genera alertas sobre dias-suscriptor candidatos con precision del 83% y recall del 69% a presupuesto, y detecta el 93% de las sesiones de arresto digital el primer dia, lo que sirve para lanzar avisos o llamadas de verificacion durante la estafa.
- Clasificacion del tipo de estafa para enrutar la respuesta: la precision del 80% y el macro-F1 de 0,86 permiten dirigir cada caso al equipo o protocolo adecuado (por ejemplo, KYC robocall frente a inversion o tareas).
- Analisis de red independiente: el modelo obtiene PR-AUC 0,987 y recall 100% en una red independiente de otro semilla y un cuarto del tamano, lo que indica que el pipeline puede transferirse a otro operador tras reentrenar y recalibrar con sus propios CDR.
- Auditoria y explicabilidad: los codigos de motivo basados en TreeSHAP permiten justificar cada accion ante el cliente o ante un regulador, algo necesario cuando se suspende o reverifica una linea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de RingFence-CDR-IN, con anillos nunca vistos en entrenamiento:

| Metrica | Resultado |
|---|---|
| PR-AUC (todas las SIM de test) | 0,990 |
| PR-AUC (anillos evasivos nunca vistos en entrenamiento) | 0,95 |
| Recall a 0,1% / 1% de tasa de falsos positivos | 95% / 99% |
| SIM fraudulentas que alcanzan el nivel de reverificar | 100% (evasivas: 100%) |
| Usuarios legitimos afectados (reverificar o superior) | 1,00% (riders 1,4%, telemarketers 0,0%, agentes comerciales 1,4%, mayores 1,3%, SIM nuevas 1,1%) |
| Nivel suspender y reverificar | 15% de SIM fraudulentas, 0,13% de legitimas |
| Precision / macro-F1 del tipo de estafa | 80% / 0,86 (anillos evasivos: 52%) |
| Alerta de victima: precision / recall a presupuesto | 83% / 69%; sesiones de arresto digital detectadas el dia 1: 93% |
| Red independiente (nueva semilla, un cuarto del tamano) | PR-AUC 0,987, recall 100%, legitimas afectadas 0,97% |

Ablation del PR-AUC en anillos evasivos: 0,92 solo con caracteristicas de comportamiento, 0,56 al anadir procedencia (shortcut learning) y 0,95 con el aumento consciente de evasion.

## Requisitos de hardware

- Inferencia en CPU: al ser LightGBM sobre 55 caracteristicas, no requiere GPU; el coste dominante es la carga del CDR y el calculo de caracteristicas agregadas.
- VRAM estimada: 0 GB (no usa GPU).
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: si, incluido portatil o contenedor pequeno; el cuello de botella es la memoria para procesar el CDR, no el modelo.
- Opciones de despliegue: API Python del propio repositorio (`ringfence.inference.RingFence`); los ficheros `risk_model.txt`, `type_model.txt` y `victim_model.txt` son modelos LightGBM estandar y pueden cargarse con la libreria `lightgbm` en cualquier servicio; no se documentan integraciones con vLLM, Ollama o TGI (no aplican a modelos de arboles).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables con los que contrastar parametros, contexto, rendimiento y licencia. Como referencia de categoria, los enfoques habituales de deteccion de fraude en telecomunicaciones son modelos de gradient boosting propietarios entrenados por cada operador, sin publicacion de pesos ni de evaluacion por anillos no vistos; RingFence se diferencia por publicar pesos, dataset sintetico, umbrales conformales y evaluacion en anillos evasivos, pero no hay datos de terceros para una tabla comparativa.

## Limitaciones y advertencias

- Entrenado sobre datos sinteticos: el propio autor indica que debe reentrenarse y recalibrarse con los CDR reales del operador antes de usarlo en produccion; el codigo lee el mismo esquema.
- La garantia conformal asume intercambiabilidad entre los suscriptores de calibracion y los vivos; es necesario recalibrar tras cambios de distribucion (deriva).
- Las victimas de otros operadores solo son visibles desde el lado de la estafa, por lo que la cobertura de alertas de victima es parcial en entornos multioperador.
- El rendimiento cae en anillos evasivos en la clasificacion de tipo de estafa (52% de precision frente al 80% global), por lo que esa etiqueta no es fiable para anillos nuevos.
- El ablation muestra que usar caracteristicas de procedencia sin el aumento de evasion provoca shortcut learning (PR-AUC 0,56 en evasivos); reentrenar sin ese aumento degrada fuertemente la generalizacion.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados de forma independiente.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no hay restricciones adicionales documentadas, pero tampoco se documenta ningun analisis de sesgos por region, genero o edad.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero los codigos de motivo derivados de TreeSHAP son explicaciones aproximadas de la contribucion de caracteristicas, no causas.
- No procesa contenido de llamadas ni texto: funciona solo con metadatos, por lo que no detecta estafas cuyo patron solo se aprecia en el audio o en la transcripcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/praviveek/ringfence-scam-sim-detector
- Dataset RingFence-CDR-IN: https://huggingface.co/datasets/praviveek/ringfence-cdr-in
- Demo (Space): https://huggingface.co/spaces/praviveek/ringfence-console
- Codigo: https://github.com/21pravi/ringfence
- Notebook: https://www.kaggle.com/code/praviveek/ringfence-scam-sim-and-victim-detection
