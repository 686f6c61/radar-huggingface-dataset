# siansari/looped-lens-sa

## Resumen

`looped-lens-sa` es un conjunto de pesos de interpretabilidad, no un modelo de lenguaje autónomo. Se trata de la propuesta del equipo SA para el Looped Lens Challenge organizado por NDIF (National Deep Inference Fabric), y funciona como una "lente" (lens) que se aplica sobre el modelo base `thinkingmachines/Inkling-2-Mini`. La lente permite leer, en puntos intermedios del cómputo, el token que el modelo tiene "en mente" durante preguntas de varios pasos.

Técnicamente, la lente consiste en una corrección afín de bajo rango por cada visita a capa del modelo base. Se definen correcciones para las visitas 23, 24, 34, 35, 36, 43, 44, 45, 46 y 47, aunque la entrada del challenge utiliza únicamente las correcciones de las visitas 43 a 47. Cada corrección toma el estado `h` que entra en la visita, lo normaliza con RMSNorm, aplica una transformación de rango 16 y lo decodifica con la normalización final y el `lm_head` del propio modelo base.

El interés del artefacto es de investigación: sirve para estudiar cómo se representan internamente los pasos intermedios de razonamiento en modelos con cómputo recurrente o "looped". No es un modelo generativo utilizable de forma general, y su repositorio no contiene pesos del modelo base ni datos del challenge. La relevancia es acotada al ámbito de interpretabilidad mecanicista y al citado concurso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad: corrección afín de bajo rango por visita a capa, aplicada sobre el modelo base `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 10 correcciones de 2304x16 (A) + 16x2304 (B) + 2304 (c); aproximadamente 0,74 M de parámetros por visita, unos 7,4 M en total |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo base `Inkling-2-Mini`) |
| Tipos de cuantizacion | Pesos almacenados en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Tensores `A`, `B` y `c` en fp16; formato de serialización no especificado en la model card |

## Arquitectura y entrenamiento

La lente opera sobre las visitas 23, 24, 34, 35, 36, 43, 44, 45, 46 y 47 del modelo base. Para cada visita, dado el estado de entrada `h`, se calcula `u = h / rms(h)` y después `u' = u + (u A) B + c`, con `A` de forma (10, 2304, 16), `B` de forma (10, 16, 2304) y `c` de forma (10, 2304). El estado corregido se decodifica con la normalización final y el `lm_head` del modelo base. La dimensión oculta del modelo base es, por tanto, 2304, y el rango de la corrección es 16.

El entrenamiento se realizó sobre aproximadamente 400 prompts escritos por el equipo: búsquedas (lookups), pasos de calendario y aritmética, y preguntas de dos saltos (two-hop). El objetivo es el token intermedio de la pregunta, con una pérdida de softmax muestreado (sampled-softmax) sobre unos 30 000 tokens candidatos. La entrada del challenge emplea solo las correcciones de las visitas 43 a 47. El repositorio no contiene preguntas ni respuestas del challenge.

## Capacidades

- Lectura de estados intermedios: permite decodificar el token que el modelo base tiene "en mente" en visitas concretas de su cómputo.
- Seguimiento de razonamiento multi-paso: diseñada para preguntas de dos saltos, pasos de calendario y aritmética.
- Diagnóstico de cómputo recurrente: útil para estudiar modelos con visitas repetidas a capas (looped).
- No genera texto de forma autónoma: requiere el modelo base `thinkingmachines/Inkling-2-Mini`.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificación.
- Capacidades multilingües: no disponible.
- No incluye modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente sobre activaciones del modelo base para localizar en qué visita emerge el token intermedio de una respuesta multi-paso.
- Auditoría de razonamiento aritmético: usar las correcciones de las visitas 43 a 47 para inspeccionar si el modelo representa correctamente los operandos intermedios en operaciones encadenadas.
- Análisis de preguntas de dos saltos: decodificar estados intermedios y comprobar en qué punto el modelo resuelve la primera entidad antes de la segunda.
- Diagnóstico de cómputo recurrente: comparar las lecturas de distintas visitas para estudiar cómo evoluciona la representación a lo largo de las capas repetidas.
- Reproducción de resultados del Looped Lens Challenge: replicar la entrada del equipo SA sobre el modelo base indicado y contrastar con otras lentes del concurso.
- Docencia y formación: ilustrar en un curso de interpretabilidad cómo se construye una lente lineal de bajo rango y cómo se evalúa con softmax muestreado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la lente en sí ocupa unos pocos megabytes en fp16; el requisito real lo determina el modelo base `Inkling-2-Mini`, cuyas especificaciones no se detallan en la información disponible.
- GPU recomendadas: no disponible para el modelo base; para la lente, cualquier GPU con capacidad suficiente para cargar el modelo base.
- GPU de consumo: no disponible; depende del tamaño y cuantización del modelo base.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante código de investigación que cargue los tensores y los aplique sobre activaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looped-lens-sa | Lente de interpretabilidad sobre Inkling-2-Mini | ~7,4 M (lente) | No disponible | MIT | Hugging Face |
| Otras entradas del Looped Lens Challenge | Lentes de interpretabilidad | No disponible | No disponible | No disponible | No disponible |
| Modelos base tipo Inkling-2-Mini | Modelo de lenguaje | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre lentes comparables ni sobre las especificaciones del modelo base para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no puede usarse para generación de texto, código o conversación sin el modelo base.
- Entrenada con solo unos 400 prompts de dominios concretos (lookups, calendario, aritmética, two-hop); la generalización a otras tareas es incierta.
- La pérdida se calcula sobre unos 30 000 tokens candidatos, no sobre el vocabulario completo, lo que puede sesgar las lecturas hacia ese subconjunto.
- Solo se emplean las correcciones de las visitas 43 a 47 en la entrada del challenge; las demás están presentes pero no forman parte de la evaluación reportada.
- Dependencia estricta del modelo base `thinkingmachines/Inkling-2-Mini` y de su dimensión oculta de 2304; no es portable a otros modelos sin reentrenamiento.
- Riesgo de alucinación: las lecturas intermedias pueden reflejar tokens plausibles pero incorrectos; no deben interpretarse como explicaciones fieles sin validación.
- Licencia MIT: permite uso comercial, pero el repositorio no incluye el modelo base ni datos del challenge, cuyas licencias pueden ser distintas.
- No se documentan sesgos, idiomas soportados ni evaluación de robustez.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/siansari/looped-lens-sa
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- NDIF (National Deep Inference Fabric): no disponible en la información proporcionada
- Looped Lens Challenge: no disponible en la información proporcionada
