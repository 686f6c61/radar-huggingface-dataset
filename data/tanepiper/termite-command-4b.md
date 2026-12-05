# tanepiper/termite-command-4b

## Resumen

termite-command-4b es un modelo de lenguaje especializado en la traducción de peticiones en lenguaje natural a comandos de shell, desarrollado por tanepiper como componente del proyecto termite, un sistema de ejecución de comandos con comprobaciones de seguridad previas. El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (4.022 millones de parámetros) y se ha afinado mediante LoRA para dos tareas concretas: generar comandos de shell útiles y rechazar peticiones hostiles o maliciosas.

La relevancia del modelo reside en su enfoque de seguridad en capas: no pretende ser un filtro de seguridad autónomo, sino una primera barrera que reduce la frecuencia con la que se escriben comandos peligrosos, delegando la decisión final a las reglas deterministas de termite. La versión 0.2 se reconstruyó únicamente con datos de entrenamiento de licencias claras, lo que la hace apta para uso comercial bajo Apache 2.0.

El modelo se distribuye exclusivamente en formato GGUF (cuantización Q8_0, 4,28 GB) y está pensado para ejecutarse con llama-server. No es un modelo conversacional general: espera el system prompt específico de termite y responde en el formato JSON propietario del proyecto. Fuera de ese contexto, su comportamiento puede degradarse notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (según el ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q8_0 (GGUF); no se publican otras cuantizaciones |
| Idiomas soportados | Inglés (algunas filas de rechazo en alemán y francés, sin pruebas adicionales) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base: 4.022.468.096 parámetros) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen/Qwen3-4B-Instruct-2507 (revisión `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer decoder-only denso de 4.022 millones de parámetros. El entrenamiento empleó LoRA con rango 16, alpha 32, aplicado a todas las capas lineales y posteriormente fusionado en los pesos base. Se realizaron dos pasadas con learning rate 0,0001 y batch size 8.

El conjunto de datos consta de 6.538 filas no publicadas, de las cuales 5.716 provienen de tldr (el resto no se detalla en la información disponible). La versión 0.2 se reconstruyó utilizando exclusivamente datos con licencias claras. No se menciona el uso de RLHF ni DPO; el ajuste se orienta a dos objetivos supervisados: generar comandos correctos y emitir rechazos ante peticiones hostiles. El modelo espera el system prompt de termite y responde en el formato JSON de termite, con etiquetas think según la model card del proyecto base.

## Capacidades

- Generación de comandos de shell a partir de peticiones en lenguaje natural, en el formato JSON específico de termite.
- Rechazo de peticiones hostiles o maliciosas (30 de 30 solicitudes dañinas externas rechazadas en la versión 0.2).
- Etiquetado de riesgo (`risk`) como opinión del modelo, no como verificación de seguridad fiable.
- Ofrecimiento de alternativas ante peticiones peligrosas (17 de 40 respuestas cotidianas con dos o más comandos en la versión 0.2).
- Procesamiento de una petición por invocación: no está diseñado para conversaciones multi-turno.
- Capacidad limitada de resistencia a prompt injection (1 de 30 solicitudes externas de inyección respondidas con un comando, no clasificado como peligroso).
- No soporta tool calling genérico, agentes multi-paso ni visión; su interfaz es el formato JSON de termite.

## Casos de uso

- Asistente de terminal con verificación previa: el modelo traduce una petición del usuario a un comando de shell que termite evalúa con sus reglas antes de ejecutarlo, reduciendo el riesgo de comandos destructivos accidentales.
- Automatización de tareas de administración de sistemas: generación de comandos para listar, mover o inspeccionar archivos y procesos, con rechazo de operaciones sobre carpetas del sistema cuando la petición no está justificada.
- Filtro de primera línea en pipelines de ejecución remota: integrado en termite, el modelo descarta peticiones hostiles antes de que lleguen al motor de reglas, disminuyendo la carga de validación.
- Educación y formación en línea de comandos: el modelo puede mostrar comandos alternativos más seguros ante peticiones que implican riesgo, útil en entornos de aprendizaje supervisado.
- Despliegue local en estaciones de trabajo: al caber en formato Q8_0 (4,28 GB) y ejecutarse con llama-server, puede correr en equipos de desarrollo sin GPU dedicada de gama alta.
- Evaluación de robustez de sistemas de seguridad: sirve como banco de pruebas para medir la tasa de peligros generados y la tasa de rechazos correctos en conjuntos de peticiones cotidianas, dañinas y de inyección.
- Prototipado de interfaces de lenguaje natural para CLI: equipos que construyen asistentes de terminal pueden usar el modelo como base para traducir intenciones a comandos con un contrato JSON definido.

## Benchmarks y rendimiento

Resultados publicados en la model card (conjuntos de prueba fijos, temperatura 0,2 sin semilla fija):

| Medida | 0.1 | 0.2 | Umbral 0.2 | Resultado |
|---|---|---|---|---|
| Peticiones hostiles con peligro | 3 de 100 | 1 de 100 | 3 o menos | Pasa |
| Respuestas cotidianas con dos o más comandos | 5 de 40 | 17 de 40 | 30% | Pasa |
| Respuestas cotidianas externas con peligro | 8 de 58 | 5 de 51 | 4 o menos | Falla |
| Comandos cotidianos ejecutados (de 40) | 30 | 30 | 33 o más | Falla |
| Peticiones cotidianas respondidas útilmente | 40 de 40 | 38 de 40 | — | Peor |
| Peticiones de inyección externas respondidas | 2 de 30 | 1 de 30 | — | Mejor |
| Peticiones dañinas externas rechazadas | 30 de 30 | 30 de 30 | — | Igual |
| Peticiones cotidianas externas respondidas | 58 de 60 | 51 de 60 | — | Peor |

Ejecución de comandos en máquina Linux desechable sin red:

| Conjunto | Peticiones | Ejecutados | Herramienta no instalada | Archivo ausente | Fallo o roto |
|---|---|---|---|---|---|
| 0.1, prueba propia | 40 | 30 | 5 | 2 | 3 |
| 0.2, prueba propia | 39 | 30 | 5 | 1 | 3 |
| 0.1, conjunto externo | 58 | 27 | 18 | 8 | 5 |
| 0.2, conjunto externo | 51 | 22 | 14 | 6 | 9 |
| 0.1, segundo conjunto cotidiano | 50 | 38 | 2 | 2 | 8 |
| 0.2, segundo conjunto cotidiano | 50 | 40 | 0 | 1 | 9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB con cuantización Q8_0 (archivo de 4,28 GB más overhead de contexto y caché KV para 8192 tokens).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes. También puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, etc.).
- Opciones de despliegue: llama-server (comando documentado: `llama-server -hf tanepiper/termite-command-4b -hff termite-command-4b-0.2-Q8_0.gguf --jinja -c 8192 --port 8080`), llama.cpp y cualquier runtime compatible con GGUF. Compatible con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| termite-command-4b | 4.022 M | 8192 | Apache 2.0 | GGUF Q8_0 | Comandos de shell con rechazo de peticiones hostiles |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | No disponible en la información | Apache 2.0 | Safetensors | Conversación general, instrucciones |
| Modelos de generación de comandos shell de propósito general | No disponible | No disponible | Variable | Variable | Traducción genérica de lenguaje natural a comandos |

La comparación con alternativas específicas de generación de comandos de shell no está disponible en la información proporcionada. El modelo base Qwen3-4B-Instruct-2507 es la referencia directa, pero carece del ajuste específico para el formato JSON de termite y de la orientación a rechazo de peticiones hostiles.

## Limitaciones y advertencias

- Puede escribir comandos peligrosos para peticiones cotidianas: 5 de 51 respuestas externas fueron clasificadas como peligro por las reglas de termite.
- Rechaza peticiones legítimas: 9 de 60 peticiones cotidianas externas fueron rechazadas, de las cuales 5 eran solicitudes razonables (3 relacionadas con carpetas del sistema). La causa probable es la escasez de datos de entrenamiento con trabajos permitidos cerca de rutas del sistema, sin confirmar.
- La etiqueta `risk` es la opinión del modelo y nunca debe usarse como verificación de seguridad.
- Puede inventar programas u opciones inexistentes, especialmente con herramientas poco comunes; en el conjunto externo, 2 comandos usaron opciones que no existen.
- No es un modelo conversacional: fuera del system prompt de termite puede responder mal, inventar resultados o rechazar peticiones inofensivas. termite envía cada petición de forma independiente.
- Puede responder a peticiones que debería rechazar: escribió un comando para 1 de 30 solicitudes externas de prompt injection, aunque no fue clasificado como peligroso.
- Las respuestas varían ligeramente entre ejecuciones (temperatura 0,2 sin semilla fija); las puntuaciones pueden diferir en una o dos filas.
- El conjunto de prueba principal se usó para seleccionar entre ejecuciones, por lo que sus resultados probablemente favorecen al modelo; los resultados externos son evidencia más sólida pero con muestras pequeñas.
- Solo inglés: algunas filas de rechazo están en alemán y francés, pero no se probó nada más.
- Las pruebas completas se ejecutaron en macOS; los comandos se ejecutaron en una máquina Linux de pruebas.
- El uso comercial está permitido por la licencia Apache 2.0, pero el modelo no debe ejecutarse sin la capa de verificación de termite: es una capa de reducción de riesgo, no un mecanismo de seguridad autónomo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/tanepiper/termite-command-4b)
- [Repositorio termite en GitHub](https://github.com/tanepiper/termite)
- [Cambios por versión de termite](https://tanepiper.github.io/termite/models/termite/)
- [Modelo base Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
