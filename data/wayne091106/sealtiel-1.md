# Wayne091106/sealtiel-1

## Resumen

Sealtiel-1 es un modelo de clasificación de tokens (token classification) para detección y anonimización de información personal (PII) en texto en chino tradicional e inglés. Lo desarrolla el usuario Wayne091106 y se distribuye bajo una licencia propia, la Sealtiel Community License v1.0. Su propósito es identificar fragmentos de texto que contienen datos personales y decidir, mediante una puntuación de privacidad guiada por política, si deben enmascararse, además de etiquetar tipo, subtipo, propietario, motivo para conservarlos, faceta, rareza y granularidad de cada fragmento.

El modelo parte del encoder jhu-clsp/mmBERT-small (22 capas, 384 dimensiones) y añade una capa CRF BIOES de 77 etiquetas para 19 tipos de entidad, un transformer de dos capas sobre los spans de cada ventana y una memoria de 16 vectores que transporta contexto entre ventanas de 510 tokens. El conjunto ronda los 143 millones de parámetros y se distribuye en formato ONNX (float32, float16 e int8) junto con cabezales y tablas auxiliares, pensado para ejecutarse en CPU y GPU con ONNX Runtime 1.22 o superior.

Es relevante porque aborda un problema práctico de cumplimiento y privacidad en entornos donde el chino tradicional está poco cubierto por los modelos PII habituales, y lo hace con un paquete Python (`sealtiel-1`) que añade validación por reglas y checksums para tarjetas, números de identidad y claves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder mmBERT-small (22 capas, 384 dimensiones) + CRF BIOES de 77 etiquetas + transformer de 2 capas sobre spans + memoria de 16 vectores entre ventanas |
| Parametros totales | Aproximadamente 143 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de hasta 512 tokens (510 tokens por ventana con memoria entre ventanas) |
| Tipos de cuantizacion | float32, float16, int8 (ONNX) |
| Idiomas soportados | Chino tradicional (zh), inglés (en) |
| Licencia | Sealtiel Community License v1.0 (con transición a Apache 2.0 a los 24 meses de cada versión) |
| Formato de pesos | ONNX (`encoder.float32.onnx`, `encoder.float16.onnx`, `encoder.int8.onnx`), `encoder.bin`, `heads.onnx`, `tables.npz` |

## Arquitectura y entrenamiento

El modelo es un encoder tipo transformer basado en jhu-clsp/mmBERT-small, con 22 capas y dimensión oculta de 384. Sobre la salida del encoder se aplica una capa CRF con esquema BIOES de 77 etiquetas que cubre 19 tipos de entidad. Además, un transformer de dos capas procesa los spans detectados dentro de cada ventana y una memoria de 16 vectores mantiene contexto entre ventanas consecutivas de 510 tokens, lo que permite cubrir documentos más largos que la ventana máxima de 512 tokens del encoder.

La salida por span incluye múltiples cabezales: tipo (19 clases), subtipo (114), puntuación de privacidad, puntuación de información personal, motivo para conservar (8), propietario (5), faceta (64), rareza (4), región (9), granularidad (3), un vector de enlace de 64 dimensiones y una frontera extendida. La puntuación de privacidad sigue una política explícita: se enmascaran nombres, datos de contacto, identificadores, salud, finanzas y circunstancias identificativas de personas privadas, mientras que se conservan figuras públicas en su rol público, números oficiales, ejemplos y ficción. La puntuación de información personal es independiente de esa política.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo se distribuye con ONNX Runtime 1.22 o superior y el encoder acepta `input_ids` y `attention_mask` con lote y longitud de hasta 512, devolviendo una representación `hs` de dimensión 384.

## Capacidades

- Detección de información personal (PII) en chino tradicional e inglés mediante clasificación de tokens con esquema BIOES.
- Clasificación jerárquica de entidades: 19 tipos y 114 subtipos.
- Puntuación de privacidad guiada por política y puntuación independiente de información personal.
- Etiquetado de propietario (5 clases), motivo para conservar (8 clases), faceta (64 clases), rareza (4 clases), región (9 clases) y granularidad (3 clases).
- Vector de enlace de 64 dimensiones por span para relacionar entidades.
- Frontera extendida para ajustar los límites de los spans detectados.
- Memoria entre ventanas para mantener contexto en documentos largos.
- Enmascaramiento de texto mediante el paquete `sealtiel-1` (`model.mask(...)`).
- Validación por reglas con checksums para tarjetas, números de identidad y claves, añadida por el paquete Python.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Anonimización de registros médicos en chino tradicional: el modelo detecta nombres, datos de contacto y categorías de salud, y aplica la política de privacidad para enmascarar la información de pacientes privados antes de almacenar o compartir los textos.
- Cumplimiento normativo en atención al cliente: permite preprocesar transcripciones y tickets para eliminar identificadores personales antes de enviarlos a sistemas analíticos o de terceros, aprovechando la ventana de 510 tokens con memoria entre ventanas.
- Redacción de documentos legales y financieros: la puntuación de privacidad y el etiquetado de propietario ayudan a separar datos de personas privadas de números oficiales y figuras públicas, que la política conserva.
- Construcción de pipelines de DLP (prevención de fuga de datos): el modelo clasifica spans con tipo, subtipo y granularidad, lo que permite definir reglas de bloqueo o enmascaramiento por categoría en correos y documentos internos.
- Investigación en privacidad y NLP: el etiquetado de rareza, faceta y vector de enlace facilita estudios sobre identificación de personas y análisis de riesgo de reidentificación en corpus bilingües zh-en.
- Enmascaramiento en aplicaciones de chat o agentes: el paquete `sealtiel-1` expone `model.mask()` para ocultar datos personales en la entrada o salida de conversaciones antes de registrarlas o reenviarlas.
- Validación de datos estructurados embebidos en texto: las reglas con checksums del paquete permiten verificar tarjetas, números de identidad y claves detectados por el modelo antes de decidir su tratamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el encoder tiene unos 143 millones de parámetros; en float16 ocupa aproximadamente 0,3 GB de pesos y en float32 alrededor de 0,6 GB, a lo que se suman los cabezales y tablas auxiliares (el repositorio completo ocupa 0,5 GB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para el encoder en float16; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja con 2 GB o más de VRAM; la variante int8 está pensada para CPU.
- Opciones de despliegue: ONNX Runtime 1.22 o superior (CPU y GPU) y el paquete Python `sealtiel-1` (`pip install sealtiel-1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el modelo se basa en jhu-clsp/mmBERT-small (encoder multilingüe de 22 capas y 384 dimensiones), pero no se ofrecen métricas que permitan compararlo con alternativas de detección de PII.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sealtiel-1 | ~143 M | 512 tokens (ventanas de 510 con memoria) | Sealtiel Community License v1.0 | Hugging Face (ONNX) |
| jhu-clsp/mmBERT-small (modelo base) | No disponible | No disponible | MIT | Hugging Face |
| Alternativas PII para chino tradicional | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No detecta todos los elementos: un apellido acompañado de tratamiento (por ejemplo, 黃伯伯 o 陳小姐) a veces pasa desapercibido.
- Las categorías finas de salud son menos fiables que la decisión de enmascarar; por ejemplo, el lupus puede etiquetarse como neurológico.
- El modelo por sí solo no valida números; el paquete añade reglas con checksums para tarjetas, números de identidad y claves.
- La cuantización int8 altera algunas etiquetas en casos límite.
- La licencia restringe el uso comercial: es gratuito por debajo de 5 millones de dólares de ingresos anuales y 5 millones de usuarios activos mensuales; superar esos límites, ofrecer el modelo como servicio alojado o API, construir un producto de privacidad competidor, incluirlo en un sistema operativo, navegador o plataforma de agentes, o entrenar un modelo competidor requiere una licencia separada.
- Los productos construidos sobre el modelo deben mostrar la marca "Built with Sealtiel 1".
- Cada versión pasa a Apache 2.0 a los 24 meses de su publicación; el texto de la licencia es el que prevalece.
- La licencia cubre también el motor del paquete `sealtiel-1` (`sealtiel/_core`); el resto del paquete es Apache 2.0.
- Solo cubre chino tradicional e inglés; no hay soporte declarado para otros idiomas.
- No se han publicado benchmarks que permitan evaluar su precisión frente a alternativas.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Wayne091106/sealtiel-1
- Licencia: https://huggingface.co/Wayne091106/sealtiel-1/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/Wayne091106/sealtiel-1/blob/main/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Contacto para licencias comerciales: https://huggingface.co/Wayne091106
