# Xlab-Kurumi/Kurumi

## Resumen

Kurumi es un modelo de decisiones de propósito general orientado al dominio financiero, desarrollado por Xlab-Kurumi. Su objetivo declarado es la investigación en comprensión financiera, análisis especializado, transferencia entre tareas y toma de decisiones integrada. La versión actual, G0, es una línea base densa unificada construida sobre el backbone Gemma 4 31B-it de Google DeepMind, con un módulo Readout independiente y configuración de decisión propia.

El modelo se distribuye en formato safetensors con licencia Apache 2.0 y un total de 31.273.088.876 parámetros, lo que lo sitúa en la categoría de 31B densos. La model card está redactada en chino y remite a un repositorio de GitHub para el código y el diseño de investigación, así como a un dataset separado (Kurumi-Data) con los datos de entrenamiento organizados por módulos.

Su relevancia radica en ser un ejemplo de adaptación vertical de un modelo generalista de última generación a un dominio regulado y técnicamente exigente como el financiero, manteniendo trazabilidad de linaje (Gemma 4 31B-it → Karpo-decision-31B → Kurumi G0) y una licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense, basada en el backbone Gemma 4 31B-it con modulo Readout independiente |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con textos de licencia Gemma 4 incluidos para componentes derivados) |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Kurumi G0 es un modelo denso que hereda el backbone de Gemma 4 31B-it a través de Karpo-decision-31B (MachinePulse). Sobre ese backbone se añade un módulo Readout independiente y una configuración de decisión específica del proyecto. La versión G0 corresponde a la fusión de los pesos M3-7500, presentada como línea base de desarrollo unificada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La model card indica que los datos de entrenamiento se almacenan por módulos en el dataset Kurumi-Data y que existe un contrato de datos documentado en el repositorio de GitHub, pero los detalles cuantitativos no están incluidos en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del backbone Gemma 4 31B-it.
- Comprensión y análisis en el dominio financiero, según el objetivo declarado del proyecto.
- Transferencia entre tareas y toma de decisiones integrada mediante el módulo Readout y la configuración de decisión.
- Capacidades multilingües: no disponibles en la información proporcionada (la model card está en chino, pero no se especifican idiomas soportados).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Análisis financiero asistido: el modelo puede emplearse para resumir informes trimestrales, extraer métricas clave y generar comentarios analíticos sobre estados financieros, aprovechando su especialización declarada en comprensión financiera.
- Investigación en toma de decisiones: al estar diseñado como modelo de decisiones con módulo Readout, es adecuado como banco de pruebas académico para estudiar transferencia entre tareas y evaluación de decisiones en entornos financieros.
- Clasificación y enrutado de documentos financieros: integrado en pipelines de procesamiento documental para categorizar contratos, facturas o informes según su tipo y riesgo.
- Generación de borradores de informes regulatorios: el modelo puede redactar borradores estructurados a partir de datos tabulares, que luego revisa un analista humano, gracias a su ventana de contexto (no especificada) y su enfoque financiero.
- Evaluación comparativa de modelos verticales: sirve como referencia en estudios que comparan adaptaciones de Gemma 4 frente a otros modelos financieros, dado su linaje documentado y licencia permisiva.
- Prototipado de asistentes de análisis de inversión: con licencia Apache 2.0, puede desplegarse en entornos de investigación y prototipos comerciales sin restricciones copyleft, siempre que se respeten los avisos de licencia de los componentes Gemma 4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27B parámetros en precisión completa (bf16/fp16) se requieren aproximadamente 62,5 GB de VRAM solo para pesos; en cuantización de 8 bits, en torno a 31-35 GB; en 4 bits, aproximadamente 16-20 GB (estimaciones basadas en el tamaño de parámetros, no en datos publicados).
- GPU recomendadas: para precisión completa, A100 80 GB, H100 80 GB o configuraciones multi-GPU; para cuantización 8 bits, A100 40 GB o L40S; para cuantización 4 bits, RTX 4090 (24 GB) o RTX A6000 (48 GB).
- Cabe en GPU de consumo: sí, en cuantizaciones de 4 bits en tarjetas con 24 GB o más (RTX 4090, RTX 3090).
- Opciones de despliegue: no se especifican en la información disponible; por formato safetensors y arquitectura basada en Gemma, serían aplicables frameworks estándar como vLLM, TGI o llama.cpp tras conversión a GGUF, aunque esto no está confirmado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kurumi G0 | 31,27B (denso) | No disponible | Apache 2.0 | Adaptación financiera sobre Gemma 4 31B-it con modulo Readout |
| Gemma 4 31B-it | ~31B (denso) | No disponible | Gemma License | Modelo base generalista de Google DeepMind |
| Karpo-decision-31B | ~31B (denso) | No disponible | No disponible | Modelo intermedio de MachinePulse del que deriva Kurumi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles explícitamente; al derivar de Gemma 4 y de un dataset financiero propio, puede heredar sesgos del backbone y del corpus de entrenamiento, no documentados.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni tasas de alucinación; en dominio financiero, cualquier salida debe validarse por un profesional.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados en la información disponible.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero incluye textos de licencia Gemma 4 y NOTICE de terceros; es necesario revisar y cumplir las obligaciones de los componentes derivados antes de uso comercial.
- Caveats para producción: el modelo tiene 12 descargas y 0 likes en el Hub, lo que indica un proyecto en fase temprana de investigación; la model card remite a revisiones fijadas (G0 o commit concreto) para reproducibilidad, y `main` puede cambiar. No hay benchmarks publicados que respalden su rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xlab-Kurumi/Kurumi
- Revisión G0: https://huggingface.co/Xlab-Kurumi/Kurumi/tree/G0
- Commit fijado: https://huggingface.co/Xlab-Kurumi/Kurumi/commit/2dded11e340c27fd9b43454209c170a133e3bed1
- Repositorio GitHub del proyecto: https://github.com/sjyinzju/Kurumi
- Manifiesto de la versión G0: https://github.com/sjyinzju/Kurumi/blob/main/releases/G0.yaml
- Guía de colaboración del modelo: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/CONTRIBUTING.md
- Guía de colaboración del código: https://github.com/sjyinzju/Kurumi/blob/main/CONTRIBUTING.md
- Dataset Kurumi-Data: https://huggingface.co/datasets/Xlab-Kurumi/Kurumi-Data
- Contrato de datos: https://github.com/sjyinzju/Kurumi/blob/main/docs/data-contract.md
- Modelo base Karpo-decision-31B: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Modelo upstream Gemma 4 31B-it: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache 2.0: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/NOTICE
- Licencia Gemma 4: https://huggingface.co/Xlab-Kurumi/Kurumi/blob/main/licenses/Gemma-4-LICENSE
