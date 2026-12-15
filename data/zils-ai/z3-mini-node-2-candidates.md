# zils-ai/z3-mini-node-2-candidates

## Resumen

zils-ai/z3-mini-node-2-candidates es un repositorio de archivo publicado por la organizacion zils-ai que contiene un conjunto de "candidate bodies" (candidatos) entrenados por un minero temprano de Zils y enviados a evaluacion en octubre de 2026. Cada carpeta del repositorio corresponde a una submission tal y como la recibieron los validadores. No se trata de un release oficial de z3 ni de un modelo servido por la API de Zils.

El modelo se etiqueta como `decision-model` dentro del ecosistema Zils y esta construido sobre la arquitectura `qwen3_5` (segun el tag del Hub), con pesos en formato safetensors y codigo personalizado (`custom_code`). Los metadatos del Hub indican 4.539.265.536 parametros totales y un tamano de repositorio de 81,7 GB, lo que sugiere que el archivo incluye multiples variantes o checkpoints candidatos. La licencia declarada es Apache 2.0.

Su relevancia es limitada y de caracter documental: sirve como registro historico del proceso de mineria de Zils y como material de referencia para quienes estudian ese mecanismo, pero no debe confundirse con un modelo listo para produccion. El autor redirige explicitamente a los "weekly soups" (zils-ai/z3-mini-weekly) y a la pagina de la organizacion para los modelos vigentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tag del Hub; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |
| Tamano del repositorio | 81,7 GB |
| Pipeline | no disponible |
| Descargas / likes | 30 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO. El unico dato tecnico estructural es el tag `qwen3_5`, que apunta a la familia de arquitecturas Qwen 3.5, y la presencia de `custom_code`, lo que implica que la carga del modelo requiere ejecutar codigo propio del repositorio (habitualmente mediante `trust_remote_code=True`).

El proceso de entrenamiento se enmarca en el sistema de mineria de Zils: un minero entreno varios "candidate bodies" y los envio a los validadores para su evaluacion en octubre de 2026. No se especifica el algoritmo de mineria, la composicion del dataset ni los criterios de validacion aplicados. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- El repositorio se etiqueta como `decision-model`, lo que sugiere un proposito orientado a toma de decisiones, aunque no se detalla en que consiste esa capacidad.
- Generacion de texto: no confirmada de forma explicita en la documentacion disponible.
- Razonamiento, codigo, matematicas, vision o audio: no disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Archivo historico del proceso de mineria de Zils: el repositorio permite a investigadores y participantes del ecosistema inspeccionar como se estructuraron las submissions de octubre de 2026 y comparar candidatos entre si.
- Auditoria de validacion: al conservar cada submission tal y como la recibieron los validadores, sirve para reproducir o revisar decisiones de evaluacion tomadas por el sistema de Zils.
- Estudio de arquitecturas derivadas de Qwen 3.5: los checkpoints pueden analizarse para entender variaciones introducidas por el minero sobre la base qwen3_5, siempre que se acepte la carga con codigo personalizado.
- Referencia para desarrolladores de mineros: quienes construyan nuevos mineros pueden usar estas submissions como ejemplo de formato y estructura de entrega.
- Experimentacion controlada en entornos aislados: dado el tamano (4.539 millones de parametros y 81,7 GB de repo), puede desplegarse en infraestructura con GPU de gama alta para pruebas internas de carga y comportamiento.
- Base para comparativas internas: permite contrastar el rendimiento de candidatos archivados frente a los modelos vigentes de la serie z3-mini-weekly.

No se recomienda su uso en escenarios de produccion, atencion al cliente, generacion de codigo ni otras aplicaciones finales, ya que el propio autor indica que no es un release ni se sirve por la API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de 4.539 millones de parametros en FP16 requiere aproximadamente 9-10 GB solo para pesos, mas memoria para el contexto y el overhead del runtime; en cuantizacion de 8 bits rondaria los 5 GB y en 4 bits unos 3 GB. Estas cifras son estimaciones genericas y no estan confirmadas por el autor.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) en FP16, y en GPUs de 8-12 GB con cuantizacion, siempre que la arquitectura qwen3_5 sea compatible con los runtimes habituales.
- Capacidad en GPU consumer: probable en RTX 4090 y similares en FP16; en GPUs de 8 GB requeriria cuantizacion y verificacion previa.
- Opciones de despliegue: no documentadas. Al usar `custom_code`, es necesario confiar en el codigo del repositorio; la compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta confirmada y depende de que la arquitectura qwen3_5 y el codigo personalizado esten soportados.
- Latencia y throughput: no disponibles.
- Nota: el repositorio ocupa 81,7 GB, por lo que conviene descargar solo las carpetas o checkpoints necesarios en lugar del repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| zils-ai/z3-mini-node-2-candidates | 4.539 M (metadatos Hub) | no disponible | Apache 2.0 | Archivo de candidatos, no es release | No servido por la API de Zils |
| zils-ai/z3-mini-weekly | no disponible | no disponible | no disponible | Modelos vigentes ("weekly soups") | Recomendado por el autor para uso actual |
| Qwen 3.5 (familia base) | no disponible | no disponible | no disponible | Release oficial de la familia | Arquitectura de referencia del tag `qwen3_5` |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de produccion: el autor indica explicitamente que ninguna de estas carpetas es un release de z3 ni se sirve por la API de Zils.
- Requiere ejecutar codigo personalizado (`custom_code`), lo que implica riesgos de seguridad si no se audita el repositorio antes de cargarlo.
- Documentacion muy escasa: sin contexto, idiomas, benchmarks ni detalles de entrenamiento, no es posible evaluar su calidad de forma objetiva.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni evaluaciones publicadas, se desconoce su comportamiento en tareas generativas.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de archivo y la falta de soporte hacen desaconsejable su uso en produccion.
- Tamano del repositorio (81,7 GB): puede suponer un coste significativo de almacenamiento y ancho de banda si se descarga completo.
- Fecha de creacion y actualizacion (octubre y diciembre de 2026): se trata de un artefacto historico, no mantenido de forma activa segun la model card.
- No hay garantia de compatibilidad con runtimes estandar de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zils-ai/z3-mini-node-2-candidates
- Modelos semanales vigentes: https://huggingface.co/zils-ai/z3-mini-weekly
- Pagina de la organizacion Zils: https://huggingface.co/zils-ai
- Documentacion sobre el proceso de mineria: https://docs.zils.ai
