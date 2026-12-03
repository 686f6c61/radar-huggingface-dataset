# taiger7196/mrmaie-b2-gguf

## Resumen

MrMaie B2 (publicado como `taiger7196/mrmaie-b2-gguf`) es un modelo de generacion de texto de 4.447 millones de parametros (aproximadamente 4,4 B) distribuido en formato GGUF por el usuario taiger7196, derivado del modelo base XHToken/Spark-X2.6-4B. El autor lo presenta como un punto de partida de la familia MrMaie B2, con vocacion de servir de base para futuras versiones B2.1 y B2.2. La model card destaca tres objetivos de diseno: velocidad de inferencia superior a 120 tokens por segundo en GPU de consumo, una ventana de contexto nativa de 256k tokens y un conjunto de guardrails orientados a evitar acciones destructivas en entornos de ejecucion de codigo (coding harnesses).

El modelo se publica bajo licencia Apache 2.0 y declara soporte para italiano, ingles y chino mandarin. La informacion disponible sobre arquitectura interna, composicion del dataset de entrenamiento y proceso de alineacion es muy limitada: la model card es fundamentalmente un anuncio de producto y no incluye detalles tecnicos sobre la arquitectura mas alla del tamano y el contexto. No se han publicado resultados de benchmarks en la informacion disponible.

Es relevante ahora porque combina un tamano contenido (apto para hardware de consumo) con una ventana de contexto muy amplia y una licencia permisiva, lo que lo situa en la categoria de modelos pequenos de contexto largo orientados a despliegues locales y tareas de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de XHToken/Spark-X2.6-4B; no se detalla en la model card) |
| Parametros totales | 4.447.623.680 (aprox. 4,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k tokens (contexto nativo declarado por el autor) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en formato GGUF, pero no se detallan los niveles de cuantizacion incluidos) |
| Idiomas soportados | italiano (it), ingles (en), chino mandarin (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo etiquetado como transformers y gguf) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base es XHToken/Spark-X2.6-4B, del que no se aportan especificaciones tecnicas en esta ficha. La model card no describe si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o cualquier otra variante, ni detalla el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF, DPO u otras formas de alineacion.

Las unicas innovaciones tecnicas mencionadas por el autor son de caracter funcional y de rendimiento: una ventana de contexto nativa de 256k tokens, un mecanismo de "token saving" (ahorro de tokens, sin especificar el mecanismo concreto) y guardrails de seguridad disenados para prevenir acciones destructivas en harnesses de codigo. No se proporcionan detalles sobre decodificacion especulativa, atencion lineal u otras optimizaciones de arquitectura.

## Capacidades

- Generacion de texto conversacional en italiano, ingles y chino mandarin.
- Ventana de contexto nativa de 256k tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Orientacion a tareas de codigo, con guardrails declarados para evitar acciones destructivas en entornos de ejecucion (coding harnesses).
- Mecanismo de "token saving" declarado por el autor (sin detalle tecnico disponible).
- Rendimiento objetivo superior a 120 tokens por segundo en GPU de consumo, incluidas generaciones anteriores.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (el modelo es exclusivamente de texto).

## Casos de uso

- Asistencia de codigo en local: el modelo puede integrarse en editores o IDEs para autocompletado y generacion de fragmentos, aprovechando su tamano de 4,4 B para ejecutarse en GPU de consumo y sus guardrails para limitar acciones peligrosas en el harness.
- Procesamiento de repositorios y documentos largos: con 256k tokens de contexto, puede analizar ficheros de codigo extensos, documentacion tecnica o historiales de conversacion completos en una sola pasada.
- Chat multi-turno en italiano: adecuado para productos de atencion al cliente o asistentes conversacionales dirigidos al mercado italiano, uno de los idiomas declarados.
- Generacion de texto en chino mandarin e ingles: util para aplicaciones bilingues o trilingues que requieran un unico modelo con licencia Apache 2.0.
- Despliegue en hardware modesto: al distribuirse en GGUF y con un objetivo de mas de 120 tokens por segundo en GPU de consumo, encaja en prototipos y entornos de desarrollo sin infraestructura de centro de datos.
- Base para fine-tuning y experimentacion: al ser Apache 2.0 y de tamano contenido, sirve como punto de partida para ajustes especificos de dominio o para las futuras versiones B2.1 y B2.2 anunciadas por el autor.
- Automatizacion de tareas de codigo con supervision: los guardrails declarados permiten usarlo en pipelines donde se ejecutan comandos generados, con menor riesgo de operaciones destructivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara un objetivo de rendimiento de mas de 120 tokens por segundo en GPU de consumo, sin cifras verificables de MMLU, HumanEval, GSM8K ni otras evaluaciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa por tamano (4,4 B de parametros), una cuantizacion de 4 bits requeriria del orden de 3 GB de pesos, y una de 8 bits en torno a 5 GB, sin contar la memoria adicional para la cache KV, que con contexto de 256k tokens puede ser muy elevada.
- GPU recomendadas: no especificadas por el autor. El modelo declara estar disenado para GPU de consumo, incluidas generaciones anteriores.
- GPU de consumo: segun el objetivo del autor, deberia caber en GPU de consumo; no se detallan modelos concretos.
- Opciones de despliegue: al distribuirse en GGUF, es compatible con runners de dicho formato (por ejemplo llama.cpp u Ollama). El repo tambien esta etiquetado como transformers. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: el autor declara un objetivo superior a 120 tokens por segundo en GPU de consumo; no se aportan mediciones detalladas por hardware.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- La model card es esencialmente un anuncio de producto y carece de detalles tecnicos sobre arquitectura, datos de entrenamiento y alineacion.
- No se han publicado benchmarks; el rendimiento declarado (mas de 120 tokens por segundo, contexto de 256k) no esta verificado de forma independiente.
- Solo se declaran tres idiomas (italiano, ingles y chino mandarin); el espanol no figura entre los idiomas soportados.
- Riesgo de alucinacion: no cuantificado ni evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Los guardrails para coding harnesses se anuncian pero no se detalla su implementacion ni su alcance; no deben considerarse una garantia de seguridad en produccion.
- El contexto nativo de 256k tokens implica un consumo de memoria considerable para la cache KV, lo que puede limitar el despliegue real en GPU de consumo pese al reducido tamano del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B antes de un despliegue en produccion.
- El modelo se presenta como base para versiones futuras (B2.1 y B2.2), lo que sugiere que su madurez puede ser limitada.

## Enlaces

- Hugging Face: https://huggingface.co/taiger7196/mrmaie-b2-gguf
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Imagen del proyecto (referenciada en la model card): https://huggingface.co/taiger7196/mrmaie-b2-base/resolve/main/MrMaie.webp
