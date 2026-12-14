# niruai/Nanbeige4-3B-Thinking-2510-GGUF

## Resumen

Nanbeige4-3B-Thinking-2510-GGUF es la versión cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2510, un modelo de lenguaje de aproximadamente 3.900 millones de parámetros desarrollado por el equipo Nanbeige y orientado a razonamiento paso a paso en matemáticas, lógica y programación. Esta distribución concreta la publica NIRU AI, un laboratorio independiente con sede en India centrado en llevar modelos competentes a dispositivos de borde (teléfonos, portátiles y hardware de bajo coste).

El modelo base es un transformer tipo Llama de 3B parámetros que genera su cadena de razonamiento antes de emitir la respuesta final, de modo que produce salidas más largas que un modelo de chat convencional. Esta versión GGUF permite ejecutarlo con llama.cpp y herramientas compatibles, con cuatro niveles de cuantización que van de 1,8 GB (Q3_K_M) a 4,2 GB (Q8_0), lo que lo hace viable en equipos sin GPU dedicada.

La relevancia actual del modelo reside en su relación entre capacidad de razonamiento y requisitos de hardware: un modelo de 3B con modo de pensamiento explícito que cabe en memoria de consumo y se distribuye bajo licencia Apache 2.0, lo que facilita su integración en productos comerciales y en pipelines locales sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del repo) |
| Parámetros totales | 3.933.637.120 (~3,9B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q4_K_M, Q3_K_M |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivados de safetensors del modelo base) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4-3B-Thinking-2510 es un transformer denso de aproximadamente 3.900 millones de parámetros con arquitectura de la familia Llama, según indican las etiquetas del repositorio. Está diseñado con un modo de razonamiento explícito: genera su cadena de pensamiento entre etiquetas think antes de producir la respuesta final, un patrón habitual en modelos entrenados para tareas de matemáticas, lógica y código.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal. Lo que sí se documenta es el proceso de cuantización: los pesos originales en safetensors se convirtieron primero a GGUF en F16 con llama.cpp y después se cuantizaron a cada formato publicado, con comprobaciones puntuales mediante diversos prompts para verificar la fiabilidad de las salidas.

## Capacidades

- Razonamiento paso a paso con cadena de pensamiento explícita entre etiquetas think antes de la respuesta final.
- Resolución de problemas matemáticos, como el ejemplo de la model card (cálculo de 17 × 23 con razonamiento intermedio).
- Razonamiento lógico y tareas de deducción secuencial.
- Generación de código y asistencia en programación, según la descripción del modelo base.
- Conversación multi-turno en modo chat.
- Soporte de inglés y chino.
- Ejecución local en CPU y con offloading a GPU mediante llama.cpp.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistencia matemática local: el modelo resuelve operaciones y problemas aritméticos mostrando el razonamiento intermedio, útil en herramientas educativas que se ejecutan en portátiles sin conexión.
- Tutor de lógica y resolución de problemas: al exponer la cadena de pensamiento, permite al estudiante revisar cada paso del razonamiento y no solo el resultado final.
- Generación de código en entornos con recursos limitados: con la cuantización Q4_K_M (2,3 GB) puede integrarse en editores o scripts de automatización que corren en máquinas sin GPU dedicada.
- Prototipado de agentes de razonamiento: sirve como banco de pruebas para pipelines que necesitan un modelo con modo thinking antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: NIRU AI orienta estas cuantizaciones a teléfonos, portátiles y hardware de bajo coste, donde el modelo cabe en 1,8-2,3 GB de RAM.
- Procesamiento de texto en inglés y chino: adecuado para tareas de generación y análisis bilingüe en mercados que requieren ambos idiomas.
- Experimentación académica: al ser Apache 2.0 y ejecutable con llama.cpp, facilita la reproducción de experimentos de razonamiento en hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamaño del archivo más 1-2 GB para la ventana de contexto, según la model card. Q8_0: ~4,2 GB + contexto; Q6_K: ~3,2 GB + contexto; Q4_K_M: ~2,3 GB + contexto; Q3_K_M: ~1,8 GB + contexto.
- GPU recomendadas: no se especifican modelos concretos; el modelo funciona en CPU y admite offloading a GPU si la compilación de llama.cpp lo incluye.
- GPU de consumo: cabe en tarjetas con 6-8 GB de VRAM en cuantizaciones Q4_K_M o Q6_K, y en equipos con 4 GB en Q3_K_M, aunque la model card no confirma modelos concretos.
- Opciones de despliegue: llama.cpp (llama-cli y herramientas asociadas); el repositorio incluye la etiqueta endpoints_compatible, lo que sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento explícito | Licencia | Formato |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2510 (GGUF, este repo) | ~3,9B | No disponible | Sí (etiquetas think) | Apache 2.0 | GGUF |
| Modelos de razonamiento de ~3B de la familia Qwen | No disponible en esta ficha | No disponible | Habitualmente sí | Varía según versión | Safetensors, GGUF |
| Modelos de razonamiento de ~3B de la familia Llama | No disponible en esta ficha | No disponible | Según variante | Llama license | Safetensors, GGUF |

No se dispone de datos de benchmarks ni de comparativas verificadas con alternativas concretas en la información proporcionada; la comparación anterior es estructural y no de rendimiento.

## Limitaciones y advertencias

- Las salidas son más largas de lo habitual porque incluyen la cadena de razonamiento; hay que prever más tokens de generación y mayor latencia percibida.
- Solo se documentan inglés y chino; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en dominios especializados y en cadenas de razonamiento largas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Las cuantizaciones Q3_K_M y Q4_K_M pueden degradar la calidad del razonamiento respecto a Q6_K y Q8_0; la model card recomienda empezar por Q6_K.
- La licencia Apache 2.0 permite uso comercial, pero el crédito del modelo base corresponde al equipo Nanbeige; esta distribución solo añade la cuantización.
- Los requisitos de memoria son estimaciones del autor de la cuantización y deben validarse en el hardware objetivo.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse en producción sin pruebas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/niruai/Nanbeige4-3B-Thinking-2510-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2510
- llama.cpp (herramienta de ejecución): no se incluye enlace en la información disponible
- Paper, blog o demo oficial: no disponibles en la información proporcionada
