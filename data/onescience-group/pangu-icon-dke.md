# OneScience-Group/Pangu-ICON-DKE

## Resumen

Pangu-ICON-DKE es un repositorio de evaluación determinista, no un modelo de lenguaje ni un modelo meteorológico entrenado. Lo publica OneScience-Group como reproducción de ingeniería del protocolo experimental del artículo "Can Artificial Intelligence-Based Weather Prediction Models Simulate the Butterfly Effect?" (DOI 10.1029/2023GL105747), desarrollado originalmente por equipos del DLR y la LMU de Múnich. Su objetivo es diagnosticar el crecimiento de perturbaciones en las condiciones iniciales de Pangu-Weather frente a ICON mediante mapas de energía cinética diferencial (DKE), medias globales y espectros de número de onda total.

El repositorio no contiene pesos oficiales ni un modelo entrenado: implementa un diagnóstico forward sin parámetros que recorre cinco experimentos con cinco miembros cada uno, 73 pasos horarios, un nivel de 300 hPa y una rejilla global de 721×1440 con protocolo espectral T719. Los datos incluidos son sintéticos y parametrizados, generados de forma perezosa por bloques, y sirven únicamente para validar el flujo de trabajo de ingeniería (inferencia, evaluación y visualización), no para reproducir resultados del artículo.

Es relevante para investigadores en ciencias de la Tierra y AI4S que necesiten un andamiaje reproducible para comprobar particionado multi-GPU, protocolos de datos y generación de diagnósticos espectrales antes de aplicar el pipeline a datos reales de Pangu o ICON. No es un modelo generativo: no produce texto, código ni predicciones meteorológicas operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diagnóstico forward sin parámetros sobre protocolo de evaluación Pangu-Weather / ICON (no es un transformer ni un modelo neuronal entrenado) |
| Parametros totales | 0 (sin parámetros entrenables; el checkpoint solo almacena configuración y estado del protocolo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal de 73 pasos horarios) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (documentación y etiquetas) |
| Licencia | cc-by-4.0 (código del repositorio; pesos oficiales de Pangu e ICON no se redistribuyen y quedan sujetos a sus propias licencias) |
| Formato de pesos | checkpoint PyTorch `.pt` (weight/pangu_icon_dke.pt), solo estado de protocolo; salidas en `.npz` y `.json` |

## Arquitectura y entrenamiento

El repositorio no implementa una arquitectura neuronal propia. Reproduce el protocolo de evaluación del estudio citado: cinco experimentos de perturbación con cinco miembros cada uno, pronósticos de 73 horas, campos a 300 hPa sobre rejilla global 721×1440 y espectros T719. El diagnóstico DKE es una operación determinista y sin parámetros que calcula mapas de energía cinética diferencial, crecimiento horario, compensación de escala y correlación espacial entre experimentos.

No existe etapa de entrenamiento. El script `scripts/train.py` solo verifica el protocolo de datos, el particionado de experimentos y el forward diagnóstico; no crea optimizador, no ejecuta backward y no produce parámetros entrenados. Los datos de entrenamiento son sintéticos y parametrizados, generados por `scripts/fake_data.py` en bloques perezosos, preservando la estructura (5 experimentos × 5 miembros × 73 tiempos × 1 nivel × rejilla 721×1440 × T719) pero sustituyendo los pronósticos reales por parámetros analíticos. No se redistribuyen pesos oficiales de Pangu ni software de ICON.

## Capacidades

- Cálculo de mapas globales de DKE y medias horarias a partir de campos de pronóstico.
- Cálculo de espectros de número de onda total T719 y compensación de escala.
- Diagnóstico del crecimiento de perturbaciones en condiciones iniciales (efecto mariposa) comparando Pangu-Weather e ICON.
- Correlación espacial entre experimentos y análisis de predictibilidad intrínseca.
- Particionado de cinco experimentos sin duplicación mediante `torchrun` en múltiples GPUs.
- Ejecución en entornos ModelScope, OneCode y Hugging Face para validación del flujo completo.
- Generación de artefactos: `result/inference_results.npz`, `result/evaluation/metrics.json`, `result/evaluation/dke_diagnostics.png`.
- Soporte de GPU y DCU (con DTK 25.04.2 o superior); CPU válida para comprobaciones de conectividad con datos sintéticos.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un LLM.

## Casos de uso

- Evaluación del efecto mariposa: comparar el crecimiento de perturbaciones en condiciones iniciales entre Pangu-Weather e ICON usando los cinco experimentos del protocolo, útil para estudiar predictibilidad intrínseca en modelos de IA frente a modelos físicos.
- Diagnóstico DKE y espectral: calcular mapas globales de DKE, crecimiento horario y espectros T719 para verificar que el pipeline reproduce las magnitudes esperadas antes de aplicar datos reales.
- Validación en ModelScope/OneCode: comprobar generación de datos sintéticos, inferencia, evaluación y visualización en esos entornos antes de migrar a producción científica.
- Validación en Hugging Face/OneCode: ejecutar el flujo completo no supervisado de evaluación en entornos alojados para verificar dependencias y rutas de artefactos.
- Comprobación de protocolo multi-GPU: particionar los cinco experimentos sin duplicación con `torchrun --nproc_per_node=8` para validar escalado y sincronización antes de lanzar campañas reales.
- Integración en pipelines AI4S: usar el repositorio como plantilla de referencia para estructurar evaluaciones deterministas de modelos meteorológicos con artefactos estandarizados (npz, json, png).
- Docencia y formación: ilustrar cómo se diseña un protocolo de evaluación reproducible sin entrenamiento, con datos sintéticos y diagnóstico sin parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio indica explícitamente que los resultados con datos sintéticos validan únicamente el flujo de ingeniería y no representan el rendimiento formal del artículo.

## Requisitos de hardware

- GPU o DCU recomendada; CPU suficiente para comprobaciones de conectividad y protocolo con la configuración sintética por defecto.
- DCU: requiere DTK 25.04.2 o superior (o la versión recomendada por OneScience para el clúster).
- GPU: sin requisito de VRAM específico documentado, ya que no hay pesos de modelo; el consumo lo determina el tamaño de los campos sintéticos generados por bloques.
- Despliegue: ejecución directa con Python 3.11 y el paquete `onescience[earth-gpu]` o `onescience[earth-dcu]`; particionado multi-GPU mediante `torchrun`.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño de bloque configurado en `fake_data.py`.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pangu-ICON-DKE | Repositorio de evaluación determinista (sin parámetros) | 0 | no aplica (73 pasos horarios) | cc-by-4.0 | Hugging Face, Gitee, GitHub |
| Pangu-Weather | Modelo meteorológico neuronal (3D Earth-specific transformer) | no disponible en la información | no aplica | sujeta a su proyecto original | Pesos no redistribuidos aquí |
| ICON | Modelo meteorológico físico (no neuronal) | no aplica | no aplica | sujeta a su proyecto original | Software no redistribuido aquí |

La comparación directa con modelos de lenguaje o de propósito general no procede: Pangu-ICON-DKE es un artefacto de evaluación científica, no un modelo generativo.

## Limitaciones y advertencias

- No es un modelo entrenado ni generativo: no produce texto, código, predicciones operativas ni respuestas conversacionales.
- Los datos incluidos son sintéticos y parametrizados; los resultados no representan datos oficiales de Pangu, ICON o ECMWF ni los resultados del artículo.
- No se redistribuyen pesos oficiales de Pangu-Weather ni el software de ICON; su uso queda sujeto a las licencias de sus proyectos originales.
- El checkpoint `weight/pangu_icon_dke.pt` solo almacena configuración y estado del protocolo, no parámetros útiles para inferencia meteorológica real.
- La licencia cc-by-4.0 cubre el código del repositorio, pero no concede derechos sobre los datos o pesos de terceros referenciados.
- Documentación únicamente en inglés; no hay soporte multilingüe.
- Sin benchmarks publicados: no es posible comparar su rendimiento numérico con el estudio original a partir de la información disponible.
- Requiere adaptar `fake_data.py` o sustituir la fuente de datos para trabajar con pronósticos reales, lo que queda fuera del alcance del repositorio tal como se distribuye.

## Enlaces

- Hugging Face: https://huggingface.co/OneScience-Group/Pangu-ICON-DKE
- Paper: https://doi.org/10.1029/2023GL105747
- OneScience en GitHub: https://github.com/onescience-ai/OneScience
- OneScience Skills en GitHub: https://github.com/onescience-ai/oneskills
- OneScience en Gitee: https://gitee.com/onescience-ai/onescience
- OneScience Skills en Gitee: https://gitee.com/onescience-ai/oneskills
- Entorno OneCode: https://web-2069360198568017922-iaaj.ksai.scnet.cn:58043/home
