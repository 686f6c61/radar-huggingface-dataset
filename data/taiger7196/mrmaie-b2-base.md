# taiger7196/mrmaie-b2-base

## Resumen

MrMaie B2 Base (mrmaie-b2-base) es un modelo de generacion de texto de 4.447 millones de parametros (aproximadamente 4,4 B) publicado por el usuario taiger7196 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo XHToken/Spark-X2.6-4B, orientado a generacion conversacional y a tareas de codigo, con una ventana de contexto nativa declarada de 256 000 tokens. El modelo se distribuye bajo licencia Apache 2.0 y esta disponible en formato safetensors para su uso con la libreria transformers.

La propuesta del autor gira en torno a la eficiencia: segun la model card, el modelo esta disenado para superar los 120 tokens por segundo en GPUs de consumo, incluidas generaciones anteriores, manteniendo el contexto nativo de 256k. Tambien se menciona un mecanismo de ahorro de tokens y guardrails de seguridad pensados para evitar acciones destructivas en entornos de ejecucion de codigo (coding harnesses). El autor presenta esta version como una base sobre la que construira las futuras B2.1 y B2.2, sin expectativas especialmente ambiciosas para esta release inicial.

Los idiomas declarados son italiano, ingles y chino mandarin. El modelo incorpora codigo personalizado (custom_code), lo que implica que requiere confiar en implementaciones remotas o cargar modulos adicionales para su ejecucion. La informacion publica disponible es escasa: la model card es muy breve y no incluye detalles sobre datos de entrenamiento, benchmarks ni procedencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de XHToken/Spark-X2.6-4B; detalles no disponibles) |
| Parametros totales | 4.447.623.680 (aproximadamente 4,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256 000 tokens (declarado como contexto nativo) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Italiano (it), ingles (en), chino mandarin (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 17,8 GB; incluye codigo personalizado) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna. El modelo se presenta como un finetune del checkpoint XHToken/Spark-X2.6-4B, del que no se aportan especificaciones en la informacion disponible. Por el tamano (4,4 B de parametros) y el pipeline declarado (text-generation con transformers), cabe esperar un transformer decoder-only, pero no se confirma en la model card. El modelo requiere `custom_code`, lo que sugiere que la implementacion de la arquitectura o de alguna capa especifica no es estandar en transformers.

Tampoco se detallan los datos de entrenamiento: no se indica el numero de tokens utilizados, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT. La model card menciona de forma generica "ahorro de tokens" (token saving) y "guardrails de seguridad" para coding harnesses, pero sin describir el mecanismo tecnico. No hay informacion sobre innovaciones como decodificacion especulativa, atencion lineal o arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag "conversational" y el pipeline de text-generation.
- Soporte declarado de contexto largo: ventana nativa de 256 000 tokens, adecuada para documentos extensos o conversaciones prolongadas.
- Capacidades orientadas a codigo: la model card menciona guardrails para evitar acciones destructivas en coding harnesses, lo que sugiere uso en entornos de ejecucion de codigo.
- Multilinguee en tres idiomas: italiano, ingles y chino mandarin.
- Ahorro de tokens declarado por el autor (sin detalles tecnicos sobre como se implementa).
- No se confirma soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistencia conversacional en italiano: el modelo declara soporte nativo de italiano, por lo que puede emplearse en chatbots de atencion al cliente para ese mercado, aprovechando la ventana de 256k tokens para mantener historiales largos de conversacion.
- Procesamiento de documentos extensos: con 256 000 tokens de contexto, es viable resumir o extraer informacion de contratos, informes o bases de codigo completas en una sola pasada, sin necesidad de fragmentacion.
- Asistencia de codigo con salvaguardas: los guardrails mencionados para coding harnesses lo hacen candidato para entornos donde el modelo propone comandos o parches y se requiere evitar operaciones destructivas (por ejemplo, borrado de ficheros o comandos de sistema peligrosos).
- Generacion de texto en ingles para prototipado rapido: al ser un modelo de 4,4 B, puede desplegarse en hardware modesto para pruebas de concepto de generacion de texto y chat.
- Traduccion y generacion multilinguee entre italiano, ingles y chino: util para equipos que operan en esos tres mercados y necesitan un unico modelo ligero.
- Base para ajuste fino posterior: el autor lo presenta explicitamente como fundamento para B2.1 y B2.2, por lo que sirve como punto de partida para fine-tuning en dominios especificos con recursos limitados.
- Inferencia en GPUs de consumo: orientado a despliegues donde el throughput importa (el autor afirma mas de 120 tokens por segundo), como demos interactivas o servicios de baja latencia en hardware no enterprise.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento aportada por el autor es una expectativa de mas de 120 tokens por segundo en GPUs de consumo, sin especificar GPU, cuantizacion ni metodologia de medicion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,4 B de parametros en safetensors (17,8 GB en el repo, presumiblemente en precision de 16 bits o superior), la inferencia en FP16 requeriria aproximadamente 9-10 GB de VRAM solo para pesos, mas memoria para el KV cache. Con contexto de 256k tokens, el KV cache puede ser muy elevado y exigir GPUs con 40-80 GB o tecnicas de atencion eficiente.
- GPUs recomendadas: no disponible de forma explicita. Por tamano, una RTX 4090 (24 GB) o A100/H100 serian adecuadas para FP16; para contexto completo de 256k probablemente se necesiten A100 80 GB o H100.
- Cabe en GPU de consumo: si, en principio, en GPUs con al menos 12-16 GB para pesos en cuantizacion de 8 bits o inferior, aunque el contexto largo limitaria el uso practico.
- Opciones de despliegue: transformers (libreria declarada). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI; el uso de custom_code puede complicar la integracion con motores de inferencia optimizados.
- Latencia y throughput: el autor declara una expectativa de mas de 120 tokens por segundo en GPUs de consumo, sin datos verificables.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base (XHToken/Spark-X2.6-4B) en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, se puede comparar con otros modelos de ~4 B de parametros y contexto largo, pero sin cifras de rendimiento verificables la comparacion seria especulativa.

| Modelo | Parametros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| mrmaie-b2-base | 4,4 B | 256k | Apache 2.0 | no disponible |
| XHToken/Spark-X2.6-4B (base) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~4 B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Informacion muy escasa: la model card no documenta datos de entrenamiento, arquitectura interna ni procesos de alineacion, lo que dificulta evaluar sesgos y calidad.
- Riesgo de alucinacion: sin benchmarks ni evaluaciones publicadas, no hay evidencia sobre la fiabilidad factual del modelo.
- Contexto largo no verificado: los 256k tokens son una declaracion del autor; no se aportan pruebas de rendimiento en contextos largos (por ejemplo, pruebas de aguja en pajar).
- Idiomas limitados: solo italiano, ingles y chino; no se declara soporte de castellano, por lo que su uso en espanol no esta garantizado.
- Codigo personalizado: el modelo requiere `custom_code`, lo que implica riesgos de seguridad al cargar implementaciones no auditadas y puede limitar la compatibilidad con herramientas estandar.
- Guardrails no documentados: se mencionan protecciones para coding harnesses, pero sin especificar su alcance ni su eficacia; no deben considerarse garantia de seguridad en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al ser un finetune conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B, cuya licencia no se detalla en la informacion disponible.
- Modelo base declarado como fundamento de futuras versiones: el propio autor indica que esta release no debe generar grandes expectativas, lo que sugiere que puede estar incompleta o ser inestable para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/taiger7196/mrmaie-b2-base
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
