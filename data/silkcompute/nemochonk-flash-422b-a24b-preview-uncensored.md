# silkcompute/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es una version "abliterated" (sin rechazo) y anunciada como proximamente disponible del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicado por silkcompute. Se trata de un modelo de mezcla de expertos (MoE) de 422.000 millones de parametros totales con 24.000 millones activos por token, con una ventana de contexto de 1.048.576 tokens y capacidad multimodal de entrada (texto e imagenes). Segun la model card, el modelo se orienta a razonamiento con esfuerzo configurable (niveles `low`, `high` y `max`), tool calling y generacion de codigo.

El punto relevante para evaluacion es que, en el momento de esta ficha, los pesos y el acceso via API no estan publicados: la model card indica explicitamente que se anadiran cuando esten listos. Por tanto, no hay artefactos descargables ni resultados de benchmarks verificables para esta variante. La ficha recoge las especificaciones declaradas por el autor y las advertencias correspondientes.

El modelo se publica bajo el pipeline `image-text-to-text`, con el tag de idioma `en` y sin licencia especificada en la informacion disponible, lo que condiciona cualquier uso en produccion hasta que se aclare la licencia heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer multimodal segun los tags del repositorio |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (pesos aun no publicados) |

## Arquitectura y entrenamiento

La informacion disponible indica una arquitectura de mezcla de expertos con 422.000 millones de parametros totales y 24.000 millones activos por token, lo que situa la eficiencia de inferencia en el rango de un modelo denso de 24B. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas de texto e imagen. Incluye un mecanismo de esfuerzo de razonamiento configurable en tres niveles (`low`, `high`, `max`), lo que sugiere un modo de razonamiento extendido controlable por el usuario o por la API.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre tecnicas concretas de atencion o decodificacion. La variante es un proceso de "abliteration" aplicado sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, tecnica que modifica los pesos para reducir los comportamientos de rechazo; el autor no detalla la metodologia empleada ni el grado de degradacion asociado. Tampoco se indica si la informacion multimodal del modelo base se conserva intacta tras el proceso.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento de esfuerzo configurable (`low`, `high`, `max`).
- Procesamiento de entradas de texto e imagen (pipeline `image-text-to-text`).
- Tool calling y function calling, segun los tags del repositorio.
- Soporte para agentes de codigo: la model card menciona integracion con el CLI `npx silkcompute` para coding agents.
- Generacion de codigo.
- Comportamiento "uncensored" o "abliterated": el autor declara la reduccion de rechazos del modelo base.
- Ventana de contexto de hasta 1.048.576 tokens para entradas extensas.
- Integracion con clientes compatibles con las APIs de OpenAI y Anthropic una vez publicado el acceso.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede cargar arboles de codigo extensos, multiples ficheros y documentacion en una sola peticion, lo que resulta adecuado para tareas de revision y refactorizacion a escala de proyecto. Depende de la disponibilidad de los pesos, que aun no estan publicados.
- Agentes de programacion multi-paso: el soporte declarado de tool calling y la integracion prevista con el CLI `npx silkcompute` lo orientan a bucles de ejecucion de comandos y edicion de ficheros; el nivel de esfuerzo de razonamiento permite ajustar coste y latencia por paso.
- Procesamiento de documentos tecnicos con imagenes: al aceptar texto e imagen, puede extraer informacion de diagramas, capturas o figuras junto con el texto de manuales y especificaciones en una misma peticion.
- Atencion sobre contexto muy largo en analisis legal o tecnico: los 1.048.576 tokens permiten resumir y consultar expedientes o informes extensos sin trocear en exceso, siempre que la calidad de recuperacion en ventanas tan largas se valide empiricamente.
- Razonamiento intensivo bajo demanda: el nivel de esfuerzo `max` encaja en tareas de matematicas, planificacion o depuracion donde interesa un modo de razonamiento extendido, reservando `low` para tareas triviales.
- Uso mediante API compatible con OpenAI y Anthropic: los clientes existentes podrian apuntar a `https://api.silkcompute.com` sin reescribir integraciones, lo que reduce el coste de adopcion cuando el servicio este disponible.
- Generacion de codigo en pipelines automatizados: los tags de `coding` y `tool-calling` sugieren su uso en tareas de autocompletado y generacion de pruebas, aunque sin benchmarks publicados no hay evidencia cuantitativa de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para esta variante porque los pesos no estan publicados. Como referencia teorica, un modelo MoE de 422B totales y 24B activos en precision de 16 bits requiere almacenar los 422B parametros completos (del orden de 800 GB o mas), muy por encima de una GPU individual; con cuantizacion agresiva de 4 bits el almacenamiento se reduciria a unos 200-250 GB, aunque estos calculos no estan confirmados por el autor.
- GPU recomendadas: no disponibles. Por el tamano total de parametros, el despliegue realista requeriria nodos multi-GPU (A100/H100 80 GB en configuraciones de 4 a 8 unidades o mas), no una GPU consumer.
- GPU consumer: no cabe en tarjetas consumer como una RTX 4090 (24 GB) salvo escenarios de offloading extremo a RAM, no documentados por el autor.
- Opciones de despliegue: el autor anuncia acceso mediante API en `https://api.silkcompute.com` para clientes OpenAI y Anthropic, y via `npx silkcompute` para agentes de codigo. No se indican soportes de vLLM, llama.cpp, Ollama o TGI para pesos locales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| silkcompute/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos | 1.048.576 tokens | no disponible | Anunciado, pesos no publicados |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B totales / 24B activos | no disponible en la informacion proporcionada | no disponible | Modelo base referenciado |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento para ninguna de las alternativas evaluadas en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos y el acceso via API no estan publicados; la model card declara explicitamente que se anadiran cuando esten listos. Cualquier evaluacion numerica o prueba de inferencia no es posible en la fecha de esta ficha.
- Ausencia de datos de benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni otros que permitan estimar el rendimiento real.
- Licencia no disponible: al ser una modificacion de un modelo base de terceros (mistralai), la licencia heredada condiciona el uso comercial y la redistribucion. No debe asumirse permisividad.
- Sobrecoste de almacenamiento: pese a los 24B parametros activos, los 422B totales obligan a alojar todos los expertos, lo que encarece el despliegue local frente a un modelo denso de 24B.
- Idiomas: solo se declara ingles (`en`); no hay soporte documentado de castellano ni de otros idiomas.
- Comportamiento abliterated: la reduccion de rechazos puede aumentar la probabilidad de generar contenido inapropiado o de degradar capacidades tras la intervencion en los pesos; el autor no publica analisis de degradacion.
- Riesgo de alucinacion: no existe evaluacion publicada del comportamiento del modelo en tareas de contexto largo (hasta 1M de tokens), donde la degradacion de la atencion es habitual.
- Documentacion limitada: no se especifican cuantizaciones, formato de pesos ni metodologia de entrenamiento, lo que dificulta auditar el artefacto.
- Entrada multimodal declarada por pipeline, pero sin detalles de resolucion, numero de imagenes por peticion ni cobertura de tareas de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/silkcompute/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Modelos activos de Silk Compute: https://silkcompute.com/models?utm_source=huggingface&utm_medium=model_card&utm_campaign=nemochonk-flash-422b-a24b-preview-uncensored
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart?utm_source=huggingface&utm_medium=model_card&utm_campaign=nemochonk-flash-422b-a24b-preview-uncensored
- Guia del CLI: https://silkcompute.com/docs/cli?utm_source=huggingface&utm_medium=model_card&utm_campaign=nemochonk-flash-422b-a24b-preview-uncensored
- Perfil en Hugging Face: https://huggingface.co/silkcompute
- API: https://api.silkcompute.com
