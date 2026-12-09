# OneScience-Group/Samudra

## Resumen

Samudra es un emulador global del océano desarrollado por el equipo M2LInES, diseñado para reproducir la evolución del modelo de circulación oceánica OM4 (NOAA/GFDL) mediante una red neuronal profunda. En lugar de ejecutar el costoso modelo físico, Samudra predice estados oceánicos globales en una rejilla de aproximadamente un grado de resolución con un paso temporal de cinco días, lo que permite acelerar simulaciones climáticas de forma sustancial.

La arquitectura se basa en ConvNeXt aplicada a un tensor de 77 canales de estado pronóstico y 4 canales de forzamiento de frontera, siguiendo el protocolo definido en el artículo original publicado en Geophysical Research Letters (DOI 10.1029/2024GL114318). El repositorio de OneScience-Group es una reproducción independiente del trabajo original, empaquetada con scripts de entrenamiento, inferencia y visualización.

Este modelo es relevante para la comunidad de ciencias de la Tierra porque demuestra que los emuladores neuronales pueden sustituir a modelos numéricos de alta complejidad en tareas de pronóstico oceánico y experimentación climática, reduciendo el coste computacional. No obstante, conviene señalar que los pesos entrenados aún no están publicados en el repositorio y que el modelo no es un modelo de lenguaje: no procesa texto ni mantiene conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 77 canales de estado y 4 de forzamiento sobre rejilla de ~1 grado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en la documentacion; el modelo no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch); checkpoints en `data/checkpoints/model_bak.pth` |

## Arquitectura y entrenamiento

Samudra emplea una red convolucional de tipo ConvNeXt que opera sobre campos oceánicos estructurados en rejilla, no sobre secuencias de texto. La entrada combina 77 canales de estado pronóstico con 4 canales de forzamiento de frontera, y el modelo produce el estado oceánico global tras un paso temporal de cinco días, lo que permite realizar despliegues autorregresivos (rollouts) sobre múltiples pasos.

El entrenamiento se realiza sobre datos generados por el modelo OM4 de NOAA/GFDL, distribuidos a través del dataset M2LInES/Samudra-OM4, que debe convertirse al formato NPZ nativo del repositorio. El repositorio incluye un script `scripts/fake_data.py` para generar datos sintéticos de validación del pipeline (no aptos para evaluación científica). Se soporta entrenamiento en una GPU (`scripts/train.py`) y multi-GPU con `torchrun` y DistributedDataParallel. No se detalla en la informacion disponible el número de tokens ni la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Emulación de la evolución del estado oceánico global sobre rejilla de ~1 grado con paso temporal de 5 días.
- Pronóstico autorregresivo de múltiples pasos mediante rollouts sucesivos.
- Procesamiento de 77 canales de estado pronóstico y 4 canales de forzamiento de frontera.
- Entrenamiento y ajuste sobre datos OM4 en formato NPZ.
- Inferencia por lotes con salida en NPZ y visualización de mapas de pronóstico y perfiles de temperatura.
- Entrenamiento distribuido multi-GPU con PyTorch DistributedDataParallel.
- Ejecución en GPU, DCU (con DTK 25.04.2 o superior) y CPU para validación de conectividad.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües.

## Casos de uso

- Simulación oceánica global: entrenar el emulador sobre datos OM4 siguiendo el protocolo de 77 canales de estado y 4 de forzamiento para reproducir la circulación oceánica a escala global con un coste muy inferior al del modelo físico.
- Pronóstico estacional acelerado: ejecutar rollouts autorregresivos de cinco días para generar proyecciones de temperatura y salinidad a medio plazo, útiles en estudios de variabilidad climática.
- Validación rápida en local: usar el fixture sintético generado con `scripts/fake_data.py` para comprobar que el pipeline de entrenamiento, inferencia y visualización funciona antes de lanzar experimentos con datos reales.
- Investigación en emuladores neuronales: servir como base reproducible para comparar arquitecturas convolucionales frente al modelo numérico OM4 en tareas de forecasting oceánico.
- Generación de mapas y perfiles para comunicación científica: el script `scripts/result.py` produce `forecast_maps.png` y `temperature_profile.png`, aprovechables en informes y publicaciones.
- Entrenamiento distribuido en clústeres: lanzar `torchrun --nproc_per_node=8 scripts/train.py` para escalar el ajuste del emulador en entornos multi-GPU o con aceleradores DCU.
- Integración en flujos AI4S: ejecutar el paquete en el entorno OneCode o ModelScope para prototipado rápido sin gestionar manualmente dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU o DCU recomendadas; la CPU solo es apta para importación y verificación de conectividad a pequeña escala.
- Usuarios de DCU deben instalar DTK 25.04.2 o superior (o la versión recomendada por OneScience para su clúster).
- Entorno Python 3.11 con `onescience[earth-gpu]` o `onescience[earth-dcu]`; se soporta instalación con `uv`.
- Entrenamiento multi-GPU mediante `torchrun` con DistributedDataParallel (el ejemplo de la model card usa 8 procesos).
- VRAM estimada para inferencia: no disponible.
- GPU concretas recomendadas (A100, H100, RTX 4090, etc.): no disponible.
- Opciones de despliegue: scripts propios de PyTorch (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion / paso temporal | Licencia | Pesos disponibles |
|---|---|---|---|---|
| Samudra (esta ficha) | Emulador oceánico ConvNeXt | ~1 grado / 5 dias | Apache 2.0 | Anunciados, aun no publicados |
| OM4 (NOAA/GFDL) | Modelo numerico de circulacion oceanica | Malla nativa OM4 | no disponible | Modelo fisico, no pesos neuronales |
| Emuladores neuronales de clima comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre Samudra y alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos entrenados aún no están publicados: el repositorio indica que se subirán "pronto", por lo que la inferencia con pesos reales no es posible todavía.
- El repositorio es una reproducción independiente del artículo original, no la implementación oficial de M2LInES.
- El fixture sintético (`scripts/fake_data.py`) no es válido para evaluación científica; solo sirve para validar el pipeline.
- El modelo no es un modelo de lenguaje: no procesa texto, no soporta conversación, tool calling ni agentes.
- Riesgo de deriva en rollouts autorregresivos largos: los emuladores neuronales acumulan error paso a paso; no se documenta en la información disponible el comportamiento a largo plazo.
- Sesgos y limitaciones de dominio: el emulador está entrenado exclusivamente sobre la distribución de OM4 y puede no generalizar a regímenes climáticos fuera de esa distribución.
- La licencia Apache 2.0 permite uso comercial, pero la precisión científica del emulador debe validarse de forma independiente antes de cualquier aplicación operativa.
- No se documentan métricas de sesgo, calibración ni incertidumbre en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneScience-Group/Samudra
- Dataset de entrenamiento: https://huggingface.co/datasets/M2LInES/Samudra-OM4
- Paper: https://doi.org/10.1029/2024GL114318
- Repositorio OneScience en GitHub: https://github.com/onescience-ai/OneScience
- Repositorio OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- Repositorio de skills en GitHub: https://github.com/onescience-ai/oneskills
- Repositorio de skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
