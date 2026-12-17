# RuFlect/LangGap-InternW0-Delta-LDS

## Resumen

LangGap-InternW0-Delta-LDS es una política de robótica (policy) publicada por RuFlect, consistente en un ajuste fino del modelo base InternRobotics/InternW0-Delta-Libero mediante Linear Decodability Supervision (LDS). Corresponde al paso de entrenamiento 1469 y se trata de la política "all-train" empleada en la evaluación principal del benchmark del proyecto LangGap. El modelo está orientado a la generación de acciones para manipulación robótica en el entorno LIBERO.

El modelo se distribuye como un checkpoint de inferencia (`internw0_delta_libero.pt`) que debe cargarse en el runtime upstream de InternW0-Delta LIBERO, junto con `dataset_stats.json` y `native_config.yaml`. Depende de dos activos congelados: Wan-AI/Wan2.2-TI2V-5B y Alibaba-DAMO-Academy/RynnBrain1.1-2B. Su relevancia radica en que implementa una técnica de supervisión (LDS) orientada a mejorar el seguimiento de instrucciones en world action models, un problema conocido como "language gap" en políticas robóticas.

El repositorio ocupa 12,4 GB e incluye parámetros de inferencia y ficheros de soporte, sin estado del optimizador ni cachés de entrenamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica basada en el runtime InternW0-Delta LIBERO; componentes congelados Wan2.2-TI2V-5B y RynnBrain1.1-2B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`internw0_delta_libero.pt`) |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectónicos completos en la información proporcionada. El modelo es un ajuste fino de InternRobotics/InternW0-Delta-Libero, una política para el benchmark LIBERO, y depende de los activos congelados Wan-AI/Wan2.2-TI2V-5B y Alibaba-DAMO-Academy/RynnBrain1.1-2B. La innovación técnica destacable es la Linear Decodability Supervision (LDS), una forma de supervisión auxiliar que se aplica durante el entrenamiento para mejorar el seguimiento de instrucciones en world action models.

El checkpoint corresponde al paso 1469 de entrenamiento y utiliza todas las escenas de supervisión de localización disponibles; la model card advierte explícitamente de que no representa un split de entrenamiento con escenas retenidas (held-out). Las cabezas auxiliares LDS se descartan en inferencia. No se proporcionan datos sobre número de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de acciones para manipulación robótica en el entorno LIBERO.
- Seguimiento de instrucciones en lenguaje natural dentro de world action models (objetivo declarado de LDS).
- Inferencia en el runtime upstream de InternW0-Delta LIBERO, con ajustes nativos de cámara, memoria y códec de acciones.
- Supervisión auxiliar de localización (LDS) durante el entrenamiento; las cabezas LDS no se usan en inferencia.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de referencia en el benchmark LangGap: esta es la política "all-train" usada en la evaluación principal, por lo que sirve como punto de comparación reproducible frente a la política RoboTwin-IF y la de generalización con escenas retenidas.
- Investigación sobre seguimiento de instrucciones en robótica: permite reproducir y analizar el efecto de Linear Decodability Supervision sobre el "language gap" en políticas de acción.
- Manipulación robótica en LIBERO: ejecución de tareas de manipulación con el runtime nativo de InternW0-Delta, manteniendo los ajustes de cámara, memoria y códec de acciones.
- Reproducción de experimentos del paper: el repositorio incluye `model-release.json` con la identidad del checkpoint, el paso de entrenamiento y la procedencia, lo que facilita la trazabilidad en estudios comparativos.
- Integración en pipelines de investigación con activos congelados: al depender de Wan2.2-TI2V-5B y RynnBrain1.1-2B, encaja en entornos donde esos modelos ya están desplegados y se quiere evaluar una política derivada.
- Auditoría de releases de modelos robóticos: `SHA256SUMS` y `model-release.json` permiten verificar la integridad de los ficheros y la procedencia del checkpoint en entornos de producción o revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 12,4 GB, pero no se detalla el desglose entre pesos y activos congelados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime upstream de InternW0 (https://github.com/InternRobotics/InternW0) con el checkpoint `internw0_delta_libero.pt`, `dataset_stats.json` y `native_config.yaml`; requiere los activos congelados Wan-AI/Wan2.2-TI2V-5B y Alibaba-DAMO-Academy/RynnBrain1.1-2B.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LangGap-InternW0-Delta-LDS | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (RuFlect) |
| InternRobotics/InternW0-Delta-Libero (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Política RoboTwin-IF de LangGap | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Política de generalización con escenas retenidas de LangGap | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos cuantitativos para establecer una comparativa de rendimiento entre estas variantes.

## Limitaciones y advertencias

- El checkpoint no representa un split de entrenamiento con escenas retenidas: usa todas las escenas de supervisión de localización disponibles, por lo que no debe interpretarse como evidencia de generalización a escenas no vistas.
- Es una política específica del benchmark LIBERO y del runtime InternW0-Delta; no es un modelo de propósito general.
- Requiere los activos congelados Wan2.2-TI2V-5B y RynnBrain1.1-2B, lo que condiciona el despliegue y el consumo de recursos.
- Las cabezas auxiliares LDS se descartan en inferencia; su presencia en el entrenamiento no implica que estén disponibles en producción.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero los activos congelados de terceros pueden tener sus propias condiciones que deben revisarse.
- El repositorio no incluye estado del optimizador ni cachés de entrenamiento, por lo que no es apto para reanudar el entrenamiento directamente.

## Enlaces

- Hugging Face: https://huggingface.co/RuFlect/LangGap-InternW0-Delta-LDS
- Modelo base: https://huggingface.co/InternRobotics/InternW0-Delta-Libero
- Implementación upstream InternW0: https://github.com/InternRobotics/InternW0
- Código LDS: https://github.com/RuFlect-Intelligence/Linear-Decodability-Supervision
- Paper: https://arxiv.org/abs/2611.27401
- Activo congelado Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Activo congelado RynnBrain1.1-2B: https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain1.1-2B
