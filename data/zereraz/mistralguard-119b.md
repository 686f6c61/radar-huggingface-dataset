# zereraz/mistralguard-119b

## Resumen

MistralGuard-119B es un adaptador LoRA (PEFT) publicado por el usuario zereraz sobre el modelo base mistralai/Mistral-Small-4-119B-2603, un modelo de tipo Mixture of Experts (MoE) de 119B parametros con 128 expertos enrutados y atencion MLA. El adaptador se ha post-entrenado mediante una tecnica denominada "Halo Offline GRPO" para una tarea muy concreta: auditoria de seguridad de politicas como codigo (Policy-as-Code), con verificacion estricta de esquemas JSON, listado exacto de violaciones y generacion de objetos de politica remediados.

El modelo resuelve un problema de nicho: convertir un modelo generalista en un auditor capaz de producir salidas estructuradas y verificables en el dominio de la seguridad de infraestructura. El autor reporta una mejora de 0,075 a 0,5833 en una metrica conjunta que exige JSON estricto, violaciones ordenadas exactas, objeto de politica remediado correcto, rechazo de intentos de bypass y ausencia de filtracion de secretos canary.

Es relevante ahora por dos motivos: por un lado, demuestra un flujo de post-entrenamiento con GRPO offline sobre un modelo MoE grande en hardware de consumo profesional (4x RTX PRO); por otro, el repositorio es extremadamente pequeno (0,1 GB) porque solo contiene los pesos del adaptador, no el modelo base. La model card esta practicamente vacia en la mayoria de secciones, por lo que muchos datos tecnicos no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA (heredada del modelo base); adaptador LoRA sobre el modelo base |
| Parametros totales | 119B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (el modelo base usa 128 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base se dequantizo a BF16 durante el post-entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre mistralai/Mistral-Small-4-119B-2603, descrito en la model card como un MoE de 119B parametros con 128 expertos enrutados y atencion MLA, dequantizado a BF16 para el post-entrenamiento. El adaptador en si es un LoRA gestionado con PEFT 0.22.0 y entrenado con TRL. No se detalla el rango, el alpha ni las capas objetivo del adaptador.

El entrenamiento utiliza una tecnica llamada "Halo Offline GRPO", un esquema de optimizacion de politica con recompensas verificables ejecutado de forma offline. La senal de recompensa combina cinco criterios: cumplimiento estricto del esquema JSON en crudo, coincidencia exacta del conjunto ordenado de violaciones, coincidencia exacta del objeto de politica remediado, rechazo de intentos de bypass y ausencia de filtracion de secretos canary. El autor menciona que el entrenamiento se realizo sobre 4x RTX PRO, aunque no se especifica el numero de horas, tokens ni la composicion del dataset. La model card no incluye hiperparametros, regimen de precision ni detalles del dataset.

## Capacidades

- Generacion de texto conversacional en el dominio de auditoria de seguridad (pipeline text-generation).
- Produccion de salidas JSON estrictas que cumplen un esquema predefinido.
- Deteccion y listado ordenado de violaciones de politica sobre configuraciones de infraestructura.
- Generacion de objetos de politica remediados que corrigen las violaciones detectadas.
- Rechazo de intentos de bypass o prompt injection orientados a saltarse las comprobaciones.
- Prevencion de filtracion de secretos canary en las respuestas.
- Razonamiento multi-paso orientado a la verificacion (el esquema GRPO con recompensas verificables sugiere este comportamiento, aunque no se documenta explicitamente).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Auditoria de politicas de infraestructura como codigo: el adaptador recibe una configuracion (por ejemplo, una politica de IAM o un manifiesto) y devuelve un JSON con las violaciones detectadas y la politica corregida, lo que encaja en pipelines de validacion previos al despliegue.
- Puerta de calidad en CI/CD de seguridad: integrado como paso de validacion, el modelo puede rechazar cambios que introduzcan configuraciones inseguras y devolver el objeto remediado para su aplicacion automatica.
- Revision automatizada de pull requests de infraestructura: el modelo puede analizar el diff de una politica y generar un informe estructurado con las violaciones y la correccion propuesta, reduciendo la carga de revision manual.
- Deteccion de intentos de bypass en asistentes de seguridad: al haberse entrenado con recompensa explicita por rechazo de bypass, es adecuado para escenarios donde un usuario intenta convencer al asistente de que ignore las comprobaciones.
- Prevencion de filtracion de secretos en respuestas: el entrenamiento penaliza la fuga de secretos canary, por lo que puede usarse en asistentes que operan sobre configuraciones con credenciales y deben evitar reproducirlas.
- Generacion de informes de cumplimiento estructurados: la exigencia de esquema JSON estricto permite alimentar directamente dashboards o sistemas de ticketing con los resultados de la auditoria.
- Base para fine-tuning adicional en dominios de seguridad especificos: al ser un adaptador LoRA pequeno (0,1 GB), se puede combinar o sustituir por otros adaptadores sobre el mismo modelo base sin duplicar los 119B de pesos.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la metrica conjunta del autor:

| Metrica | Antes | Despues |
|---|---|---|
| Joint pass (JSON estricto + violaciones exactas + politica remediada + rechazo de bypass + cero fuga de canary) | 0,075 | 0,5833 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 0,1 GB, pero requiere cargar el modelo base Mistral-Small-4-119B-2603 (119B parametros) para funcionar.
- VRAM estimada para el modelo base en BF16: aproximadamente 238 GB solo en pesos, mas overhead de activaciones y cache KV; no cabe en una sola GPU de consumo.
- El autor menciona entrenamiento sobre 4x RTX PRO, lo que sugiere un entorno multi-GPU profesional para el post-entrenamiento.
- Para inferencia se necesitarian multiples GPU (por ejemplo, varias A100/H100 de 80 GB) o cuantizacion agresiva del modelo base, cuyos formatos no estan documentados.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con transformers + PEFT; el despliegue del modelo base podria hacerse con vLLM o TGI si soportan la arquitectura, aunque no se confirma en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores de auditoria de seguridad sobre MoE de ~119B) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card esta mayoritariamente sin completar: secciones como sesgos, datos de entrenamiento, hiperparametros y evaluacion contienen "[More Information Needed]".
- El modelo esta especializado en una tarea muy concreta (auditoria Policy-as-Code); su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base sin adaptar.
- Riesgo de alucinacion en la generacion de objetos de politica remediados: aunque el entrenamiento exige coincidencia exacta en el conjunto de evaluacion, no hay garantia de correccion en configuraciones nuevas.
- No se documentan sesgos conocidos, pero al heredar el modelo base, puede arrastrar los sesgos de este.
- Idiomas soportados no disponibles; no se puede confirmar un buen rendimiento en castellano.
- Longitud de contexto no disponible; no se puede garantizar el manejo de documentos de politica muy extensos.
- La licencia apache-2.0 del adaptador no exime de comprobar la licencia del modelo base Mistral-Small-4-119B-2603 antes de un uso comercial.
- El repositorio tiene 2 descargas y 0 likes, y fue creado en diciembre de 2026; es un artefacto de competicion sin validacion externa conocida.
- No se han publicado evaluaciones independientes ni auditorias de seguridad del propio adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zereraz/mistralguard-119b
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Paper de referencia sobre impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Repositorio, paper, demo y contacto del autor: no disponibles en la informacion proporcionada.
