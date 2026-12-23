# y352184741/TopoX

## Resumen

TopoX es un modelo de visión por computador para conducción autónoma que reconstruye la topología de carriles (geometría, semántica y conectividad dirigida) a partir de vídeo surround-view. Lo desarrollan investigadores de CUHKSZ, Tencent, NTU y JHU, y ha sido aceptado en KDD 2027. No es un modelo de lenguaje: es un sistema de percepción basado en un backbone ResNet-50 con codificador multi-cámara PV-to-BEV, generador de queries con denoising, decodificador de grafo de segmentos de carril con positional embedding iterativo y memoria en streaming.

El modelo resuelve el problema de la generación de grafos de carriles espacio-temporales, una tarea central para la planificación de rutas en sistemas de conducción autónoma. Su relevancia radica en que combina predicción por frame con propagación temporal de adyacencia, lo que permite mantener coherencia topológica a lo largo del tiempo en lugar de predecir cada frame de forma aislada.

El checkpoint publicado usa ResNet-50, 200 queries de carril, 66 queries propagadas y 6 capas de decodificador, y se evalúa sobre el subconjunto A de OpenLane-V2 (150 escenas, 4.806 frames).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multi-camara PV-to-BEV + generador de queries con denoising + decodificador de grafo de segmentos de carril con positional embedding iterativo + memoria en streaming; backbone ResNet-50 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepcion, no de lenguaje); usa memoria en streaming |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `state_dict`) |
| Idiomas soportados | en (etiqueta de idioma del repo; el modelo no procesa texto) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch `state_dict` (`.pth`) |

## Arquitectura y entrenamiento

TopoX combina cuatro componentes: un encoder multi-cámara PV-to-BEV que proyecta las vistas surround en un espacio bird's-eye view, un generador de queries con denoising, un decodificador de grafo de segmentos de carril con positional embedding iterativo y propagación temporal de adyacencia, y una memoria en streaming que mantiene información entre frames. El checkpoint publicado emplea ResNet-50 como backbone, 200 queries de carril, 66 queries propagadas y 6 capas de decodificador.

El entrenamiento sigue 12 épocas por frame con 33.516 iteraciones en streaming, usando semilla 42. No se detalla en la información disponible el número total de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de percepción). La innovación técnica destacable es la propagación temporal de adyacencia junto con el positional embedding iterativo, que refinan conjuntamente la geometría y la conectividad del grafo de carriles.

## Capacidades

- Reconstrucción de geometría de carriles a partir de vídeo surround-view multi-cámara.
- Predicción de semántica de carriles (segmentos de carril y elementos asociados).
- Predicción de conectividad dirigida entre segmentos (grafo de carriles).
- Razonamiento topológico espacio-temporal mediante propagación de adyacencia entre frames.
- Memoria en streaming para coherencia temporal a lo largo de secuencias de vídeo.
- Refinamiento opcional de la adyacencia de salida mediante GeoDist (puntuaciones de distancia entre extremos).
- No dispone de generación de texto, tool calling, capacidades de agente ni procesamiento de lenguaje natural.

## Casos de uso

- Planificación de rutas en conducción autónoma: el modelo genera el grafo de carriles con conectividad dirigida que el planificador necesita para calcular trayectorias legales y coherentes con la topología de la vía.
- Percepción en vehículos con cámaras surround: integrado en el pipeline de percepción, reconstruye la red de carriles en BEV a partir de las cámaras del vehículo, sustituyendo mapas HD preconstruidos en zonas no cartografiadas.
- Mantenimiento de mapas: al predecir topología de carriles desde vídeo, puede usarse para actualizar o validar mapas HD con datos de flota, detectando cambios en la conectividad.
- Validación de sistemas de percepción: el checkpoint sobre OpenLane-V2 permite reproducir métricas (mAP, AP_lane, AP_ped, TOP_lsls) como referencia en investigación y benchmarking.
- Investigación en razonamiento topológico temporal: la combinación de positional embedding iterativo y propagación de adyacencia sirve como base para experimentos sobre coherencia temporal en grafos de carriles.
- Simulación y gemelos digitales de tráfico: el grafo de carriles predicho alimenta simuladores que necesitan topología de la red viaria para generar agentes y rutas.
- Análisis de intersecciones complejas: la conectividad dirigida y la semántica de carriles permiten modelar maniobras en cruces donde la geometría por sí sola es ambigua.

## Benchmarks y rendimiento

Evaluación sobre OpenLane-V2 Subset A (validación: 150 escenas / 4.806 frames). Puntuaciones en porcentaje.

| Configuracion | Backbone | mAP | AP_lane | AP_ped | TOP_lsls |
|---|---|---:|---:|---:|---:|
| TopoX | ResNet-50 | 39.06 | 37.40 | 40.71 | 30.15 |
| TopoX + GeoDist | ResNet-50 | 39.06 | 37.40 | 40.71 | 32.10 |

Ambas filas usan el mismo checkpoint; GeoDist refina la adyacencia de salida con puntuaciones de distancia entre extremos, mejorando TOP_lsls de 30.15 a 32.10 sin alterar mAP, AP_lane ni AP_ped.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo ocupa 0,2 GB y el backbone es ResNet-50, por lo que el checkpoint es ligero, pero no se especifica el pico de memoria en inferencia.
- GPU recomendadas: no disponible; al usar ResNet-50 y un decodificador de 6 capas, es plausible su ejecución en GPU consumer, aunque no se confirma en la documentación.
- Cabe en GPU consumer: no confirmado explícitamente; el tamaño del repo (0,2 GB) sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: inferencia mediante el repositorio de código con `tools/dist_test.sh` (PyTorch distribuido); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables de la misma categoría (generación de grafos de carriles espacio-temporales) con los que contrastar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse sobre OpenLane-V2, el rendimiento puede degradarse en entornos no representados en ese dataset (condiciones meteorológicas, países, tipos de vía).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el modelo puede predecir segmentos o conexiones de carril inexistentes en escenas ambiguas u ocluidas.
- Limitaciones de contexto o idioma: el modelo no procesa texto; la etiqueta de idioma `en` del repo no implica capacidades lingüísticas. La coherencia temporal depende de la memoria en streaming y puede degradarse en secuencias largas.
- Restricciones de licencia: GPL-3.0, licencia copyleft que impone obligaciones de distribución del código derivado si se integra en productos; conviene revisar su compatibilidad con uso comercial propietario.
- Caveats para producción: el checkpoint es un `state_dict` de PyTorch con instrucciones de evaluación distribuidas; no se documentan cuantizaciones, formatos de exportación ni latencias, por lo que la integración en producción requiere trabajo adicional de optimización y validación.
- El modelo está orientado a investigación (aceptado en KDD 2027) y no se aportan garantías de robustez en condiciones reales de conducción.

## Enlaces

- Hugging Face: https://huggingface.co/y352184741/TopoX
- Repositorio de código: https://github.com/YimingYang23/TopoX
- Paper (PDF, KDD 2027): https://github.com/YimingYang23/TopoX/blob/main/assets/3862868.3871352.pdf
- Instalación: https://github.com/YimingYang23/TopoX/blob/main/docs/installation.md
- Preparación de datos: https://github.com/YimingYang23/TopoX/blob/main/docs/data.md
- arXiv (TopoStreamer): https://arxiv.org/abs/2507.00709
- Resultados exactos: results.json (en el repo de Hugging Face)
- Checksums: SHA256SUMS (en el repo de Hugging Face)
