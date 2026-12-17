# RainKeyApp/gemma-4-e4b-euro25-t8-p4

## Resumen

RainKeyApp/gemma-4-e4b-euro25-t8-p4 es un checkpoint derivado de Gemma 4 E4B Base (Google) publicado por el usuario RainKeyApp. Se trata de una version "text-only" del modelo multimodal original, a la que se ha eliminado el componente de vision y se ha cuantizado en formato MLX para ejecucion en Apple Silicon. La cuantizacion aplicada es mixta: Q8-g64 en el tronco (trunk) y Q4-g32 en la capa PLE (Per-Layer Embeddings), segun indica la model card.

El checkpoint incorpora ademas un recorte de vocabulario denominado "Euro-25" (179.712 tokens) orientado a 25 idiomas europeos, pensado para tareas de ensenanza (RainKey Pro/Mac FLEX-T) y generacion de escritura multilingue (RainWrite). El repositorio ocupa 5,9 GB y la licencia declarada es Apache 2.0, heredada del modelo base de Google.

Su relevancia es limitada y muy especifica: se trata de un modelo derivado con 0 descargas y 0 likes en el momento de la consulta, orientado a un caso de uso propietario (RainKey) sobre hardware Apple. No hay informacion publica sobre parametros totales, longitud de contexto, benchmarks ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E4B Base (sin componente multimodal); cuantizacion mixta Q8-g64 trunk + Q4-g32 PLE |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (Q8-g64 en trunk, Q4-g32 en PLE), formato MLX |
| Idiomas soportados | 25 idiomas europeos segun la model card ("Euro-25"); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B Base de Google, un transformer de la familia Gemma 4 en su variante "E4B". La model card indica que el checkpoint original es multimodal y que en esta derivacion se ha eliminado el componente multimodal para dejar unicamente el modulo de texto ("multimodal-stripped text-only"). No se detalla el numero de capas, dimensiones, atencion ni si el modelo base emplea tecnicas como atencion lineal o decodificacion especulativa.

El proceso de derivacion descrito consiste en: (1) eliminacion del modulo multimodal, (2) cuantizacion mixta en MLX con Q8-g64 para el tronco y Q4-g32 para la capa PLE, y (3) recorte de vocabulario a 179.712 tokens bajo el esquema "Euro-25" orientado a 25 idiomas europeos. No se especifica el numero de tokens de entrenamiento original, la composicion del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documenta si el recorte de vocabulario conlleva reentrenamiento o solo remapeo de embeddings.

## Capacidades

- Generacion de texto en modo solo texto (sin vision, audio ni otras modalidades).
- Escritura multilingue orientada a 25 idiomas europeos mediante el vocabulario Euro-25 y el caso de uso "RainWrite".
- Aplicaciones de ensenanza o tutoria ("RainKey Pro/Mac FLEX-T teaching"), segun la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.
- Capacidades de codigo, matematicas o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Escritura multilingue en 25 idiomas europeos: el vocabulario Euro-25 de 179.712 tokens esta disenado para cubrir lenguas europeas con una tokenizacion mas eficiente; se usaria para generacion de textos, correccion o reescritura en esos idiomas.
- Tutoria o ensenanza asistida en local: la model card menciona explicitamente "teaching" en el contexto RainKey Pro/Mac FLEX-T, por lo que el modelo encaja en flujos de asistencia educativa ejecutados en Mac con Apple Silicon.
- Inferencia local en Mac: al estar en formato MLX con cuantizacion 8-bit/4-bit, puede ejecutarse en equipos Apple con memoria unificada sin GPU dedicada, lo que lo hace adecuado para prototipos offline.
- Procesamiento de texto privado en dispositivo: al ser un modelo pequeno cuantizado y ejecutable en local, sirve para tareas de redaccion o clasificacion donde no se quiera enviar datos a la nube.
- Base para ajuste fino en dominios concretos: al derivar de Gemma 4 Base con licencia Apache 2.0, puede usarse como punto de partida para fine-tuning en tareas de texto en idiomas europeos.
- Evaluacion comparativa de recortes de vocabulario: el checkpoint permite estudiar el impacto del vocabulario Euro-25 frente al vocabulario original de Gemma 4 en tareas multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 5,9 GB en disco; la memoria necesaria para inferencia en MLX sera del orden de esa cifra mas el overhead de ejecucion, pero no se proporciona un dato verificado.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con memoria unificada.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX no es el habitual para CUDA, aunque podria requerir conversion a otro formato.
- Opciones de despliegue: MLX (libreria declarada). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RainKeyApp/gemma-4-e4b-euro25-t8-p4 | no disponible | no disponible | sin benchmarks | Apache 2.0 | Hugging Face (0 descargas) |
| Gemma 4 E4B Base (Google) | no disponible en esta ficha | no disponible | no disponible | Apache 2.0 (segun la model card) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo derivado sin benchmarks publicados: no hay evidencia de rendimiento frente al Gemma 4 E4B Base original.
- El recorte de vocabulario Euro-25 puede degradar el rendimiento en idiomas fuera de los 25 europeos cubiertos.
- La eliminacion del modulo multimodal implica perdida total de capacidades de vision o audio respecto al modelo base.
- No se documenta el proceso de cuantizacion mas alla de los parametros Q8-g64 y Q4-g32; la perdida de calidad asociada no esta medida.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni mantenimiento demostrado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que los terminos del modelo base de Google sean compatibles con la derivacion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de memoria.
- Formato MLX: requiere conversion para su uso en entornos CUDA o de servidor no Apple.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RainKeyApp/gemma-4-e4b-euro25-t8-p4
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
