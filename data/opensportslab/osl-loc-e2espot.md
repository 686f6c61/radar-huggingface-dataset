# OpenSportsLab/OSL-loc-E2ESpot

## Resumen

OSL-loc-E2ESpot es una familia de modelos de localización temporal de eventos deportivos (action spotting) publicada por OpenSportsLab dentro del proyecto OpenSportsLib. El repositorio funciona como catálogo de versiones: cada revisión contiene un par de pesos y configuración asociados a un experimento concreto (conjunto de datos, tamaño de red, semilla y receta de entrenamiento), y se carga mediante `LocalizationModel.from_pretrained` seleccionando una revisión explícita.

Resuelve el problema de detectar de forma precisa el instante (frame) en que ocurre un evento deportivo en un vídeo, evaluado con la métrica habitual de action spotting a tolerancias de ±1 y ±2 frames. El catálogo cubre los conjuntos de datos Tennis, FS-Comp, FS-Perf, FineDiving y FineGym, con dos tamaños de red (200MF y 800MF) y variantes de longitud de clip (16 frames, entre otras).

Es relevante porque publica junto a los pesos las métricas medidas por experimento y las predicciones de test en formato `.osl.json`, lo que permite reproducir los resultados de las tablas del artículo y comparar configuraciones (pequeña frente a grande, ±1 frente a ±2 frames) sin reentrenar. El modelo no es lingüístico: es un modelo de visión por computador para vídeo deportivo y no dispone de información de contexto, idiomas ni licencia en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de vision para localizacion temporal de eventos; variantes de red de 200MF y 800MF) |
| Parametros totales | No disponible (el catalogo referencia variantes "200MF" y "800MF", sin recuento explicito de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; variantes con clip de 16 frames (tabla 3a) y otras longitudes no detalladas |
| Tipos de cuantizacion | No disponible (pesos en `model.pth`, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pth`) junto con `config.yaml` y predicciones en `.osl.json` |

## Arquitectura y entrenamiento

La ficha no aporta detalles de la arquitectura interna (tipo de backbone, capas, atencion o cabezas de prediccion). Lo que si documenta es la existencia de dos escalas de red, 200MF y 800MF, y de variantes por longitud de clip: la tabla 3a compara una configuración de 16 frames en Tennis, FS-Comp, FS-Perf, FineDiving y FineGym, con enlaces a pesos, configuración y resultados de cada experimento.

El entrenamiento se organiza por experimentos identificados por conjunto de datos y semilla (por ejemplo, `tennis_small_rgb` con semilla 1). Las métricas publicadas corresponden a test y se ofrecen tanto en crudo como con supresión de no máximos (NMS); para los modelos 200MF se aplican elecciones de tolerancia de NMS por tolerancia (tabla 2e) y para 800MF se usa el postprocesado registrado en la tabla 3e. No se indica el número de tokens, la composición del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Localización temporal de eventos deportivos (action spotting) en vídeo, con evaluación a tolerancia de ±1 y ±2 frames.
- Variantes para cinco conjuntos de datos: Tennis, FS-Comp, FS-Perf, FineDiving y FineGym.
- Dos escalas de red (200MF y 800MF) y configuraciones con distinta longitud de clip (16 frames documentada).
- Postprocesado configurable mediante NMS con tolerancias específicas por experimento.
- Exportación de predicciones en formato `.osl.json` para evaluación reproducible.
- Integración con la librería `opensportslib` y carga por revisión explícita con `LocalizationModel.from_pretrained`.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Anotación automática de eventos en retransmisiones de tenis: usar la variante `tennis_small_rgb` o `tennis_big_rgb` para marcar el frame exacto de cada punto o golpe con tolerancia de ±1 frame (93,18 % en 200MF ±1 y 94,46 % en 800MF ±1), reduciendo el trabajo manual de etiquetado.
- Generación de índices y clips de resumen en plataformas deportivas: localizar eventos en FS-Comp con la variante `fs_comp_small_rgb` (57,50 % a ±1 y 74,57 % a ±2) para cortar automáticamente segmentos relevantes de fútbol.
- Evaluación reproducible de investigación: cargar una revisión concreta con `LocalizationModel.from_pretrained` y comparar métricas crudas frente a NMS usando las predicciones `.osl.json` publicadas.
- Análisis de saltos en FineDiving: aplicar `finediving_small_rgb` o `finediving_big_rgb` para localizar fases de la ejecución, sabiendo que el rendimiento es bajo (19,00 % a ±1 en 200MF y 18,73 % en 800MF).
- Selección de compromiso precisión/coste: desplegar la variante 200MF cuando se necesite menor huella de cómputo y la 800MF cuando se priorice precisión (por ejemplo, 94,46 % frente a 93,18 % en Tennis a ±1).
- Estudio de sensibilidad a la longitud de clip: entrenar o evaluar variantes de 16 frames (tabla 3a) para medir el impacto de la ventana temporal en la precisión de localización.
- Integración en pipelines de análisis deportivo: exportar las predicciones `.osl.json` a un sistema de estadísticas para asociar eventos a métricas de juego.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes, test, semilla 1):

| Dataset | 200MF ±1 | 200MF ±2 | 800MF ±1 |
|---|---|---|---|
| Tennis | 93,18 | 95,74 | 94,46 |
| FS-Comp | 57,50 | 74,57 | 60,46 |
| FS-Perf | — | — | — |
| FineDiving | 19,00 | 35,69 | 18,73 |
| FineGym | — | — | — |

Además, la tabla 3a (longitud de clip) reporta 94,23 para la variante de 16 frames en Tennis con tolerancia ±1 frame y el ajuste de NMS registrado. No se han publicado en la información disponible resultados de benchmarks comparativos con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el tamaño del repositorio completo es de 0,7 GB, lo que incluye pesos, configuraciones y predicciones de múltiples experimentos, no un único modelo.
- GPU recomendadas: no disponible. Al tratarse de una red de escala 200MF/800MF sobre vídeo, es previsible que quepa en GPU de consumo, pero no hay datos oficiales de memoria.
- Cabe en GPU de consumo: no confirmado por el autor.
- Opciones de despliegue: librería `opensportslib` con `LocalizationModel.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de modelos comparables de action spotting ni referencias externas para contrastar.

## Limitaciones y advertencias

- No se especifica licencia: el uso comercial queda sin garantía hasta consultar al autor.
- No se documentan sesgos ni composición de los datos de entrenamiento.
- Riesgo de falsos positivos y negativos en eventos poco representados: los resultados en FineDiving (19,00 % a ±1) y FS-Comp (57,50 % a ±1) son bajos y limitan su uso en producción sin revisión humana.
- FS-Perf y FineGym no tienen métricas publicadas en las tablas mostradas (celdas vacías), por lo que no hay evidencia de rendimiento en esos dominios.
- El repositorio es un catálogo de versiones: cargar `main` sin seleccionar una revisión explícita puede no devolver los pesos esperados.
- Los resultados dependen del ajuste de NMS y de la tolerancia (±1 frente a ±2 frames); comparar cifras sin fijar el postprocesado lleva a conclusiones erróneas.
- Modelo específico de visión deportiva: no soporta texto, múltiples idiomas ni tareas fuera del dominio de eventos deportivos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot
- Revisión Tennis (200MF, semilla 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_small_rgb
- Revisión Tennis (800MF, semilla 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_big_rgb
- Revisión FS-Comp (200MF, semilla 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/fs_comp_small_rgb
- Revisión FS-Comp (800MF, semilla 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/fs_comp_big_rgb
- Revisión FineDiving (200MF, semilla 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_small_rgb
- Revisión FineDiving (800MF, semilla 1): https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/finediving_big_rgb
- Revisión Tennis 16 frames: https://huggingface.co/OpenSportsLab/OSL-loc-E2ESpot/tree/tennis_length_16
