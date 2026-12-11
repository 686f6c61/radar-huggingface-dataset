# Songkai/kai-skill-lora

## Resumen

kai-skill-lora es una colección de dos adaptadores LoRA publicados por el usuario Songkai sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. No es un modelo completo, sino un par de adaptadores PEFT que especializan el modelo base en dos tareas concretas de generación de contenido: la creación de presentaciones (`slide-creator`) y la generación de informes estructurados (`kai-report-creator`). Cada adaptador produce una representación intermedia (IR o BRIEF) que un renderizador determinista posterior convierte en el artefacto final.

El repositorio separa las responsabilidades en dos subcarpetas: `content`, que escribe la IR para ambas habilidades, y `router`, que clasifica la petición y la dirige a la habilidad correcta, incluyendo el rechazo de solicitudes fuera de alcance. Esta separación permite cargar y descargar adaptadores según la fase del pipeline, aunque en la práctica ambos se usan de forma secuencial.

El interés del proyecto es doble. Por un lado, demuestra que un modelo de 4B parámetros con un adaptador LoRA puede igualar en primera pasada a un modelo profesor mucho mayor (GLM-5.3) cuando este último dispone del contrato completo de la habilidad en el contexto. Por otro, cuantifica con detalle el coste y la latencia de ambas aproximaciones, lo que resulta útil para quien evalúe alternativas locales frente a APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3 |
| Parametros totales | No disponible (adaptadores LoRA; el base Qwen3-4B-Instruct-2507 tiene ~4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; la evaluacion se realizo en 4 bits |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. Sobre él se aplican dos adaptadores LoRA independientes entrenados con QLoRA en una RTX 4090 (los nombres internos de los adaptadores, `4090-qlora-full-v4fix3` y `4090-router-lora-fix1`, así lo indican). Los datos de entrenamiento fueron generados por GLM-5.3, que actúa como profesor, usando el endpoint de codificación de BigModel con temperatura 0.3 y esfuerzo de razonamiento bajo. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal no está en la arquitectura, sino en el contrato de salida: el adaptador `content` aprende a emitir una representación intermedia con formato fijo (IR o BRIEF) que un renderizador determinista convierte después en HTML o en el documento final. El adaptador `router` aprende a clasificar la petición entre las dos habilidades o a rechazarla. El autor documenta que este contrato no emerge de forma espontánea en modelos grandes sin instrucciones explícitas: GLM-5.3 con prompts desnudos obtuvo 0/60 en enrutamiento y 0/52 en IR, mientras que con el contrato completo en contexto alcanzó 60/60 y 45/52. Esto sugiere que la ganancia del ajuste fino consiste en internalizar el formato, no en añadir conocimiento nuevo.

## Capacidades

- Generación de la representación intermedia (IR/BRIEF) para presentaciones (`slide-creator`) e informes estructurados (`kai-report-creator`).
- Enrutamiento de peticiones a la habilidad adecuada, con rechazo explícito de solicitudes fuera de alcance.
- Generación de gráficos en la IR, con sintaxis validada por un validador externo (se documentan fallos concretos en tipos de gráfico ilegales).
- Generación de bloques KPI en informes, aunque con fallos documentados cuando el KPI se escribe como prosa sin cifra real.
- Soporte bilingüe chino-inglés, limitado a los dos idiomas declarados.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio.
- No se documenta un modo de razonamiento explícito ni etiquetas think en la información disponible.

## Casos de uso

- Generación automatizada de presentaciones corporativas: el adaptador `content` recibe un brief textual y emite la IR que el renderizador de `slide-creator` convierte en diapositivas. Es adecuado porque el formato de salida está fijado y validado, lo que reduce la variabilidad frente a pedir HTML directamente a un modelo general.
- Generación de informes estructurados con secciones y gráficos: el adaptador produce el BRIEF que `kai-report-creator` renderiza. Encaja en pipelines donde el informe debe seguir una plantilla estricta y pasar validadores automáticos antes de publicarse.
- Clasificación y enrutamiento en un servicio multi-habilidad: el adaptador `router` decide si una petición corresponde a presentaciones, a informes o a ninguna de las dos, lo que permite montar un endpoint único que derive al trabajador correcto.
- Despliegue local sin dependencia de API: con ~78 s de mediana por caso en una RTX 4090 en 4 bits, el sistema es viable para generación por lotes nocturna o para entornos con requisitos de soberanía del dato, donde no se quiere enviar contenido a un proveedor externo.
- Prototipado de contratos de formato para nuevas habilidades: el par router+content sirve como plantilla para entrenar adaptadores equivalentes sobre otras tareas con salida estructurada, reutilizando el mismo pipeline de validación.
- Evaluación comparativa local frente a API: el repositorio incluye la metodología y los números de la comparación con GLM-5.3, lo que permite reproducir el experimento para decidir entre inferencia local y API en función de coste, latencia y cuota.

## Benchmarks y rendimiento

Evaluación sobre un conjunto reservado de 60 casos, nunca usado en entrenamiento, con la calibración kai-report-creator v1.28.1 y slide-creator v2.34.2.

| Metrica | Este modelo (Qwen3-4B + LoRA) | GLM-5.3, prompts desnudos | GLM-5.3, Skill completo |
|---|---|---|---|
| Enrutamiento | 60/60 | 0/60 | 60/60 |
| IR primera pasada | 46/52 (88,5%) | 0/52 | 45/52 (86,5%) |
| IR tras reparación | No medido (una pasada) | No aplica | 52/52 |
| Slide, nivel estricto | 24/26 | No disponible | 26/26 |
| Slide, validación ordinaria | 26/26 | No disponible | No disponible |
| Report, primera pasada | 20/26 | No disponible | 21/26 |

Datos de coste y latencia medidos el 2026-11-01:

| Metrica | Este modelo (RTX 4090, 4 bits, single-stream) | GLM-5.3 (API) |
|---|---|---|
| Tokens de salida por caso activado | ~1.500 (≈29 enrutamiento + ≈1.500 IR) | ~3.000 |
| Tiempo mediano por caso activado | 77,7 s (2,1 s enrutamiento + 75,6 s IR) | 15,7 s |
| Tokens totales del conjunto | No disponible | 157.153 |
| Coste por llamada | 0 | Coste de API |

El autor advierte que la cercanía observada entre 45/52 y 46/52 no constituye una afirmación de equivalencia estadística, y que el efecto del bucle de reparación en el modelo LoRA no se ha medido.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa ~0,5 GB en el repositorio; el modelo base Qwen3-4B en 4 bits ocupa aproximadamente 2,5-3 GB, por lo que el conjunto cabe holgadamente en GPUs de consumo con 8 GB o más. En fp16 el base requiere unos 8 GB.
- GPU recomendadas: RTX 4090 (usada en la evaluación), A100, H100 para mayor throughput. Cualquier GPU consumer con 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) debería poder ejecutar el modelo en 4 bits.
- Cabe en GPU consumer: sí, en 4 bits con 8 GB o más.
- Opciones de despliegue: transformers + peft (documentado en la model card), y previsiblemente vLLM, TGI o llama.cpp tras fusionar los adaptadores, aunque el autor solo menciona la comparación de stacks de inferencia como trabajo futuro (fase 2).
- Latencia y throughput: mediana de 77,7 s por caso activado en RTX 4090 a 4 bits y single-stream, desglosada en 2,1 s de enrutamiento y 75,6 s de generación de IR. No se documenta throughput agregado ni latencia en otros hardwares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-skill-lora (este) | ~4B (base) + LoRA | No disponible | Adaptador especializado en IR para presentaciones e informes | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | No disponible en la informacion proporcionada | Modelo generalista base | Apache 2.0 | Hugging Face |
| GLM-5.3 | No disponible | No disponible | Modelo profesor, uso vía API | No disponible | API BigModel |

La comparación relevante es frente a GLM-5.3 con el contrato completo: primera pasada casi idéntica (46/52 frente a 45/52), pero GLM-5.3 alcanza 52/52 con una ronda de reparación, mientras que el efecto de reparación en el LoRA no se ha medido. En latencia, la API es unas cinco veces más rápida por caso, pero el modelo local no tiene coste por llamada ni límite de cuota.

## Limitaciones y advertencias

- El adaptador de informes falla de forma persistente en tres casos de semántica de KPI (report-05, 09, 17): escribe el KPI como prosa sin cifra real, y sobrevivió a dos rondas de datos de reparación dirigidos.
- Fallos de sintaxis de gráficos: tipo de gráfico ilegal `type=table` en report-18 y report-26, y bloque de barras sin marcador obligatorio en report-24.
- Dos casos de presentación (slide-01 y slide-09) pasan la validación ordinaria pero son rechazados por la puerta estricta de producción; el autor lo clasifica como problema de la puerta, no del modelo.
- El contrato de formato no emerge sin instrucciones: sin el prompt de habilidad, el modelo base no produce la IR esperada. Cualquier uso debe acompañarse del contrato y del renderizador correspondientes.
- Solo se declaran chino e inglés; no hay evidencia de calidad en otros idiomas.
- Riesgo de alucinación en cifras: el propio diseño intenta mitigarlo dejando el bloque KPI explícitamente vacío cuando no hay datos reales, pero los fallos documentados muestran que la mitigación no es completa.
- El modelo no ha sido evaluado en el bucle de reparación, por lo que su rendimiento en producción con reintentos es desconocido.
- Es un adaptador, no un modelo autónomo: requiere cargar el base Qwen3-4B-Instruct-2507 y el renderizador de cada habilidad. La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del base.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta; no hay validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Songkai/kai-skill-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio PEFT: https://github.com/huggingface/peft
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
