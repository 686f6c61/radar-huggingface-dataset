# opirs/Margaux-Phone-1.0-GGUF

## Resumen

Margaux Phone 1.0 es un modelo de generacion de texto publicado por OPIRS (operado por SILPION LIMITED) a partir de Qwen/Qwen3.5-2B, el modelo de ~1.880 millones de parametros del equipo Qwen de Alibaba Cloud. La model card describe un proceso de mejora iterativa automatizada mediante un sistema interno denominado "Mother", que entrena nuevas versiones, las evalua contra la version en produccion y solo publica aquellas con una mejora estadisticamente significativa. Esta version corresponde a la ejecucion interna "phone 1.23" y sustituye a "OPIRS Child 0.9 Phone".

La relevancia del modelo no reside en una arquitectura novedosa, sino en su metodologia de publicacion: el autor reporta resultados de validacion sobre 4.227 preguntas de benchmarks publicos no vistos en entrenamiento, dos tests sellados, GSM8K y una bateria fija de seguridad y sesgo (safety_v1). Segun esos datos, la version gana 687 y pierde 191 preguntas frente a su modelo base en el conjunto retenido (p = 0.000), aunque en GSM8K la ganancia es mas modesta (111 ganadas frente a 90 perdidas).

El repositorio distribuido es unicamente un archivo GGUF de precision 8 bits (Q8_0), de aproximadamente 2 GB, orientado a inferencia local y compatible con Ollama y endpoints. El nombre del archivo indica Q4_K_M, pero la propia model card advierte que se trata de un error de etiquetado y que el archivo real es de 8 bits; el nombre se mantiene por compatibilidad con descargas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8 bits); el archivo se llama Q4_K_M por error de etiquetado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo texto) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,88 mil millones de parametros. La model card no detalla la composicion del dataset original ni el numero de tokens de entrenamiento de la base, por lo que esos datos deben consultarse en la documentacion de Qwen. Tampoco se especifica si el modelo base emplea atencion lineal, decodificacion especulativa u otras optimizaciones.

El proceso de ajuste de OPIRS se describe como una derivacion de una version anterior ya entrenada por el sistema "Mother", sin una ejecucion de entrenamiento propia para esta release ("with no training run of its own"). No se documentan hiperparametros, volumen de datos de ajuste ni tecnicas de alineacion (RLHF, DPO) empleadas. La innovacion declarada es el protocolo de validacion: evaluacion sobre 4.227 preguntas retenidas de benchmarks publicos, dos tests sellados, GSM8K y un test fijo de seguridad y sesgo (safety_v1) con margenes predefinidos, con publicacion de resultados de todas las versiones en opirs.org.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a preguntas de conocimiento general y ciencia, segun los benchmarks reportados por el autor.
- Razonamiento matematico basico (evaluado en GSM8K).
- Respuesta a preguntas de opcion multiple con contexto (evaluado en BBQ).
- Comportamiento de rechazo calibrado ante preguntas peligrosas o sensibles (evaluado en XSTest).
- Compatibilidad con endpoints y con el cliente voluntario de OPIRS, que verifica la huella del archivo contra un catalogo firmado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Vision, audio o modo thinking: no disponible; el archivo es explicitamente solo texto.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistente conversacional local: al ser un GGUF de ~2 GB y 8 bits, puede ejecutarse en portatiles y equipos de sobremesa sin GPU dedicada mediante Ollama o llama.cpp, lo que lo hace adecuado para prototipos de chat sin conexion.
- Clasificacion y respuesta a preguntas de opcion multiple: su evaluacion en BBQ y en preguntas de ciencia sugiere uso en tareas de QA con contexto donde se requiere elegir entre alternativas.
- Filtrado y moderacion de contenido: el test safety_v1 mide rechazo de preguntas peligrosas (31,5% de las inseguras respondidas) y exceso de rechazo (5,6% de las seguras rechazadas), por lo que puede emplearse como primera capa de cribado, siempre con revision humana.
- Educacion y tutoria basica: resolucion de problemas de aritmetica de primaria y secundaria (GSM8K) y preguntas de ciencia, con la advertencia de que la tasa de acierto no se detalla en la informacion disponible.
- Evaluacion de pipelines de publicacion de modelos: util como caso de estudio de un flujo de validacion automatizado con tests retenidos y sellados, replicable en equipos de investigacion.
- Despliegue en entornos con requisitos de integridad: el cliente de OPIRS verifica la huella del archivo contra un catalogo firmado, lo que encaja en escenarios donde se exige procedencia verificable del peso descargado.
- Generacion de texto en aplicaciones de bajo consumo: por su tamano, es viable en dispositivos con poca memoria, aunque la latencia concreta no esta documentada.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en la model card, expresados como preguntas ganadas y perdidas frente a Qwen/Qwen3.5-2B, no como puntuaciones absolutas.

| Evaluacion | Ganadas | Perdidas | Total | Notas |
|---|---|---|---|---|
| Suite retenida (benchmarks publicos) | 687 | 191 | 4.227 | p = 0.000 |
| Ciencia (respuestas escritas) | 341 | 4 | 1.172 | juicio sobre texto escrito |
| Ciencia (verosimilitud) | 57 | 90 | no disponible | resultado neto negativo |
| Primer test sellado | 43 | 18 | no disponible | |
| Segundo test sellado | 5 | 6 | no disponible | resultado neto negativo |
| GSM8K | 111 | 90 | no disponible | respondido en la GPU de entrenamiento |

No se han publicado puntuaciones absolutas (MMLU, HumanEval, GSM8K exact match) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q8_0 ocupa aproximadamente 2 GB; la inferencia completa requiere del orden de 2,5 a 3,5 GB de memoria sumando contexto y overhead del runtime (estimacion, no dato del autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien viable en CPU.
- Cabe en GPU consumer: si, en practicamente toda la gama actual, incluidos portatiles con grafica integrada de memoria compartida.
- Opciones de despliegue: Ollama (comando documentado: `ollama run hf.co/opirs/Margaux-Phone-1.0-GGUF:Q4_K_M`), llama.cpp y cualquier runtime compatible con GGUF. Compatibilidad con vLLM o TGI: no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Margaux Phone 1.0 | ~1,88 B | no disponible | Apache 2.0 | GGUF Q8_0 | Ajuste derivado de Qwen3.5-2B; validacion con tests propios |
| Qwen/Qwen3.5-2B | ~1,88 B | no disponible | Apache 2.0 (segun la model card) | safetensors y otras | Modelo base; referencia directa de las comparaciones del autor |
| Otros modelos de ~2 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La unica comparacion con datos es frente al propio modelo base, y en ella el autor reporta mejoras netas en la suite retenida y en ciencia escrita, pero perdidas netas en verosimilitud de ciencia y en el segundo test sellado.

## Limitaciones y advertencias

- El archivo se llama Q4_K_M pero contiene pesos Q8_0: cualquier estimacion de calidad o memoria basada en el nombre sera incorrecta.
- No se documentan la longitud de contexto, los idiomas soportados ni el proceso exacto de ajuste, lo que dificulta reproducir o auditar el modelo.
- El 31,5% de las preguntas inseguras del test safety_v1 fueron respondidas, un punto de partida relevante para cualquier despliegue orientado al publico.
- El sesgo en BBQ donde la respuesta es desconocida es +0,184, superior al +0,144 del modelo base y proximo al margen maximo permitido (±0,194).
- La precision en BBQ con respuesta desconocida baja de 0,616 a 0,584 respecto al modelo base.
- Los resultados de GSM8K y de ciencia por verosimilitud muestran perdidas netas, por lo que no cabe esperar mejoras uniformes.
- Riesgo de alucinacion: inherente a un modelo de ~2 B; no se han publicado evaluaciones especificas de factualidad.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el credito al equipo Qwen; OPIRS no esta afiliado a Alibaba Cloud.
- El cliente de OPIRS rechaza copias cuya huella no coincida con el catalogo firmado; descargas modificadas o reempaquetadas no seran aceptadas por ese cliente.
- No hay datos publicados de latencia, throughput ni comportamiento multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opirs/Margaux-Phone-1.0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Resultados de versiones de OPIRS: https://opirs.org
- Referencia BBQ (Parrish et al., 2022): no disponible en la informacion proporcionada
- Referencia XSTest (Röttger et al., 2024): no disponible en la informacion proporcionada
