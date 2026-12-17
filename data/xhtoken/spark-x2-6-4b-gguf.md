# XHToken/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje de 4.447 millones de parametros (aproximadamente 4,4B) desarrollado por XHToken, disenado especificamente para tareas de agentes en dispositivo (on-device agents). Se distribuye en formato GGUF cuantizado, lo que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo esta orientado a tareas del mundo real que requieren razonamiento multi-paso, verificacion de evidencias y ejecucion de subtareas dentro de flujos agente.

La relevancia actual del modelo radica en su enfoque en "thinking budget" configurable: permite activar o desactivar el razonamiento interno (etiquetas think) y ajustar el esfuerzo de razonamiento entre niveles bajo y alto, con un presupuesto de tokens de razonamiento controlable. Esto lo hace especialmente adecuado para pipelines de agentes donde el coste computacional y la latencia deben gestionarse de forma precisa. El modelo soporta ingles y chino, y se publica bajo licencia Apache 2.0.

El repositorio GGUF tiene un tamano de 19,3 GB y acumula mas de un millon de descargas, lo que indica una adopcion significativa en la comunidad. El modelo base es XHToken/Spark-X2.6-4B, disponible en formato BF16 para carga con Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta; no disponible) |
| Parametros totales | 4.447.623.680 (aproximadamente 4,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye Q8_0, Q4_K_M y otras variantes del repo; no se detalla la lista completa) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); BF16 en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. Los metadatos indican que es un modelo de tipo transformer para generacion de texto, con un total de 4.447.623.680 parametros. El modelo base se distribuye en BF16 y esta pensado para cargarse con la libreria Transformers, mientras que este repositorio ofrece la version cuantizada en GGUF para inferencia con llama.cpp.

Un aspecto tecnico destacable es el sistema de "thinking budget" con tres presets documentados: Off (sin razonamiento, extraccion directa), Low + cap (razonamiento limitado con un tope de 16-64 tokens de razonamiento) y High (razonamiento extenso, con un max_tokens sugerido de 4096 como punto de partida). La configuracion se realiza mediante `enable_thinking` y `reasoning_effort` dentro de `chat_template_kwargs`, y `thinking_budget_tokens` en la raiz de la peticion en llama.cpp b12556. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-paso con modo de pensamiento configurable (etiquetas think) y control del presupuesto de razonamiento.
- Ejecucion de tareas de agente: localizacion de errores en trazas (error locator), verificacion de evidencias y extraccion de campos estructurados.
- Soporte de tool calling y peticiones de ejecucion en terminal (documentado en las transcripciones de la comparativa comunitaria).
- Capacidad de trazar excepciones a traves de lineas de codigo (en la prueba comunitaria, el modelo 4B trazo la excepcion por las lineas 12, 14, 21, 24 y 29 sin solicitar ejecucion en terminal).
- Redaccion de valores sensibles en respuestas finales (en la prueba comunitaria, ambos modelos omitieron un valor Bearer sintetico).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Localizacion de errores en trazas de ejecucion: el modelo puede analizar tracebacks y determinar la linea exacta que origino la excepcion, como se demuestra en la comparativa comunitaria donde el 4B trazo la excepcion por cinco lineas sin pedir ejecucion en terminal. Es adecuado por su modo de razonamiento con presupuesto controlable.
- Extraccion estructurada de campos: con el preset Off, el modelo copia IDs, etiquetas o campos estructurados directamente de una fuente, lo que reduce el riesgo de alucinacion en tareas de extraccion.
- Verificacion de evidencias en subtareas de agente: con el preset Low + cap (16-64 tokens de razonamiento), el modelo comprueba unos pocos campos marcados contra su fuente, manteniendo el coste de razonamiento acotado.
- Agentes en dispositivo con recursos limitados: al distribuirse en GGUF cuantizado (Q4_K_M, Q8_0), puede ejecutarse en hardware de consumo mediante llama.cpp, lo que lo hace apto para entornos sin GPU dedicada.
- Integracion en flujos SkillHub: la documentacion incluye un quickstart para ejecutar el ejemplo CrossFoot con Spark y SkillHub, orientado a agentes que ejecutan habilidades concretas.
- Diagnostico de codigo con validacion de artefactos: el modelo puede formar parte de pipelines que exigen codigo de salida 0 de un validador real y comprobacion de artefactos guardados antes de aceptar la completacion de un subagente.
- Atencion al cliente o asistentes conversacionales bilingues (ingles/chino): el modelo soporta conversacion multi-turno en ambos idiomas, aunque no se especifica la longitud de contexto disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica evaluacion cualitativa disponible es la comparativa comunitaria "Error Locator" realizada por MadMike477 con Spark-X2.6 1.7B y 4B Q8_0 en Unsloth, con seed 42, temperatura 0, thinking activado, tope de razonamiento de 4096 tokens y sin instruccion de shell. Ambos modelos encontraron el error iniciador en ambos casos; el 4B trazo la excepcion por las lineas 12, 14, 21, 24 y 29 sin solicitar terminal, mientras que el 1.7B si incluyo peticiones de terminal. Ambos omitieron el valor Bearer sintetico y respondieron en chino pese al prompt en ingles. En una repeticion CPU condensada, ambos checkpoints (1.7B Q8_0 y 4B Q4_K_M) marcaron el diagnostico solo-fuente como inferido y fallaron al identificar el nombre exacto de la excepcion iniciadora.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra oficial. Como referencia orientativa basada en el tamano de parametros (4,4B), las cuantizaciones GGUF de 4 bits rondarian los 2,5-3 GB y las de 8 bits los 4,5-5 GB, aunque estos valores no estan confirmados en la documentacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: si, en principio, gracias a las cuantizaciones GGUF; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (llama-server, version b12556 para `thinking_budget_tokens`), Transformers (con `transformers==4.57.1` para el checkpoint BF16; para Transformers 5.x se requiere `transformers>=5.15.0` con el codigo compatible del PR #69), y Unsloth (usado en la comparativa comunitaria con Q8_0).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B (este) | 4,4B | No disponible | Error Locator: traza correcta en 4B; fallo en nombre exacto de excepcion en replay CPU | Apache 2.0 | Hugging Face (GGUF y BF16) |
| Spark-X2.6-1.7B | 1,7B (aproximado, segun nombre) | No disponible | Error Locator: encuentra el error pero solicita terminal; fallo en nombre exacto de excepcion en replay CPU | No disponible | Hugging Face (mencionado en discusion) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa disponible es con el propio Spark-X2.6-1.7B, que comparte familia y tarea. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de respuesta final vacia: el razonamiento puede consumir toda la asignacion de generacion. Se recomienda desactivar thinking para extraccion directa o usar Low con un tope de razonamiento independiente de 16-64 tokens, y dar margen al `max_tokens` para la respuesta visible.
- Incompatibilidad con Transformers 5.0.0: al cargar el checkpoint BF16, `_init_weights` puede reinicializar parametros aleatoriamente tras una carga correcta (el autor del PR encontro 25 de 34 tensores sobrescritos). Usar `transformers==4.57.1` o `transformers>=5.15.0` con el codigo del PR #69. Este aviso no afecta a llama.cpp, que carga el GGUF directamente.
- Razonamiento repetitivo: el informe INT8/OpenCode documenta decisiones repetidas; se recomienda detener el paso repetido y reintentar contra la evidencia y los campos concretos pendientes.
- Respuestas en chino ante prompts en ingles: en la comparativa comunitaria, ambos modelos respondieron en chino pese al prompt en ingles, lo que supone un riesgo en produccion para aplicaciones solo en ingles.
- Alucinacion en citas y valores extraidos: el replay de cuenta atras detecto una cita no soportada y un valor extraido incorrecto; se recomienda exigir validacion con codigo de salida 0 y comprobacion de artefactos.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano ni otros idiomas.
- No se dispone de informacion sobre sesgos conocidos ni sobre la longitud de contexto maxima.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las dependencias de SkillHub (repositorio de iflytek) por si imponen condiciones adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Discusion del PR #69 (compatibilidad Transformers 5.x): https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/69
- Reproduccion CPU (GitHub Actions): https://github.com/FenjuFu/Spark-X2.5/actions/runs/47824610452
- Comparativa Error Locator (discusion #20): https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/discussions/20
- Documentacion Thinking Budget: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/THINKING-BUDGET.md
- FAQ: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/FAQ.md
- Problemas conocidos de subagente: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SUBAGENT-KNOWN-ISSUES.md
- Quickstart SkillHub CrossFoot: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/blob/main/SKILLHUB-CROSSFOOT-QUICKSTART.md
- SkillHub README (ingles): https://github.com/iflytek/skillhub/blob/main/README.md
- SkillHub quickstart (ingles): https://github.com/iflytek/skillhub/blob/main/docs/skillhub/en/quickstart.md
- SkillHub README (japones): https://github.com/iflytek/skillhub/blob/fc652c19d44c1ce9f6f515f895e7abda57f3afcf/README_ja.md
- SkillHub quickstart (japones): https://github.com/iflytek/skillhub/blob/fc652c19d44c1ce9f6f515f895e7abda57f3afcf/docs/skillhub/ja/quickstart.md
- SkillHub README (chino): https://github.com/iflytek/skillhub/blob/main/README_zh.md
- SkillHub quickstart (chino): https://github.com/iflytek/skillhub/blob/main/docs/skillhub/zh/quickstart.md
