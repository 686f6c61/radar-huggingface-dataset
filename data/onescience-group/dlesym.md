# OneScience-Group/DLESyM

## Resumen

DLESyM (Deep Learning Earth System Model) es un modelo de sistema terrestre que acopla de forma asíncrona módulos de atmósfera y océano basados en aprendizaje profundo para simulaciones climáticas libres de larga duración y diagnóstico de precipitación. Lo desarrolla un equipo de investigación en ciencias de la atmósfera y aprendizaje automático, y esta ficha corresponde a una reproducción de ingeniería independiente publicada por OneScience-Group. El modelo aborda el coste computacional de los modelos climáticos acoplados tradicionales, sustituyendo componentes físicos por redes neuronales que permiten rollouts estables a menor coste.

La arquitectura se basa en módulos U-Net: DLWP (atmosférico), DLOM (oceánico) y un módulo de precipitación, entrenados conjuntamente con campos ERA5, OLR de ISCCP y SST del periodo 1983-2017. El acoplamiento es asíncrono, lo que permite ejecutar los módulos con distintas frecuencias temporales y mantener la estabilidad en simulaciones prolongadas.

Es relevante porque demuestra que un sistema terrestre puramente basado en deep learning puede reproducir el clima observado y analizar variabilidad interna (ENSO, monzones, modos anulares) con un coste muy inferior al de los modelos numéricos acoplados. El repositorio de Hugging Face no incluye pesos: solo configuraciones y scripts de entrenamiento, inferencia y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (módulos DLWP atmosférico, DLOM oceánico y módulo de precipitación, acoplados asíncronamente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal definida por los ciclos de acoplamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (documentación y metadatos; el modelo opera sobre campos físicos, no texto) |
| Licencia | Apache 2.0 (repositorio de reproducción); pesos y código originales sujetos a sus propias licencias |
| Formato de pesos | no incluidos en el repositorio; pesos oficiales en el repositorio GitHub de los autores |

## Arquitectura y entrenamiento

DLESyM combina tres módulos neuronales: DLWP para la atmósfera, DLOM para el océano y un módulo específico de precipitación. Cada uno se implementa como una U-Net que mapea estados del sistema en pasos temporales sucesivos. El acoplamiento es asíncrono: los módulos intercambian información con frecuencias distintas, lo que reduce el coste y mejora la estabilidad de los rollouts largos frente a un acoplamiento síncrono.

El entrenamiento utiliza campos de reanálisis ERA5, radiación de onda larga saliente de ISCCP y temperatura superficial del mar (SST) para el periodo 1983-2017. La optimización es conjunta sobre los tres módulos, de modo que el módulo de precipitación aprende a diagnosticar precipitación acumulada a partir de los estados atmosféricos generados. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). El repositorio de OneScience proporciona scripts de entrenamiento con soporte multi-GPU mediante `torchrun` y una configuración de smoke test sobre CPU.

## Capacidades

- Simulación climática libre de larga duración con rollouts atmósfera-océano estables.
- Análisis de variabilidad climática interna: ENSO, monzones y modos anulares.
- Diagnóstico de precipitación acumulada a partir de estados atmosféricos.
- Acoplamiento asíncrono atmósfera-océano con módulos entrenados conjuntamente.
- Entrenamiento multi-GPU y multi-proceso mediante `torchrun`.
- Evaluación con diagnósticos de deriva (drift) tras cuatro ciclos de acoplamiento en inferencia.
- Ejecución en GPU, DCU (aceleradores con DTK 25.04.2) y CPU para validación de conectividad.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje: es un modelo de simulación física.

## Casos de uso

- Simulación climática de larga duración: ejecutar rollouts acoplados atmósfera-océano durante décadas simuladas para estudiar la evolución del clima actual, aprovechando la estabilidad del acoplamiento asíncrono.
- Análisis de ENSO: generar trayectorias largas y analizar la periodicidad e intensidad de El Niño-Oscilación del Sur en la variabilidad interna simulada.
- Estudio de monzones: simular ciclos anuales y evaluar la estacionalidad y las anomalías de precipitación monzónica con el módulo de diagnóstico.
- Análisis de modos anulares: caracterizar patrones de variabilidad extratropical (por ejemplo, NAO o SAM) en simulaciones de clima actual.
- Diagnóstico de precipitación: alimentar estados atmosféricos simulados o reanalizados y obtener precipitación acumulada para comparación con observaciones.
- Validación de pipelines de ciencia climática: usar los scripts de entrenamiento, inferencia y evaluación del repositorio para verificar datos, métricas climáticas y visualización antes de escalar a producción.
- Experimentos de sensibilidad y benchmarking de modelos neuronales del clima: comparar la deriva y las métricas de un sistema puramente deep learning frente a modelos numéricos acoplados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU o DCU recomendados para entrenamiento e inferencia; la CPU solo soporta la configuración de smoke test por defecto.
- DCU: requiere DTK 25.04.2 o versión compatible recomendada por OneScience, con el extra `onescience[earth-dcu]`.
- GPU: instalación mediante `onescience[earth-gpu]`, con Python 3.11 y toolchain GCC 12 (`libstdcxx-ng=12`, `libgcc-ng=12`, `gcc_linux-64=12`, `gxx_linux-64=12`).
- Entrenamiento multi-GPU con `torchrun --standalone --nproc_per_node=N scripts/train.py`.
- VRAM estimada: no disponible (la model card no especifica tamaño de los módulos ni resolución de los campos).
- Modelos de GPU concretos (A100, H100, RTX 4090): no disponibles en la información proporcionada.
- Opciones de despliegue: scripts propios del repositorio (`scripts/train.py`, `scripts/inference.py`, `scripts/result.py`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Acoplamiento | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DLESyM (esta ficha) | U-Net acoplada atmósfera-océano | Asíncrono | ERA5, ISCCP OLR, SST (1983-2017) | Apache 2.0 (reproducción) | Configuraciones y scripts en HF; pesos en GitHub de los autores |
| Modelos numéricos acoplados (p. ej. CESM, ECMWF IFS acoplado) | Físicos | Síncrono | Física y asimilación | Varía | Estándar en centros climáticos |
| Modelos neuronales atmosféricos individuales (p. ej. FourCastNet, GraphCast) | Red neuronal atmosférica | No acoplado al océano | Reanálisis | Varía | Públicos |

La comparación cuantitativa con alternativas concretas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio de Hugging Face no incluye pesos (`weight/` vacío): es una reproducción de ingeniería, no el modelo entrenado listo para usar.
- Los pesos y el código originales están sujetos a sus propias licencias y términos, distintos de la Apache 2.0 del repositorio de reproducción.
- Entrenado con datos de 1983-2017: no cubre escenarios de cambio climático futuro ni periodos fuera de ese rango sin reentrenamiento o validación adicional.
- Sesgos potenciales derivados de ERA5 e ISCCP: errores sistemáticos de reanálisis y observaciones pueden propagarse a las simulaciones.
- Riesgo de deriva en rollouts muy largos; la evaluación reportada se limita a cuatro ciclos de acoplamiento en inferencia.
- Idioma y documentación únicamente en inglés; no hay soporte multilingüe.
- No es un modelo de lenguaje: no admite tool calling, agentes ni generación de texto.
- Para producción climática se requiere validación independiente de métricas y estabilidad; la model card no aporta cifras de benchmark.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/DLESyM
- Paper (arXiv): https://arxiv.org/abs/2409.16247
- Código y pesos oficiales: https://github.com/AtmosSci-DLESM/DLESyM
