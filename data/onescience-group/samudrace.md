# OneScience-Group/SamudrACE

## Resumen

SamudrACE es un modelo acoplado de emulación climática que combina un emulador atmosférico tridimensional con un emulador oceánico tridimensional para reproducir el comportamiento de un modelo climático completo a una fracción de su coste computacional. Lo desarrollan equipos de Ai2, la Universidad de Nueva York, la Universidad de Princeton, NOAA/GFDL, la Universidad de Columbia y colaboradores, y se describe en el artículo arXiv 2509.12490. No es un modelo de lenguaje: es un emulador científico de sistema terrestre.

El repositorio de Hugging Face `OneScience-Group/SamudrACE` es una reproducción de ingeniería independiente de las especificaciones públicas del modelo, publicada bajo licencia Apache 2.0 e integrada en el ecosistema OneScience. El modelo original se entrenó con una simulación de control preindustrial de 200 años del modelo GFDL CM4, y el componente atmosférico sigue el estilo ACE2 mientras que el oceánico sigue el estilo SamudraI.

Su relevancia actual reside en que permite simulaciones climáticas acopladas estables a largo plazo con un coste muy inferior al de los modelos físicos tradicionales, preservando un estado multinivel a resolución lógica de un grado y manteniendo la coherencia entre la atmósfera y el océano mediante el intercambio de SST, hielo marino y flujos superficiales en espacio de estado físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Emuladores neuronales acoplados de atmósfera 3D (estilo ACE2) y océano 3D (estilo SamudraI) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos) |
| Licencia | Apache 2.0 (reproducción); pesos, código y datos originales sujetos a sus propias licencias |
| Formato de pesos | checkpoint PyTorch (`.pt`) |
| Framework | PyTorch |
| Resolución espacial | lógica de un grado, multinivel |
| Canales atmosféricos | 46 |
| Canales oceánicos | 80 |
| Campos totales | 126 |
| Ratio de acoplamiento | 20 pasos atmosféricos por 1 paso oceánico |
| Datos de entrenamiento | simulación de control preindustrial de 200 años de GFDL CM4 |

## Arquitectura y entrenamiento

SamudrACE es un modelo acoplado compuesto por dos emuladores neuronales: un emulador atmosférico tridimensional inspirado en ACE2 y un emulador oceánico tridimensional inspirado en SamudraI. Ambos componentes intercambian variables en espacio de estado físico (temperatura superficial del mar, hielo marino y flujos superficiales) en lugar de hacerlo en espacio latente, lo que favorece la estabilidad de las simulaciones prolongadas y permite diagnosticar la deriva climática del modelo.

El entrenamiento se realizó sobre una simulación de control preindustrial de 200 años del modelo GFDL CM4. El acoplamiento se implementa con una proporción de 20 pasos atmosféricos por cada paso oceánico, y el entrenamiento realiza retropropagación acoplada a través de los 20 pasos atmosféricos y el paso oceánico. La reproducción de OneScience conserva los 126 campos descritos en el artículo, los 46 canales atmosféricos, los 80 canales oceánicos, las coordenadas originales de las teselas y el marcador de cobertura global incompleta. Se han verificado ejecuciones en un solo proceso y en DDP con dos procesos mediante `torchrun`. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO, que en cualquier caso no resultan aplicables a un emulador climático.

## Capacidades

- Emulación de atmósfera tridimensional con 46 canales de salida.
- Emulación de océano tridimensional con 80 canales de salida.
- Simulación climática acoplada estable a largo plazo mediante intercambio de estados físicos.
- Acoplamiento con ratio 20:1 entre pasos atmosféricos y oceánicos.
- Diagnóstico de deriva climática mediante proxies atmosféricos, de calor y de salinidad.
- Emulación climática global con estado multinivel a resolución lógica de un grado.
- Entrenamiento multi-GPU mediante `torchrun` con DDP.
- Ejecución en GPU, DCU (con DTK 25.04.2 o compatible) y CPU para validación de conectividad con configuración de muestra pequeña.
- No soporta tool calling, function calling, razonamiento multi-paso textual ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Simulación climática acoplada: se ejecutan 20 pasos del emulador atmosférico por cada paso del emulador oceánico, permitiendo reproducir la evolución conjunta de atmósfera y océano a un coste muy inferior al de un modelo físico acoplado.
- Diagnóstico de deriva climática: el modelo permite evaluar proxies atmosféricos, de calor y de salinidad para detectar desviaciones sistemáticas respecto al clima de referencia de GFDL CM4, algo crítico antes de usar el emulador en estudios de largo plazo.
- Emulación climática global: al preservar un estado multinivel a resolución lógica de un grado con 126 campos, resulta adecuado para generar trayectorias climáticas de forma masiva en experimentos de sensibilidad.
- Validación de pipelines científicos en ModelScope/OneCode: permite verificar datos estructurados, entrenamiento, inferencia, métricas climáticas y visualización dentro del ecosistema OneScience.
- Entrenamiento distribuido de emuladores climáticos: mediante `torchrun` se pueden lanzar entrenamientos multi-proceso, útil para reproducir y ajustar el modelo con datos propios.
- Prototipado en CPU: con la configuración de muestra pequeña por defecto se puede validar la conectividad y el flujo de datos antes de escalar a GPU o DCU.
- Investigación en acoplamiento atmósfera-océano: el intercambio en espacio de estado físico facilita estudiar la estabilidad numérica y la propagación de errores entre componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU o DCU recomendadas para entrenamiento e inferencia; la CPU solo se contempla para validación de conectividad con la configuración de muestra pequeña.
- Usuarios de DCU deben instalar DTK 25.04.2 o una versión compatible recomendada por OneScience antes de instalar el paquete.
- Entorno GPU: Python 3.11 con `libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12` y `gxx_linux-64=12`.
- Instalación mediante `pip install onescience[earth-gpu]` o `onescience[earth-dcu]` desde el mirror de OneScience.
- Entrenamiento multi-GPU verificado con `torchrun --nproc_per_node=2 --nnodes=1`.
- VRAM estimada: no disponible.
- Modelos de GPU concretos recomendados: no disponible.
- Latencia y throughput: no disponible.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Acoplamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamudrACE | Emulador acoplado atmósfera 3D + océano 3D | Lógica de 1 grado, multinivel | 20 pasos atmósfera : 1 paso océano | Apache 2.0 (reproducción) | Hugging Face (OneScience-Group) |
| ACE2 | Emulador atmosférico | No disponible | No acoplado | No disponible | No disponible |
| SamudraI | Emulador oceánico | No disponible | No acoplado | No disponible | No disponible |
| GFDL CM4 | Modelo climático físico acoplado | Nativa del modelo | Acoplado físicamente | Sujeta a términos de GFDL/NOAA | No disponible |

La comparación cuantitativa de rendimiento frente a ACE2, SamudraI o GFDL CM4 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es una reproducción de ingeniería independiente de las especificaciones públicas; no es la implementación oficial del artículo.
- Los pesos, el código y los datos originales de GFDL CM4 están sujetos a sus propias licencias y términos, distintos de la licencia Apache 2.0 del repositorio.
- El modelo se entrenó exclusivamente con una simulación de control preindustrial de 200 años de GFDL CM4, por lo que su validez fuera de ese régimen climático no está garantizada.
- Riesgo de deriva climática acumulada en simulaciones largas; el propio modelo incluye utilidades de diagnóstico de deriva, lo que sugiere que este fenómeno es una limitación relevante.
- Marcador de cobertura global incompleta: el estado no cubre necesariamente el globo completo, lo que debe tenerse en cuenta al interpretar resultados.
- Idioma: documentación y metadatos únicamente en inglés; no es un modelo multilingüe ni de propósito general.
- No dispone de tool calling, agentes, razonamiento textual ni capacidades de visión o audio.
- No se han publicado datos de benchmarks, latencia ni requisitos de VRAM en la información disponible, lo que dificulta planificar despliegues en producción.
- El número de descargas (24) y de likes (0) indica una adopción muy baja, con escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OneScience-Group/SamudrACE
- Artículo (arXiv): https://arxiv.org/abs/2509.12490
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneScience Skills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneScience Skills en Gitee: https://gitee.com/onescience-ai/oneskills
