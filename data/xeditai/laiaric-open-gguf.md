# xeditai/laiaric-open-GGUF

## Resumen

laiaric-open es un modelo de extracción estructurada texto-a-JSON desarrollado por xeditai, publicado bajo licencia Apache 2.0. Se trata de un modelo de tipo "System 1": está especializado en una tarea concreta (convertir texto libre en JSON conforme a un esquema) y no en razonamiento multi-paso general. Con 4.205.751.296 parámetros (aproximadamente 4,2 mil millones), se posiciona en el rango de modelos pequeños que pueden ejecutarse en hardware de consumo.

El repositorio documentado aquí contiene las cuantizaciones GGUF del modelo base `xeditai/laiaric-open`, pensadas para su uso con llama.cpp y Ollama. La model card reporta un rendimiento de más de 46 tokens por segundo con la cuantización Q8_0, lo que lo hace adecuado para pipelines de extracción de datos en producción donde la latencia importa.

Su relevancia actual radica en el auge de los flujos de trabajo que necesitan salidas estructuradas fiables (function calling, extracción de entidades, rellenado de formularios). El modelo está diseñado para combinarse con decodificación restringida por esquema (constrained decoding), y la model card documenta resultados detallados en el benchmark JSONSchemaBench, incluyendo un procedimiento de reintento con validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles específicos no disponibles en la model card) |
| Parametros totales | 4.205.751.296 (~4,2 mil millones) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (según el ejemplo de `llama-server -c 8192`) |
| Tipos de cuantizacion | Q8_0 (8,5 BPW, 4,2 GB) y Q4_K_M (5,1 BPW, 2,6 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repo); safetensors en el modelo base |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer de aproximadamente 4,2 mil millones de parámetros. El modelo se presenta como un sistema "System 1" especializado en extracción texto-a-JSON: dado un texto fuente y un esquema, genera un objeto JSON que respeta dicho esquema, manteniendo cada valor extraído junto con su evidencia y devolviendo `null` cuando el texto no proporciona un valor.

La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí documenta el formato de extracción propio del modelo (objeto `fields` de nivel superior con valores y evidencia) y su plantilla de chat con etiquetas `im_start` e `im_end`. El modelo está pensado para funcionar junto con decodificación restringida por esquema JSON en llama.cpp, lo que constituye su principal innovación práctica.

## Capacidades

- Generación de JSON estructurado a partir de texto libre, conforme a un esquema proporcionado.
- Extracción de valores con evidencia asociada y uso de `null` cuando el dato no está en la fuente.
- Decodificación restringida por esquema JSON (json_schema) en llama.cpp, que eleva la tasa de conformidad con el esquema.
- Compatibilidad con plantilla de chat propia (turnos user/assistant).
- Procedimiento de reintento guiado por errores del validador (hasta dos reintentos documentados).
- Soporte de inferencia con llama.cpp y Ollama mediante los ficheros GGUF.
- Capacidades multilingües: no disponible.
- Tool calling, agentes, visión o audio: no disponible en la información proporcionada (el modelo está orientado a extracción estructurada, no a uso agéntico general).

## Casos de uso

- Extracción de entidades en pipelines de datos: dado un texto (correo, contrato, artículo) y un esquema de campos, el modelo devuelve un JSON con los valores extraídos y su evidencia, adecuado para alimentar bases de datos o ETL.
- Rellenado de formularios automatizado: a partir de texto libre de un usuario, generar el JSON que cumple el esquema del formulario, usando decodificación restringida para maximizar la validez.
- Integración en APIs con function calling: el modelo puede producir argumentos JSON válidos para llamadas a funciones, combinando el esquema del endpoint con la plantilla de chat.
- Normalización de datos no estructurados: convertir registros de texto (notas, tickets) en registros JSON normalizados con campos tipados.
- Validación y reintento en producción: usar el procedimiento documentado (añadir el error del validador al siguiente prompt) para recuperar respuestas que fallan el esquema, con un máximo de dos reintentos.
- Despliegue en hardware modesto: con la cuantización Q4_K_M (2,6 GB) puede ejecutarse en GPUs de consumo para tareas de extracción de bajo volumen y baja latencia.
- Servicio local de extracción con Ollama: crear un Modelfile con temperatura 0 y la plantilla documentada para ofrecer extracción JSON en local sin dependencia de la nube.

## Benchmarks y rendimiento

Resultados en JSONSchemaBench GitHub Easy (577 casos), con `laiaric-open-Q8_0.gguf`, llama.cpp b11836, temperatura 0 y máximo 1.024 tokens de salida:

| Configuración | JSON válido | Respuestas que pasan el esquema |
|---|---:|---:|
| Chat sin restricciones de esquema | 537/577 (93,07%) | 125/577 (21,66%) |
| Chat con restricciones de esquema | 570/577 (98,79%) | 540/577 (93,59%) |
| Chat con restricciones y hasta dos reintentos | 577/577 (100,00%) | 553/577 (95,84%) |

Rendimiento reportado: más de 46 tokens/s con Q8_0. La model card advierte que el 95,84% mide conjuntamente modelo, decodificador, validador y procedimiento de reintento, y que el procedimiento se desarrolló tras examinar el split de test, por lo que conviene validarlo en un split nuevo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4,2 GB para Q8_0 y 2,6 GB para Q4_K_M (tamaños de fichero; la VRAM real depende del contexto y del backend).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q8_0 con contexto moderado; para Q4_K_M basta con 4-6 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama; endpoints compatibles según los tags del repo.
- Latencia y throughput: más de 46 tokens/s con Q8_0 según la model card; el resto de configuraciones no está documentado.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks de modelos comparables de extracción estructurada, por lo que la comparación cuantitativa no está disponible. A modo orientativo, la categoría de modelos de ~4 mil millones de parámetros con licencia Apache 2.0 y soporte GGUF es amplia, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| laiaric-open | ~4,2 mil millones | 8192 | Apache 2.0 | GGUF / safetensors |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en extracción texto-a-JSON; no está pensado como modelo de chat general ni de razonamiento multi-paso.
- El formato de extracción propio (objeto `fields` con evidencia) puede no coincidir con el esquema solicitado; la model card documenta que muchas respuestas válidas fallan el esquema por esta razón.
- Devuelve `null` cuando el texto no contiene el valor, lo que puede no ser deseable en todos los flujos.
- El rendimiento del 95,84% incluye decodificación restringida, validador y reintentos; sin estas piezas la tasa de conformidad cae drásticamente (21,66% sin restricciones).
- El procedimiento de reintento se desarrolló tras examinar el split de test, con riesgo de sobreajuste a ese conjunto.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Sesgos conocidos y riesgo de alucinación: no documentados explícitamente en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el modelo base y sus condiciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xeditai/laiaric-open-GGUF
- Modelo base: https://huggingface.co/xeditai/laiaric-open
- Repositorio GitHub: https://github.com/raycollabs/laiaric
- Dataset JSONSchemaBench (split GitHub Easy): https://huggingface.co/datasets/epfl-dlab/JSONSchemaBench/tree/83df923/Github_easy
- Documentación del servidor llama.cpp b11836: https://github.com/ggml-org/llama.cpp/blob/b11836/tools/server/README.md
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
