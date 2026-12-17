# XHToken/Spark-X2.6-4B

## Resumen

Spark-X2.6-4B es un modelo de lenguaje de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) desarrollado por XHToken, orientado a despliegue en dispositivo (on-device) y a tareas de agente en el mundo real. Es la evolución de Spark-X2.5-4B y mantiene exactamente la misma arquitectura que su predecesor, de modo que las mejoras de capacidad provienen del post-entrenamiento: el autor reporta avances sustanciales en código, flujos agénticos, contexto largo, multilingüismo y razonamiento.

El modelo se distribuye en formato Hugging Face Transformers con pesos safetensors, licencia Apache 2.0 y soporte declarado de inglés y chino. Su relevancia actual radica en que combina un tamaño contenido (apto para GPU de consumo y ejecución local) con un modo de razonamiento configurable mediante presupuesto de pensamiento, algo poco habitual en modelos de esta escala y especialmente útil para agentes que deben extraer datos estructurados con evidencia verificable.

La model card pone el foco en el control del presupuesto de razonamiento: el razonamiento y el texto final comparten la asignación de generación, por lo que un razonamiento excesivo puede dejar la respuesta final vacía. El autor recomienda iniciar las tareas de extracción corta con el modo de pensamiento desactivado, comprobar la razón de parada y validar la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Spark-X2.6, código personalizado; misma arquitectura que Spark-X2.5-4B) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona mejoras en contexto largo, sin cifra) |
| Tipos de cuantizacion | no disponible en la model card principal; existe repo GGUF oficial (XHToken/Spark-X2.6-4B-GGUF) y la documentación cita un informe INT8/OpenCode |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); GGUF en el repositorio GGUF oficial |

Datos adicionales del Hub: tamaño del repositorio 12,7 GB, pipeline `text-generation`, librería `transformers`, modelo base `XHToken/Spark-X2.6-4B-Base`, 21.825 descargas y 1.045 likes en el momento de la consulta. Versión de Transformers recomendada por el autor: `4.57.1` con el código publicado del modelo.

## Arquitectura y entrenamiento

Spark-X2.6-4B es un transformer de 4,1 mil millones de parámetros que conserva la arquitectura de Spark-X2.5-4B. El autor indica explícitamente que las ganancias de capacidad respecto a la generación anterior se obtienen mediante un post-entrenamiento mejorado, no mediante cambios estructurales. El modelo parte de un checkpoint base (`Spark-X2.6-4B-Base`) y se publica como modelo post-entrenado en formato Transformers.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Sí documenta un mecanismo de presupuesto de pensamiento (thinking budget) con niveles Off y Low, pensado para limitar el razonamiento en tareas de extracción y verificación, y advierte de que el razonamiento y la respuesta final comparten el límite de generación. También se documentan problemas conocidos en subagentes, como la revisión repetida de una misma decisión, con recomendaciones de detener el paso repetido y reintentar contra la evidencia concreta.

Un detalle técnico relevante para la integración: con la versión 5.0.0 de Transformers y un parche candidato anterior (`b2072c5`), el modelo cargaba pero repetía un único token en las cuatro ejecuciones de prueba; el contribuyente lo atribuyó a que `_init_weights` reinicializaba 25 de 34 tensores inspeccionados tras la carga. El parche candidato `5897fae` preserva los pesos inicializados y supera 4/4 salidas esperadas en pruebas independientes de inferencia en CPU con BF16 y PyTorch `2.15.0+cpu`, con KV cache activada y desactivada, decodificación greedy y pensamiento desactivado.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con modo de pensamiento configurable y presupuesto de razonamiento (niveles Off y Low documentados).
- Programación y tareas de código, con mejoras reportadas por el autor respecto a Spark-X2.5-4B.
- Flujos agénticos y uso como subagente dentro de sistemas mayores, con presupuesto de generación acotado.
- Extracción estructurada de datos con verificación de evidencia: la documentación exige resolver el registro citado, comprobar el artefacto guardado y obtener código de salida 0 del validador real.
- Contexto largo (mejora declarada, sin cifra de ventana publicada).
- Multilingüismo limitado a los idiomas declarados (en, zh).
- No se declaran capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Extracción estructurada de campos desde documentos: el modelo puede ejecutarse con el modo de pensamiento desactivado para tareas de extracción corta, evitando que el razonamiento consuma el presupuesto de generación y deje la respuesta final vacía. El autor documenta un caso de reproducción de cuenta atrás en el que la validación detectó una cita no soportada y un valor extraído incorrecto.
- Agentes locales en dispositivo: con 4,1 mil millones de parámetros cabe en GPU de consumo y en CPU con cuantización, lo que permite ejecutar subagentes de verificación en el propio equipo del desarrollador sin depender de la nube.
- Subagente de verificación dentro de un pipeline mayor: la documentación describe su uso como subagente con presupuesto de razonamiento acotado (nivel Low con tope independiente) para comprobaciones estrechas contra evidencia concreta.
- Asistencia de programación en local: las mejoras declaradas en código y flujos agénticos lo hacen adecuado para autocompletado y edición asistida en entornos con requisitos de privacidad, siempre que se fije la versión `transformers==4.57.1`.
- Atención al cliente y conversación multi-turno en inglés o chino: el pipeline declarado es `text-generation` con etiqueta `conversational`, orientado a diálogo; la ventana de contexto exacta no está publicada, por lo que la longitud de las conversaciones debe validarse empíricamente.
- Procesamiento de documentos en chino e inglés con verificación: la combinación de extracción estructurada y requisitos de evidencia (registro citado resuelto, artefacto guardado, código de salida 0) encaja en flujos de auditoría documental donde cada dato extraído debe ser trazable.
- Despliegue en entornos sin GPU: las pruebas independientes en CPU con BF16, KV cache y decodificación greedy confirman que el modelo es ejecutable en CPU, útil para prototipado y CI.

## Benchmarks y rendimiento

La model card incluye una figura de comparación de benchmarks (`images/benchmark_spark26_4b.svg`) y menciona mejoras sustanciales en código, agente, contexto largo, multilingüismo y razonamiento, pero no se han publicado en la información disponible los valores numéricos de esos benchmarks ni las tablas comparativas asociadas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,2 GB solo para pesos (4,11 mil millones de parámetros a 2 bytes), más overhead de KV cache y activaciones; el repositorio ocupa 12,7 GB.
- En cuantización de 8 bits, el peso se reduce a unos 4,1 GB; en 4 bits, a unos 2,1 GB, más overhead. No se publican cifras oficiales de VRAM por cuantización.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo es apto para GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) en BF16 y para GPU de menor VRAM con cuantización; no se confirma compatibilidad con modelos concretos.
- Ejecución en CPU verificada de forma independiente con BF16 y PyTorch `2.15.0+cpu`, con KV cache activada y desactivada y decodificación greedy.
- Opciones de despliegue: Transformers (`transformers==4.57.1` con el código publicado), repositorio GGUF oficial (`XHToken/Spark-X2.6-4B-GGUF`) y `llama-server`, para el que la documentación incluye comprobaciones de humo (smoke checks) de subagente. No se confirma soporte de vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | 4.112.079.360 | no disponible | Apache 2.0 | Hugging Face (safetensors y GGUF) | Modelo foco de esta ficha; post-entrenamiento mejorado sobre la misma arquitectura que Spark-X2.5-4B |
| Spark-X2.5-4B | no disponible | no disponible | no disponible | Hugging Face | Predecesor directo; misma arquitectura según el autor, con mejoras de capacidad atribuidas al post-entrenamiento de la versión 2.6 |
| Spark-X2.6-4B-Base | no disponible | no disponible | Apache 2.0 (heredada del modelo) | Hugging Face | Checkpoint base sobre el que se post-entrena la versión conversacional |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de contexto de los modelos comparados, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de respuesta final vacía: el razonamiento y el texto final comparten el presupuesto de generación; el autor recomienda iniciar la extracción corta con pensamiento desactivado, comprobar la razón de parada y validar la salida.
- Decisiones repetidas en subagentes: la documentación de problemas conocidos recoge que el razonamiento puede revisitar la misma decisión; se recomienda detener el paso repetido y reintentar contra la evidencia y los campos pendientes.
- Verificación obligatoria de evidencia: la documentación exige resolver el registro citado, comprobar el artefacto guardado y obtener código de salida 0 del validador real; se documenta un caso en que la validación detectó una cita no soportada y un valor extraído incorrecto.
- Compatibilidad de versiones: usar `transformers==4.57.1` con el código publicado; con Transformers 5.0.0 y un parche candidato anterior el modelo repetía un único token por reinicialización de pesos en `_init_weights`.
- Cobertura lingüística limitada a inglés y chino; no se declaran otros idiomas.
- No se publican la longitud de contexto ni los datos de entrenamiento, lo que dificulta estimar el comportamiento en conversaciones o documentos muy largos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales en la información disponible.
- No se declaran capacidades de visión, audio ni tool calling explícito, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Guía de presupuesto de pensamiento: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md
- Comprobaciones de humo con llama-server: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md#copy-and-run-the-subagent-smoke-checks
- FAQ de presupuesto corto: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md#short-budget-faq
- Extracción estructurada y evidencia: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md#structured-extraction-and-source-evidence
- Problemas conocidos de subagentes: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SUBAGENT-KNOWN-ISSUES.md
- Requisitos de evidencia para aceptar la finalización: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md#require-evidence-before-accepting-subagent-completion
- Discusión sobre compatibilidad con Transformers: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/69
- Diagnóstico del contribuyente: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/69#6b1ee5f53afa5f079918a04c
- CI independiente y salidas en bruto: https://github.com/FenjuFu/Spark-X2.5/actions/runs/49456398589
- Notas de versión no publicadas: https://huggingface.co/XHToken/Spark-X2.6-4B/blob/main/RELEASE-NOTES.md
- Wiki de Spark-X2.6: https://github.com/XHToken/Spark-X2.6/wiki/FAQ
- Entornos de ejecución locales: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#local-runtimes
- Extracción estructurada con Spark-X2.6-4B: https://github.com/XHToken/Spark-X2.6/wiki/FAQ#structured-extraction-with-spark-x26-4b
