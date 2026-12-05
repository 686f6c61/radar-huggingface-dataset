# QianqianTech/custos-1.0-mlx

## Resumen

custos 1.0 (MLX) es un ajuste fino del modelo Qwen3.5-9B de Alibaba, publicado por QianqianTech bajo licencia Apache-2.0. Está especializado en ciberseguridad para escenarios de operación de seguridad en entornos gubernamentales y empresariales: análisis de amenazas, trazabilidad de ataques, análisis de vulnerabilidades, auditoría de cumplimiento y asistencia en respuesta a incidentes. El repositorio contiene los pesos en formato MLX de 16 bits, pensados para su ejecución en Apple Silicon mediante la librería `mlx_lm`.

Se trata de un modelo de 9.000 millones de parámetros con arquitectura transformer densa, heredada íntegramente del base Qwen3.5-9B, sobre el que se ha realizado un entrenamiento adicional de dominio. No se documentan en la información disponible ni el número de tokens de entrenamiento, ni la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Su relevancia actual radica en dos factores: por un lado, la escasez de modelos abiertos especializados en ciberseguridad con licencia permisiva; por otro, la disponibilidad de pesos nativos para MLX, que permite desplegar el modelo en equipos Mac con chip de la serie M sin necesidad de GPU dedicada. El autor mantiene además un repositorio paralelo con pesos BF16 para vLLM y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.5-9B) |
| Parametros totales | 9.000 millones (aproximado, segun modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos MLX de 16 bits en este repositorio; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX (16 bits); BF16 disponible en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura transformer del Qwen3.5-9B, sin modificaciones estructurales documentadas. El ajuste fino se orienta a un dominio vertical concreto: la operación de seguridad. La model card enumera las áreas de entrenamiento (análisis de logs y alertas, reconstrucción de cadenas de ataque, interpretación de vulnerabilidades, cumplimiento normativo y respuesta a incidentes), pero no detalla el volumen de datos, la proporción entre datos sintéticos y reales, ni el proceso de alineación posterior.

No se documentan innovaciones técnicas específicas del ajuste, como decodificación especulativa, atención lineal o modos de razonamiento extendido. La única particularidad técnica relevante es la distribución en formato MLX, que permite aprovechar la memoria unificada de los chips Apple Silicon y ejecutar el modelo con `mlx_lm` de forma nativa.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Análisis asistido de logs y alertas de seguridad, con interpretación de eventos y priorización de hallazgos.
- Reconstrucción de cadenas de ataque y correlación de indicadores de compromiso.
- Explicación de vulnerabilidades y evaluación de su impacto potencial.
- Redacción de materiales de auditoría y autoevaluación de cumplimiento normativo.
- Generación de recomendaciones de respuesta y resúmenes post-incidente.
- Soporte de conversación multi-turno mediante la interfaz de `mlx_lm.server`.
- No se documenta soporte de tool calling, function calling, capacidades de agente autónomo, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de alertas SOC: el modelo recibe el texto de una alerta y su contexto de log para clasificar su severidad, descartar falsos positivos y proponer los siguientes pasos de investigación, aprovechando su entrenamiento específico en interpretación de eventos de seguridad.
- Análisis de vulnerabilidades: dado el identificador y la descripción de un CVE, el modelo genera un resumen del vector de ataque, los sistemas afectados y las mitigaciones recomendadas, útil para equipos sin analistas dedicados a esta tarea.
- Redacción de informes de incidente: a partir de una cronología de eventos, el modelo produce un borrador estructurado con causa raíz, impacto y acciones de remediación, reduciendo el tiempo de documentación posterior a un incidente.
- Asistencia en auditoría de cumplimiento: el modelo ayuda a mapear controles internos frente a marcos normativos y a redactar la justificación de cada control, adecuado para equipos de cumplimiento en entornos regulados.
- Formación y simulación: generación de escenarios de ataque y preguntas de evaluación para entrenar a analistas junior, con explicaciones detalladas de cada fase de la cadena de ataque.
- Despliegue local en estaciones de trabajo Mac: gracias a los pesos MLX, un analista puede ejecutar el modelo en un MacBook con chip M-series sin enviar datos sensibles de seguridad a servicios en la nube, lo que resulta relevante en entornos con requisitos de confidencialidad.
- Enriquecimiento de tickets de soporte de seguridad: el modelo resume y clasifica consultas entrantes de usuarios internos, derivando las que requieren escalado a un analista humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos de 16 bits ocupan aproximadamente 18 GB en disco (el repositorio completo pesa 12,6 GB, lo que sugiere una distribución de pesos compatible con cuantización parcial o pesos ya compactados; el dato exacto no está disponible). Para inferencia en 16 bits se recomienda disponer de al menos 20-24 GB de memoria unificada.
- Apple Silicon: el formato MLX está diseñado para chips M1, M2, M3 y M4. Un Mac con 24 GB o más de memoria unificada (M2 Pro en adelante, o M1 Max/M2 Max/M3 Max) es el entorno natural de ejecución.
- GPU dedicadas: para los pesos BF16 del repositorio paralelo, se requiere una GPU con al menos 24 GB de VRAM, como una RTX 4090, A100 40 GB o H100.
- Despliegue: `mlx_lm.server` en macOS para este repositorio; vLLM o Transformers para la variante BF16.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| custos 1.0 (MLX) | 9B (aprox.) | No disponible | Ciberseguridad | Apache-2.0 | MLX safetensors |
| Qwen3.5-9B (base) | 9B (aprox.) | No disponible | Generalista | Apache-2.0 | Safetensors, GGUF |
| Modelos abiertos de ciberseguridad de tamano similar | No disponible | No disponible | Ciberseguridad | Variable | Variable |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de custos 1.0 frente a su modelo base ni frente a otras alternativas especializadas. La comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en chino e inglés; no se documenta soporte de castellano ni de otros idiomas.
- No se han publicado evaluaciones de sesgo, robustez ni tasas de alucinación; en un dominio crítico como la ciberseguridad, una recomendación errónea puede tener consecuencias operativas graves.
- La model card indica explícitamente que el modelo es una ayuda para el análisis y la redacción de materiales, y que no sustituye el escaneo real, la respuesta a incidentes ni las conclusiones de cumplimiento. Cualquier salida debe ser validada por un profesional.
- No se documenta el proceso de alineación ni las medidas de seguridad aplicadas durante el ajuste fino, por lo que el riesgo de respuestas inseguras o de contenido operativo peligroso no está cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no declara la titularidad del desarrollo ni políticas de versión comercial o certificaciones, lo que conviene verificar antes de integrarlo en un producto.
- El repositorio MLX está limitado a Apple Silicon; para otros entornos es necesario acudir al repositorio BF16 paralelo.
- No se dispone de información sobre la longitud de contexto efectiva, lo que impide garantizar el procesamiento de logs o documentos extensos.

## Enlaces

- Repositorio Hugging Face (MLX): https://huggingface.co/QianqianTech/custos-1.0-mlx
- Repositorio Hugging Face (BF16, vLLM/Transformers): https://huggingface.co/QianqianTech/custos-1.0
- Repositorio ModelScope: https://modelscope.cn/models/QianqianTech/custos-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
