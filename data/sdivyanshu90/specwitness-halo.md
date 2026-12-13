# sdivyanshu90/specwitness-halo

## Resumen

SpecWitness Halo es un adaptador LoRA de rango 16 entrenado sobre el modelo Qwen/Qwen3-4B-Instruct-2507 (commit cdbee75f). Lo desarrolla el usuario sdivyanshu90 en el contexto de la competición White Circle Halo. El adaptador resuelve una tarea muy acotada: dado un texto breve con una política de despacho revisada y tres peticiones, genera un array JSON con tres letras que identifican cada resultado conforme a dicha política.

El modelo no es un asistente generalista ni un modelo de razonamiento abierto. Es un componente de un pipeline de verificación de cambios de comportamiento: un intérprete ejecuta el código candidato, un scorer independiente enumera 108 peticiones válidas y comprueba los informes emitidos. El modelo nunca lee el candidato, la función original ni la clave de respuestas, lo que limita su superficie de uso a la generación de etiquetas de resultado.

Su relevancia es acotada y experimental: demuestra cómo un adaptador pequeño (0,3 GB de repositorio) sobre un modelo de 4 mil millones de parámetros puede especializarse en una tarea de dominio restringido con lenguaje controlado, rangos enteros pequeños y decodificación greedy de como máximo 48 tokens nuevos. La licencia Apache 2.0 facilita su reutilización, pero la ausencia de benchmarks públicos y de idiomas declarados limita su evaluación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre las cuatro proyecciones de atención de Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-4B-Instruct-2507 tiene 4 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el adaptador; heredada del modelo base Qwen3-4B-Instruct-2507 (no especificada en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite cuantizaciones estándar, no detalladas) |
| Idiomas soportados | No disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 exclusivamente sobre las cuatro proyecciones de atención del modelo base Qwen/Qwen3-4B-Instruct-2507 (commit cdbee75f17c01a7cc42f958dc650907174af0554). El entrenamiento usó 2.304 ejemplos sintéticos, una pasada con batch size 4, tasa de aprendizaje máxima 0,00010, semilla 73, precisión BF16 y una única GPU RTX PRO 6000. Cada grupo de contratos varía el tratamiento de la igualdad y la prioridad de excepciones simultáneas, y se proporciona el total aritmético de cada petición.

La innovación técnica no está en la arquitectura sino en el diseño del dominio: lenguaje restringido, rangos enteros pequeños y construcción de sondas controladas. La inferencia debe hacerse con decodificación greedy desde el límite del asistente y como máximo 48 tokens nuevos. Existe un adaptador anterior (paso 216) usado para una auditoría de revisores separada, cuyas mediciones asociadas no describen este checkpoint.

## Capacidades

- Generación de un array JSON de tres letras a partir de una política de despacho revisada y tres peticiones.
- Identificación de resultados conforme a una política con reglas de igualdad y prioridad de excepciones simultáneas.
- Operación dentro de un pipeline de verificación con intérprete y scorer independientes.
- Salida estructurada y determinista bajo decodificación greedy con límite de 48 tokens nuevos.
- No soporta tool calling ni function calling de forma declarada.
- No soporta agentes ni razonamiento multi-paso general.
- Capacidades multilingües no declaradas.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Verificación de cambios en políticas de despacho: el adaptador etiqueta los tres resultados esperados de una política revisada, y el intérprete del pipeline comprueba si el código candidato produce una diferencia. Es adecuado porque el dominio está restringido a 108 peticiones válidas enumerables.
- Auditoría de conformidad en sistemas de reglas: dado un contrato con prioridades de excepciones, el modelo genera las letras de resultado que el scorer contrasta con los informes emitidos, detectando desviaciones en la implementación.
- Pruebas de regresión semántica: integrado en CI, el adaptador puede generar etiquetas de referencia para comparar el comportamiento de una función antes y después de un cambio, siempre con revisión humana del resultado.
- Generación de casos de prueba sintéticos: los 2.304 ejemplos de entrenamiento y la estructura de grupos de contratos sirven como plantilla para construir sondas adicionales en dominios con lenguaje controlado.
- Investigación sobre especialización con LoRA: el adaptador es un ejemplo reproducible de cómo un rango 16 sobre cuatro proyecciones basta para una tarea de clasificación estructurada con salida JSON corta.
- Evaluación de pipelines de verificación: sirve para medir la tasa de falsas alarmas del intérprete y del scorer en un conjunto acotado de políticas revisadas, con la advertencia de que tres ejemplos no prueban equivalencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador ocupa 0,3 GB y se suma al modelo base Qwen3-4B-Instruct-2507, que en BF16 requiere del orden de 8 GB y en cuantizaciones de 4 bits alrededor de 2,5-3 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 6000; para inferencia cabe en GPUs consumer con suficiente VRAM para el base, como RTX 4090 o RTX 3090 en cuantización.
- Cabe en GPU consumer: sí, siempre que se cargue el modelo base en una cuantización adecuada; el adaptador en sí es mínimo.
- Opciones de despliegue: PEFT sobre transformers; compatible con vLLM, TGI y llama.cpp solo si se fusiona el adaptador con el base y se convierte al formato correspondiente (no confirmado en la información).
- Latencia y throughput: no disponibles; la decodificación está limitada a 48 tokens nuevos en modo greedy, lo que acota la latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecWitness Halo (este) | Adaptador LoRA sobre 4B | No disponible | Etiquetado JSON de resultados de política | Apache 2.0 | Hugging Face, 47 descargas |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la información | Instrucción generalista | Apache 2.0 | Hugging Face |
| Adaptador anterior paso 216 (mismo autor) | LoRA sobre 4B | No disponible | Auditoría de revisores separada | Apache 2.0 | Hugging Face (rama 88b2288) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento usa datos sintéticos generados por el autor, lo que puede introducir sesgos de diseño en la distribución de contratos.
- Riesgo de alucinación: los errores pueden causar falsas alarmas en el pipeline de verificación; la model card lo advierte explícitamente.
- Limitación fundamental: tres ejemplos no prueban equivalencia entre implementaciones; el modelo no sustituye una demostración formal.
- El modelo no revisa parches arbitrarios; solo opera sobre el formato de política revisada y tres peticiones para el que fue entrenado.
- Idiomas no declarados; el uso fuera del inglés o del lenguaje controlado del dominio no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse la atribución y cumplir las condiciones del modelo base Qwen3-4B-Instruct-2507.
- En producción debe mantenerse una persona responsable de interpretar la política real; el adaptador es un componente auxiliar, no un decisor autónomo.
- Las mediciones del adaptador anterior (paso 216) no describen este checkpoint y no deben reutilizarse.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sdivyanshu90/specwitness-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Commit del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Dataset y runner: https://huggingface.co/datasets/sdivyanshu90/specwitness-halo-data
- Demo (Space): https://huggingface.co/spaces/sdivyanshu90/specwitness-halo
- Código fuente: https://github.com/sdivyanshu90/halo/tree/work/specwitness
- Adaptador anterior (paso 216): https://huggingface.co/sdivyanshu90/specwitness-halo/tree/88b228883b3871100fb36e23dc8ea7c5316b7cfb
