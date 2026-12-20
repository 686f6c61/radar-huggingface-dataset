# Rainingstars/SuperNav-Policy

## Resumen

SuperNav-Policy es una política de navegación robótica desarrollada por Rainingstars que predice trayectorias cortas a partir de cuatro vistas RGB sincronizadas y un objetivo puntual relativo. El modelo combina un backbone DINOv2 ViT-S/14 afinado con una cabeza de flow matching condicional y una cabeza de parada (stop), y se distribuye como un checkpoint PyTorch completo (~0,1 GB) correspondiente a la política EMA de la tercera época.

La relevancia del modelo radica en su enfoque de navegación local basada en visión: en lugar de generar una trayectoria determinista, produce N candidatos de 8 pasos mediante integración de flow matching en cuatro pasos, lo que permite diversidad de trayectorias y selección asíncrona mediante BID en el controlador de navegación. Está entrenado y evaluado en el benchmark HabitatGS-Benchmark_localnav del mismo autor.

El modelo utiliza únicamente la observación actual (sin memoria recurrente explícita) y está orientado a robots con cuatro cámaras (frontal, derecha, trasera e izquierda) montadas a 0,60 m sobre el suelo, con un campo de visión horizontal de 92,66°.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone DINOv2 ViT-S/14 + cabeza de flow matching condicional + cabeza de parada |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de navegación con observación única; sin ventana de contexto textual) |
| Tipos de cuantización | No disponible (checkpoint PyTorch fp32/fp16 según el archivo) |
| Idiomas soportados | Inglés (etiqueta `en`; el modelo no procesa texto libre) |
| Licencia | Project Registration License v1.0 (prl-1.0); backbone DINOv2 bajo Apache 2.0 |
| Formato de pesos | PyTorch (`epoch_03_ema.pt`) |

## Arquitectura y entrenamiento

SuperNav-Policy es una política de navegación basada en visión que procesa cuatro imágenes RGB sincronizadas (frontal, derecha, trasera e izquierda) redimensionadas a 392×224 píxeles, junto con un objetivo relativo expresado en metros (avance y desplazamiento lateral izquierdo respecto a un punto de referencia situado 0,34 m por delante de la base del robot). El backbone es un DINOv2 ViT-S/14 afinado, sobre el que se montan una cabeza de flow matching condicional que genera incrementos de trayectoria y una cabeza de parada que produce una probabilidad única compartida entre candidatos.

La salida son N trayectorias de 8 pasos cada una con tres componentes por paso (traslación del centro del cuerpo en ejes avance/izquierda en el instante de captura e incremento de guiñada en radianes, positivo a la izquierda). La generación de candidatos se realiza mediante integración de flow matching en cuatro pasos. La selección asíncrona de trayectoria (BID) se ejecuta en el controlador de navegación, no en el modelo. El checkpoint distribuido corresponde a la política EMA de la tercera época. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Predicción de trayectorias cortas de navegación (8 pasos) a partir de cuatro vistas RGB y un objetivo relativo en metros.
- Generación de múltiples candidatos de trayectoria mediante flow matching condicional (integración en 4 pasos).
- Estimación de probabilidad de parada (stop) compartida entre candidatos.
- Procesamiento de observaciones visuales de 640×360 RGB con 92,66° de campo de visión horizontal.
- Integración con un controlador de navegación externo para selección asíncrona de trayectoria (BID).
- Ejecución en CPU y GPU mediante PyTorch 2.5+ y torchvision 0.20+.
- No dispone de generación de texto, tool calling, capacidades de agente conversacional ni procesamiento de audio.

## Casos de uso

- Navegación local de robots móviles en interiores: el modelo predice trayectorias de 8 pasos a partir de cuatro vistas RGB, adecuado para robots con configuración de cámaras panorámicas que necesitan evitar obstáculos y alcanzar un objetivo relativo.
- Planificación de movimiento reactiva en entornos simulados: integrado en un controlador que ejecuta selección BID asíncrona, permite reaccionar a cambios en la escena sin necesidad de reconstrucción de mapa global.
- Evaluación de políticas de navegación en benchmarks: el checkpoint sirve como referencia reproducible en HabitatGS-Benchmark_localnav, con ejemplo de inferencia en CPU y salida esperada documentada.
- Robots de servicio con múltiples cámaras: la entrada de cuatro vistas sincronizadas cubre 360° alrededor del robot, útil para plataformas con cámaras frontal, trasera y laterales.
- Investigación en flow matching aplicado a robótica: el modelo ejemplifica el uso de cabezas de flow matching condicional para generar diversidad de trayectorias en lugar de una salida determinista.
- Despliegue en hardware con recursos limitados: el tamaño del repositorio (~0,1 GB) y la disponibilidad de inferencia en CPU con imágenes sintéticas permiten pruebas rápidas sin simulador.
- Integración en pipelines de control con parada condicional: la cabeza de stop permite al controlador detener el robot cuando la probabilidad supera un umbral configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa ~0,1 GB y el backbone es ViT-S/14, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: no especificadas por el autor; por tamaño del modelo, cualquier GPU con al menos 2-4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch 2.5+ con torchvision 0.20+; el paquete incluye el módulo `supernav_policy.predict` con modo `--smoke` para pruebas con imágenes sintéticas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El ejemplo documentado ejecuta 16 muestras en CPU con semilla fija, pero no se reportan tiempos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de navegación robótica basados en flow matching con cuatro vistas RGB y objetivo relativo.

## Limitaciones y advertencias

- El modelo utiliza únicamente la observación actual; no mantiene memoria recurrente explícita del historial de navegación.
- La selección de trayectoria (BID) no forma parte del modelo: el comando de inferencia devuelve los candidatos antes de la selección, que debe implementarse en el controlador.
- Los valores de salida pueden variar ligeramente entre hardware y versiones de software, según advierte el autor.
- La licencia Project Registration License v1.0 (prl-1.0) no es una licencia open source estándar; es necesario revisar sus términos antes de uso comercial. El backbone DINOv2 mantiene Apache 2.0.
- El modelo está etiquetado únicamente para inglés y no procesa texto; las capacidades multilingües no aplican.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación fuera del benchmark del autor.
- El modelo está diseñado para una configuración específica de cámaras (cuatro vistas a 0,60 m de altura, 92,66° HFOV); su uso con otra configuración requeriría validación.
- La primera ejecución descarga el código fuente de DINOv2 desde GitHub; para inferencia offline es necesario configurar `DINOV2_REPO`.

## Enlaces

- Hugging Face: https://huggingface.co/Rainingstars/SuperNav-Policy
- Dataset del benchmark: https://huggingface.co/datasets/Rainingstars/HabitatGS-Benchmark_localnav
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Licencia: LICENSE (en el repositorio del modelo)
- Avisos de terceros: THIRD_PARTY_NOTICES.md (en el repositorio del modelo)
- Licencia DINOv2: DINOv2-LICENSE (en el repositorio del modelo)
