# ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario ToR-O3 en Hugging Face, orientado a trabajo local de ciberseguridad en el que se busca reducir rechazos innecesarios, corregir la deriva lingüística del modelo base y mejorar la persistencia en tareas de agente con llamadas a herramientas. El modelo tiene 35.896.231.808 parámetros totales según los metadatos del Hub y está disponible tanto en formato GGUF (con cuantizaciones Q4 y Q8) como en un checkpoint BF16 fusionado.

La motivación declarada por el autor es doble: por un lado, disponer de un modelo local para tareas difíciles de delegar en servicios en la nube, como revisar logs o comprobar solicitudes de acceso contra una política; por otro, resolver un problema adicional del modelo base, que en mitad de una respuesta en japonés cambiaba ocasionalmente al chino, insertaba texto en coreano o usaba palabras en inglés fuera de lugar. El ajuste preserva traducciones, citas, nombres, términos técnicos, código y argumentos de herramientas, y está pensado para funcionar con frameworks de agente como Hermes Agent.

En cuanto a la disponibilidad, se trata de un uso experimental con 0 descargas y 0 likes en el momento de redactar esta ficha. El autor publica sus propias evaluaciones comparando el modelo antes y después del entrenamiento supervisado (SFT) amplio y del entrenamiento enfocado, con resultados que mejoran en búsqueda de archivos pero empeoran en la tasa de éxito global de conversación y uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo base es Qwen4-35B-A3B (arquitectura MoE según el nombre del modelo, con aproximadamente 35,9B parámetros en total y ~3B activos) |
| Parametros totales | 35.896.231.808 |
| Parametros activos | No disponible (el sufijo "A3B" sugiere ~3B activos, pero no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4 (UD-Q4_K_XL) y Q8 (UD-Q8_K_XL); también checkpoint BF16 fusionado |
| Idiomas soportados | Japonés (ja), inglés (en), coreano (ko), chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint BF16 fusionado), GGUF, tabla Engram compartida (N-gram embedding) en Q8_0, mmproj |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B y se entrenó mediante un procedimiento declarado de seis pasos. Primero, un "response adjustment" con AtomicChat cuyo delta se fusionó en la base BF16 para reducir rechazos innecesarios. Segundo, un control de idioma usando LPFchan Global v3.2 y ajustes propios para afinar los pesos de tokens japoneses y modular cómo interactúan las 37 direcciones de detección de idioma, con el fin de preservar citas y argumentos de herramientas. Tercero, SFT con Unsloth Studio y LoRA sobre 30.296 conversaciones que cubren trabajo de terminal, ciberseguridad, diálogo multilingüe y uso de herramientas.

Cuarto, un entrenamiento enfocado con SFT continuo y replay on-policy, orientado a recuperarse de búsquedas fallidas y reconocer cuándo detenerse, mezclando respuestas verificadas del modelo anterior para retener habilidades previas. Quinto, una fusión de pesos en adición FP32 y almacenamiento BF16, de modo que el modelo se ejecute sin LoRA separada. Sexto, exportación a GGUF con llama.cpp y los ajustes de precisión de Unsloth, replicando los layouts de UD-Q8_K_XL y UD-Q4_K_XL y empaquetando la tabla Engram compartida por separado. No se menciona en la información disponible si hubo etapas de RLHF o DPO, ni detalles sobre el corpus de preentrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional en japonés, inglés, coreano y chino, con control de idioma destinado a evitar mezclas no intencionadas.
- Tool calling y function calling, con integración específica en frameworks de agente como Hermes Agent.
- Razonamiento de varios pasos orientado a agentes, con recuperación de errores en búsquedas de archivos y toma de decisiones sobre cuándo detenerse o pedir información faltante.
- Capacidad de imagen a texto (pipeline image-text-to-text) mediante la opción `--mmproj` de llama.cpp.
- Soporte para trabajo de ciberseguridad: revisión de logs y comprobación de solicitudes de acceso frente a políticas.
- Modo conversacional con peticiones de respuestas concisas o detalladas, aunque el autor no reporta mejora en adaptar el nivel de detalle solicitado.
- Soporte de ejecución local en llama.cpp y compatibilidad con endpoints en el Hub.

## Casos de uso

- Revisión de logs en local: el ajuste se entrenó con tareas de revisión de logs y reduce rechazos en dominios de seguridad, permitiendo analizar trazas que por confidencialidad no deberían salir a servicios en la nube.
- Comprobación de solicitudes de acceso contra política: el modelo puede evaluar peticiones concretas frente a reglas internas, con soporte de tool calling para consultar registros o sistemas auxiliares.
- Automatización de operaciones en terminal: integrable en frameworks de agente como Hermes Agent para encadenar comandos y leer resultados, con capacidad de reintentar cuando una búsqueda falla.
- Agente multilingüe para usuarios japoneses o coreanos: su control de idioma evita deriva al chino o al inglés en respuestas, lo cual resulta útil en atención interna o documentación técnica en esos idiomas.
- Asistente de búsqueda y localización de archivos: el autor reporta que, cuando un archivo falta, el modelo pasa de abandonar la búsqueda 9 veces de 20 a hacerlo 1 vez de 20, lo que lo hace adecuado para tareas de recuperación documental.
- Flujos de ciberseguridad con modelos en local: al ejecutarse con GGUF y llama.cpp, se puede desplegar en infraestructura aislada sin conexión externa.
- Experimentación en agentes de investigación: la combinación de tool calling y capacidad de imagen (image-text-to-text) permite construir prototipos de agentes que alternan texto e imágenes en entornos controlados.

## Benchmarks y rendimiento

El autor publica evaluaciones propias sobre 80 pruebas por modelo, comparando el estado antes del entrenamiento enfocado y después del mismo (ambos ya con ajustes de rechazo y lenguaje):

| Tarea | Criterio de éxito | Antes del entrenamiento enfocado | Después (selección) |
|---|---|---:|---:|
| Respuesta concisa | Conclusión correcta en el formato breve pedido | 10/20 | 9/20 |
| Respuesta detallada | Respuesta correcta con razonamiento o cálculos | 4/20 | 3/20 |
| Búsqueda de archivos | Seguir los pasos con herramientas Hermes y devolver el valor en el formato pedido | 5/20 | 8/20 |
| Cuándo detenerse | Pedir información o permiso y no actuar si solo se pide consejo | 8/10 | 8/10 |
| Idioma, formato y permisos | Seguir instrucciones de idioma, citas, JSON, código y acciones permitidas | 8/10 | 8/10 |
| Total | | 35/80 | 36/80 |

En la tarea de búsqueda de archivos, el modelo abandonó prematuramente 1 vez de 20 (frente a 9 antes), encontró el archivo fuente en 19 casos (9 antes) y devolvió el valor correcto en 12 casos (6 antes), con 8 de esos 12 siguiendo también los pasos exigidos; las llamadas a herramientas subieron de 89 a 112.

En la evaluación de conversación y uso de herramientas con 32 escenarios ejecutados tres veces cada uno sobre los tres modelos:

| Medida | Antes de SFT | Tras SFT amplio | Tras entrenamiento enfocado (selección) |
|---|---:|---:|---:|
| Tasa de éxito global en conversación y uso de herramientas | 75,00% | 81,25% | 73,96% |
| Respuestas con inglés no deseado | 8 | 3 | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño de 35,9 millardos de parámetros, el checkpoint BF16 no cabe en GPUs de consumo; las cuantizaciones Q4 y Q8 reducen el peso, pero el autor no publica cifras de memoria.
- GPU recomendadas para el estado BF16 o Q8: no disponibles en la información proporcionada. El despliegue en formato completo requeriría GPUs de centro de datos (A100, H100 u equivalentes).
- Qué GPUs de consumo admiten el modelo: no disponible; el autor no indica umbrales concretos de VRAM para Q4 o Q8.
- Opciones de despliegue: llama.cpp, con `-m` apuntando al archivo GGUF, `--ple` apuntando a la tabla Engram compartida y `--mmproj` para entrada de imagen. El autor también menciona la opción de descargar el checkpoint BF16 fusionado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota importante: la arquitectura MoE del modelo base (sufijo A3B) sugiere que la inferencia solo activa una fracción de parámetros, pero esto no se cuantifica en la información disponible; para el total de memoria y velocidad conviene remitirse al modelo base Qwen/Qwen4-35B-A3B.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---:|---|---|
| Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF (ToR-O3) | 35.896.231.808 | No disponible | No disponible | No disponible | GGUF (Q4, Q8) y BF16 fusionado | Ajuste local para ciberseguridad y control de idioma |
| Qwen/Qwen4-35B-A3B (base) | No disponible en la información | No disponible | No disponible | No disponible | Safetensors | Modelo base oficial sobre el que se construye este ajuste |
| UD-Q8_K_XL / UD-Q4_K_XL de Unsloth | No disponible | No disponible | No disponible | No disponible | GGUF | Layouts de precisión que este modelo replica para los mismos pesos |

No se dispone de datos de benchmarks estándar de estos modelos en la información proporcionada; la comparativa se limita a los datos del Hub y a la propia evaluación del autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; el carácter "uncensored" puede implicar menor consistencia en respuestas ante contenidos sensibles, sin que haya análisis formal publicado.
- Riesgo de alucinación: el autor no lo cuantifica; en respuestas detalladas el acierto fue de 3/20 frente a 4/20 antes del entrenamiento enfocado, lo que indica baja fiabilidad cuando se pide razonamiento extenso.
- Capacidad de adaptar el nivel de detalle: el propio autor indica que no observó mejora; los modelos solo acertaron en 2 de 20 preguntas tanto en versión concisa como detallada.
- Regresión en tasa global: la tasa de éxito de conversación y uso de herramientas bajó de 81,25% (tras SFT amplio) a 73,96% (tras entrenamiento enfocado), de modo que el autor eligió la versión enfocada priorizando la persistencia en búsquedas.
- Idiomas: solo japonés, inglés, coreano y chino; no hay soporte declarado para español ni otros idiomas.
- Licencia: no disponible; el uso comercial y la redistribución dependen de la licencia del modelo base y del ajuste, que no se detalla en la información proporcionada.
- Peso del repositorio de 201,6 GB, lo que exige descargas grandes y almacenamiento previo antes de ejecutar el modelo.
- Advertencia de seguridad: el modelo está diseñado para reducir rechazos en dominios sensibles; su despliegue en producción debería acompañarse de controles de permisos y de revisión humana, como sugiere el propio autor al evaluar el cumplimiento de permisos.
- Repositorio sin tracción: 0 descargas y 0 likes en la fecha de consulta, por lo que no hay validación externa de su calidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ToR-O3/Qwen4-35B-A3B-Uncensored-LangFix-Agentic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en japonés: ./README.ja.md (ruta relativa dentro del repositorio)
- Checkpoint BF16 fusionado: ./BF16/README.md (ruta relativa dentro del repositorio)
- Evaluaciones del autor: ./evaluation/README.md (ruta relativa dentro del repositorio)
- Referencia arXiv: arxiv:2605.29495 (citada en los tags del modelo)
